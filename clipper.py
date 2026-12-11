"""Clip Vyrex: turn a long video into scored, captioned vertical Shorts.

  python clipper.py clips  <youtube link or file> [-n 20] [--layout blur|split] [--cam x,y,w,h]
  python clipper.py rank   "Funniest Moments" a.mp4=Label b.mp4=Label ... [--no-voice]
"""
import argparse, asyncio, html, json, os, random, re, subprocess, sys, threading, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import imageio_ffmpeg

import judge

ROOT = Path(__file__).parent
OUT = ROOT / "out"
FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1080, 1920
VOICE = "en-US-ChristopherNeural"
HOOK_WORDS = set("what why how no bro wait oh stop never insane crazy actually wtf nah dude "
                 "omg look watch secret worst best first".split())


STOP = threading.Event()  # set by the app's Stop button
GAMEPLAY = ROOT / "gameplay"  # your own recordings to play underneath clips


class Stopped(Exception):
    pass


def ff(*args, cwd=None):
    p = subprocess.Popen([FF, "-y", "-hide_banner", "-loglevel", "error", *map(str, args)], cwd=cwd,
                         stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, errors="replace")
    while True:
        try:
            _, err = p.communicate(timeout=0.5)
            break
        except subprocess.TimeoutExpired:
            if STOP.is_set():
                p.kill()
                p.communicate()
                raise Stopped()
    if p.returncode:
        raise RuntimeError("ffmpeg failed: " + err[-1500:])


def gameplay_files():
    return [p for p in GAMEPLAY.glob("*") if p.suffix.lower() in (".mp4", ".mov", ".mkv", ".webm")]


def duration(path):
    p = subprocess.run([FF, "-hide_banner", "-i", str(path)], capture_output=True, text=True, errors="replace")
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", p.stderr)
    if not m:
        raise RuntimeError(f"cannot read {path}")
    return int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])


def fetch(src, work, log=print):
    """Return (video path, info). Accepts a local file or a URL."""
    if Path(src).is_file():
        return Path(src).resolve(), {"title": Path(src).stem, "channel": "", "url": "",
                                     "path": str(Path(src).resolve())}
    import yt_dlp
    opts = {"format": "bv*[height<=1080]+ba/b[height<=1080]", "merge_output_format": "mp4",
            "outtmpl": str(work / "source.%(ext)s"), "ffmpeg_location": FF,
            "noplaylist": True, "quiet": True, "noprogress": True,
            # the top comments, for the ones that point at a moment
            "getcomments": True, "extractor_args": {"youtube": {"max_comments": ["400", "400", "0", "0"],
                                                                "comment_sort": ["top"]}}}

    def hook(d):
        total = d.get("total_bytes") or d.get("total_bytes_estimate")
        if d.get("status") == "downloading" and total:
            log(f"Getting the video {int(d['downloaded_bytes'] * 100 / total)}%")

    opts["progress_hooks"] = [hook]
    with yt_dlp.YoutubeDL(opts) as y:
        info = y.extract_info(src, download=True)
    path = next(p for p in work.glob("source.*") if p.suffix in (".mp4", ".mkv", ".webm"))
    return path.resolve(), {"title": info.get("title", ""), "channel": info.get("channel", ""),
                            "url": info.get("webpage_url", src), "license": info.get("license"),
                            **judge.signals(info)}


def transcribe(video, work, model_name, log=print):
    """Runs in its own process: loading the speech model twice in one program can freeze it."""
    cache = work / "words.json"
    if not cache.exists():
        errors = work / "transcribe.log"
        with open(errors, "w", encoding="utf-8") as err:
            p = subprocess.Popen([sys.executable, str(Path(__file__).resolve()), "_transcribe",
                                  str(video), str(cache), model_name],
                                 stdout=subprocess.PIPE, stderr=err, text=True, errors="replace")
            try:
                for line in p.stdout:
                    if line.startswith("PCT "):
                        log(f"Transcribing {line.split()[1]}%")
            except BaseException:  # stopped: don't leave the speech model running
                p.kill()
                p.wait()
                raise
        if p.wait() or not cache.exists():
            raise RuntimeError("Transcribing failed: " + errors.read_text(errors="replace")[-300:])
        errors.unlink()
    return json.loads(cache.read_text(encoding="utf-8"))


def _transcribe_now(video, cache, model_name):
    from faster_whisper import WhisperModel

    def run(device, compute):
        model = WhisperModel(model_name, device=device, compute_type=compute)
        # beam_size=1 is about twice as fast and nearly as accurate for captions
        segments, info = model.transcribe(video, word_timestamps=True, vad_filter=True, beam_size=1,
                                          condition_on_previous_text=False)
        words = []
        for s in segments:
            words += [{"s": w.start, "e": w.end, "w": w.word.strip()} for w in s.words]
            print("PCT", min(99, int(s.end * 100 / max(info.duration, 1))), flush=True)
        return words

    try:
        words = run("cuda", "int8_float32")
    except Exception:  # missing CUDA libraries is common on Windows
        words = run("cpu", "int8")
    Path(cache).write_text(json.dumps(words), encoding="utf-8")


def loudness(video, work):
    """RMS loudness per half second, as z-scores."""
    wav = work / "audio.wav"
    ff("-i", video, "-vn", "-ac", 1, "-ar", 16000, wav)
    with wave.open(str(wav)) as f:
        a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32)
    wav.unlink()
    n = 8000
    rms = np.sqrt((a[: len(a) // n * n].reshape(-1, n) ** 2).mean(axis=1) + 1)
    return (rms - rms.mean()) / (rms.std() + 1e-6)


def sentences(words):
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        gap = words[i + 1]["s"] - w["e"] if i + 1 < len(words) else 9
        if w["w"].endswith((".", "?", "!")) or gap > 0.8:
            out.append(cur)
            cur = []
    return out


def pick(ctx, lo=30, hi=45, from_s=0, to_s=None):
    """Every moment worth considering, best first. Overlaps are removed later."""
    words, loud = ctx["words"], ctx["loud"]
    to_s = to_s or len(loud) / 2
    spans = []
    sents = sentences([w for w in words if w["s"] >= from_s and w["e"] <= to_s])
    for i, first in enumerate(sents):
        start = max(0.0, first[0]["s"] - 0.15)
        for last in sents[i:]:
            end = last[-1]["e"] + 0.35
            if end - start > hi + 15:
                break
            if end - start >= lo and lo <= sum(y - x for x, y in tighten(words, loud, start, end)) <= hi:
                spans.append((start, end))
    if ctx["heat"] is not None:  # the most replayed spots count even when nobody is talking
        length = (lo + hi) / 2
        for t in np.argsort(ctx["heat"])[::-1][::10][:40] / 2:
            start = min(max(from_s, t - 0.5 * length), to_s - length)
            if start >= from_s:
                spans.append((float(start), float(start + length)))
    cands = []
    for start, end in spans:
        score, parts, peak = judge.score(ctx, start, end, HOOK_WORDS)
        cands.append({"start": start, "end": end, "score": score, "parts": parts, "peak": peak})
    return sorted(cands, key=lambda c: -c["score"])


def apart(cands, n):
    chosen = []
    for c in cands:
        if all(c["end"] <= o["start"] or c["start"] >= o["end"] for o in chosen):
            chosen.append(c)
        if len(chosen) == n:
            break
    return chosen


def stamp(t):
    t = max(0, t)
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def no_emoji(text):
    """The font burned into the video has no emojis, so they only go in the YouTube title."""
    return re.sub(r"[☀-➿️‍🀀-🫿]", "", text).strip()


# slurs are muted and masked; strong swearing is only masked. Both get Shorts held back or removed.
SLURS = re.compile(r"\b(n+i+(g{2,}(a+h?|e+r+)|g+a+h?)s?|f+a+g+(g+o+t+)?s?|r+e+t+a+r+d+(s|ed)?)\b", re.I)
SWEARS = re.compile(r"\b(\w*fuck\w*|\w*shit\w*|bitch\w*|cunt\w*)\b", re.I)


def censor(text):
    for pattern in (SLURS, SWEARS):
        text = pattern.sub(lambda m: m[0][0] + "*" * (len(m[0]) - 1), text)
    return text


def clean(text):
    text = censor(text)
    return re.sub(r"[{}\\\n]", "", text)


ASS_HEAD = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Cap,Impact,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,8,3,2,60,60,520,1
Style: Title,Arial Black,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,7,2,8,60,60,150,1
Style: List,Arial Black,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,7,50,50,0,1
Style: Credit,Arial,34,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,3,0,2,40,40,300,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""


def event(start, end, style, text, layer=0):
    return f"Dialogue: {layer},{stamp(start)},{stamp(end)},{style},,0,0,0,,{text}\n"


def caption_events(words, start, end):
    """Two or three words at a time, the spoken word highlighted yellow."""
    inside = [w for w in words if start <= w["s"] < end]
    groups, cur = [], []
    for w in inside:
        if cur and (len(cur) == 3 or w["s"] - cur[-1]["e"] > 0.6 or cur[-1]["w"].endswith((".", "?", "!"))
                    or sum(len(x["w"]) for x in cur) + len(w["w"]) > 15):
            groups.append(cur)
            cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    out = ""
    for gi, g in enumerate(groups):
        stop = groups[gi + 1][0]["s"] if gi + 1 < len(groups) else g[-1]["e"] + 0.3
        stop = min(stop, g[-1]["e"] + 0.5, end)
        for i, w in enumerate(g):
            a = w["s"] - start
            b = (g[i + 1]["s"] if i + 1 < len(g) else stop) - start
            line = " ".join((r"{\c&H00F0FF&}" + clean(x["w"]).upper() + r"{\c&HFFFFFF&}") if j == i
                            else clean(x["w"]).upper() for j, x in enumerate(g))
            pop = r"{\fscx85\fscy85\t(0,90,\fscx100\fscy100)}" if i == 0 else ""
            out += event(a, max(b, a + 0.05), "Cap", pop + line)
    return out


def tighten(words, loud, start, end, gap=1.0):
    """Parts of the clip to keep, relative to start. Cuts long pauses only when they are also
    quiet, so a loud silent reaction stays in."""
    inside = [w for w in words if start <= w["s"] < end]
    keep, begin = [], 0.0
    for a, b in zip(inside, inside[1:]):
        if b["s"] - a["e"] > gap:
            seg = loud[int(a["e"] * 2) + 1: int(b["s"] * 2)]
            if len(seg) and seg.max() < 0:
                keep.append((begin, a["e"] + 0.3 - start))
                begin = b["s"] - 0.2 - start
    keep.append((begin, end - start))
    return keep


def squeeze(t, keep):
    """Where time t (relative to the clip start) lands after the cuts."""
    out = 0.0
    for a, b in keep:
        if t < a:
            return out
        if t <= b:
            return out + t - a
        out += b - a
    return out


def layout_filter(layout, cam):
    if layout == "split":
        x, y, w, h = cam
        return (f"[0:v]split[a][b];"
                f"[a]crop=iw*{w}:ih*{h}:iw*{x}:ih*{y},scale={W}:704:force_original_aspect_ratio=increase,crop={W}:704[top];"
                f"[b]scale={W}:1216:force_original_aspect_ratio=increase,crop={W}:1216[bot];"
                f"[top][bot]vstack[v0]")
    # "zoom" cuts the sides off to a square, so the picture is nearly twice as tall on a phone
    front = "crop='min(iw,ih)':ih," if layout == "zoom" else ""
    return (f"[0:v]split[a][b];"
            f"[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=8:2,"
            f"scale={W}:{H},eq=brightness=-0.12[bg];"
            f"[b]{front}scale={W}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2[v0]")


def render(video, start, end, ass_text, out, layout="blur", cam=(0, 0, .3, .3), punch=None, keep=None, under=None, mute=()):
    """keep and punch are relative to start; punch is on the timeline after the cuts.
    under is (gameplay file, where to start in it) to play below the clip."""
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    ass = out.with_suffix(".ass")
    # with gameplay underneath, the captions sit on the seam between the two pictures
    head = ASS_HEAD.replace(",60,60,520,1", ",60,60,830,1") if under else ASS_HEAD
    if layout == "split" and not under:  # keep the title off the face: put it just under the camera
        head = head.replace(",60,60,150,1", ",60,60,730,1")
    ass.write_text(head + ass_text, encoding="utf-8")
    graph = layout_filter(layout, cam)
    pick_video, pick_audio = "null", "anull"
    if keep and len(keep) > 1:
        expr = "+".join(f"between(t,{a:.2f},{b:.2f})" for a, b in keep)
        pick_video = f"fps=30,select='{expr}',setpts=N/30/TB"
        pick_audio = f"aselect='{expr}',asetpts=N/SR/TB"
    if under:
        fit = ("force_original_aspect_ratio=decrease,pad=1080:1056:(ow-iw)/2:(oh-ih)/2" if layout == "blur"
               else "force_original_aspect_ratio=increase,crop=1080:1056")
        graph = (f"[vin]fps=30,scale=1080:1056:{fit},setsar=1[top];[1:v]fps=30,"
                 f"scale=1080:864:force_original_aspect_ratio=increase,crop=1080:864,setsar=1[bot];"
                 f"[top][bot]vstack=shortest=1[v0]")
    graph = f"[0:v]{pick_video}[vin];" + graph.replace("[0:v]", "[vin]")
    last = "v0"
    if punch is not None:  # zoom punch-in on the loudest moment
        z = f"if(between(t,{punch:.2f},{punch + 1.6:.2f}),1.14,1)"
        graph += (f";[v0]scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':eval=frame,"
                  f"crop={W}:{H}[v1]")
        last = "v1"
    graph += f";[{last}]fps=30,setsar=1,ass={ass.name},format=yuv420p[v]"
    # sound effects are generated here: a whoosh to open, a low boom on the zoom punch
    stereo = "aformat=sample_rates=48000:channel_layouts=stereo"
    quiet = "+".join(f"between(t,{a:.2f},{b:.2f})" for a, b in mute)
    quiet = f",volume=0:enable='{quiet}'" if quiet else ""
    graph += (f";[0:a]{pick_audio},{stereo}{quiet}[voice];anoisesrc=d=0.35:c=pink:r=48000:a=0.5,highpass=f=900,"
              f"afade=t=in:d=0.22,afade=t=out:st=0.22:d=0.13,{stereo}[whoosh]")
    sounds = "[voice][whoosh]"
    if punch is not None:
        ms = max(0, int(punch * 1000))
        graph += f";sine=f=58:d=0.5:r=48000,afade=t=out:d=0.5,volume=2.5,{stereo},adelay={ms}|{ms}[boom]"
        sounds += "[boom]"
    graph += (f";{sounds}amix=inputs={sounds.count('[')}:duration=first:normalize=0,"
              f"loudnorm=I=-14:TP=-1.5,aresample=48000[a]")
    below = (["-stream_loop", -1, "-ss", f"{under[1]:.2f}", "-t", f"{end - start:.2f}", "-i",
              Path(under[0]).resolve()] if under else [])
    common = ["-ss", f"{start:.2f}", "-t", f"{end - start:.2f}", "-i", Path(video).resolve(), *below,
              "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-c:a", "aac", "-b:a", "160k"]
    try:
        ff(*common, "-c:v", "h264_nvenc", "-preset", "p5", "-cq", 23, "-b:v", 0, out.name, cwd=out.parent)
    except RuntimeError:
        ff(*common, "-c:v", "libx264", "-preset", "veryfast", "-crf", 22, out.name, cwd=out.parent)
    ass.unlink()


def title_for(words, start, end):
    inside = [w for w in words if start <= w["s"] < end]
    if not inside:
        return ""
    best = max(sentences(inside), key=lambda s: sum(x["w"].lower().strip(".,!?") in HOOK_WORDS for x in s)
               + s[-1]["w"].endswith(("?", "!")) * 2 - abs(len(s) - 7) * 0.2)
    return clean(" ".join(w["w"] for w in best[:8])).rstrip(".,")


def describe(kind, title, info):
    """Short description in the style current Shorts use: one line, credit, a few hashtags."""
    channel = info.get("channel", "")
    tag = "#" + re.sub(r"\W+", "", channel).lower() if channel else ""
    line = f"Ranking the {title} 😂 Which one got you?" if kind == "ranking" else f"{title} 😭"
    tags = "#ranking #funny #funnymoments #shorts" if kind == "ranking" else "#streamerclips #funnymoments #shorts"
    credit = f"Credit: {channel} {info.get('url', '')}".strip() if channel else ""
    return "\n\n".join(x for x in (line, credit, f"{tag} {tags}".strip()) if x)


def slim(info):
    return {k: v for k, v in info.items() if k not in ("heat", "comments")}


def framing(layout, cam, ai):
    """"auto" follows what the AI saw; without it the whole picture is kept."""
    if layout != "auto":
        return layout, cam
    if ai.get("facecam"):
        return "split", tuple(ai["facecam"])
    return ("zoom" if ai.get("framing") == "zoom" else "blur"), cam


def make_clips(src, n=20, layout="auto", cam=(0, 0, .3, .3), model="base.en", job=None, log=print,
               lo=30, hi=45, from_s=0, to_s=None, gameplay=False):
    job = job or re.sub(r"\W+", "-", src)[-40:].strip("-")
    work = OUT / job
    work.mkdir(parents=True, exist_ok=True)
    log("Getting the video")
    video, info = fetch(src, work, log)
    log("Transcribing")
    pool = ThreadPoolExecutor(1)  # the picture check runs while the speech model works
    moving = pool.submit(judge.motion, FF, video, STOP)
    words = transcribe(video, work, model, log)
    pool.shutdown(wait=False)
    log("Finding the best moments")
    loud = loudness(video, work)
    log("Watching the picture")
    ctx = {"words": words, "loud": loud, "motion": moving.result(),
           "heat": judge.heat_track(info.get("heat"), len(loud)), "comments": info.get("comments", [])}
    log("Judging the moments")
    shortlist = apart(pick(ctx, lo, hi, from_s, to_s), min(12, max(8, 2 * n)))
    if not shortlist:
        raise RuntimeError(f"No {lo}-{hi} second moments found. Try a shorter length or a wider time range.")
    log("Asking the AI about the best moments")
    verdicts, ai_note = judge.review(FF, video, info, ctx, shortlist)
    for i, c in enumerate(shortlist):
        if i in verdicts:  # the AI saw it; the viewer signals still count for something
            c.update(ai=verdicts[i], score=round(0.65 * verdicts[i]["score"] + 0.35 * c["score"]))
        elif verdicts:
            c["score"] = round(0.35 * c["score"])
    chosen = apart(sorted(shortlist, key=lambda c: -c["score"]), n)
    used = [x for x, have in (("most replayed", ctx["heat"] is not None), ("viewer comments", ctx["comments"]))
            if have]
    judged = (f"Scored from {' and '.join(used)}, plus sound and picture. " if used
              else "No viewer data for this video, so scored from sound, picture and dialogue. ") + ai_note
    base_tags = judge.hashtags(info)
    clips = []
    for i, c in enumerate(chosen, 1):
        log(f"Rendering clip {i}/{len(chosen)}")
        ai = c.get("ai", {})
        title = clean(ai.get("title") or judge.comment_title(ctx, c["start"], c["end"])
                      or title_for(words, c["start"], c["end"]) or info["title"][:60])
        if not ai.get("title") and info["channel"] and info["channel"].lower() not in title.lower():
            title = f"{info['channel']}: {title}"
        title = censor(title)
        tags = judge.hashtags(info, ai["hashtags"]) if ai.get("hashtags") else base_tags
        keep = tighten(words, loud, c["start"], c["end"])
        length = sum(y - x for x, y in keep)
        moved = [{**w, "s": squeeze(w["s"] - c["start"], keep), "e": squeeze(w["e"] - c["start"], keep)}
                 for w in words if c["start"] <= w["s"] < c["end"]]
        ass = event(0, length, "Title", no_emoji(title).upper()) + caption_events(moved, 0, length)
        if info["channel"]:
            ass += event(0, length, "Credit", "from: " + clean(info["channel"]))
        name = f"clip{i:02d}_score{c['score']}.mp4"
        shape, box = framing(layout, cam, ai)
        under = None
        if gameplay and gameplay_files():
            loop = random.choice(gameplay_files())
            under = (loop, random.uniform(0, max(0.0, duration(loop) - length - 1)))
        render(video, c["start"], c["end"], ass, work / name, shape, box,
               punch=squeeze(c["peak"] - c["start"], keep), keep=keep, under=under,
               mute=[(w["s"], w["e"] + 0.05) for w in moved if SLURS.search(w["w"])])
        clips.append({"file": name, "title": judge.tagged_title(title, tags), "description": judge.description(title, ai.get("why"), info, tags),
                      "why": censor(ai.get("why", "")),
                      "score": c["score"], "parts": c["parts"],
                      "start": round(c["start"], 1), "seconds": round(c["end"] - c["start"], 1),
                      "cut": round(c["end"] - c["start"] - length, 1)})
        # saved after every clip, so the app can show each one as soon as it is ready
        (work / "report.json").write_text(json.dumps({"source": slim(info), "judged": judged, "clips": clips}, indent=2),
                                          encoding="utf-8")
    write_report(work, info, clips)
    log(f"Done: {len(clips)} clips in {work}")
    return work


def write_report(work, info, clips):
    cards = "".join(
        f"<figure><video src='{c['file']}' controls preload='metadata'></video><figcaption>"
        f"<b>{c['score']}/100</b> {html.escape(c['title'])}<br><small>"
        + " · ".join(f"{k} {v}" for k, v in c["parts"].items()) + "</small></figcaption></figure>"
        for c in clips)
    (work / "report.html").write_text(
        "<meta charset=utf-8><title>Clips</title><style>body{font:15px system-ui;background:#111;color:#eee;"
        "display:flex;flex-wrap:wrap;gap:16px;padding:16px}figure{width:260px;margin:0}video{width:100%}</style>"
        + cards, encoding="utf-8")


def speak(text, out):
    import edge_tts
    asyncio.run(edge_tts.Communicate(text, VOICE, rate="+12%").save(str(out)))


RANK_COLORS = ["&H00D7FF&", "&HE0E0E0&", "&H3C8CE0&", "&H66FF66&", "&HFFCC33&",
               "&HFF66CC&", "&H6666FF&", "&HFFFF66&", "&H99FF99&", "&HCC99FF&"]


def make_ranking(title, items, voice=True, out=None, max_each=11.0, info=None, log=print):
    """items: [(path, label)] or [(path, label, start, end, words)] in play order.
    Counts down, so the last item is number 1."""
    out = Path(out or OUT / "rankings" / (re.sub(r"\W+", "-", title).strip("-") + ".mp4")).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    n = len(items)
    words_in_title = clean(title).upper().split()
    half = len(words_in_title) // 2
    heading = ("RANKING " + " ".join(words_in_title[:half]) + r"\N{\c&H00F0FF&}"
               + " ".join(words_in_title[half:]))
    parts = []
    for i, (path, label, *cut) in enumerate(items):
        log(f"Rendering ranking part {i + 1}/{n}")
        rank = n - i
        start = cut[0] if cut else 0
        length = min(cut[1] - start if cut else duration(path), max_each)
        ass = event(0, length, "Title", heading)
        for r in range(1, n + 1):
            text = f"{r}."
            if r >= rank:
                text += " " + clean(items[n - r][1])
            ass += event(0, length, "List",
                         rf"{{\pos(50,{470 + (r - 1) * 96})\c{RANK_COLORS[(r - 1) % 10]}}}{text}")
        if cut:
            ass += caption_events(cut[2], start, start + length)
        part = out.parent / f"_part{i}.mp4"
        render(path, start, start + length, ass, part)
        if voice:
            line = out.parent / "_voice.mp3"
            speak(f"Number {rank}. {label}", line)
            mixed = out.parent / f"_mix{i}.mp4"
            ff("-i", part, "-i", line, "-filter_complex",
               "[0:a]volume=0.8[a];[1:a]volume=1.4[b];[a][b]amix=inputs=2:duration=first:normalize=0[m]",
               "-map", "0:v", "-map", "[m]", "-c:v", "copy", "-c:a", "aac", "-ar", 48000, mixed)
            line.unlink()
            os.replace(mixed, part)
        parts.append(part)
    listing = out.parent / "_list.txt"
    listing.write_text("".join(f"file '{p.name}'\n" for p in parts), encoding="utf-8")
    ff("-f", "concat", "-safe", 0, "-i", listing.name, "-c", "copy", out, cwd=out.parent)
    for p in [*parts, listing]:
        p.unlink()
    # list the ranking video in report.json so the app can upload it
    report = out.parent / "report.json"
    data = json.loads(report.read_text(encoding="utf-8")) if report.exists() else {"source": {}, "clips": []}
    data["clips"] = [c for c in data["clips"] if c["file"] != out.name]
    data["clips"].append({"file": out.name, "title": judge.tagged_title(f"Ranking the {title} 😂", "#ranking #funny"),
                          "description": describe("ranking", title, info or {})})
    report.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return out


def main():
    sys.stdout.reconfigure(errors="replace")  # emoji titles on Windows consoles
    if sys.argv[1:2] == ["_transcribe"]:
        return _transcribe_now(*sys.argv[2:5])
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("clips")
    c.add_argument("src")
    c.add_argument("-n", type=int, default=20)
    c.add_argument("--layout", choices=["auto", "zoom", "blur", "split"], default="auto")
    c.add_argument("--cam", default="0,0,0.3,0.3", help="facecam box as fractions x,y,w,h (split layout)")
    c.add_argument("--model", default="base.en")
    c.add_argument("--job")
    c.add_argument("--min", type=int, default=30, help="shortest clip in seconds")
    c.add_argument("--max", type=int, default=45, help="longest clip in seconds")
    r = sub.add_parser("rank")
    r.add_argument("title")
    r.add_argument("items", nargs="+", help="file.mp4=Label, listed from worst to best")
    r.add_argument("--no-voice", action="store_true")
    a = ap.parse_args()
    if a.cmd == "clips":
        make_clips(a.src, a.n, a.layout, tuple(map(float, a.cam.split(","))), a.model, a.job, lo=a.min, hi=a.max)
    else:
        items = [tuple(x.split("=", 1)) if "=" in x else (x, "") for x in a.items]
        print(make_ranking(a.title, items, voice=not a.no_voice))


if __name__ == "__main__":
    sys.exit(main())
