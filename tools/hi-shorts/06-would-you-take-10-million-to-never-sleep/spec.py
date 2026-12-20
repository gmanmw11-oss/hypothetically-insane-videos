TWIST_SCENE = 4; MUSIC_ROOT = 60; MUSIC_BPM = 134; HUD = None
SCENES = [
 dict(bg=("#1b4332", "#081c15"), fx=["dots"], items=[
   dict(k="rain", ch="💵", n=18, speed=160, size=44, at="s"),
   dict(k="title", text="$10,000,000", y=240, size=72, color="#3fd17a", at="s", nopop=True, sfx=False),
   dict(k="title", text="NEVER SLEEP. NEVER TIRED.", y=310, size=38, at="s", nopop=True, sfx=False),
   dict(k="emoji", ch="😳", x=270, y=500, size=200, at="s", until="l:1", anim=["shake"]),
   dict(k="emoji", ch="🤔", x=270, y=500, size=200, at="l:1", anim=["pop", "wobble"]),
   dict(k="stamp", text="DEAL?", y=680, size=70, color="#ffd23f", at="w:take"),
 ], sfx=[("cash", "s")]),
 dict(bg=("#6a4c93", "#22223b"), fx=["stars"], items=[
   dict(k="title", text="24 HOURS AWAKE", y=240, size=58, at="s"),
   dict(k="emoji", ch="🥴", x=270, y=470, size=200, at="s", anim=["pop", "wobble"]),
   dict(k="stamp", text="LIKE BEING DRUNK", y=670, size=52, color="#ff3b3b", at="w:drunk"),
 ]),
 dict(bg=("#f77f00", "#6a040f"), fx=["speed"], items=[
   dict(k="title", text="DAY 11", y=240, size=80, color="#ffd23f", at="s"),
   dict(k="emoji", ch="⏳", x=270, y=470, size=190, at="s", until="l:1", anim=["pop", "wobble"]),
   dict(k="pill", text="RANDY GARDNER, 1960s", y=660, size=32, color="#7a4cff", at="w:randy", until="l:1"),
   dict(k="emoji", ch="😵‍💫", x=270, y=470, size=200, at="l:1", anim=["pop", "spin"], spin=60),
   dict(k="stamp", text="SEEING THINGS", y=670, size=56, color="#ff3b3b", at="w:seeing"),
 ]),
 dict(bg=("#d00000", "#370617"), fx=["speed"], items=[
   dict(k="flash", color="#ff3b3b", at="s"),
   dict(k="title", text="LAB RATS", y=240, size=64, at="s"),
   dict(k="emoji", ch="🐀", x=270, y=470, size=200, at="s", until="w:died", anim=["pop", "shake"]),
   dict(k="emoji", ch="💀", x=270, y=470, size=200, at="w:died", anim=["pop", "shake"]),
   dict(k="stamp", text="DEAD IN WEEKS", y=670, size=58, color="#ff3b3b", at="w:weeks"),
 ], sfx=[("boom", "w:died")]),
 dict(bg=("#06d6a0", "#073b4c"), fx=["sparkles", "rays"], items=[
   dict(k="title", text="BUT IN THIS DEAL...", y=240, size=54, color="#ffd23f", at="s"),
   dict(k="emoji", ch="😎", x=270, y=470, size=200, at="s", until="l:1", anim=["pop", "bounce"]),
   dict(k="title", text="+8 HOURS", y=440, size=100, color="#ffffff", at="l:1", until="l:2"),
   dict(k="pill", text="A THIRD OF YOUR LIFE BACK", y=580, size=30, color="#2fbf71", at="w:third", until="l:2"),
   dict(k="emoji", ch="❓", x=270, y=470, size=200, at="l:2", anim=["pop", "wobble"]),
   dict(k="stamp", text="NOBODY KNOWS", y=670, size=58, color="#ff3b3b", at="w:nobody"),
 ], sfx=[("riser", "s", 1.0), ("hit", "w:nobody")]),
 dict(bg=("#1b4332", "#081c15"), fx=["dots"], items=[
   dict(k="rain", ch="💵", n=14, speed=120, size=40, at="s"),
   dict(k="title", text="$10M + NO SLEEP", y=260, size=52, at="s"),
   dict(k="title", text="FOREVER?", y=330, size=60, color="#3fd17a", at="w:forever"),
   dict(k="pill", text="YES", x=175, y=470, size=36, color="#2fbf71", at="s", pulse=True),
   dict(k="pill", text="NO", x=365, y=470, size=36, color="#ff3b3b", at="s", pulse=True),
   dict(k="pill", text="TAG WHO'D SAY YES", y=570, size=30, color="#ff7a3b", at="w:tag", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=650, size=22, color="#7a4cff", at="w:tag", pulse=True),
 ], sfx=[("cash", "w:tag")]),
]
