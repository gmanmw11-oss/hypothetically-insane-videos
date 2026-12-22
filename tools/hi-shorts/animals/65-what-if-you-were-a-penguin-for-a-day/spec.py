TWIST_SCENE = 3; MUSIC_ROOT = 60; MUSIC_BPM = 132; MOOD = "happy"
PG = "🐧"
HUD = dict(**{"from": 1, "to": 4}, bar=dict(label="PENGUIN LEVEL", keys=[(1, "s", 30), (2, "s", 60), (3, "s", 85), (3, "e", 100)]))
TIMELINE = dict(y=205, hold=0, stages=[(1, "6 AM"), (2, "NOON"), (3, "TWIST")])
SCENES = [
 dict(bg=("#ff9ac1", "#7a4cff"), fx=["rays"], items=[
   dict(k="title", text="YOU PICK THE", y=220, size=70, color="#ffffff", at="s", until="l:1", nopop=True, sfx=False),
   dict(k="title", text="NEXT ANIMAL!", y=300, size=78, color="#ffd23f", at="s", until="l:1", nopop=True, sfx=False),
   dict(k="emoji", ch="🦒", x=-60, y=450, size=140, at="s", to=(75, 450), dur=0.35, until="l:1", anim=["pulse"]),
   dict(k="emoji", ch="🦈", x=600, y=450, size=140, at="s", to=(465, 450), dur=0.35, until="l:1", anim=["pulse"]),
   dict(k="emoji", ch="🫵", x=420, y=640, size=100, at="s", until="l:1", anim=["pulse"]),
   dict(k="emoji", ch=PG, x=270, y=560, size=240, at="s", anim=["wobble"]),
   dict(k="title", text="BEST GIFT EVER?", y=220, size=64, color="#ffffff", at="l:1"),
   dict(k="title", text="A ROCK.", y=300, size=80, color="#ffd23f", at="w:rock"),
   dict(k="emoji", ch="🪨", x=420, y=640, size=120, at="l:1", anim=["pop", "pulse"]),
   dict(k="emoji", ch="🎁", x=420, y=430, size=90, at="w:gift", anim=["pop", "shake"]),
 ], sfx=[("hit", "s")]),
 dict(bg=("#9ff0ff", "#1971c2"), fx=["bubbles"], items=[
   dict(k="title", text="6:00 AM", y=275, size=64, at="s"),
   dict(k="emoji", ch=PG, x=270, y=480, size=170, at="s", until="w:underwater", anim=["pop", "wobble"]),
   dict(k="X", x=270, y=480, r=90, at="w:fly", until="w:underwater"),
   dict(k="emoji", ch=PG, x=60, y=540, size=150, rot=-30, at="w:underwater", to=(480, 430), dur=1.4, anim=["pop"]),
   dict(k="emoji", ch="🐟", x=420, y=600, size=70, at="w:underwater", anim=["pop", "float"]),
   dict(k="pill", text="FLIES UNDERWATER", y=700, size=42, color="#1864ab", at="w:zoom", pulse=True),
 ]),
 dict(bg=("#e7f5ff", "#74c0fc"), fx=["rain:❄️"], items=[
   dict(k="title", text="NOON", y=275, size=64, at="s"),
   dict(k="emoji", ch=PG, x=270, y=480, size=160, at="s", until="w:huddle", anim=["pop", "shake"]),
   dict(k="emoji", ch="🥶", x=130, y=370, size=80, at="w:freezing", until="w:huddle", anim=["pop"]),
   dict(k="scatter", chars=[PG], n=14, area=(80, 400, 460, 640), at="w:huddle", end="w:friends"),
   dict(k="emoji", ch="🔥", x=270, y=520, size=70, at="w:middle", anim=["pop", "pulse"]),
   dict(k="pill", text="TAKE TURNS IN THE MIDDLE", y=720, size=40, color="#7a2cff", at="w:turns", pulse=True),
 ]),
 dict(bg=("#ff9a3c", "#ff3b6b"), fx=["rays"], items=[
   dict(k="flash", color="#ffffff", at="s"),
   dict(k="title", text="PLOT TWIST!", y=275, size=70, color="#ffd23f", at="s"),
   dict(k="emoji", ch=PG, x=150, y=500, size=160, at="s", anim=["pop", "wobble"]),
   dict(k="emoji", ch=PG, x=400, y=500, size=160, at="s+0.3", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🪨", x=275, y=560, size=80, at="w:pebble", anim=["pop", "bounce"]),
   dict(k="emoji", ch="💖", x=275, y=420, size=80, at="w:nest", anim=["pop", "pulse"]),
   dict(k="pill", text="A PEBBLE GIFT", y=700, size=44, color="#7a2cff", at="w:pebble", until="l:2", pulse=True),
   dict(k="pill", text="BEST. GIFT. EVER.", y=700, size=48, color="#ff4f8b", at="l:2", pulse=True),
 ], sfx=[("riser", "s", 1.0)]),
 dict(bg=("#ff9ac1", "#7a4cff"), fx=["rays"], items=[
   dict(k="pill", text="COMMENT YOUR PICK", y=210, size=44, color="#ff4f8b", at="s", until="w:remember", pulse=True),
   dict(k="pill", text="TOP COMMENT GETS MADE", y=275, size=30, color="#1d1a2b", at="s", until="w:remember", pulse=True),
   dict(k="emoji", ch="🦒", x=-60, y=450, size=140, at="s", to=(75, 450), dur=0.35, anim=["pulse"]),
   dict(k="emoji", ch="🦈", x=600, y=450, size=140, at="s", to=(465, 450), dur=0.35, anim=["pulse"]),
   dict(k="emoji", ch=PG, x=270, y=560, size=240, at="s", anim=["wobble"]),
   dict(k="pill", text="FOLLOW TO SEE IF YOURS WINS", y=735, size=28, color="#7a4cff", at="s", until="w:remember", pulse=True, sfx="ding"),
   dict(k="emoji", ch="🫵", x=420, y=640, size=100, at="w:remember", anim=["pulse"]),
   dict(k="title", text="YOU PICK THE", y=220, size=70, color="#ffffff", at="w:remember", nopop=True, sfx=False),
   dict(k="title", text="NEXT ANIMAL!", y=300, size=78, color="#ffd23f", at="w:remember", nopop=True, sfx=False),
 ]),
]
