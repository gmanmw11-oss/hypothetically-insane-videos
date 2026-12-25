# In This Town (3D blocky story shorts)
Copy an episode folder to a scratch dir, then:
1. `npm i three@0.170`
2. `python3 voice_run.py` makes the voices (audio/lines.json). `timing.json` is the flattened version with absolute times (start 0.05s).
3. `python3 mix.py` makes audio/mix.wav
4. `node render.cjs sheet 0 1` makes check frames; `node render.cjs video P 4` for P=0..3 makes part0-3.mp4
5. Join the parts and add the audio with ffmpeg (loudnorm I=-14).

02-tallest-first-person: Noah narrates (AnaNeural +68%, +32Hz). voice_run.py also writes timing.json.
`python3 mix.py nomusic` makes audio/mix_nomusic.wav (voices + effects only).

03-tallest-teen: Noah = BrianMultilingualNeural +60% (first version was +34%), +32Hz. Lines by the same speaker are recorded in one take, then split.
Order: voice_run.py, events.py (sound timings), mix.py, render.cjs.

04-tallest-soft-style: rounder characters, dot-eye faces, blurred backgrounds, pitched-roof houses, party lights, one lowercase word at a time.
Extra step: `bash master.sh` after mix.py makes audio/fin*.wav (brighter, even level). Needs `npm i @fontsource/fredoka`.
Voice in 04: stock AndrewNeural +44%, +66Hz (Noah speaking in the scene: +35%, +105Hz).
Exact length: LEN=60 node render.cjs video i 4, then atempo=<timing total/60> on the audio when muxing.
05-ep2-shortest: Part 2 (cloud town, stilts, Dad, vote cards). Same run order as 04.
07-dont-look-back: new story (kitchen, classroom, spoon reflection, see-through people, crumble effect, looping end). Order: voice_run.py, retime.py (adds or trims pauses without re-recording), events.py, mix.py (and `mix.py nomusic`), master.sh, build.sh <name> <council folder>. build.sh also calls council_prep.sh (it expects it at ../council/prep.sh).
08-unicorn: unicorn town, each unicorn with its own power (riders, school bus, front porch, pink box, chained box). Same voice settings as 06. Order: voice_run.py, events.py, mix.py (and mix.py nomusic), master.sh, build.sh. emo.py, retime.py and tune.sh are from the old cut and are not used.
09-one-memory: complete story, warm glow look, big yellow captions. Edit part_a.js (people, jars, rooms) and part_b.js (shots), then gen.py makes main.js (it reads the town and lens code from 08-unicorn/main.js; fix the path at the top of gen.py if you move it). Sound: events.py, mix.py nomusic, score.py (hum and piano), master.sh. Then build.sh.
10-ep3-plug: Part 3. Edit shots.js, then gen.py makes main.js from Part 2's (../05-ep2-shortest/main.js) without changing Part 2. Order: voice_run.py, events.py, mix.py and mix.py nomusic, master.sh, gen.py, build.sh <name>.
