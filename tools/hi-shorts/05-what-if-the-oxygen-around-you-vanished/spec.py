TWIST_SCENE = 4; MUSIC_ROOT = 55; MUSIC_BPM = 138; HUD = None
SCENES = [
 dict(bg=("#0b132b", "#1c2541"), fx=["dots"], items=[
   dict(k="title", text="0% OXYGEN", y=240, size=74, color="#ff3b3b", at="s", nopop=True, sfx=False),
   dict(k="title", text="YOU WOULDN'T FEEL IT", y=310, size=42, at="s", nopop=True, sfx=False),
   dict(k="emoji", ch="🙂", x=270, y=500, size=200, at="s", until="l:1", anim=["pulse"]),
   dict(k="emoji", ch="⏱", x=270, y=490, size=200, at="l:1", anim=["pop", "wobble"]),
   dict(k="pill", text="SECOND BY SECOND", y=670, size=32, color="#2f8fff", at="w:second"),
 ], sfx=[("heartbeat", "s", 1.5), ("ticking", "l:1", 1.5)]),
 dict(bg=("#3a86ff", "#023e8a"), fx=["bubbles"], items=[
   dict(k="title", text="0:01", y=240, size=90, color="#ffd23f", at="s"),
   dict(k="emoji", ch="😮‍💨", x=270, y=480, size=190, at="s", until="w:nothing", anim=["pop", "pulse"]),
   dict(k="emoji", ch="🙂", x=270, y=480, size=190, at="w:nothing", anim=["pop"]),
   dict(k="pill", text="FEELS NORMAL", y=670, size=34, color="#2fbf71", at="w:wrong"),
 ]),
 dict(bg=("#7209b7", "#240046"), fx=["speed"], items=[
   dict(k="title", text="0:15", y=240, size=90, color="#ffd23f", at="s"),
   dict(k="emoji", ch="🧠", x=270, y=470, size=190, at="s", until="w:pass", anim=["pop", "shake"]),
   dict(k="emoji", ch="😵", x=270, y=470, size=200, at="w:pass", anim=["pop", "shake"]),
   dict(k="stamp", text="PASSED OUT", y=670, size=60, color="#ff3b3b", at="w:out"),
 ]),
 dict(bg=("#d00000", "#370617"), fx=["speed"], items=[
   dict(k="flash", color="#ff3b3b", at="s"),
   dict(k="title", text="4:00", y=240, size=90, color="#ffffff", at="s"),
   dict(k="emoji", ch="🧠", x=270, y=470, size=200, at="s", anim=["pop", "shake"]),
   dict(k="stamp", text="BRAIN CELLS DYING", y=670, size=48, color="#ff3b3b", at="w:die"),
 ], sfx=[("alarm", "s", 1.2)]),
 dict(bg=("#1b263b", "#0d1b2a"), fx=["stars"], items=[
   dict(k="title", text="WHY NO WARNING?", y=240, size=56, color="#ffd23f", at="s"),
   dict(k="title", text="CO₂", y=450, size=140, color="#3fd17a", at="s"),
   dict(k="pill", text="CAUSES THE PANIC, NOT LOW O₂", y=640, size=26, color="#7a4cff", at="w:carbon"),
 ], sfx=[("riser", "s", 1.0)]),
 dict(bg=("#3a0ca3", "#10002b"), fx=["dots"], items=[
   dict(k="title", text="FEEL IT COMING", y=260, size=50, at="s"),
   dict(k="title", text="OR NEVER KNOW?", y=330, size=54, color="#3fd17a", at="w:never"),
   dict(k="pill", text="FEEL IT", x=150, y=470, size=30, color="#ff7a3b", at="s", pulse=True),
   dict(k="pill", text="NEVER KNOW", x=380, y=470, size=30, color="#2f8fff", at="s", pulse=True),
   dict(k="pill", text="TAG A FRIEND", y=570, size=30, color="#ff3b3b", at="w:tag", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=650, size=22, color="#7a4cff", at="w:tag", pulse=True),
 ], sfx=[("ding", "w:tag")]),
]
