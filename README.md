# Clip Vyrex

Paste a YouTube link, get vertical clips with captions and a rating, then upload them on a schedule.
Only post footage you made or have permission to use.

## Making the videos (new computer or new Claude: start here)

Everything needed to keep making the videos is in [MACBOOK-START-HERE.md](MACBOOK-START-HERE.md): channels, rules, characters, style, voices, posting and status. The Blender project is in [blender-studio](blender-studio/README.md).

## Easiest way (Windows)

1. [Download the app](https://github.com/opticraider2010-lgtm/Clip/archive/refs/heads/main.zip) and unzip it.
2. Install Python 3.11+ from python.org if you do not have it (tick "Add to PATH").
3. Double-click `start.bat`. The app opens in your browser.

## Install (Windows, Python 3.11 or newer)

    pip install -r requirements.txt
    python app.py

The first run downloads a speech model (a few hundred MB).

## Use it

    python app.py                       # open http://localhost:8756, paste a link
    python clipper.py clips "<link>" -n 20
    python clipper.py clips "<link>" --layout split --cam 0,0,0.3,0.3
    python clipper.py rank "Funniest Stream Moments" "a.mp4=Chair broke" "b.mp4=No way" "c.mp4=He ate it"
    python upload.py out/<job> --rights "campaign: NAME"        # shows the schedule
    python upload.py out/<job> --rights "campaign: NAME" --go   # uploads, scheduled 2 a day

Ranking items are listed worst first; the last one is number 1.
The 0-100 rating compares moments inside one video (hook, loudness, pace, length, clean ending).
It does not predict views. Compare it with your real retention after about 20 uploads.
It needs talking in the video, so silent pet footage works only in `rank` mode.
Clips are 30 to 45 seconds by default; the app also lets you pick lengths and a time range.
The downloaded video is deleted after clipping to save space.

## How clips are picked

Moments are scored from YouTube's "most replayed" graph and timestamped viewer comments on the source
video, plus loud reactions, picture movement, the opening line and the ending. Hashtags come from the
video's tags and YouTube search suggestions.

**AI review (optional):** if the Claude Code program on the PC is signed in (`claude auth login`), it
looks at frames and dialogue from the best moments, picks the winners and writes titles. This sends
those frames, dialogue and comments to Anthropic and uses your Claude plan.

## Framing, gameplay and stopping

- **Automatic framing** puts a face cam on top when the AI sees one, otherwise zooms in to fill the screen.
- **Gameplay underneath:** press *Open gameplay folder*, drop in a gameplay video you recorded, refresh,
  and tick the box.
- **Stop** ends a run; clips already finished are kept.
- Slurs are muted and masked in captions, and strong swearing is masked.

## Post to YouTube (no setup)

Press **Post to YouTube** on a clip. The app copies the description, opens YouTube's upload page and
highlights the video file. Drag it in (the title fills itself), press Ctrl+V in the description, publish.
Use the browser that is signed in to your channel.

## Optional: publish from inside the app (needs a Google API key)

In the app: paste a link, pick Streamer clips or Ranking video, watch each clip with its rating, then press Publish now or Schedule.
One-time setup: follow the setup box, choose the downloaded key file, press Connect YouTube.
A parent should create the key (Google's API terms need legal age).
The command line works too:

1. console.cloud.google.com: new project, then enable "YouTube Data API v3".
2. OAuth consent screen: External; add your channel's Google account as a test user.
3. Credentials: OAuth client ID, type "Desktop app"; download it here as `client_secret.json`.
4. Run an upload with `--go`; a browser window asks you to allow it.

In testing mode the sign-in expires after about 7 days; delete `token.json` and allow again.
Check that the first scheduled video really goes public. Google has locked uploads from
unreviewed API projects to private in the past.

## 5 smartest plays, ranked

1. **Paid clipping campaigns** (Content Rewards and similar). The campaign is your permission and it
   pays per view without the YouTube Partner Program. Wins because it is the only one that is both
   allowed and able to pay in the first month. Content Rewards and Whop campaigns are 18+ only
   (terms checked December 2026), so skip this if you are younger.
2. **Be the clipper for one small streamer.** Ask them directly; agree on a fee or share in writing.
3. **Ranking videos with your own voice and opinions**, from permitted footage. Best shot at passing
   YouTube's reused-content review.
4. **Sell clipping as a service** to small streamers, using this tool.
5. **Your own footage** (your pets, your gameplay). Slowest, but nobody can take it away.

Keep one audience per channel: streamer clips here, pets on a second channel if you want them.

## 30 video ideas

1. Ranking funniest Kai Cenat reactions
2. Ranking Streamer University moments
3. Ranking IShowSpeed's craziest saves
4. Ranking CaseOh rage moments
5. Ranking GTA 6 streamer fails
6. Ranking GTA 6 police chases gone wrong
7. Ranking streamers getting jumpscared
8. Ranking chair and desk breaks
9. Ranking "I'm ending stream" moments
10. Ranking donation messages that backfired
11. Ranking parents walking in on stream
12. Ranking pets interrupting streams
13. Ranking worst food challenges
14. Ranking luckiest wins on stream
15. Ranking biggest chokes
16. Ranking streamer vs chat arguments
17. Ranking funniest guest moments
18. Ranking IRL stream encounters
19. Ranking accidental mutes
20. Ranking tech disasters mid-stream
21. Ranking instant karma moments
22. Ranking funniest roasts
23. Ranking streamers trying to cook
24. Ranking horror game screams
25. Ranking Fortnite clutch reactions
26. Ranking Minecraft heartbreaks
27. Ranking cats knocking things over
28. Ranking dogs caught guilty
29. Ranking pets scared of nothing
30. Ranking talking pets

## Money (estimates from third-party sources, December 2026)

| Monthly views | YouTube Shorts ads (about $0.03-0.10 per 1,000) | Campaigns (about $0.55 per 1,000 actually paid) |
|---|---|---|
| 100,000 | $0 until accepted | about $55 |
| 1,000,000 | $30-100 | about $550 |
| 10,000,000 | $300-1,000 | about $5,500, rarely available at that volume |

YouTube ads need 1,000 subscribers plus 10 million Shorts views in 90 days (reported to become
20 million for new applicants on 1 February 2027), and plain re-uploads are rejected as reused content.
The usual result for a new clip channel is $0.

## Asking a streamer (copy, fill in, send from your own account)

> Hey! I make short vertical clips with captions. Can I clip your streams and post them on my
> YouTube channel, crediting you? If the channel ever earns money, are you OK with that, and do you
> want a share? A simple "yes" in reply is enough. I'll take down anything you ask me to.

## The 30-day war series

Scripts, scene code, props and results for the three-channel Roblox war story are in [war-series](war-series/README.md).
