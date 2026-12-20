TWIST_SCENE = 5; MUSIC_ROOT = 60; MUSIC_BPM = 124; MOOD = "happy"
GF = "#ff8c1a"
HUD = dict(**{"from": 2, "to": 6}, bar=dict(label="GOLDFISH LEVEL", keys=[(2, "s", 25), (3, "s", 45), (4, "s", 65), (5, "s", 85), (5, "e", 100)]))
TIMELINE = dict(y=205, hold=0, stages=[(2, "6 AM"), (3, "9 AM"), (4, "NOON"), (5, "TWIST")])
SCENES = [
 dict(bg=("#9fe8ff", "#2f8fff"), fx=["bubbles"], items=[
   dict(k="title", text="GOLDFISH FOR A DAY?!", y=210, size=48, at="s", nopop=True, sfx=False),
   dict(k="emoji", ch="🐟", x=270, y=470, size=230, at="s", tint=GF, anim=["pop", "wobble"]),
   dict(k="pill", text="3-SECOND MEMORY?", y=300, size=34, color="#ff3b3b", at="s", until="w:myth"),
   dict(k="stamp", text="MYTH!", y=680, size=80, color="#ff3b3b", at="w:myth"),
 ], sfx=[("pop", "s")]),
 dict(bg=("#c9a7ff", "#7a4cff"), fx=["rays", "sparkles"], items=[
   dict(k="title", text="STAY TILL THE END", y=250, size=52, color="#ffd23f", at="s"),
   dict(k="emoji", ch="🐟", x=270, y=480, size=200, at="s", tint=GF, anim=["pop", "bounce"]),
   dict(k="emoji", ch="👀", x=270, y=340, size=90, at="w:eyes", anim=["pop"]),
   dict(k="pill", text="SECRET VISION", y=670, size=34, color="#7a4cff", at="w:see", pulse=True),
 ]),
 dict(bg=("#ffd6a5", "#ff8c6b"), fx=["sparkles"], items=[
   dict(k="title", text="6:00 AM", y=275, size=64, at="s"),
   dict(k="emoji", ch="⏰", x=270, y=470, size=170, at="s", until="l:1", anim=["pop", "shake"]),
   dict(k="emoji", ch="👁️", x=200, y=470, size=130, at="l:1", anim=["pop"]),
   dict(k="emoji", ch="👁️", x=340, y=470, size=130, at="l:1", anim=["pop"]),
   dict(k="stamp", text="NO EYELIDS", y=680, size=60, color="#ff4f8b", at="w:eyelids"),
 ]),
 dict(bg=("#ffe08a", "#ffa94d"), fx=["sparkles"], items=[
   dict(k="title", text="9:00 AM", y=275, size=64, at="s"),
   dict(k="emoji", ch="🐟", x=270, y=470, size=180, at="s", tint=GF, until="l:1", anim=["pop", "bounce"]),
   dict(k="emoji", ch="🍽️", x=270, y=470, size=170, at="l:1", until="l:2", anim=["pop"]),
   dict(k="X", x=270, y=470, r=90, at="w:stomach", until="l:2"),
   dict(k="pill", text="NO STOMACH", y=680, size=40, color="#ff3b3b", at="w:stomach", until="l:2", pulse=True),
   dict(k="emoji", ch="🐟", x=270, y=470, size=160, at="l:2", tint=GF, anim=["pop", "wobble"]),
   dict(k="pill", text="SNACK LITTLE & OFTEN", y=680, size=32, color="#2fbf71", at="w:snack", pulse=True),
 ]),
 dict(bg=("#5ee7c4", "#1a8f9e"), fx=["bubbles"], items=[
   dict(k="title", text="NOON", y=275, size=64, at="s"),
   dict(k="emoji", ch="🧠", x=270, y=470, size=170, at="s", until="l:1", anim=["pop", "pulse"]),
   dict(k="emoji", ch="🔔", x=180, y=470, size=140, at="l:1", until="l:2", anim=["pop", "shake"]),
   dict(k="emoji", ch="🐟", x=370, y=480, size=150, at="l:1", tint=GF, until="l:2", anim=["pop", "bounce"]),
   dict(k="pill", text="REMEMBERS FOR MONTHS", y=680, size=32, color="#7a4cff", at="w:months", until="l:2", pulse=True),
   dict(k="emoji", ch="🕹️", x=200, y=480, size=140, at="l:2", anim=["pop", "shake"]),
   dict(k="emoji", ch="🐟", x=370, y=480, size=150, at="l:2", tint=GF, anim=["pop", "bounce"]),
   dict(k="stamp", text="LEVER = FOOD", y=680, size=56, color="#ff8c1a", at="w:lever"),
 ]),
 dict(bg=("#ff9a3c", "#ff3b6b"), fx=["rays"], items=[
   dict(k="flash", color="#ffffff", at="s"),
   dict(k="title", text="PLOT TWIST!", y=275, size=70, color="#ffd23f", at="s"),
   dict(k="emoji", ch="🐟", x=270, y=490, size=200, at="s", tint=GF, until="l:1", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🌈", x=250, y=480, size=230, at="l:1", anim=["pop"]),
   dict(k="emoji", ch="🐟", x=270, y=570, size=100, at="l:1", tint=GF, anim=["pop", "bounce"]),
   dict(k="stamp", text="SEES ULTRAVIOLET", y=700, size=48, color="#3a0ca3", at="w:ultraviolet", until="l:2"),
   dict(k="flash", color="#b388ff", at="l:2"),
   dict(k="emoji", ch="🟣", x=640, y=400, size=120, at="l:2", to=(420, 400), dur=0.6, anim=["pulse"]),
   dict(k="pill", text="UV", x=420, y=400, size=40, color="#3a0ca3", at="l:2+0.6", pulse=True),
   dict(k="stamp", text="EXTRA COLOR UNLOCKED!", y=720, size=42, color="#7a2cff", at="w:extra"),
 ], sfx=[("riser", "s", 1.0)]),
 dict(bg=("#8e6bd9", "#4a3a8a"), fx=["confetti"], items=[
   dict(k="title", text="WOULD YOU BE A", y=250, size=44, at="s", nopop=True, sfx=False),
   dict(k="title", text="GOLDFISH FOR A DAY?", y=305, size=44, color="#ffd23f", at="s", nopop=True, sfx=False),
   dict(k="emoji", ch="🐟", x=270, y=460, size=160, tint=GF, at="s", anim=["pop", "bounce"]),
   dict(k="pill", text="YES", x=175, y=600, size=38, color="#2fbf71", at="w:yes", pulse=True),
   dict(k="pill", text="NO", x=365, y=600, size=38, color="#ff3b3b", at="w:yes+0.35", pulse=True),
   dict(k="pill", text="NEXT UP: CROW", y=680, size=30, color="#333344", at="w:crow", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=740, size=22, color="#7a4cff", at="w:follow", pulse=True, sfx="ding"),
 ]),
]
