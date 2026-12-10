"""Upload the clips of one job to YouTube, scheduled a few per day. app.py uses this too.

  python upload.py out/<job> --rights "permission from NAME" [--per-day 2] [--min-score 50] [--go]

Without --go it only prints the schedule. --rights records why you may use the footage.
Needs client_secret.json (OAuth "Desktop app" client) next to this file; see README.md.
"""
import argparse, datetime as dt, json, sys
from pathlib import Path

ROOT = Path(__file__).parent
SECRET, TOKEN, CHANNEL = ROOT / "client_secret.json", ROOT / "token.json", ROOT / "channel.json"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload",
          "https://www.googleapis.com/auth/youtube.readonly"]  # readonly: to show which channel is connected
HOURS = [12, 17, 20, 9, 15, 22]  # local posting hours, used in this order


def service(interactive=True):
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES) if TOKEN.exists() else None
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
        except RefreshError:
            creds = None
    if not creds or not creds.valid:
        if not interactive:
            raise RuntimeError("YouTube is not connected. Press Connect YouTube again.")
        flow = InstalledAppFlow.from_client_secrets_file(str(SECRET), SCOPES)
        creds = flow.run_local_server(port=0, timeout_seconds=300)
    TOKEN.write_text(creds.to_json())
    return build("youtube", "v3", credentials=creds)


def connect():
    """Sign in and remember which channel was chosen."""
    TOKEN.unlink(missing_ok=True)
    CHANNEL.unlink(missing_ok=True)
    items = service().channels().list(part="snippet", mine=True).execute().get("items")
    if not items:
        TOKEN.unlink(missing_ok=True)
        raise RuntimeError("That Google account has no YouTube channel.")
    info = {"id": items[0]["id"], "title": items[0]["snippet"]["title"]}
    CHANNEL.write_text(json.dumps(info))
    return info


def connected_channel():
    return json.loads(CHANNEL.read_text()) if TOKEN.exists() and CHANNEL.exists() else None


def pending(job):
    report = json.loads((job / "report.json").read_text(encoding="utf-8"))
    done_path = job / "uploaded.json"
    done = json.loads(done_path.read_text()) if done_path.exists() else {}
    return report, done, [c for c in report["clips"] if c["file"] not in done]


def slots(count, per_day, taken=()):
    """The next free posting times, skipping ones already used by earlier uploads."""
    now = dt.datetime.now().astimezone()
    out, day = [], 0
    while len(out) < count:
        for hour in sorted(HOURS[:per_day]):
            when = (now + dt.timedelta(days=day)).replace(hour=hour, minute=0, second=0, microsecond=0)
            if len(out) < count and when > now + dt.timedelta(minutes=30) and utc(when) not in taken:
                out.append(when)
        day += 1
    return out


def utc(when):
    return when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def booked(out_dir):
    return {v["publishAt"] for f in out_dir.glob("*/uploaded.json") for v in json.loads(f.read_text()).values()}


def upload(job, clips, rights, per_day=2, log=print, interactive=True, now=False):
    """Upload clip dicts (from report.json): public right away if now, otherwise scheduled."""
    from googleapiclient.http import MediaFileUpload
    if not rights.strip():
        raise ValueError("Say why you may post this footage.")
    report, done, _ = pending(job)
    source = report.get("source", {})
    yt = service(interactive)
    times = [dt.datetime.now().astimezone()] * len(clips) if now else slots(len(clips), per_day, booked(job.parent))
    for i, (clip, when) in enumerate(zip(clips, times), 1):
        title = clip["title"].replace("<", "").replace(">", "")[:91] + " #shorts"  # YouTube allows 100
        log(f"Uploading {i}/{len(clips)}: {title}")
        credit = f"Original: {source.get('channel', '')} {source.get('url', '')}" if source.get("url") else ""
        body = {"snippet": {"title": title, "description": (clip.get("description") or f"{credit}\n#shorts").replace("<", "").replace(">", "").strip(), "categoryId": "24"},
                "status": {"privacyStatus": "public" if now else "private", "selfDeclaredMadeForKids": False,
                           **({} if now else {"publishAt": utc(when)})}}
        res = yt.videos().insert(part="snippet,status", body=body,
                                 media_body=MediaFileUpload(str(job / clip["file"]), resumable=True)).execute()
        done[clip["file"]] = {"id": res["id"], "publishAt": utc(when), "rights": rights, "now": now,
                              "privacy": res.get("status", {}).get("privacyStatus")}
        (job / "uploaded.json").write_text(json.dumps(done, indent=2))
    locked = now and any(v.get("now") and v.get("privacy") == "private" for v in done.values())
    log("Uploaded, but YouTube kept it private. Set it to Public in YouTube Studio." if locked else
        "Published." if now else f"Scheduled {len(times)}.")


def main():
    sys.stdout.reconfigure(errors="replace")  # emoji titles on Windows consoles
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job", type=Path)
    ap.add_argument("--rights", required=True, help='"own" or "permission from X"')
    ap.add_argument("--per-day", type=int, default=2, choices=range(1, 7))
    ap.add_argument("--min-score", type=int, default=0)
    ap.add_argument("--go", action="store_true")
    a = ap.parse_args()
    todo = [c for c in pending(a.job)[2] if c.get("score", 100) >= a.min_score]
    if not todo:
        return print("Nothing left to upload.")
    for clip, when in zip(todo, slots(len(todo), a.per_day, booked(a.job.resolve().parent))):
        print(f"{when:%a %b %d %H:%M}  {clip.get('score', '-'):>3}  {clip['title']}")
    if a.go:
        upload(a.job.resolve(), todo, a.rights, a.per_day)
    else:
        print("\nDry run. Add --go to upload.")


if __name__ == "__main__":
    sys.exit(main())
