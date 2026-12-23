"""Narration for the Studio test: a male voice sped up so it also gets higher. Writes voice.wav and words.json."""
import asyncio, json, subprocess, wave
import numpy as np, edge_tts, imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()
SR, UP = 44100, 1.36
LINES = [("hook", "In this world, your age is how many friends you have.", 0.12),
         ("make", "Make a friend? Happy birthday!", 0.12),
         ("lose", "Lose one? You get younger.", 0.15),
         ("milo", "My name is Milo. I have zero friends.", 0.25),
         ("baby", "So I have been a baby, for twelve years.", 0.7)]
async def say(text, path):
    ws = []
    with open(path, "wb") as f:
        async for c in edge_tts.Communicate(text, "en-US-BrianNeural", rate="+8%", boundary="WordBoundary").stream():
            if c["type"] == "audio": f.write(c["data"])
            elif c["type"] == "WordBoundary": ws.append((c["offset"] / 1e7 / UP, (c["offset"] + c["duration"]) / 1e7 / UP, c["text"]))
    raw = subprocess.run([FF, "-v", "error", "-i", path, "-af", f"aresample={SR},asetrate={int(SR * UP)},aresample={SR}", "-f", "s16le", "-ac", "1", "-"], capture_output=True, check=True).stdout
    return ws, np.frombuffer(raw, np.int16).astype(np.float32) / 32768
async def main():
    t, out, shots = 0.05, [], []
    for k, (name, text, gap) in enumerate(LINES):
        ws, a = await say(text, f"l{k}.mp3")
        a = a[:int((ws[-1][1] + 0.06) * SR)]
        shots.append({"name": name, "start": t, "end": t + len(a) / SR + gap, "words": [[t + x, t + y, w] for x, y, w in ws]})
        out.append((int(t * SR), a)); t = shots[-1]["end"]
    v = np.zeros(int(t * SR), np.float32)
    for i, a in out: v[i:i + len(a)] += a[:len(v) - i]
    w = wave.open("voice.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(v * 1.2, -1, 1) * 32000).astype(np.int16).tobytes()); w.close()
    json.dump({"total": t, "shots": shots}, open("words.json", "w"))
    print(f"{t:.1f}s, {sum(len(s['words']) for s in shots) / t:.1f} words/s")
    for s in shots: print(s["name"], [(round(a, 2), w) for a, b, w in s["words"]])
asyncio.run(main())
