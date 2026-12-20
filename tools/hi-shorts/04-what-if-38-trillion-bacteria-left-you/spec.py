TWIST_SCENE = 4; MUSIC_ROOT = 57; MUSIC_BPM = 136; HUD = None
SW = dict(k="rain", ch="🦠", n=24, speed=170, size=44)
SCENES = [
 # 0 hook: fully visible on frame 0, one number only
 dict(bg=("#3a0ca3", "#10002b"), fx=["dots"], items=[
   dict(SW, at="s", until="l:2"),
   dict(k="title", text="38 TRILLION", y=240, size=72, color="#3fd17a", at="s", nopop=True, sfx=False),
   dict(k="title", text="LEAVE YOU TONIGHT", y=310, size=44, at="s", nopop=True, sfx=False),
   dict(k="emoji", ch="😨", x=270, y=500, size=200, at="s", until="l:1", anim=["shake"]),
   dict(k="emoji", ch="🦠", x=200, y=500, size=150, at="l:1", until="l:2", anim=["pop", "wobble"]),
   dict(k="emoji", ch="😃", x=360, y=520, size=100, at="w:human", until="l:2", anim=["pop"]),
   dict(k="pill", text="MORE THAN YOUR HUMAN CELLS", y=660, size=26, color="#ff3b3b", at="w:human", until="l:2"),
   dict(k="emoji", ch="💀", x=270, y=490, size=200, at="l:2", anim=["pop", "shake"]),
   dict(k="stamp", text="SURVIVE?!", y=670, size=66, color="#ffd23f", at="w:survive"),
 ], sfx=[("heartbeat", "s", 1.5), ("boom", "w:survive")]),
 # 1 food
 dict(bg=("#fb8500", "#9d0208"), fx=["bubbles"], items=[
   dict(k="title", text="YOUR FOOD", y=240, size=60, at="s"),
   dict(k="emoji", ch="🍔", x=270, y=470, size=190, at="s", until="l:1", anim=["pop", "wobble"]),
   dict(k="stamp", text="LESS ENERGY", y=660, size=54, color="#ff3b3b", at="w:energy", until="l:1"),
   dict(k="emoji", ch="🐭", x=190, y=470, size=150, at="l:1", anim=["pop", "bounce"]),
   dict(k="emoji", ch="🍽", x=380, y=470, size=120, at="w:eat", anim=["pop", "wobble"]),
   dict(k="pill", text="MUST EAT MORE", y=660, size=34, color="#7a4cff", at="w:more"),
 ]),
 # 2 defenses
 dict(bg=("#4361ee", "#14213d"), fx=["grid"], items=[
   dict(k="title", text="YOUR DEFENSES", y=240, size=56, at="s"),
   dict(k="emoji", ch="🛡", x=270, y=470, size=190, at="s", anim=["pop", "shake"]),
   dict(k="stamp", text="UNTRAINED", y=660, size=56, color="#ff3b3b", at="w:untrained", until="l:1"),
   dict(k="pill", text="WEAKER IMMUNE SYSTEM", y=660, size=32, color="#2f8fff", at="w:weaker"),
 ]),
 # 3 invaders (scariest, concrete)
 dict(bg=("#d00000", "#370617"), fx=["speed"], items=[
   dict(k="flash", color="#ff3b3b", at="s"),
   dict(k="title", text="THE INVADERS", y=240, size=58, color="#ffd23f", at="s"),
   dict(k="emoji", ch="👾", x=270, y=470, size=200, at="s", until="w:diff-0.3", anim=["pop", "shake"]),
   dict(k="title", text="C. DIFF", y=470, size=110, color="#3fd17a", at="w:diff-0.3", until="l:2"),
   dict(k="pill", text="LOVES AN EMPTY GUT", y=640, size=32, color="#ff3b3b", at="w:empty", until="l:2"),
   dict(k="emoji", ch="🏥", x=270, y=460, size=180, at="l:2", anim=["pop", "shake"]),
   dict(k="stamp", text="~500,000 A YEAR", y=660, size=54, color="#ff3b3b", at="w:half"),
 ], sfx=[("alarm", "s", 1.2)]),
 # 4 the answer
 dict(bg=("#06d6a0", "#073b4c"), fx=["sparkles", "rays"], items=[
   dict(k="title", text="WOULD YOU SURVIVE?", y=240, size=50, color="#ffd23f", at="s"),
   dict(k="stamp", text="PROBABLY!", y=470, size=90, color="#2fbf71", at="w:probably", until="l:2"),
   dict(k="emoji", ch="🐭", x=270, y=470, size=170, at="l:2", anim=["pop", "bounce"]),
   dict(k="pill", text="ONLY IN A STERILE BUBBLE", y=670, size=30, color="#7a4cff", at="w:bubbles"),
 ], sfx=[("ding", "w:probably")]),
 # 5 ending: ~3s, twist question, loops back
 dict(bg=("#3a0ca3", "#10002b"), fx=["dots"], items=[
   dict(SW, at="s"),
   dict(k="title", text="BUBBLE FOREVER", y=270, size=52, at="s"),
   dict(k="title", text="FOR $1,000,000?", y=340, size=56, color="#3fd17a", at="w:million"),
   dict(k="pill", text="YES", x=175, y=480, size=36, color="#2fbf71", at="w:yes-0.1", pulse=True),
   dict(k="pill", text="NO", x=365, y=480, size=36, color="#ff3b3b", at="w:no-0.1", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=600, size=22, color="#7a4cff", at="w:million", pulse=True),
 ], sfx=[("cash", "w:million")]),
]
