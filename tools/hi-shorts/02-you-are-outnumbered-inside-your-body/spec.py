TWIST_SCENE = 3; MUSIC_ROOT = 57; MUSIC_BPM = 132; HUD = None
SCENES = [
 # 0 hook: shocking claim + motion in the first second
 dict(bg=("#3a0ca3", "#10002b"), fx=["dots"], items=[
   dict(k="flash", color="#3fd17a", at="s"),
   dict(k="rain", ch="🦠", n=22, speed=160, size=46, at="s"),
   dict(k="title", text="YOU'RE", y=230, size=64, at="s"),
   dict(k="title", text="OUTNUMBERED", y=300, size=64, color="#3fd17a", at="w:outnumbered"),
   dict(k="emoji", ch="😨", x=270, y=490, size=190, at="s+0.1", until="l:1", anim=["pop", "shake"]),
   dict(k="counter", a=0, b=38, y=500, size=120, suf="", at="w:thirty-eight", end="w:trillion", color="#3fd17a"),
   dict(k="pill", text="TRILLION BACTERIA IN YOU", y=650, size=30, color="#ff3b3b", at="w:trillion"),
 ], sfx=[("heartbeat", "s", 1.5)]),
 # 1 the count
 dict(bg=("#f72585", "#7209b7"), fx=["sparkles"], items=[
   dict(k="title", text="THE COUNT", y=240, size=60, at="s"),
   dict(k="emoji", ch="😃", x=150, y=450, size=140, at="s", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🦠", x=390, y=450, size=150, at="w:only", anim=["pop", "bounce"]),
   dict(k="text", text="YOU: 30T", x=150, y=575, size=30, at="w:thirty"),
   dict(k="text", text="THEM: 38T", x=390, y=575, size=30, at="w:thirty+0.4"),
   dict(k="stamp", text="MORE BACTERIA THAN HUMAN", y=690, size=32, color="#3fd17a", at="w:more"),
 ]),
 # 2 gut + weight
 dict(bg=("#fb8500", "#9d0208"), fx=["bubbles"], items=[
   dict(k="title", text="YOUR GUT", y=240, size=60, at="s"),
   dict(k="rain", ch="🦠", n=14, speed=90, size=38, at="s", until="l:1"),
   dict(k="emoji", ch="⚖", x=270, y=470, size=170, at="l:1", until="l:2", anim=["pop", "wobble"]),
   dict(k="counter", a=0, b=200, y=650, size=64, suf=" GRAMS", at="w:two", end="w:grams", color="#ffd23f", until="l:2"),
   dict(k="emoji", ch="🍎", x=270, y=470, size=180, at="l:2", anim=["pop", "bounce"]),
   dict(k="pill", text="TINY ROOMMATES", y=660, size=34, color="#7a4cff", at="w:roommates"),
 ]),
 # 3 twist
 dict(bg=("#06d6a0", "#073b4c"), fx=["sparkles", "rays"], items=[
   dict(k="flash", color="#ffd23f", at="s"),
   dict(k="title", text="PLOT TWIST!", y=240, size=60, color="#ffd23f", at="s"),
   dict(k="emoji", ch="🤝", x=270, y=470, size=180, at="l:1", until="l:2", anim=["pop", "bounce"]),
   dict(k="emoji", ch="🍔", x=150, y=470, size=140, at="w:digest", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🛡", x=390, y=470, size=140, at="w:immune", anim=["pop", "bounce"]),
   dict(k="stamp", text="YOU NEED THEM", y=670, size=52, color="#3fd17a", at="w:digest"),
 ], sfx=[("riser", "s", 1.0)]),
 # 4 ending: argument question
 dict(bg=("#3a0ca3", "#10002b"), fx=["confetti"], items=[
   dict(k="title", text="MORE HUMAN OR", y=280, size=46, at="s"),
   dict(k="title", text="MORE BACTERIA?", y=345, size=52, color="#3fd17a", at="w:bacteria"),
   dict(k="pill", text="HUMAN", x=165, y=480, size=30, color="#2f8fff", at="w:human#2-0.1", pulse=True),
   dict(k="pill", text="BACTERIA", x=380, y=480, size=30, color="#2fbf71", at="w:bacteria#2-0.1", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=600, size=22, color="#7a4cff", at="w:follow-0.1", pulse=True, sfx="ding"),
 ], sfx=[("chime", "s")]),
]
