# Blender studio

The new look for our story Shorts: soft clay-like block characters, big detailed sets, golden or moonlit light. Made with Blender 5.3 and Python. Nothing here is downloaded art; every mesh, face, sound and song is made by the code.

## Set up a Mac (once)
1. Install Blender 5.3 from blender.org into Applications, and Python 3.11 or newer from python.org.
2. `cd blender-studio`, then `bash mac.sh setup`.
3. `python get_voice.py` gets the free voice engine (about 725 MB).
4. Put the two voice samples, `default.wav` and `it_m1.wav`, in `cbt/human/`. They are in the private folder, not here.

`mac.sh` was written on Windows and has not been run on a Mac yet. Run `check` and a few `stills` first.

## Make a video
| Step | Command | What to look for |
|---|---|---|
| Overlap test | `bash mac.sh check` | 44 lines, all OK |
| Test pictures | `bash mac.sh stills 1.5 5.5 11.9` | `bl/sheet.jpg`. `5.5` means shot 5, halfway through |
| Full render | `bash mac.sh render` | fills `bl/fr3/`. Stops and starts safely, finished frames are skipped |
| Sound | `bash mac.sh sound` | needs `shad/voice.wav` first |
| Finish | `bash mac.sh finish shadow.mp4` | glow, captions and sound added |

## Voice, step by step (run from blender-studio/)
1. `python shad/rec.py` records 4 takes of every line.
2. `python shad/sel.py default` checks the words in each take and how lively it is.
3. Save the best takes as `shad/best.npz` with names g0, g1, g2...
4. `day4/shad_lines.py` sets the order and pauses. `python shad/mixv.py shad` makes `voice.wav` and `words.json`.
5. Copy `shad/words.json` to `bl/shad_words.json`. Shots are timed to the spoken words.
6. `shad/cues.json` places music and effects on words. The words must match exactly.

## Files
| File | Job |
|---|---|
| `bl/lib.py` | materials, boxes, balls, curves, characters (`Person`), lights |
| `bl/set.py` | the giant town: 336 buildings in 8 rings, harbor, lighthouse, clock tower, 900 trees, mountains, clouds |
| `bl/sw.py` | "The Biggest Shadow" opening: people, Victor, truck, duck, the shadow effect, 11 shots, the overlap test |
| `bl/gi.py`, `geo.py` | giant at the window test, sculpted head and hands |
| `bl/rw.py`, `geo2.py` | rope between floating islands test |
| `bl/faces.py`, `faces2.py` | draws the faces (18 expressions). Run from blender-studio/ |
| `bl/nets.py` | turns sculpted shapes into meshes |
| `bl/fin3.py`, `fin4.py`, `fin5.py` | finish for giant, rope, shadow |
| `day2/bed4.py`, `day3/snd3.py` | original music and home-made sound effects |
| `cbt/act.py` | voice engine: `voice(sample)` then `say(voice, text, seed, temp)` |
| `day3/thumb.py` | thumbnails with DAY N text |

## Rules that stop glitches
- Reserve every spot with `free()` and `take()` before placing something, so nothing shares space.
- Arms: a negative x rotation moves them forward and up. Keep them turned slightly outward so they don't cut into the body.
- Every mesh needs a UV layer named `UVMap` before joining, or faces vanish.
- Never put two flat surfaces at the same height. They flicker.
- Run `check` again after moving anything.
- Only one Blender at a time.
