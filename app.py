"""Clip Vyrex web app. Run: python app.py  (it opens http://localhost:8756)"""
import html, json, os, re, shutil, subprocess, threading, traceback, time, webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, unquote

import clipper
import upload

PORT = int(os.environ.get("CLIP_PORT", 8756))
HOSTS = (f"localhost:{PORT}", f"127.0.0.1:{PORT}")
LOGO = clipper.ROOT / "brand" / "avatar.png"
state = {"busy": False, "log": "", "started": 0, "ranking": False, "job": ""}
STEPS = ["Download", "Listen", "Pick moments", "Render"]
lock = threading.Lock()
esc = html.escape

# Look: the page borrows the style burned into the clips themselves (heavy condensed
# type, white and caption yellow with a black edge) over the channel's violet.
STYLE = """<style>
:root{--ink:#130f1f;--panel:#1f1833;--line:#372c57;--violet:#7c3aed;--yellow:#ffe600;--text:#f6f3ff;--mute:#a99fc4}
*{box-sizing:border-box}
body{margin:0;background:var(--ink);color:var(--text);font:16px/1.45 Bahnschrift,"Segoe UI",system-ui,sans-serif}
.app{display:grid;grid-template-columns:264px minmax(0,1fr);min-height:100vh}
aside{background:#0e0a19;border-right:1px solid var(--line);padding:18px 14px;display:flex;flex-direction:column;gap:6px;position:sticky;top:0;height:100vh;overflow-y:auto}
.brand{display:flex;align-items:center;gap:10px;font:26px Impact,"Arial Black",sans-serif;color:var(--text);text-decoration:none;padding:0 4px 14px}
.brand img{width:36px;height:36px;border-radius:50%}
.new{background:var(--yellow);color:#160f00;margin-bottom:14px}
aside p{margin:6px 6px 2px;color:var(--mute);font-size:13px}
.item{display:grid;grid-template-columns:34px minmax(0,1fr);gap:10px;align-items:center;padding:8px;border-radius:10px;color:var(--text);text-decoration:none;font-size:14px}
.item:hover{background:var(--panel)}.item[aria-current]{background:var(--panel);box-shadow:inset 3px 0 var(--yellow)}
.item b{display:grid;place-items:center;height:34px;border-radius:8px;background:var(--line);font:18px Impact,sans-serif;font-weight:400}
.item span{overflow:hidden;white-space:nowrap;text-overflow:ellipsis}.item small{display:block;color:var(--mute)}
aside details{margin-top:auto;padding:6px;font-size:14px}
main{padding:28px 32px 80px;max-width:1180px;width:100%;margin:0 auto}
.composer{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:22px;max-width:760px;margin:0 auto}
.composer input,.composer select,.composer .kinds label{background:var(--ink)}
h1,h2{font-family:Impact,"Arial Black",sans-serif;font-weight:400;letter-spacing:.4px;margin:0}
h1{font-size:clamp(30px,4vw,44px);line-height:1.1;text-align:center;margin:12px 0 20px}
h2{font-size:26px;margin:44px 0 4px}
.note{color:var(--mute);margin:0 0 18px;font-size:14px}
input,select,textarea{width:100%;font:inherit;color:var(--text);background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:11px 13px}
textarea{resize:vertical;font-size:14px}
:focus-visible{outline:3px solid var(--yellow);outline-offset:2px}
.paste{display:flex;gap:10px}
.paste input{font-size:19px;padding:16px 18px}
button,.btn{font:inherit;font-weight:700;border:0;border-radius:10px;padding:11px 16px;cursor:pointer;background:var(--violet);color:#fff;text-decoration:none;text-align:center;display:inline-block}
button:disabled{opacity:.45;cursor:default}
.go{background:var(--yellow);color:#160f00;font:22px Impact,"Arial Black",sans-serif;padding:0 28px;white-space:nowrap}
.quiet{background:transparent;border:1px solid var(--line);color:var(--text);font-weight:400}
.kinds{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:12px 0}
.kinds label{border:2px solid var(--line);border-radius:12px;padding:12px 16px;cursor:pointer;background:var(--panel)}
.kinds input{position:absolute;opacity:0;width:1px}
.kinds b{display:block;font-size:18px}.kinds span{color:var(--mute);font-size:14px}
.kinds label:has(input:checked){border-color:var(--yellow)}
.kinds label:has(input:focus-visible){outline:3px solid var(--yellow)}
#ranktitle{display:none}.maker:has(input[value=ranking]:checked) #ranktitle{display:block}
.under{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:12px;font-size:14px}
.under label{display:flex;align-items:center;gap:8px}.under input{width:auto}.under span{color:var(--mute);font-size:13px}
.ranges{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:10px;font-size:13px;color:var(--mute)}
details{margin-top:12px}summary{cursor:pointer;color:var(--mute)}
details>div{display:grid;gap:10px;margin-top:10px}
.status{max-width:760px;margin:18px auto 0;padding:16px 20px;border-radius:14px;background:var(--panel);border:1px solid var(--line);overflow-wrap:anywhere}
.status.working{border-color:var(--violet)}.status.finished{border-color:#2fd37a}.status.failed{border-color:#ff5c6c;color:#ffb3ba}
.line{display:flex;justify-content:space-between;gap:14px}.line b{font:24px Impact,sans-serif;font-weight:400;color:var(--yellow)}
.bar{height:14px;border-radius:7px;background:var(--ink);margin:10px 0;overflow:hidden}
.bar div{height:100%;border-radius:7px;background:linear-gradient(90deg,#7c3aed,#ff4fa3,#ffe600);transition:width .6s}
.working .bar div{background-image:repeating-linear-gradient(45deg,transparent 0 10px,#ffffff30 10px 20px),linear-gradient(90deg,#7c3aed,#ff4fa3,#ffe600);animation:move 1s linear infinite}
.finished .bar div{background:#2fd37a}
@keyframes move{to{background-position:28px 0,0 0}}
@media(prefers-reduced-motion:reduce){.working .bar div{animation:none}}
.pills{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;list-style:none;margin:0;padding:0;font-size:13px;color:var(--mute);text-align:center}
.pills li{padding:5px;border-radius:8px;background:var(--ink)}
.pills li.done{color:#07200f;background:#2fd37a}.pills li.now{color:#160f00;background:var(--yellow);font-weight:700}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:30px 22px}
.clip{display:flex;flex-direction:column;gap:9px;min-width:0}
.screen{position:relative}
video{width:100%;aspect-ratio:9/16;background:#000;border-radius:16px;display:block}
.score{position:absolute;right:10px;top:13%;font:46px/1 Impact,"Arial Black",sans-serif;color:var(--yellow);-webkit-text-stroke:6px #000;paint-order:stroke fill;pointer-events:none}
.score small{font-size:17px;color:#fff;-webkit-text-stroke:4px #000}
.bars{display:grid;grid-template-columns:54px 1fr;gap:3px 8px;font-size:12px;color:var(--mute);align-items:center}
.bars i{height:5px;border-radius:3px;background:linear-gradient(90deg,var(--violet) var(--v),var(--line) var(--v))}
.row{display:flex;gap:8px}.row>*{flex:1}
.posted{color:#2fd37a;font-weight:700;margin:8px 0 0}
.steps{background:var(--panel);border:1px solid var(--yellow);border-radius:12px;padding:10px 12px 10px 30px;margin:0;font-size:14px}
.rankform{max-width:720px;display:grid;gap:8px}
.rankform label{display:grid;grid-template-columns:26px 1fr;align-items:center;font:22px Impact,sans-serif;color:var(--yellow)}
a{color:#c4b5fd}
@media(max-width:860px){.app{display:block}aside{position:static;height:auto;max-height:46vh;border-right:0}main{padding:18px 14px 60px}}
@media(max-width:560px){.ranges{grid-template-columns:1fr 1fr}.paste{flex-direction:column}.go{padding:14px}.kinds{grid-template-columns:1fr}}
</style>"""

SCRIPT = """<script>
// "Post to YouTube" without any key: copy the description, open YouTube's upload page,
// and have the app highlight the video file (named after the title) so it can be dragged in.
function post(btn){
  const card = btn.closest('.clip'), f = card.querySelector('form');
  navigator.clipboard.writeText(f.description.value).catch(()=>{});
  window.open('https://www.youtube.com/upload', '_blank');
  fetch('/post', {method:'POST', body:new URLSearchParams(new FormData(f))})
    .then(r => { card.querySelector('.steps').hidden = !r.ok; if(!r.ok) alert('Could not prepare the file.'); });
}
// show finished clips while the rest are still rendering, without disturbing ones being watched
async function addClips(job){
  const page = new DOMParser().parseFromString(await (await fetch('/job/'+job)).text(), 'text/html');
  const fresh = page.querySelector('.grid'), here = document.querySelector('.grid');
  if(!fresh) return;
  if(!here || here.dataset.job !== job){ document.getElementById('results').innerHTML = page.getElementById('results').innerHTML; return; }
  fresh.querySelectorAll('.clip').forEach(c => { if(!here.querySelector(`[data-file="${c.dataset.file}"]`)) here.append(c); });
}
function copyText(btn){
  navigator.clipboard.writeText(btn.closest('form').description.value).then(()=>btn.textContent='Copied');
}
</script>"""


def background(work, *args):
    """Run one long task at a time and show its progress on the page."""
    with lock:
        if state["busy"]:
            return
        clipper.STOP.clear()
        state.update(busy=True, log="Starting", started=time.time(), ranking=False, job="")

    def run():
        try:
            work(*args)
        except Exception as e:
            if clipper.STOP.is_set():
                state["log"] = "Stopped. Clips that were already finished are kept."
            else:
                traceback.print_exc()
                state["log"] = f"That didn't work: {str(e)[:300]}"
        finally:
            clipper.STOP.clear()
            state["busy"] = False

    threading.Thread(target=run, daemon=True).start()


def log(message):
    if clipper.STOP.is_set():
        raise clipper.Stopped()
    state["log"] = message


def make(url, n, layout, kind, title, lo=30, hi=45, from_s=0, to_s=None, gameplay=False):
    ranking = state["ranking"] = kind == "ranking"
    name = state["job"] = time.strftime("job-%Y%m%d-%H%M%S")
    job = clipper.OUT / name
    try:
        clipper.make_clips(url, 5 if ranking else n, layout, job=name, log=log,
                           lo=lo, hi=hi, from_s=from_s, to_s=to_s, gameplay=gameplay)
        if ranking:
            clips = upload.pending(job)[0]["clips"]
            rank(job, title, [(i, " ".join([w for w in c["title"].split() if w[0] != "#"][:3])) for i, c in enumerate(clips)])
        else:
            log("Your clips are ready.")
    finally:
        free_space(job)
        if clipper.STOP.is_set() and not (job / "report.json").exists():
            shutil.rmtree(job, ignore_errors=True)
            state["job"] = ""


def free_space(job):
    """The downloaded video is by far the biggest file and is not needed once clips exist."""
    for p in [*job.glob("source.*"), job / "audio.wav"]:
        try:
            p.unlink(missing_ok=True)
        except OSError:  # still being read; it goes when you delete the job
            pass


def connect():
    log("Finish the sign-in in the browser window that just opened")
    log(f"Connected to {upload.connect()['title']}")


def send(job, clip, now):
    upload.upload(job, [clip], "confirmed in app: made it or have permission", log=log, interactive=False, now=now)


def source_of(job):
    return next((p for p in job.glob("source.*") if p.suffix in (".mp4", ".mkv", ".webm")), None)


def rank(job, title, picks):
    """picks: [(clip index, label)] best first."""
    report = upload.pending(job)[0]
    words = json.loads((job / "words.json").read_text(encoding="utf-8"))
    items = []
    for i, label in reversed(picks):  # play the worst first, number 1 last
        c = report["clips"][i]
        items.append((None, label, c["start"], c["start"] + c["seconds"], words))
    video = source_of(job) or report["source"].get("path")
    if not video:  # it was deleted to save space, so fetch it again
        video = clipper.fetch(report["source"]["url"], job, log)[0]
    items = [(video, *item[1:]) for item in items]
    log("Rendering the ranking video")
    name = re.sub(r"\W+", "-", title).strip("-") + time.strftime("-%H%M%S") + ".mp4"
    clipper.make_ranking(title, items, out=clipper.OUT / "rankings" / name, info=report["source"], log=log)
    free_space(job)
    log("Your ranking video is ready.")


def reveal(job, clip_file, title):
    """Put a copy named after the title in out/to-post and highlight it in File Explorer."""
    folder = clipper.OUT / "to-post"
    folder.mkdir(parents=True, exist_ok=True)
    name = re.sub(r'[\\/:*?"<>|\x00-\x1f]', "", title).strip(" .")[:90] or "clip"
    target = folder / f"{name}.mp4"
    target.unlink(missing_ok=True)
    try:
        os.link(job / clip_file, target)  # takes no extra disk space
    except OSError:
        shutil.copy2(job / clip_file, target)
    if os.name == "nt":
        subprocess.Popen(f'explorer /select,"{target.resolve()}"')


def seconds(text):
    """"90", "1:30" or "1:02:03" as seconds; anything else is ignored."""
    if not re.fullmatch(r"\d+(:\d{1,2}){0,2}", text):
        return 0
    total = 0
    for part in text.split(":"):
        total = total * 60 + int(part)
    return total


def clock(t):
    t = int(t)
    return f"{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


def job_dir(name):
    path = clipper.OUT / name
    return path if name and path.resolve().parent == clipper.OUT.resolve() and (path / "report.json").is_file() else None


def jobs():
    return [p.parent for p in sorted(clipper.OUT.glob("*/report.json"), key=lambda p: -p.stat().st_mtime)]


def job_name(job):
    if job.name == "rankings":
        return "Ranking videos"
    report = upload.pending(job)[0]
    title = report.get("source", {}).get("title") or job.name
    return title[:38] + ("…" if len(title) > 38 else "")


def clip_card(job, i, c, done, connected, when_next=""):
    src = f"/{quote(job.name)}/{quote(c['file'])}"
    badge = f"<div class=score>{c['score']}<small>/100</small></div>" if "score" in c else ""
    bars = "".join(f"<span>{esc(k)}</span><i style='--v:{int(v)}%'></i>" for k, v in c.get("parts", {}).items())
    api = ""
    if c["file"] in done and done[c["file"]].get("manual"):
        api = "<p class=posted>Posted</p>"
    elif c["file"] in done:
        d = done[c["file"]]
        when = "Published" if d.get("now") else f"Scheduled for {esc(d['publishAt'])}"
        api = f"<p class=note>{when}. <a target=_blank href='https://youtube.com/shorts/{esc(d['id'])}'>Open it</a></p>"
    elif connected:
        off = "disabled" if state["busy"] else ""
        api = (f"<div class=row><button formaction=/publish name=when value=now {off}>Publish now</button>"
               f"<button class=quiet formaction=/publish name=when value=later {off}>Schedule</button></div>")
    if c["file"] not in done:
        api += (f"<p class=note style='margin:8px 0 0'>Suggested posting time: <b>{when_next}</b></p>"
                "<button class=quiet formaction=/posted style='width:100%;margin-top:6px'>Mark as posted</button>")
    if "start" in c:
        bars += (f"<span>time</span><span>{clock(c['start'])} to {clock(c['start'] + c['seconds'])} "
                 f"({round(c['seconds'] - c.get('cut', 0))}s clip)</span>")
    if c.get("why"):
        bars += f"<span>why</span><span>{esc(c['why'])}</span>"
    if c.get("cut"):
        bars += f"<span>cut</span><span>{c['cut']}s of dead air removed</span>"
    return f"""<article class=clip data-file='{esc(c['file'])}'><div class=screen><video src='{src}' controls preload=metadata></video>{badge}</div>
<div class=bars>{bars}</div>
<form method=post><input type=hidden name=job value='{esc(job.name)}'><input type=hidden name=i value={i}>
<input name=title value='{esc(c['title'])}' maxlength=100 aria-label=Title>
<details><summary>Description and hashtags</summary><div><textarea name=description rows=6>{esc(c.get('description', ''))}</textarea>
<button type=button class=quiet onclick=copyText(this)>Copy description</button></div></details>
<div class=row style='margin-top:10px'><button type=button onclick=post(this)>Post to YouTube</button>
<a class='btn quiet' href='{src}' download>Download</a></div>{api}</form>
<ol class=steps hidden><li>Drag the highlighted file into the YouTube tab. The title fills itself in.</li>
<li>Click the description box and press Ctrl+V.</li><li>Press Next until you can press Publish.</li></ol></article>"""


def results(job):
    report, done, _ = upload.pending(job)
    connected = upload.connected_channel()
    # two posts a day, so uploads are spaced out instead of dumped at once
    free = iter(upload.slots(len(report["clips"]), 2, upload.booked(clipper.OUT)))
    cards = [clip_card(job, i, c, done, connected,
                       "" if c["file"] in done else next(free).strftime("%a %I:%M %p").replace(" 0", " "))
             for i, c in enumerate(report["clips"])]
    if job.name == "rankings":
        cards.reverse()  # newest first
    note = "Post only footage you made or have permission to use."
    if job.name != "rankings":
        note = (f"Best first. {esc(report.get('judged', ''))} "
                "The score compares moments inside this video; it can't predict views. ") + note
    return (f"<h2>{esc(job_name(job))}</h2><p class=note>{note}</p><div class=grid data-job='{esc(job.name)}'>{''.join(cards)}</div>"
            + ranking_box(job)
            + f"<form method=post action=/delete onsubmit=\"return confirm('Delete these videos from this PC?')\">"
              f"<input type=hidden name=job value='{esc(job.name)}'><button class=quiet style='margin-top:30px' "
              f"{'disabled' if state['busy'] else ''}>Delete these from this PC</button></form>")


def ranking_box(job):
    report = upload.pending(job)[0]
    source = report.get("source", {})
    if job.name == "rankings" or not (source.get("url") or source.get("path")) or len(report["clips"]) < 3:
        return ""
    rows = "".join(f"<label>{n}.<input name=label{n - 1} maxlength=22 value='{esc(' '.join([w for w in c['title'].split() if w[0] != '#'][:3]))}'></label>"
                   for n, c in enumerate(report["clips"][:5], 1))
    return f"""<h2>Turn these into a ranking video</h2><p class=note>Rewrite the labels before you make it.</p>
<form method=post action=/rank class=rankform><input type=hidden name=job value='{esc(job.name)}'>
<input name=title value='Funniest Stream Moments' maxlength=40 required aria-label='Ranking title'>{rows}
<button {'disabled' if state['busy'] else ''}>Make ranking video</button></form>"""


def advanced():
    """Optional direct publishing through Google's API; the Post button works without it."""
    off = "disabled" if state["busy"] else ""
    channel = upload.connected_channel()
    if channel:
        body = (f"<p>Connected to {esc(channel['title'])}.</p>"
                f"<form method=post action=/connect><button class=quiet {off}>Switch account</button></form>")
    elif upload.SECRET.exists():
        body = f"<form method=post action=/connect><button {off}>Connect YouTube</button></form>"
    else:
        body = """<p class=note>Not needed for posting. It adds publishing from inside the app, using a Google API key
that an adult creates (see README). Choose the key file here:</p><input type=file accept=.json id=f>
<form method=post action=/secret id=s><input type=hidden name=json></form>
<script>f.onchange=async()=>{s.json.value=await f.files[0].text();s.submit()}</script>"""
    return f"<details><summary>Direct publishing (optional)</summary><div>{body}</div></details>"


def ready(name):
    """How many clips of the running job can already be watched."""
    job = job_dir(name) if name else None
    try:
        return len(upload.pending(job)[0]["clips"]) if job else 0
    except ValueError:  # the file is being written this instant
        return 0


def progress():
    """Turn the latest message into a step number and a percentage."""
    text = state["log"]
    pct = re.search(r"(\d+)%", text)
    pct = int(pct[1]) if pct else 0
    part = re.search(r"(\d+)/(\d+)", text)
    share = (int(part[1]) - 1) / int(part[2]) if part else 0
    if text.startswith("Getting"):
        step, done = 0, 2 + pct * .13
    elif text.startswith("Transcribing"):
        step, done = 1, 15 + pct * .5
    elif text.startswith(("Finding", "Watching", "Judging", "Asking")):
        step, done = 2, {"F": 66, "W": 67, "J": 68, "A": 69}[text[0]]
    elif text.startswith("Rendering clip"):
        step, done = 3, 70 + share * (15 if state["ranking"] else 29)
    elif text.startswith("Rendering ranking"):
        step, done = 3, (85 + share * 14) if state["ranking"] else (5 + share * 94)
    else:
        step, done = (0, 1) if state["busy"] else (4, 100)
    secs = int(time.time() - state["started"]) if state["started"] else 0
    return {"busy": state["busy"], "text": text, "step": step, "pct": int(done), "secs": secs,
            "failed": text.startswith(("That didn't work", "Stopped")),
            "job": state["job"], "ready": ready(state["job"])}


def status_bar():
    if not state["log"] and not state["busy"]:
        return ""
    p = progress()
    pills = "".join(f"<li class='{'done' if i < p['step'] else 'now' if i == p['step'] else ''}'>{n}</li>"
                    for i, n in enumerate(STEPS))
    kind = "failed" if p["failed"] else "working" if p["busy"] else "finished"
    # While working, update in place every second and reload once at the end.
    poll = """<script>let seen=0;setInterval(async()=>{const p=await(await fetch('/status')).json();
if(!p.busy)return location.href=p.job?'/job/'+p.job:'/';
if(p.ready>seen){seen=p.ready;addClips(p.job)}
const $=i=>document.getElementById(i);$('st').textContent=p.text;$('pct').textContent=p.pct+'%';
$('fill').style.width=p.pct+'%';$('clock').textContent=Math.floor(p.secs/60)+':'+String(p.secs%60).padStart(2,'0');
document.querySelectorAll('.pills li').forEach((li,i)=>li.className=i<p.step?'done':i===p.step?'now':'')},1000)</script>""" if p["busy"] else ""
    numbers = f"<b id=pct>{p['pct']}%</b> <span id=clock>{p['secs'] // 60}:{p['secs'] % 60:02d}</span>" if p["busy"] else ""
    stop = ("<form method=post action=/stop style='margin-top:10px'><button class=quiet>Stop</button></form>"
            if p["busy"] else "")
    return f"""<div class='status {kind}' role=status><div class=line><span id=st>{esc(p['text'])}</span><span>{numbers}</span></div>
{'' if p['failed'] else f"<div class=bar><div id=fill style='width:{p['pct']}%'></div></div><ol class=pills>{pills}</ol>"}{stop}</div>{poll}"""


def home(job=None):
    all_jobs = jobs()
    job = job or (all_jobs[0] if all_jobs else None)
    items = ""
    for j in all_jobs:
        count = len(upload.pending(j)[0]["clips"])
        items += (f"<a class=item href='/job/{quote(j.name)}' {'aria-current=page' if j == job else ''}><b>{count}</b>"
                  f"<span>{esc(job_name(j))}<small>{'ranking' if j.name == 'rankings' else 'clip'}{'s' if count != 1 else ''}</small></span></a>")
    off = "disabled" if state["busy"] else ""
    return f"""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content='width=device-width,initial-scale=1'>
<title>Clip Vyrex</title><link rel=icon href=/logo>{STYLE}<div class=app>
<aside><a class=brand href=/><img src=/logo alt=''>Clip Vyrex</a>
<a class='btn new' href='/#new' onclick="setTimeout(()=>document.querySelector('[name=url]').focus(),50)">New video</a>
<p>Your library</p>{items or '<p>Nothing here yet.</p>'}{advanced()}</aside>
<main><section class=composer id=new>
<h1>Paste a video. Get Shorts.</h1>
<form class=maker method=post action=/make>
<div class=paste><input name=url placeholder='https://youtube.com/watch?v=…' aria-label='YouTube link' required>
<button class=go {off}>Make it</button></div>
<div class=kinds>
<label><input type=radio name=kind value=clips checked><b>Streamer clips</b><span>The best moments, with captions</span></label>
<label><input type=radio name=kind value=ranking><b>Ranking video</b><span>Top 5 countdown with a voice</span></label></div>
<div id=ranktitle><input name=title placeholder='Ranking title, like Funniest Stream Moments' maxlength=40></div>
<div class=ranges><label>Shortest (sec)<input name=lo type=number value=30 min=10 max=170></label>
<label>Longest (sec)<input name=hi type=number value=45 min=15 max=180></label>
<label>Use video from<input name=from placeholder='0:00'></label><label>to<input name=to placeholder='end'></label></div>
<div class=under><label><input type=checkbox name=gameplay value=1 {'' if clipper.gameplay_files() else 'disabled'}> Gameplay underneath</label>
<button class=quiet formaction=/gameplay formnovalidate>Open gameplay folder</button>
<span>{f'{len(clipper.gameplay_files())} video(s) ready' if clipper.gameplay_files() else 'Put a gameplay video you recorded in the folder, then refresh'}</span></div>
<details><summary>Options</summary><div><label>How many clips<input name=n type=number value=10 min=1 max=40></label>
<label>Layout<select name=layout><option value=auto>Automatic (recommended)</option>
<option value=zoom>Zoomed in</option><option value=blur>Whole picture, blurred background</option>
<option value=split>Facecam on top (camera in top-left corner)</option></select></label></div></details></form></section>
{status_bar()}
<div id=results>{results(job) if job else "<p class=note style='text-align:center;margin-top:40px'>Your clips will show up here.</p>"}</div>
</main></div>{SCRIPT}"""


class Handler(SimpleHTTPRequestHandler):
    def reply(self, body, kind="text/html; charset=utf-8"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def redirect(self, where="/"):
        self.send_response(303)
        self.send_header("Location", where)
        self.end_headers()

    def do_GET(self):
        if self.headers.get("Host") not in HOSTS:
            return self.send_error(403)
        if self.path == "/":
            return self.reply(home())
        if self.path == "/status":
            return self.reply(json.dumps(progress()), "application/json")
        if self.path == "/logo":
            return self.reply(LOGO.read_bytes(), "image/png")
        if self.path.startswith("/job/"):
            job = job_dir(unquote(self.path[5:]))
            return self.reply(home(job)) if job else self.send_error(404)
        return super().do_GET()  # video files inside out/

    def do_POST(self):
        # Only this app's own pages may act; other websites open in the browser may not.
        origin = self.headers.get("Origin")
        if self.headers.get("Host") not in HOSTS or (origin and origin not in [f"http://{h}" for h in HOSTS]):
            return self.send_error(403)
        size = int(self.headers.get("Content-Length", 0))
        if size > 100_000:
            return self.send_error(413)
        form = parse_qs(self.rfile.read(size).decode())
        get = lambda key, default="": form.get(key, [default])[0].strip()

        if self.path == "/delete":
            job = job_dir(get("job"))
            if job and not state["busy"]:
                shutil.rmtree(job, ignore_errors=True)
                shutil.rmtree(clipper.OUT / "to-post", ignore_errors=True)
                state["log"] = ""
        elif self.path in ("/post", "/publish", "/posted"):
            job = job_dir(get("job"))
            if not job or not get("i").isdigit():
                return self.send_error(400)
            report, done, _ = upload.pending(job)
            if int(get("i")) >= len(report["clips"]):
                return self.send_error(400)
            clip = report["clips"][int(get("i"))]
            clip = {**clip, "title": get("title") or clip["title"], "description": get("description")}
            if self.path == "/post":
                reveal(job, clip["file"], clip["title"])
                return self.reply("ok", "text/plain")
            if self.path == "/posted":
                done[clip["file"]] = {"publishAt": upload.utc(upload.slots(1, 2, upload.booked(clipper.OUT))[0]), "manual": True}
                (job / "uploaded.json").write_text(json.dumps(done, indent=2))
                return self.redirect(f"/job/{quote(job.name)}")
            if clip["file"] not in done:
                background(send, job, clip, get("when") == "now")
        elif self.path == "/stop":
            if state["busy"]:
                clipper.STOP.set()
                state["log"] = "Stopping"
        elif self.path == "/gameplay":
            clipper.GAMEPLAY.mkdir(exist_ok=True)
            os.startfile(clipper.GAMEPLAY)
        elif self.path == "/make" and get("url"):
            n = max(1, min(40, int(get("n", "10") or 10)))
            lo = max(10, min(170, int(get("lo") or 30)))
            hi = max(lo + 5, min(180, int(get("hi") or 45)))
            background(make, get("url"), n, get("layout", "auto"), get("kind"), get("title") or "Funniest Moments",
                       lo, hi, seconds(get("from")), seconds(get("to")) or None, bool(get("gameplay")))
        elif self.path == "/secret":
            try:
                data = json.loads(get("json"))
                assert data["installed"]["client_id"] and data["installed"]["client_secret"]
                upload.SECRET.write_text(json.dumps(data))
                log("Key saved. Now press Connect YouTube.")
            except Exception:
                log("That file is not a Desktop app key. Download the JSON for a Desktop app client.")
        elif self.path == "/connect" and upload.SECRET.exists():
            background(connect)
        elif self.path == "/rank":
            job = job_dir(get("job"))
            if not job:
                return self.send_error(400)
            count = min(5, len(upload.pending(job)[0]["clips"]))
            background(rank, job, get("title") or "Moments", [(i, get(f"label{i}")) for i in range(count)])
        self.redirect()


if __name__ == "__main__":
    clipper.OUT.mkdir(exist_ok=True)
    ThreadingHTTPServer.allow_reuse_address = False
    try:
        server = ThreadingHTTPServer(("127.0.0.1", PORT), partial(Handler, directory=str(clipper.OUT)))
    except OSError:
        webbrowser.open(f"http://localhost:{PORT}")
        raise SystemExit("Clip Vyrex is already running. Close the other black window first.")
    print(f"Clip Vyrex is running at http://localhost:{PORT}  (close this window to stop it)")
    if not os.environ.get("NO_BROWSER"):
        webbrowser.open(f"http://localhost:{PORT}")
    server.serve_forever()
