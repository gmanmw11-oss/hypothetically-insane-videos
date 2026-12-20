TWIST_SCENE = 3; MUSIC_ROOT = 62; MUSIC_BPM = 128; HUD = None
SCENES = [
 # 0 hook (no intro, straight in)
 dict(bg=("#7a4cff", "#2b1055"), fx=["rays", "sparkles"], items=[
   dict(k="flash", color="#ffd23f", at="s"),
   dict(k="emoji", ch="🃏", x=270, y=470, size=200, at="s", until="l:1", anim=["pop", "spin"], spin=360),
   dict(k="title", text="EVERY SHUFFLE", y=250, size=58, color="#ffd23f", at="s"),
   dict(k="pill", text="NEVER EXISTED BEFORE", y=670, size=32, color="#ff3b3b", at="w:never"),
   dict(k="stamp", text="NOT ONCE. EVER!", y=470, size=66, color="#ffd23f", at="l:1"),
 ], sfx=[("whoosh", "s"), ("boom", "l:1")]),
 # 1 the number
 dict(bg=("#f6d365", "#fda085"), fx=["sparkles"], items=[
   dict(k="title", text="52 CARDS", y=250, size=60, at="s"),
   dict(k="emoji", ch="♠", x=150, y=430, size=120, at="w:fifty-two", until="l:2", anim=["pop", "float"]),
   dict(k="emoji", ch="♥", x=390, y=430, size=120, at="w:fifty-two+0.15", until="l:2", anim=["pop", "float"]),
   dict(k="emoji", ch="♦", x=150, y=590, size=120, at="w:fifty-two+0.3", until="l:2", anim=["pop", "float"]),
   dict(k="emoji", ch="♣", x=390, y=590, size=120, at="w:fifty-two+0.45", until="l:2", anim=["pop", "float"]),
   dict(k="title", text="8", y=420, size=150, color="#ff3b3b", at="w:eight", until="l:3"),
   dict(k="pill", text="+ 67 ZEROS", y=600, size=42, color="#7a4cff", at="w:sixty-seven", until="l:3"),
   dict(k="earth", x=270, y=490, r=120, at="l:3"),
   dict(k="stamp", text="MORE THAN EARTH'S ATOMS", y=680, size=36, color="#2f8fff", at="w:atoms"),
 ], sfx=[("riser", "w:sixty-seven", 1.0), ("boom", "w:atoms")]),
 # 2 scale
 dict(bg=("#30cfd0", "#330867"), fx=["stars"], items=[
   dict(k="title", text="EVERY HUMAN EVER", y=250, size=52, at="s"),
   dict(k="emoji", ch="👥", x=270, y=470, size=180, at="w:human", until="l:1", anim=["pop", "wobble"]),
   dict(k="counter", a=0, b=117, y=660, size=60, suf=" BILLION", at="w:hundred", end="w:people", color="#ffd23f", until="l:1"),
   dict(k="emoji", ch="🃏", x=150, y=480, size=110, at="l:1", until="l:2", anim=["pop", "spin"], spin=300),
   dict(k="emoji", ch="💥", x=390, y=480, size=130, at="w:big", until="l:2", anim=["pop", "shake"]),
   dict(k="pill", text="EVERY SECOND FOR 13.8 BILLION YEARS", y=660, size=22, color="#7a4cff", at="w:second", until="l:2"),
   dict(k="emoji", ch="🤏", x=270, y=470, size=170, at="l:2", anim=["pop"]),
   dict(k="stamp", text="NOT EVEN A DENT", y=670, size=52, color="#ff3b3b", at="w:dent"),
 ], sfx=[("count", "w:hundred", 1.0), ("boom", "w:big"), ("ding", "w:dent")]),
 # 3 twist
 dict(bg=("#ff9a9e", "#fecfef"), fx=["sparkles", "rays"], items=[
   dict(k="flash", color="#ffd23f", at="s"),
   dict(k="title", text="PLOT TWIST!", y=250, size=60, color="#ffd23f", at="s"),
   dict(k="emoji", ch="🔀", x=270, y=470, size=170, at="l:1", until="l:2", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🤓", x=270, y=440, size=150, at="l:2", until="l:3", anim=["pop", "float"]),
   dict(k="counter", a=1, b=7, y=640, size=72, suf=" SHUFFLES", at="w:seven", end="w:riffle", color="#2fbf71", until="l:3"),
   dict(k="emoji", ch="😬", x=270, y=470, size=170, at="l:3", anim=["pop", "shake"]),
   dict(k="stamp", text="LESS RANDOM!", y=670, size=56, color="#ff3b3b", at="w:random"),
 ], sfx=[("riser", "s", 1.2), ("ding", "w:seven")]),
 # 4 ending
 dict(bg=("#a1c4fd", "#c2e9fb"), fx=["confetti"], items=[]),
]
SCENES[4]["items"] = ending_items([(0, "A WORLD FIRST", "#7a4cff")], ("SAME ORDER", "EVER TWICE?"), q_at="l:1")
