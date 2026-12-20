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
  - Fake Mom (from Ep 3 on): `en-US-MichelleNeural -35%, -45Hz, vol -10%`, plus an echo added with `fake_fx.sh` after the voice step (see the Ep 3 folder). It must sound clearly different from real Mom.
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
- **Ep 3 (done, Dec 20):** viewers voted **B** (Upstairs Mom was real).
  - Kitchen Mom turns into a shadow monster ("KITCHEN MOM WAS THE FAKE"). Milo runs upstairs to the real mom, who knows about his peanut allergy (Ep 2 flashback of the fridge note).
  - Glowing yellow eyes under the bedroom door: "Milo... let Mommy in."
  - Two ways out: the window ("we could jump out the window... but it's a long way down", with a red-eyed figure on the lawn) or the attic ("or hide in the attic... but something's already up there", white blinking eyes). The eye colours are a clue for viewers to argue over.
  - **Eye-colour rule (continuity):** monsters have RED eyes. Real Mom's yellow glint in Ep 2 was her night-light (explained in Ep 3). The attic eyes are WHITE, meaning not a monster; the planned idea is that it's another kid hiding.
  - Vote: **A = Window, B = Attic**. I want letters, not emoji. Ends with "Comment A or B, and why. Pick wrong... and she gets in", then black with an eye flash so it loops.
  - 32.5s. Narration starts at 0.0s. EP badge hidden for the first 3s. Council 9.5/9.6/9.5 after 4 rounds.
  - Video `series/last-kid-in-town/ep03-last-kid-in-town.mp4`, captions `series/last-kid-in-town/ep03/captions.txt`, source `tools/hi-shorts/story/ep03-last-kid-in-town/`.
- **Ep 3 result + re-cut:** the posted version got only **36% stayed** on YouTube. Why: frame 0 was a near-black monster with 3 layers of text, and the narrator gave away the answer in the first second.
  - Re-cut `series/last-kid-in-town/ep03-last-kid-in-town-recut.mp4` (24.2s, council 9.5/9.5/9.5).
  - Frame 0 is a BRIGHT bedroom: scared Mom and Milo, claw marks on the door, and big red eyes already open in the gap under it (about 60% of frame height, out of the bottom UI zone). Headline is a question on a pill: "WHO'S AT MILO'S DOOR?"
  - Narration: "Mom's here... so who's at the door?" then fake voice "Milo, let Mommy in."
  - The payoff and reveal come after the hook, then night-light, window/attic, and vote.
  - The original posted source is kept as `script_v1_posted.py` / `spec_v1_posted.py`.
  - **Hook rules learned:** bright frame 0 with a scared face plus a visible threat, ONE question headline, no spoiler in the first 5s, faces and threat above the bottom 25% of the frame, and captions max 16 characters per chunk (keep the first chunk unambiguous).
- **Ep 4 (next):** I need to tell Claude which vote won (A = window or B = attic). Keep the Ep 3 format: monster or payoff in frame 0, a recap pill for new viewers, a danger on both choices, and "A or B + why".
- **Engine:** `HI_LEAD=0.0` makes narration start at 0.0s (the default is 0.3). Ep 3's spec reuses Ep 2's helper functions by exec'ing Ep 2's spec, so keep that folder.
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
