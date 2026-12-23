# Story studio

Everything used to make the "In this world…" Roblox story Shorts: sets, characters, camera, voice, music, captions.

## How one video gets made
1. `stories/<name>/script.txt` is the story. `body.lua` says what each shot shows. `set.lua` builds places only that story needs.
2. `voice/story8.py <name>` records the free voice (Kokoro `am_adam`, one fixed pitch raise). The tone of each line is picked from what is being said.
3. `kit/voice.py` lines every word up with the recording.
4. `kit/go.sh` builds the sets in Roblox Studio and starts a play test. `playshoot.py all` makes a preview sheet of every shot.
5. `kit/make.sh <video-name>` renders the frames, adds music, sound effects and captions, checks for frozen or blank frames, and makes a small upload copy.

Each story folder needs copies of `mcp.py`, `playshoot.py`, `run.py` and `stop.py`. Only one thing can use Roblox Studio at a time, and its window must not be minimised.

## What works (23 Dec 2026)
- Say the weird rule in the first line, then right away why it is a problem for the narrator.
- "NEVER do this" horror with a twist is the best performer so far.
- Hashtags go in the title. Descriptions are in `posts.py`, titles in `titles.py`.
- Keep the voice at one pitch. Changing it line by line sounds like many different people.
- Stories, characters and music here are original. Do not reuse other channels' scripts, footage or voices.
