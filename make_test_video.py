"""Builds a synthetic talking video (computer voice over moving colors) to test the pipeline."""
import clipper
text = ("Wait, what just happened? Bro, you will not believe this. I was playing the last round and my chair broke. "
        "No way! I hit the floor and still won the game. That is the craziest thing that has ever happened on stream. "
        "Okay, quiet part now. We are going to read some messages and check the settings for a while. "
        "The volume is fine. The camera is fine. Nothing much to report here today. "
        "Why would you ever eat that? Look at it! It is moving! Stop, stop, put it down right now! "
        "I am never ordering from that place again, I promise you.")
d = clipper.OUT / "selftest"
d.mkdir(parents=True, exist_ok=True)
clipper.speak(text, d / "voice.mp3")
clipper.ff("-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30", "-i", d / "voice.mp3", "-shortest",
           "-c:v", "libx264", "-preset", "veryfast", "-c:a", "aac", d / "talk.mp4")
(d / "voice.mp3").unlink()
print(d / "talk.mp4")
