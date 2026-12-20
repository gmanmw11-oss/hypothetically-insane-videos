TWIST_SCENE = 4; MUSIC_ROOT = 57; MUSIC_BPM = 136; HUD = None
SW = dict(k="rain", ch="🦠", n=24, speed=170, size=44)
SCENES = [
 # 0 hook: number on screen at frame 1
 dict(bg=("#3a0ca3", "#10002b"), fx=["dots"], items=[
   dict(k="flash", color="#3fd17a", at="s"),
   dict(SW, at="s", until="l:2"),
   dict(k="title", text="44% HUMAN", y=250, size=72, color="#3fd17a", at="s"),
   dict(k="emoji", ch="😨", x=270, y=480, size=190, at="s", until="l:1", anim=["pop", "shake"]),
   dict(k="counter", a=0, b=38, y=480, size=130, at="l:1", end="w:trillion", color="#ff3b3b", until="l:2"),
   dict(k="pill", text="TRILLION BACTERIA", y=640, size=34, color="#ff3b3b", at="w:trillion", until="l:2"),
   dict(k="emoji", ch="🌙", x=420, y=400, size=100, at="l:2", anim=["pop", "float"]),
   dict(k="emoji", ch="🦠", x=200, y=520, size=150, at="l:2", to=(560, 200), move_at="w:left", dur=0.9, anim=["pop"]),
   dict(k="stamp", text="ALL GONE?!", y=660, size=64, color="#ffd23f", at="w:tonight"),
 ], sfx=[("heartbeat", "s", 1.5), ("whoosh", "w:left")]),
 # 1 food
 dict(bg=("#fb8500", "#9d0208"), fx=["bubbles"], items=[
   dict(k="title", text="1. YOUR FOOD", y=240, size=58, at="s"),
   dict(k="emoji", ch="🥦", x=270, y=470, size=180, at="s", until="l:1", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🚫", x=270, y=470, size=200, at="w:gone", until="l:2", anim=["pop", "shake"]),
   dict(k="emoji", ch="🐭", x=200, y=470, size=150, at="l:2", anim=["pop", "bounce"]),
   dict(k="emoji", ch="🍽", x=380, y=470, size=120, at="w:eat", anim=["pop", "wobble"]),
   dict(k="stamp", text="MUST EAT MORE", y=650, size=54, color="#ffd23f", at="w:more"),
 ]),
 # 2 defenses
 dict(bg=("#4361ee", "#14213d"), fx=["grid"], items=[
   dict(k="title", text="2. YOUR DEFENSES", y=240, size=52, at="s"),
   dict(k="emoji", ch="🛡", x=270, y=470, size=190, at="s", until="l:2", anim=["pop", "pulse"]),
   dict(k="pill", text="TRAINED BY BACTERIA", y=650, size=32, color="#2f8fff", at="w:trains", until="l:2"),
   dict(k="emoji", ch="🐭", x=270, y=470, size=170, at="l:2", anim=["pop", "shake"]),
   dict(k="stamp", text="WEAKER IMMUNE SYSTEM", y=650, size=40, color="#ff3b3b", at="w:weaker"),
 ]),
 # 3 invaders
 dict(bg=("#d00000", "#370617"), fx=["speed"], items=[
   dict(k="flash", color="#ff3b3b", at="s"),
   dict(k="title", text="3. THE INVADERS", y=240, size=54, color="#ffd23f", at="s"),
   dict(k="emoji", ch="👾", x=150, y=430, size=130, at="s+0.2", anim=["pop", "shake"]),
   dict(k="emoji", ch="👾", x=390, y=430, size=130, at="w:dangerous", anim=["pop", "shake"]),
   dict(k="emoji", ch="👾", x=270, y=560, size=150, at="w:over", anim=["pop", "shake"]),
   dict(k="stamp", text="TAKEOVER", y=680, size=60, color="#ff3b3b", at="w:fast"),
 ], sfx=[("alarm", "s", 1.2)]),
 # 4 twist
 dict(bg=("#7209b7", "#10002b"), fx=["stars"], items=[
   dict(k="title", text="THE CREEPIEST PART", y=240, size=50, color="#ffd23f", at="s"),
   dict(k="emoji", ch="🧠", x=270, y=460, size=180, at="l:1", until="l:2", anim=["pop", "pulse"]),
   dict(k="counter", a=0, b=90, y=640, size=70, suf="% IN YOUR GUT", at="w:ninety", end="w:serotonin", color="#3fd17a", until="l:2"),
   dict(k="emoji", ch="🦠", x=270, y=470, size=190, at="l:2", anim=["pop", "wobble"]),
   dict(k="stamp", text="THEY AFFECT YOUR MOOD", y=650, size=40, color="#ff3b3b", at="w:control"),
 ], sfx=[("riser", "s", 1.0)]),
 # 5 ending: short, debate question, follow on screen only
 dict(bg=("#3a0ca3", "#10002b"), fx=["dots"], items=[
   dict(SW, at="s"),
   dict(k="title", text="DELETE THEM ALL", y=270, size=50, at="s"),
   dict(k="title", text="FOR $1,000,000?", y=340, size=56, color="#3fd17a", at="w:million"),
   dict(k="pill", text="YES", x=175, y=480, size=36, color="#2fbf71", at="w:yes-0.1", pulse=True),
   dict(k="pill", text="NO", x=365, y=480, size=36, color="#ff3b3b", at="w:no-0.1", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=600, size=22, color="#7a4cff", at="w:yes", pulse=True),
 ], sfx=[("cash", "w:million"), ("ding", "w:yes")]),
]
