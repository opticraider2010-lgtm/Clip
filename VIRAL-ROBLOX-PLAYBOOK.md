# How to make viral "In this world / In this town" Roblox Shorts

Research from 22 December 2026. It covers six tutorial videos, one 45-second phone recording of about ten example Shorts, two open-source projects and several written guides.

**How it was checked.** I read the full transcript of all six videos and looked at preview frames of each one (every 5 seconds, or every 2 seconds for the Fuxol video). I went through the recording at 2 frames per second. I can't hear audio, so everything about sound comes from what people said, from measurements, or from Gemini listening to the recording. Income figures are the creators' own claims and are not verified. This is a summary in my own words; it leaves out transcripts, clips and images because they belong to their creators.

## The short version

1. **The story decides.** One channel, same look: one story got about 140,000 likes, the next about 5,500 (laSenu).
2. **The first line is an impossible rule said as if it's normal.** It should also be the title and be visible in the first frame.
3. **Show a big, clear face by 1.5 seconds.** In laSenu's sample, 11 of 12 hits did this and 0 of 5 weak videos did.
4. **New shot about every 2 seconds**, but stay in a few places instead of jumping to a new one each cut.
5. **The voice is a deep man's voice, sped up about 1.4x and about 5 semitones higher.** Several sources name ElevenLabs "Adam".
6. **Real Roblox avatars, but with drawn, expressive faces.** Blocky body, big eyes, strong eyebrows, open mouths.
7. **End by flipping or returning to the first line**, so it loops.
8. **Copying the format isn't enough.** Several sources say it has been flooded with near-identical AI videos since November 2026.

## The six videos

| Video | Channel | Length | Views on 22 Dec 2026 | Method |
|---|---|---|---|---|
| [How to Make In This Town Roblox Videos](https://www.youtube.com/watch?v=PBhgC0t3dH0) | Nicole AI | 10:21 | 25,626 | Claude + Blender kit |
| [Viral Roblox Animation Shorts With Claude](https://www.youtube.com/watch?v=OG0Ki3N0JKw) | Cocajola | 12:16 | 207,932 | Claude + Blender engine |
| [How to Make ACTUALLY Viral Roblox Shorts](https://www.youtube.com/watch?v=U62htHO08QI) | laSenu | 14:45 | 187,783 | Claude + Roblox Studio |
| [Viral "In this town" Shorts For Free](https://www.youtube.com/watch?v=LyU_H3LW4wI) | Fuxol | 3:15 | 68,281 | Claude + ElevenLabs + Google Flow |
| [The EASIEST Way to Make VIRAL Roblox Shorts](https://www.youtube.com/watch?v=tYqFKX6U5Qk) | Dare | 5:14 | 11,693 | Dare's own tool |
| [Viral Roblox Shorts Using AI](https://www.youtube.com/watch?v=Pd_1ZW49ow8) | James Rasp | 10:55 | 1,152 | RoAnimate + Roblox Studio |

### 1. Nicole AI
- **Why they work:** the rule is the hook; the hero wins through a loophole in the rule, not a power; and the top ones run 2 to 3 minutes with very fast cuts. One example had about 82 shots in under 3 minutes.
- **Seven-beat formula:** the rule, how the town lives with it, someone you love breaks it, the price, the dark secret behind it, the loophole, the save.
- **Plant the loophole early as a joke**, so the ending feels fair.
- **Look:** blocky bodies, faces that aren't blocky (open mouths, big eyes, freckles), different hair on everyone, patterned clothes, places full of props.
- **Voice:** deep male, 1.4x speed, up 5 semitones. A free voice with those settings came close to ElevenLabs Adam.
- **Example made in the video:** 43 lines and 72 shots, about 1 hour 12 minutes to render on an M4 Mac.
- **What went wrong first:** flat voice, wrong music, weak faces.
- **Seen in the frames:** soft Blender look, one bold white caption low in the frame, tight face shots mixed with street shots, warm orange light for the warehouse.

### 2. Cocajola
- **Numbers claimed:** 1.3M views paid about $232 (18 cents per 1,000 views). A longer story video earned 43 cents per 1,000 views, with 84% of people choosing to watch instead of swiping.
- **Cuts** every 3 to 4 seconds, and the story always comes full circle.
- **Don't take the AI's first ideas.** Everyone using the same tool gets similar ones. Bring your own idea, then use AI to develop it.
- **First render isn't final:** the video shows objects passing through each other and off-centre text that needed fixing.
- **Free project:** [town-story-engine](https://github.com/CocajolaOffical/town-story-engine) (MIT code, Blender, free Microsoft voices).

### 3. laSenu (the most useful one)
- Compared hits with flops instead of only copying hits, over seven versions.
- **Version 1:** 29 seconds, no names, nearly a quarter silent, camera too close. It looked dead.
- **Version 2:** more of everything (36 faces, more props, random crowds) made parts of it worse.
- **Version 4:** built around a few living places instead of many separate shots. Better, but the hero's face first appeared at 3.6 seconds, which matched the flops.
- **Version 5:** exaggerated faces everywhere looked traumatised instead of funny.
- **Version 6:** a real street from Roblox models, natural light, full figures, and one travelling camera move in place of five cuts.
- **Lifeless-frame test:** one early test had exactly one person on screen 66% of the time and two people 3% of the time. A wide camera above head height raised scenes with two or more people to 44% and cut close-ups from 70% to 7%.
- **Five story rules:** a rule nobody has heard; a whole story with names, exact numbers and talking; small details that return; an ending that flips the start; a reason to comment.
- **Free project:** [roblox-in-this-town](https://github.com/laSenu/roblox-in-this-town).

### 4. Fuxol
- Claude writes the script, ElevenLabs reads it (voice "Alex"), and Google Flow makes about six short AI video clips that get joined together.
- **Seen in the frames:** more realistic, film-like light, but characters come from an AI video model, not from Roblox.
- It suggests making extra accounts to get more free credits. Don't; that can get accounts closed.

### 5. Dare
- One tool writes, animates, voices and captions the video. It is an advert for that tool.
- Its sample runs about 1 minute 45 seconds, has a named hero, a timer that creates tension, and a small line planted early that returns at the end.
- It says many stories borrow from anime or TV plots. Original ideas are safer.

### 6. James Rasp
- Claims top channels make about $50,000 a month. The video also promotes a paid tool and a course.
- **Workflow:** script, ElevenLabs Adam, choose the "higher and faster" version, let Claude build and animate it in Roblox Studio, press Play and record the screen, crop to vertical, add music.
- **Example:** 39 shots, finished at about 30 seconds.
- **Seen in the frames:** sunny houses and school, animal-hood costumes that read instantly, one very simple prop with big text on it.

## The phone recording (about ten Shorts)

Like counts are as shown on screen. Some are partly cut off, so treat them as approximate.

| Clip | What it does |
|---|---|
| Pay for gravity (84K likes) | Two avatars walking on a sunny sidewalk, warm hazy light, yellow building, white car; cuts to a garden with ropes holding people down |
| Giant zombie (8.8K) | Purple night, giant towering over a crowd, foot stomp toward the camera |
| Believed rumours (count cut off on screen) | School hallway, whispering, speech bubble |
| Four towns, four powers (6.5K) | Four characters in a row, captions of three words with one in yellow |
| Lie = shrink | Huge two-line title: white word, then yellow word |
| Mirror (134K) | Bedroom, character walks to a mirror, then a cave |
| Climb the wall (2K) | High camera looking down a giant wall |
| Land and sea (3.2K) | Castle and ocean, two rulers facing each other |
| Turn into your food (13K) | Locker room, character becomes a pizza |
| Sneeze and teleport (4.2K) | Bright town, character jumps to a rooftop |
| Every word ages you (828) | "+1" pops up above the head as hair turns grey |

**What they share:** the rule is acted out right away; one place per idea; strong colour; characters standing in the middle; captions of one to three words around the lower third.

## Settings to use

| Part | Target |
|---|---|
| Length | 56 to 180 seconds, middle about 100 (laSenu); 2 to 3 minutes for the biggest ones (Nicole AI) |
| First face | On screen from frame 1, no later than 1.5 seconds |
| Shot length | 1.4 to 2.6 seconds; nothing static over 3 seconds |
| Places | 2 to 5, revisited from new angles |
| Camera | Wide lens, often above head height, moving most of the time |
| People | Two or more on screen in 25 to 60% of shots |
| Close-ups | Save for punchlines and reactions |
| Body | R6 (the classic six-block avatar) |
| Faces | About 25 to 30 drawn expressions; shock at most about twice per video |
| Voice speed | 3.5 to 4.7 words a second, no pause over 0.8 seconds |
| Voice pitch | 170 to 213 Hz after speeding up |
| Music | 8 to 12 dB under the voice, original or licensed |
| Loudness | About -14 to -16 LUFS |
| Captions | 1 to 3 words, lower third, bold white with dark outline, key word in yellow |
| Effects | One at a time, on a spoken word |

## Where sources disagree
- **Camera:** laSenu found one travelling shot better than constant cuts; Nicole AI and Cocajola stress constant cuts. A fair middle is to cut often but stay in the same place.
- **Close-ups:** Nicole AI's sample uses many; laSenu's tests found too many looked lifeless.
- **Voice name:** Adam is named by several sources, but one guide says no channel has confirmed it.
- **Voice in the recording:** Gemini heard mostly a young woman. A man's voice sped up 1.4x could sound like that, so treat it as unsettled.

## Mistakes to avoid
- Opening on an empty street, a tree, or a tiny character.
- Half-transparent body parts in Roblox: they flicker.
- Camera inside a wall, tree or person.
- Background blur: it softens the characters too.
- Random crowds and effects that don't serve the sentence.
- Using a free Roblox model without removing its scripts. One café model came with 50.
- Uploading many near-identical videos. YouTube can refuse to pay a whole channel for [mass-produced or repetitive content](https://support.google.com/youtube/answer/1311392?hl=en).

## Our plan
1. Build in Roblox Studio with real R6 avatars and our own drawn faces.
2. Use a free deep male voice at about 1.36x, which raises the pitch about 5 semitones. Test result: 4.1 words a second.
3. Make one 10-second scene first and get it approved.
4. Then make the full story at 60 to 100 seconds.
5. After posting, check "Viewed vs swiped away" and fix the point where viewers leave.

## Other sources
- [BloxDevGuides: viral Roblox animations](https://bloxdevguides.com/guides/viral-roblox-animations/)
- [BloxDevGuides: Claude and "In this town"](https://bloxdevguides.com/guides/claude-in-this-town-roblox-animation/)
- [Clico: Roblox story videos](https://tryclico.com/blog/how-to-make-roblox-story-videos) (sells a tool)
- [oVideo: the voice](https://ovideo.io/resources/in-this-town-roblox-voice) (sells a tool)
- [vidIQ: Shorts views](https://vidiq.com/blog/post/get-more-views-youtube-shorts/)
- Reddit could not be opened directly, so nothing here is quoted from a Reddit thread.
