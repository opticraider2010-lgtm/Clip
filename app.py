"""Local web app: make clips, connect YouTube, upload. Run: python app.py  then open http://localhost:8756"""
import html, json, re, threading, traceback, time, webbrowser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, unquote

import clipper
import upload

PORT = 8756
HOSTS = (f"localhost:{PORT}", f"127.0.0.1:{PORT}")
state = {"busy": False, "log": "Idle"}
lock = threading.Lock()
esc = html.escape

STYLE = """<style>body{font:16px system-ui;background:#0d0b14;color:#eee;max-width:640px;margin:32px auto;padding:0 16px}
input,select,button,textarea{font:inherit;padding:10px;margin:6px 0;width:100%;box-sizing:border-box;border-radius:8px;border:1px solid #444;background:#1a1726;color:#eee}
input[type=checkbox],input[type=radio]{width:auto;margin-right:8px}button{background:#7c3aed;border:0;font-weight:700;cursor:pointer}button:disabled{opacity:.5}
a{color:#c4b5fd}section{background:#15121f;border-radius:12px;padding:4px 16px 12px;margin:16px 0}video{width:100%;max-width:300px;border-radius:8px;margin:8px 0}</style>"""


def background(work, *args):
    """Run one long task at a time and show its progress on the page."""
    with lock:
        if state["busy"]:
            return
        state.update(busy=True, log="Starting")

    def run():
        try:
            work(*args)
        except Exception as e:
            traceback.print_exc()
            state["log"] = f"Failed: {str(e)[:300]}"
        finally:
            state["busy"] = False

    threading.Thread(target=run, daemon=True).start()


def log(message):
    state["log"] = message


def make(url, n, layout, kind, title):
    ranking = kind == "ranking"
    job = clipper.make_clips(url, 5 if ranking else n, layout, job=time.strftime("job-%Y%m%d-%H%M%S"), log=log)
    if ranking:
        clips = upload.pending(job)[0]["clips"]
        rank(job, title, [(i, " ".join(c["title"].split()[:3])) for i, c in enumerate(clips)])


def connect():
    log("Finish the sign-in in the browser window that just opened")
    log(f"Connected to {upload.connect()['title']}")


def send(job, clip, rights, now):
    upload.upload(job, [clip], rights, log=log, interactive=False, now=now)


def source_of(job):
    return next((p for p in job.glob("source.*") if p.suffix in (".mp4", ".mkv", ".webm")), None)


def rank(job, title, picks):
    """picks: [(clip index, label)] best first."""
    report = upload.pending(job)[0]
    words = json.loads((job / "words.json").read_text(encoding="utf-8"))
    items = []
    for i, label in reversed(picks):  # play the worst first, number 1 last
        c = report["clips"][i]
        items.append((source_of(job), label, c["start"], c["start"] + c["seconds"], words))
    log("Rendering the ranking video")
    name = re.sub(r"\W+", "-", title).strip("-") + time.strftime("-%H%M%S") + ".mp4"
    clipper.make_ranking(title, items, out=clipper.OUT / "rankings" / name, info=report["source"])
    log("Ranking video ready. It is the newest entry under Earlier clips.")


def ranking_box(job):
    report = upload.pending(job)[0]
    if not source_of(job) or len(report["clips"]) < 3:
        return ""
    rows = "".join(f"<label>Number {n}<input name=label{i} maxlength=22 value='{esc(' '.join(c['title'].split()[:3]))}'></label>"
                   for n, (i, c) in enumerate(list(enumerate(report["clips"]))[:5], 1))
    return f"""<section><h3>Make a ranking video from these</h3><form method=post action=/rank>
<input type=hidden name=job value='{esc(job.name)}'><input name=title value='Funniest Stream Moments' maxlength=40 required>{rows}
<button {'disabled' if state['busy'] else ''}>Make ranking video</button></form></section>"""


def job_dir(name):
    path = clipper.OUT / name
    return path if name and path.resolve().parent == clipper.OUT.resolve() and (path / "report.json").is_file() else None


def page(title, body):
    # While working, poll and reload only when something changes, so a playing preview is left alone.
    poll = ("<script>const was=document.getElementById('st').textContent;setInterval(async()=>{"
            "const now=await (await fetch('/status')).text();if(now!==was){"
            "if(now.startsWith('Rendering')||now.startsWith('Transcrib')||now.startsWith('Finding')||now.startsWith('Getting'))"
            "document.getElementById('st').textContent=now;else location.href='/'}},2000)</script>") if state["busy"] else ""
    return (f"<!doctype html><meta charset=utf-8><title>{esc(title)}</title>{STYLE}"
            f"<h1><a href=/ style='text-decoration:none;color:#eee'>Clip Vyrex</a></h1>"
            f"<p><b>Status:</b> <span id=st>{esc(state['log'])}</span></p>{body}{poll}")


def youtube_box():
    off = "disabled" if state["busy"] else ""
    channel = upload.connected_channel()
    if channel:
        return (f"<section><h3>YouTube: connected to {esc(channel['title'])}</h3>"
                f"<form method=post action=/connect><button {off}>Switch account</button></form></section>")
    if upload.SECRET.exists():
        return (f"<section><h3>YouTube: not connected</h3>"
                f"<form method=post action=/connect><button {off}>Connect YouTube</button></form></section>")
    return """<section><h3>YouTube: one-time setup</h3><p>Google requires your own key. A parent or other adult
should create it, since Google's API terms need someone of legal age.</p><ol>
<li><a target=_blank href=https://console.cloud.google.com/projectcreate>Create a project</a></li>
<li><a target=_blank href=https://console.cloud.google.com/apis/library/youtube.googleapis.com>Enable YouTube Data API v3</a></li>
<li><a target=_blank href=https://console.cloud.google.com/auth/overview>Set up the consent screen</a> (External) and add your channel's account as a test user</li>
<li><a target=_blank href=https://console.cloud.google.com/auth/clients>Create a client</a> of type Desktop app and download the JSON</li></ol>
<p>Then choose that file:</p><input type=file accept=.json id=f>
<form method=post action=/secret id=s><input type=hidden name=json></form>
<script>f.onchange=async()=>{s.json.value=await f.files[0].text();s.submit()}</script></section>"""


def jobs():
    return sorted(clipper.OUT.glob("*/report.json"), key=lambda p: -p.stat().st_mtime)


def clip_cards(job):
    report, done, _ = upload.pending(job)
    connected = upload.connected_channel()
    off = "" if connected and not state["busy"] else "disabled"
    cards = []
    for i, c in enumerate(report["clips"]):
        score = f"<h3>Rating {c['score']}/100</h3>" if "score" in c else "<h3>Ranking video</h3>"
        why = " · ".join(f"{k} {v}" for k, v in c.get("parts", {}).items())
        video = f"<video src='/{quote(job.name)}/{quote(c['file'])}' controls preload=metadata></video>"
        if c["file"] in done:
            d = done[c["file"]]
            when = "Published" if d.get("now") else f"Scheduled for {esc(d['publishAt'])}"
            action = f"<p>{when} · <a target=_blank href='https://youtube.com/shorts/{esc(d['id'])}'>open</a></p>"
        else:
            hint = "" if connected else "<small>Connect YouTube below to publish.</small>"
            action = f"""<form method=post action=/publish><input type=hidden name=job value='{esc(job.name)}'>
<input type=hidden name=i value={i}><input name=title value='{esc(c['title'])}' maxlength=91>
<textarea name=description rows=6>{esc(c.get('description', ''))}</textarea>
<label><input type=checkbox required>I made this or have permission to post it</label>
<button name=when value=now {off}>Publish now</button><button name=when value=later {off}>Schedule</button>{hint}</form>"""
        manual = (f"<p><a href='/{quote(job.name)}/{quote(c['file'])}' download>Download</a> · "
                  "<a target=_blank href=https://www.youtube.com/upload>Open YouTube upload</a> (no key needed)</p>")
        cards.append(f"<section>{score}<small>{why}</small><br>{video}{manual}{action}</section>")
    if job.name == "rankings":
        cards.reverse()  # newest first
    return "".join(cards)


def home(job=None):
    all_jobs = jobs()
    job = job or (all_jobs[0].parent if all_jobs else None)
    older = "".join(f"<li><a href='/job/{quote(p.parent.name)}'>{esc(p.parent.name)}</a></li>" for p in all_jobs)
    off = "disabled" if state["busy"] else ""
    return page("Clip Vyrex", f"""<section><form method=post action=/make>
<input name=url placeholder="Paste a YouTube link" required autofocus>
<label><input type=radio name=kind value=clips checked>Streamer clips</label> &nbsp;
<label><input type=radio name=kind value=ranking>Ranking video (top 5, voice countdown)</label>
<input name=title placeholder="Ranking title, e.g. Funniest Stream Moments" maxlength=40>
<button {off}>Make it</button>
<details><summary>Options</summary><input name=n type=number value=10 min=1 max=40>
<select name=layout><option value=blur>Blurred background</option><option value=split>Facecam on top (top-left cam)</option></select></details>
</form></section>
{ranking_box(job) + clip_cards(job) if job else ''}{youtube_box()}<section><h3>Earlier clips</h3><ul>{older or '<li>none yet</li>'}</ul></section>""")


class Handler(SimpleHTTPRequestHandler):
    def reply(self, body):
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body.encode())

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
            return self.reply(state["log"] if state["busy"] else "idle")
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

        if self.path == "/make" and get("url"):
            n = max(1, min(40, int(get("n", "10") or 10)))
            background(make, get("url"), n, get("layout", "blur"), get("kind"), get("title") or "Funniest Moments")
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
            if not job or not source_of(job):
                return self.send_error(400)
            picks = [(i, get(f"label{i}")) for i in range(5) if f"label{i}" in form or i < min(5, len(upload.pending(job)[0]["clips"]))]
            background(rank, job, get("title") or "Moments", picks[:len(upload.pending(job)[0]["clips"])])
        elif self.path == "/publish":
            job = job_dir(get("job"))
            if not job:
                return self.send_error(400)
            report, done, _ = upload.pending(job)
            clip = report["clips"][int(get("i"))]
            if clip["file"] not in done:
                clip = {**clip, "title": get("title") or clip["title"], "description": get("description")}
                background(send, job, clip, "confirmed in app: made it or have permission", get("when") == "now")
        self.redirect()


if __name__ == "__main__":
    clipper.OUT.mkdir(exist_ok=True)
    server = ThreadingHTTPServer(("127.0.0.1", PORT), partial(Handler, directory=str(clipper.OUT)))
    print(f"Clip Vyrex is running at http://localhost:{PORT}  (close this window to stop it)")
    webbrowser.open(f"http://localhost:{PORT}")
    server.serve_forever()
