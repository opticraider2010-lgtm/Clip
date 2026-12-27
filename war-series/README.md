# The 30-day war series

Two Roblox cities, three channels, one story. The town has 30 days to get ready. The army next door has 30 days to attack. The top comment on yesterday's video decides what gets built next.

| Channel | Side |
|---|---|
| [@OpticsStory](https://www.youtube.com/@OpticsStory) | the town |
| [@ClipVyrex](https://www.youtube.com/@ClipVyrex) | the army |
| [@BobRBWorld](https://www.youtube.com/@BobRBWorld) | Bob Breaks, the newsman covering both |

## The game (pretend money)

| What viewers do | What the city gets |
|---|---|
| view | $10 |
| like | $500 |
| comment | $1,000 |
| share | $4,000 |
| subscribe | 10 people and $10,000 |

- Everyone in the city also chips in $100 each episode.
- $1,000,000 fully equips 100 people.
- Only the single top comment from the day before gets built.
- The real numbers decide who wins on Day 30.

## Story so far

| Day | Town | Army |
|---|---|---|
| 1 | 50 people, six houses and a raccoon | a dictator with a very big plan |
| 2 | guns and vests for the first fighters | starts saving for a nuke |
| 3 | a base with a jet, gunners and radar | an air force of one very old jet |
| 4 | the spy leaves by catapult, 200 more soldiers | a tank inside a force field bubble |

## Day 4 money

| | Town | Army |
|---|---|---|
| Money | $2,470,470 | $350,340 |
| People | 4,940 | 590 |
| Spent | $2,000,000 on 200 soldiers | $300,000 on the bubble tank |
| Left | $470,470 | $50,340 |

## Views (Dec 27, 2026, about 12:20 AM Pacific)

| Channel | Subs | Day 1 | Day 2 | Day 3 |
|---|---|---|---|---|
| Optic's Story | 495 | 7,974 | 2,634 | 2,178 |
| Vyrex's Story | 54 | 775 | 762 | 597 |
| Breaking Bob | 6 | 1,407 | none | 190 |

## What we learned

- The share of people who stay to watch fell every day (Optic 74.2, 70.9, 69.1 percent. Vyrex 67.8, 65.2, 60.8 percent).
- Openings that only made sense if you saw yesterday's video lost new viewers. Day 4 opens on something anyone gets in two seconds.
- Day 4 is 43 to 52 seconds long. Earlier days ran over a minute.
- Every shot has something near, in the middle and far away, so nothing looks like an empty baseplate.
- Two to four hashtags are enough.

## What is in here

- `scripts`: the spoken script for each day and channel
- `scenes`: every shot, timed to the spoken words, plus on-screen text, music mood and sound effects
- `code`: character helpers, props built out of parts, filming, captions, sound mixing and frame checks

A shot is written as `N("first spoken words", function(t, k, u) ... end)`. `t` is video time, `k` is seconds into the shot and `u` runs from 0 to 1 across it.

Voices, finished videos and accounts are not in this repo.
