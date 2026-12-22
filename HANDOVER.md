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
- **Ep 3:** viewers voted **B** (Upstairs Mom was real).
  - **First posted version:** got only **36% stayed** on YouTube. It opened on a near-black monster with 3 layers of text, and the narrator gave away the answer in the first second. Source kept as `script_v1_posted.py` / `spec_v1_posted.py`; video `ep03-last-kid-in-town.mp4`.
  - **Re-cut** (USE THIS ONE): `series/last-kid-in-town/ep03-last-kid-in-town-recut.mp4`, 24.2s, council 9.5/9.5/9.5. Source `tools/hi-shorts/story/ep03-last-kid-in-town/` (`script.py`, `spec.py`).
  - Re-cut story:
    - Frame 0: a BRIGHT bedroom, scared Mom and Milo, claw marks on the door, big red eyes under it, and the pill "WHO'S AT MILO'S DOOR?". Narrator: "Mom's here... so who's at the door?" Fake Mom: "Milo, let Mommy in."
    - "You voted Upstairs Mom... you WERE right" cuts to the Kitchen Mom monster ("KITCHEN MOM WAS THE FAKE").
    - Real Mom: "That yellow glint? My night-light."
    - "Out the window? Look who's waiting." (red-eyed figure on the lawn). "The attic? Something's already up there." (white blinking eyes).
    - Vote **A = Window, B = Attic**, using letters, not emoji. "Comment A or B, and why. Pick wrong... and she gets in." Then black with a red-eye flash, so it loops.
  - Not posted to TikTok yet. Plan: TikTok gets the re-cut, about 7 PM, 1–2 days after Ep 2's TikTok post. On YouTube, don't delete the original (its comments hold the votes). Captions and pinned comment are in `series/last-kid-in-town/ep03/captions.txt`.
- **Continuity rules:**
  - Monsters have RED eyes. Real Mom's yellow glint in Ep 2 was her night-light.
  - The attic eyes are WHITE, meaning not a monster. Planned Ep 4 idea: it's another kid who's been hiding since 3:33, so Milo isn't the last kid after all. I haven't confirmed which answer is "right".
  - Nobody jumps out windows (kid-safe).
  - Fake Mom must sound clearly different from real Mom (see voices above).
- **Hook rules (learned from 36% vs 61.5%):**
  - Frame 0 is BRIGHT, with a scared face plus a visible threat.
  - ONE question headline on a pill.
  - No spoiler in the first ~5s.
  - Faces and the threat sit above the bottom 25% of the frame, where the buttons and caption cover it.
  - Captions split at 16 characters per chunk, so the first chunk must read unambiguously.
  - Keep it around 25s or shorter.
  - Council members say 70% stayed is possible but not guaranteed; 55–65% is a strong result for a later episode.
- **Ep 4 (next):** I need to tell Claude which vote won (A = window or B = attic). Use the hook rules above.
- **Engine:**
  - `HI_LEAD=0.0` makes narration start at 0.0s (the default is 0.3).
  - Ep 3's spec reuses Ep 2's helper functions by exec'ing Ep 2's spec, so keep that folder.
  - Build Ep 3: `HI_LEAD=0.0 bash /home/user/hi-engine2/build.sh <dir> voice`, then `<dir>/fake_fx.sh` (adds the echo to the fake-mom line, `audio/s0_1.mp3`), then `HI_LEAD=0.0 bash /home/user/hi-engine2/build.sh <dir> check video mix final`.
- Captions and pinned comments are in `series/last-kid-in-town/`.

## Animal Race (Hypothetically Insane, new format) — `tools/hi-shorts/race/` (see captions.txt there)
- A physics-sim race with the series animals. Commentary is auto-timed to race events, there's a live leaderboard and a crown on the leader, and the ending says "Like if yours won".
- Race 01 (`videos/66-animal-race-who-wins.mp4`): 21.1s. The council's guess is 65–80% stayed. It promises a rematch, so make race 02 next.
- The user wants the highest stayed %, subscribers and likes. The council says 90% stayed is unrealistic.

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
  - "What if you woke up as a cat for a day" (video 13, 107s): 1.2k views, **65% stayed**, +6 subs.
  - Openers with a real surprising fact or a dare work.
- **"Animal for a day" format** (`tools/hi-shorts/animals/`, finals in `videos/61-*`, `videos/62-*`; captions in `animals/captions.txt`):
  - Built from the council's review of the cat video, which scored it 6/6.5/5.5 (too long, too many facts per block, cluttered HUD, late follow ask).
  - The new format:
    - A surprising-fact hook in the first 2s.
    - 4 time blocks (with timeline chips), 1 fact each.
    - A single "X LEVEL" meter.
    - The twist at about 75% of runtime.
    - A "Next up: <animal>" line before the follow ask.
    - 40–50s total.
  - Octopus (61) and Goldfish (62): the council scored 9.5/9.5/9.5 after 3 rounds. Not posted yet.
  - Crow (63) and Elephant (64) are done; the Elephant was built from the council's ">50% stayed" plan.
  - Retention rules are in `animals/captions.txt`: huge frame-1 text, loop ending, 32–40s.
  - Penguin (65): 21.4s, opens "You pick the next animal!". The NEXT video must be the top-commented animal on Penguin.
  - User rules: never say "stay till the end"; open with "you pick the next one". The user's target was 90% stayed, but the council says that's unrealistic. Go short (about 20s), with a strong frame 1.
  - A recent episode (probably Elephant) got 55% stayed.
  - Mask/scary visuals: the user doesn't want demon faces. Keep visuals friendly.
  - Build: `HI_LEAD=0.0 bash /home/user/hi-engine2/build.sh <dir> voice check video mix final`.
  - Cheap council: 1 subagent playing all 3 reviewers (used when credits matter).
- **Quiz Universe bio (TikTok):** "🪐 Find the odd emoji, brain teasers & quizzes 🧠 New puzzle every day 👇"
- **Money:** YouTube Partner Program needs 1k subs plus 10M Shorts views in 90 days, or 4k watch hours; the early fan-funding tier needs 500 subs plus 3M Shorts views. Long "full story" compilations help with the watch hours. Instagram is optional extra reach.

## Storage (pending decision)
- The repo is about 2 GB, almost all MP4s in git history. GitHub warns above about 1 GB, and one push is capped at 2 GB.
- Options I offered:
  1. Commit only FINAL videos, not every re-render.
  2. Stop committing MP4s at all; just send them in chat, since the scripts rebuild any video.
  3. Rewrite history to strip old MP4s. This can't be undone, so only do it if I explicitly approve.
- I haven't chosen yet. Until I do, follow option 1.
