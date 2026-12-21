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
- **Narrator voice:** never distorted, and never change it. It's `en-US-AndrewMultilingualNeural` with `SAME = dict(rate="+12%", pitch="+12Hz")`.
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

## Wrong Century (new brand: ancient daily-life POV shorts)
- **Format:** second person and present tense. Title card at 0s ("You are a ___. Place, year."), then one day, one crisis, a two-option choice, and the **odds stamp** ("YOUR ODDS: X/10" on a parchment card, with the same stamp sound every time). Ends with a "Next life:" tease and a frame that loops back to frame 0.
- **Engine:** `tools/wrong-century/` (separate from hi-engine2, with its own dark cinematic painted-silhouette style).
  - `wc_voice.py`: edge-tts, same narrator rule (Andrew, +12%, +12Hz). One clip per beat.
  - `wc_kit.py`: painting kit (canvas, masks, Vesuvius, rooftops, figures, pots, cobbles).
  - `wc_render.py`: modes `statics`, `sheet`, `video`, `cover`, `events`.
  - `wc_mix.py`: synthesized score (calm, silence, dread, low, eerie), SFX, and the signature odds "stamp" sound.
  - Font: Cinzel (OFL) in `tools/wrong-century/fonts/`.
- **Build an episode** (run inside its folder, e.g. `tools/wrong-century/life001`):
  `python3 ../wc_voice.py && python3 ../wc_render.py statics && python3 ../wc_render.py sheet && python3 ../wc_render.py video && python3 ../wc_render.py events && python3 ../wc_mix.py`
  Then encode with ffmpeg: `-c:v libx264 -preset slow -crf 24 -tune grain -maxrate 12M -bufsize 24M`, loudnorm I=-14. See Life #001 for the exact command.
- **Each episode folder:** `script.py` (one VOICE entry per beat), `spec.py` (one scene per beat, SFX, MUSIC), and `captions.txt` (caption, pinned source comment, fact check).
- **Dates:** write years as BC and AC (e.g. "79 AC"), on screen and spoken ("seventy-nine A.C.").
- **Hook goes first:** the shocking hook line is spoken from frame 0, with the cover text on screen. The title card ("You are a ___. Place, year.") comes second.
- **Life #001** (the fuller of Pompeii) is in `wrong-century/`. It has NOT been posted yet. Next tease: the royal food taster.
