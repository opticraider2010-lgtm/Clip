"""Run first: python story_voice.py, then Blender on story_render.py, then join frames and mix.wav with ffmpeg (12 fps in, captions.ass burned in). Writes mix.wav, captions.ass, timing.json."""
import asyncio, json, subprocess, sys, wave
import numpy as np
import edge_tts, imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()
SR = 44100
# (shot name, narration, silence after)
LINES = [
    ("hook",     "In this town, every time you lie, a chicken appears.", 0.15),
    ("homework", "Tell your mom you did your homework? Chicken.", 0.15),
    ("soup",     "Say you love Grandma's soup? Two chickens.", 0.15),
    ("mayor",    "The mayor gave one speech. Now we have four hundred.", 0.25),
    ("milo",     "My name is Milo. I'm twelve. And I have never owned a chicken.", 0.2),
    ("crush",    "Then on Monday, my crush asked if I liked her new haircut.", 0.15),
    ("loveit",   "I said, I love it.", 0.55),
    ("nothing",  "Nothing happened. I was so proud. I really did love it.", 0.15),
    ("ask2",     "Then she asked, did you even notice it before I told you?", 0.2),
    ("course",   "I said, of course.", 0.7),
    ("dark",     "The sky went dark.", 0.35),
    ("giant",    "That was not a cloud.", 0.8),
    ("look",     "She looked at it. She looked at me. She said, that is a really big lie.", 0.2),
    ("what",     "I said, what lie?", 0.6),
    ("two",      "Now there are two of them.", 0.9),
]
HOT = {"lie", "chicken", "chickens", "four", "hundred", "never", "crush", "love", "course", "dark", "two", "big"}


def pcm(path):
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


async def say(text, path):
    words = []
    com = edge_tts.Communicate(text, "en-US-ChristopherNeural", rate="+14%", boundary="WordBoundary")
    with open(path, "wb") as f:
        async for c in com.stream():
            if c["type"] == "audio":
                f.write(c["data"])
            elif c["type"] == "WordBoundary":
                words.append((c["offset"] / 1e7, c["duration"] / 1e7, c["text"]))
    return words


def tone(f0, f1, dur, vol, decay=4.0):
    t = np.arange(int(SR * dur)) / SR
    freq = np.linspace(f0, f1, len(t))
    return (vol * np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-decay * t / dur)).astype(np.float32)


def cluck(pitch=1.0):
    out = np.zeros(int(SR * 0.34), np.float32)
    for at, a, b, d in [(0, 520, 760, 0.06), (0.09, 560, 800, 0.06), (0.18, 900, 420, 0.15)]:
        t = tone(a * pitch, b * pitch, d, 0.22, 2.5)
        wobble = 1 + 0.6 * np.sin(2 * np.pi * 95 * np.arange(len(t)) / SR)
        out[int(SR * at):int(SR * at) + len(t)] += t * wobble.astype(np.float32)
    return out


def boom():
    n = int(SR * 1.3)
    noise = np.random.default_rng(3).standard_normal(n).astype(np.float32)
    noise = np.convolve(noise, np.ones(60) / 60, "same")
    return tone(90, 30, 1.3, 0.8, 3) + noise * np.exp(-np.arange(n) / SR * 4).astype(np.float32) * 0.9


def add(mix, clip, at):
    i = int(at * SR)
    if i < len(mix):
        mix[i:i + len(clip)] += clip[:len(mix) - i]


async def main():
    t, voices, shots, words = 0.05, [], [], []
    for k, (name, text, gap) in enumerate(LINES):
        w = await say(text, f"line{k}.mp3")
        audio = pcm(f"line{k}.mp3")
        end_speech = w[-1][0] + w[-1][1]
        audio = audio[:int((end_speech + 0.08) * SR)]
        dur = len(audio) / SR + gap
        shots.append({"name": name, "start": t, "end": t + dur, "words": [[t + a, t + a + d, x] for a, d, x in w]})
        voices.append((audio, t))
        words += shots[-1]["words"]
        t += dur
    total = t
    mix = np.zeros(int(total * SR), np.float32)
    for audio, at in voices:
        add(mix, audio * 1.25, at)

    at = {s["name"]: s for s in shots}
    def when(name, word, n=0):
        hits = [w for w in at[name]["words"] if w[2].lower().strip(".,?!") == word]
        return hits[n][0] if hits else at[name]["start"]
    for name, word, pitch in [("hook", "chicken", 1.0), ("homework", "chicken", 1.1), ("soup", "two", 0.95), ("soup", "chickens", 1.2),
                              ("mayor", "four", 0.9), ("mayor", "hundred", 1.25), ("two", "two", 0.6)]:
        add(mix, cluck(pitch), when(name, word) + 0.05)
    for s in shots[1:]:
        add(mix, tone(300, 900, 0.09, 0.07, 1.5), s["start"] - 0.03)      # cut swish
    add(mix, boom(), at["giant"]["start"] - 0.02)
    add(mix, cluck(0.33) * 2.2, at["giant"]["end"] - 0.75)
    add(mix, tone(660, 1320, 0.35, 0.18), at["nothing"]["start"] + 0.1)   # ding
    add(mix, tone(220, 80, 0.9, 0.22, 1.5), at["course"]["end"] - 0.65)   # uh oh

    # a quiet bouncy bassline; it stops dead for the giant chicken
    beat, notes, i, b = 0.3, [131, 196, 165, 196, 147, 220, 175, 220], 0, 0.0
    while b < total:
        if not at["course"]["end"] - 0.7 < b < at["look"]["start"]:
            add(mix, tone(notes[i % 8], notes[i % 8], 0.22, 0.07, 3), b)
        b += beat
        i += 1
    mix = np.tanh(mix * 1.1)
    with wave.open("mix.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 30000).astype(np.int16).tobytes())

    def ts(x):
        return f"{int(x // 3600)}:{int(x % 3600 // 60):02d}:{x % 60:05.2f}"
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 720", "PlayResY: 1280", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: W,Arial Black,66,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,6,2,2,40,40,400,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for k, (a, b, x) in enumerate(words):
        stop = words[k + 1][0] if k + 1 < len(words) and words[k + 1][0] - b < 0.4 else b + 0.15
        colour = r"\c&H00E5FF&" if x.lower().strip(".,?!") in HOT else ""
        ass.append(f"Dialogue: 0,{ts(a)},{ts(stop)},W,,0,0,0,,{{\\fscx70\\fscy70\\t(0,90,\\fscx100\\fscy100){colour}}}{x.upper()}")
    open("captions.ass", "w", encoding="utf-8").write("\n".join(ass))
    json.dump({"total": total, "shots": shots}, open("timing.json", "w"))
    print(f"total {total:.1f}s, {len(words)} words")
    for s in shots:
        print(f'  {s["name"]:9} {s["start"]:6.2f}-{s["end"]:6.2f}')

asyncio.run(main())
