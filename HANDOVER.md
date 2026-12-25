# Handover — read this first in the new chat

Paste this into the new chat:
> "Read HANDOVER.md in my hypothetically-insane-videos repo and continue from there."

## Who I am / what we do
- I make faceless short videos (TikTok + YouTube Shorts, sometimes Instagram Reels) from my iPad. Claude renders them in the cloud and sends me the MP4.
- Channels:
  - **The Story Station**: scary story series. Profile pics are in `branding/story-station-*`.
  - **Quiz Universe**: puzzles. Profile pics are in `branding/quiz-universe-*`.
  - **Hypothetically Insane**: YouTube, 3.68k subs, my main channel. It's connected through the Windsor.ai connector (account 230099; the test channel is 219697). Windsor's free trial gives only 30 days of data, one upload a day, and analytics that lag 2–3 days. It does NOT include Shorts "stayed to watch".
- Story and puzzle content go on separate channels; don't mix them.

## Standing rules (always follow)
- **Captions:** 100 characters or fewer, with viral hashtags.
- **Content:** facts must be real, no made-up stats, no brand names or logos, and no copies of real games or other creators' videos.
- **Narrator voice (every video from now on, all channels):** Andrew, `en-US-AndrewNeural` with `dict(rate="+44%", pitch="+66Hz")`. Chosen by me on Dec 23; it replaces the old `en-US-AndrewMultilingualNeural +12% / +12Hz`. Don't change it unless I ask.
  - When the narrator says a line out loud in a scene: same voice, `rate="+35%", pitch="+105Hz"`.
  - Record back-to-back narrator lines in one take (see `tools/in-this-town/04-tallest-soft-style/voice_run.py`) so it doesn't sound robotic.
  - Older `script.py` files still have the old setting: update it before reusing them.
- **Story character voices:**
  - Milo: `en-US-AnaNeural +10%`
  - Mom: `en-US-AriaNeural -10%, -6Hz, vol -15%`
  - TV: `en-US-GuyNeural -12%, -14Hz`
- **Approvals:** never upload or post anything without asking me first.
- **"Ask the council":** spawn 3 reviewer agents (a Data Analyst, a Viewer Critic and a Growth Strategist). Give them key frames and the script, and iterate until **all three score 9.5 or higher**. I skip the council when a video copies an already-approved format.

## How to rebuild the engine (the cloud machine is wiped between chats)
```bash
cp -r ~/hypothetically-insane-videos/tools/hi-engine2 /home/user/hi-engine2
cp -r ~/hypothetically-insane-videos/tools/hi-shorts  /home/user/hi-shorts
pip install edge-tts pillow numpy scipy matplotlib   # if missing
# Fonts it expects: /usr/share/fonts/opentype/inter/Inter-*.otf, /usr/share/fonts/truetype/noto/NotoColorEmoji.ttf
bash /home/user/hi-engine2/build.sh <video_dir> voice check video mix final   # output: <dir>/<foldername minus number>.mp4
```
- Each video folder has `script.py` (VOICE lines, each written as `(text, pause, voice-opts)`) and `spec.py` (SCENES, custom draw functions and sfx).
- Anchors are written `"s"`, `"e"`, `"l:N"` (line start), `"le:N"` (line end) or `"w:word"`, with `+`/`-` offsets.
- `tools/council_grid.sh <dir> <mp4> <tag>` makes contact sheets for the council.
- Spec settings:
  - `MOOD="horror"` gives the scary score.
  - Hard foley SFX: knock, bang, rattle, doorcreak, doorbreak, footsteps, clunk, peephole, growl, tvon.

## Story series: "Last Kid in Town" (`tools/hi-shorts/story/`)
- **Ep 1:** everyone vanished at 3:33; Mom is at the door but doesn't blink; the back door creaks open; vote A (let her in) or B (hide).
  - Got 45% stayed (YouTube).
  - On TikTok: about 880 views, 63 likes, 10 comments.
- **Ep 2:** viewers voted HIDE. Milo hides in the closet; there are two moms, one in the kitchen and one upstairs, and only one is real.
  - Kitchen mom's slip: says peanut butter cookies, but the fridge note says "NO PEANUTS!".
  - Upstairs mom's slip: yellow eye glint.
  - Vote A (kitchen) or B (upstairs).
  - Council scored 9.5/9.5/9.5.
  - YouTube: 1.2k views, **61.5% stayed** (up from 45%), 11 likes, 2 comments. Comments are the weak spot.
  - It was being posted to TikTok on Dec 20.
- **Ep 3 (next):** I need to tell Claude which vote won (A or B). Fixes planned:
  - Start talking at 0.0s.
  - Add motion in frame 0.
  - Hide the "EP 3" badge for the first few seconds.
  - Use a one-tap emoji vote ("comment 🍪 or 🪜").
  - Run it through the council until 9.5.
- Captions and pinned comments are in `series/last-kid-in-town/`.

## Story series: "In This Town" (`series/in-this-town/`, source `tools/in-this-town/`)
- 3D blocky first-person stories, each with one crazy town rule. How to build: `tools/in-this-town/README.md`. Start new episodes from `04-tallest-soft-style`.
- **Ep 1:** being the tallest is illegal. Noah tells it. Cliffhanger: his mom is really the tallest. Vote: run or save her. Newest files: `ep01-tallest-final*.mp4` (59s, rebuilt from council notes; source `06-ep1-tallest-final`).
- Voices: Noah = Andrew (see standing rules). Mom = `en-US-JennyNeural` `+50% / +22Hz` (fast and lively like Noah, no pauses inside her lines: voice_run.py trims them). The boy was called Theo in the first drafts; his name is Noah now.
- Look I asked for: rounded characters, dot-eye faces, blurred backgrounds, quick cuts, one small lowercase word at a time. Fast talking.
- Always make two copies: one with the original synth track, one with no music so I can add "Numbers" by TEMPOREX in the app.
  - Council on Ep 1: old cut 7 / 7.5 / 7, rebuilt cut 7.5 / 8 / 8, final 8 / 8.5 / 8.5 (analyst / critic / strategist).
- **Ep 2:** `ep02-shortest-final*.mp4` (54s, with council fixes; I asked for it a little slower, to match the original Ep 1 pace of about 280 words a minute. Settings are in `script.py`). Made before any votes, using "save her". Noah climbs the rule sign so the claw takes him instead of Mom; it carries him to a town above the clouds where being the SHORTEST is illegal; he finds his dad. The claw only holds one. Vote: go home to MOM or stay with DAD. Dad = `en-US-BrianNeural` `+24% / -4Hz`. Council: 7 / 7 / 7.5, then 7.5 / 8 / 8, then final 8 / 8.5 / 8.5 (analyst / critic / strategist). I then asked for it as close to 10 as possible: new opening line, claw lifts Mom, new last shot (claw pulls Noah while he holds Dad's hand over the opening hole). All three said it is better; scores stayed 8 / 8.5 / 8.5. They said that is their honest ceiling before real audience stats, and none of them would block posting.
- **New story, "Don't Look Back":** `town2-dont-look-back*.mp4` (about 47s, source `07-dont-look-back`). New town, new kid **Eli**. Looking behind you is illegal: you disappear and everyone forgets you. Eli sees his forgotten sister **Maya** in a spoon. Everybody has a forgotten person walking behind them. If he turns around AND says her name they trade places, and Mom forgets him. She fades by morning because he has seen her. Vote: TURN or DON'T. Not decided yet, so Part 2 can follow the votes. The last word ("Because...") loops into the first line.
  - Tighter cut: `town2-dont-look-back-fewer-pauses*.mp4` (34s). I asked to take out a lot of the pauses: gaps between lines went from 7.25s to 1.7s, silences inside lines are trimmed too, voices are not sped up (`retime.py`, run once after `voice_run.py`). The council has not scored this cut.
  - 37s cut: `town2-dont-look-back-short-pauses*.mp4`. I said its pauses were still too short.
  - **Newest cut, post this one:** `town2-dont-look-back-emotion*.mp4` (51s). I sent a clip and asked for its voice speed and pauses, then for more emotion with the same Andrew voice. Old voice setup, not for new episodes: Andrew +2%, +95Hz (about 260 words a minute inside a sentence, 0.55s from the last word to the next sentence), and `emo.py` gives every line its own speed, pitch and feeling. Not scored by the council.
  - 41s cut: `town2-dont-look-back-medium-pauses*.mp4` (41s): about 0.2s between and inside lines, 0.3-0.6s on the big moments. Not scored by the council.
  - Voices: Eli = the same Andrew voice as Noah, Mom = Jenny, Maya = EmmaNeural +30%, +14Hz.
  - Council (analyst / critic / strategist): script 8.7 / 8.8 / 8.7, first cut 8.4 / 8.3 / 8.4, second cut 8.8 / 8.8 / 8.8 and "post it". Small fixes after that (hat, spoon handle, footsteps, Maya more solid) were not re-scored.
- **Unicorn story, Part 1:** `town3-unicorn-part1-no-note*.mp4` (45s, source `08-unicorn`; `town3-unicorn-part1.mp4`, `-powers` and `-age10` are old cuts, don't post them). Every kid gets one at ten; Noah is thirteen, so he has waited three years. My idea: everybody has a unicorn except **Noah** (same kid, hoodie and mom as "illegal to be the tallest"), it gets delivered at the end, and **Part 2 opens the box**. Every unicorn has a power: best friend's flies, teacher's grades homework with its horn, Grandma's goes 200 mph, Mom's makes pancakes, the dog's throws his ball. Noah's box is black with chains, and there is no note (I had the "sorry for the wait, this one kept escaping" line removed, so don't use it in Part 2). It knocks, an eye looks out, and he asks "What does mine do?" Part 1 never shows what's inside. Not scored by the council.
- **One Memory (complete story, no parts):** `town4-one-memory-andrew*.mp4` (newest, source `09-one-memory`; `-steady`, `-human`, `-sad` and the plain name are older reads). Made after the user sent two emotional reference clips and asked for "just one" with no parts. Everyone keeps one memory in a glass jar; Grandpa forgets Noah, but his jar holds the day he carried Noah home. The user asked for a sadder, more human read but was unhappy each time the voice changed. RULE: one voice for the whole video, the original Andrew (en-US-AndrewNeural), one setting (+18%, +16Hz), the whole script in one take, Grandpa and the nurse included. Emotion comes only from wording, pauses and slightly softer lines, never from a different voice, pitch or speed per line. The piano and the hummed tune are original; the hum is in both copies because it is part of the story.
- **Voice rule for new episodes:** use the exact voice settings of "illegal to be the tallest" (`06-ep1-tallest-final/script.py`: Andrew +44%, +66Hz; Mom +50%, +22Hz). I said the "emotional" version (`emo.py`, computer-stretched pitch) sounded robotic and asked for the words to be pronounced properly, so don't use it.
- Start episodes with the words "In this town..." (I asked for this on Ep 2).
- Council lessons for this series: danger in the first frame, don't explain the same thing twice, keep the rule's logic airtight, scared faces and something moving at the end, a vote where both choices cost something, vote cards on screen.
- **Ep 3:** `ep03-plug-final*.mp4` (58s, source `10-ep3-plug`). I asked for a stronger start, similar to Part 2: "It's illegal to be the shortest. Tonight, that's my dad." with the same push-in and jolts. I had the words "In this town" taken out of Part 3's first line. RULE: every part must make sense to someone who never saw the earlier ones, so say each rule right when it matters (cloud town drops the shortest each night; the claw only holds one; down here the tallest gets taken). The votes picked **MOM**. Noah lets go of Dad and goes home; Mom asks what is under the clouds ("We are"), Dad falls out of the sky, and Mom stands up to her full height and catches him. That makes her the tallest, so the claw takes her. Noah finds the claw's plug. Vote: **PULL** (nobody is ever taken again, but everyone up there is stuck forever) or **LEAVE** (it takes Mom). Noah is one voice setting for the whole video (Ep 2's: +36%, +66Hz), one take. Not scored by the council. I said not to change Part 2.
- **Ep 4 (next):** depends on the PULL or LEAVE vote. Start from `10-ep3-plug`. Loose end to use: where are all the other people who fell? And why don't the people up there just jump? (Nobody is tall enough to catch them except Mom.)

## Puzzles: "Find the Odd Emoji" (`puzzles/find-the-odd-emoji/`, source `tools/hi-shorts/emoji/`)
- **#1:** shows the answers (red circle), with 4 levels at 6s each.
- **#2–#11:** the format I approved.
  - The intro says "Each level gets harder. Bet you can't find all four."
  - The grid is covered ("GET READY") while the narrator talks.
  - Every level gets an equal 5.8s timer.
  - Grids are 56/72/80/99 emojis, with A–I / 1–11 coordinates.
  - **No hints and no answers shown.**
  - The ending says "Comment where the final one was. Bonus if you got all four. Follow for more puzzles." It does NOT promise answers or "number 3".
- To make more: edit `tools/hi-shorts/emoji/gen.py` (VIDS dict), run it, then `buildall2.sh`. The shared template is `findkit.py`.
- Answers and captions: `puzzles/find-the-odd-emoji/captions-3-11.txt` and `02-captions.txt`. (#2 answers: C6, G3, B8, G10.)

## Other notes
- **Best posting times:** 6–9 PM local, about 7 PM ideal. Backup is noon–2 PM. Avoid after 10 PM and before 10 AM.
- **What did well on Hypothetically Insane:**
  - Ants "what if": 1.1k views, 68% watched.
  - "$10M but never sleep": 552 views, 58% watched.
  - Openers with a real surprising fact or a dare work. "What if you were a cat?" style openers flopped.
- **Quiz Universe bio (TikTok):** "🪐 Find the odd emoji, brain teasers & quizzes 🧠 New puzzle every day 👇"
- **Money:** YouTube Partner Program needs 1k subs plus 10M Shorts views in 90 days, or 4k watch hours; the early fan-funding tier needs 500 subs plus 3M Shorts views. Long "full story" compilations help with the watch hours. Instagram is optional extra reach.
