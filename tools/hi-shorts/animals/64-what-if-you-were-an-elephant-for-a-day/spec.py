TWIST_SCENE = 6; MUSIC_ROOT = 55; MUSIC_BPM = 128; MOOD = "happy"
EL = "🐘"
HUD = dict(**{"from": 2, "to": 7}, bar=dict(label="ELEPHANT LEVEL", keys=[(2, "s", 20), (3, "s", 40), (4, "s", 60), (5, "s", 75), (6, "s", 90), (6, "e", 100)]))
TIMELINE = dict(y=205, hold=0, stages=[(2, "6 AM"), (3, "9 AM"), (4, "NOON"), (5, "6 PM"), (6, "TWIST")])
SCENES = [
 dict(bg=("#a5d8ff", "#4c6ef5"), fx=["speed"], items=[
   dict(k="title", text="NO JUMPING.", y=230, size=78, color="#ff3b3b", at="s", until="l:1", nopop=True, sfx=False),
   dict(k="title", text="EVER.", y=310, size=78, color="#ffd23f", at="s", until="l:1", nopop=True, sfx=False),
   dict(k="emoji", ch=EL, x=270, y=520, size=290, at="s", anim=["wobble"]),
   dict(k="X", x=270, y=520, r=170, at="s", until="l:1"),
   dict(k="title", text="ELEPHANT FOR A DAY?!", y=230, size=50, color="#ffd23f", at="l:1"),
   dict(k="emoji", ch="🤔", x=420, y=330, size=90, at="l:1", anim=["pop", "wobble"]),
 ], sfx=[("hit", "s")]),
 dict(bg=("#c9a7ff", "#7a4cff"), fx=["rays", "sparkles"], items=[
   dict(k="emoji", ch=EL, x=200, y=480, size=170, at="s", anim=["pop", "bounce"]),
   dict(k="speech", text="???", x=360, y=340, w=160, h=70, size=40, at="w:secret"),
   dict(k="pill", text="WHAT'S YOUR NAME?", y=670, size=34, color="#7a4cff", at="w:name", pulse=True),
 ]),
 dict(bg=("#d8f5a2", "#5cb85c"), fx=["sparkles"], items=[
   dict(k="title", text="6:00 AM", y=275, size=64, at="s"),
   dict(k="emoji", ch=EL, x=170, y=490, size=170, at="s", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🌿", x=380, y=400, size=90, at="w:breakfast", anim=["pop"]),
   dict(k="emoji", ch="🍉", x=420, y=500, size=90, at="w:eat", anim=["pop"]),
   dict(k="emoji", ch="🍌", x=340, y=570, size=80, at="w:hundred", anim=["pop"]),
   dict(k="emoji", ch="🥬", x=450, y=600, size=80, at="w:fifty", anim=["pop"]),
   dict(k="pill", text="UP TO 150 KG A DAY", y=710, size=42, color="#14532d", at="w:kilos", pulse=True),
 ]),
 dict(bg=("#ffd6a5", "#ff8c6b"), fx=["sparkles"], items=[
   dict(k="title", text="9:00 AM", y=275, size=64, at="s"),
   dict(k="emoji", ch=EL, x=200, y=490, size=180, at="s", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🥜", x=420, y=520, size=80, at="w:snack", to=(300, 450), move_at="w:trunk", dur=0.6, anim=["pop"]),
   dict(k="emoji", ch="💪", x=400, y=380, size=110, at="w:tens", anim=["pop", "shake"]),
   dict(k="pill", text="TENS OF THOUSANDS", y=700, size=42, color="#7a2cff", at="w:tens", pulse=True),
 ]),
 dict(bg=("#ffe066", "#ff922b"), fx=["rays"], items=[
   dict(k="title", text="NOON", y=275, size=64, at="s"),
   dict(k="emoji", ch="☀️", x=400, y=370, size=130, at="s", anim=["pop", "pulse"]),
   dict(k="emoji", ch=EL, x=220, y=520, size=180, at="s", until="w:mud", anim=["pop", "shake"]),
   dict(k="emoji", ch="🥵", x=110, y=380, size=80, at="w:hot", until="w:mud", anim=["pop"]),
   dict(k="emoji", ch=EL, x=220, y=520, size=180, at="w:mud", tint="#8b5a2b", anim=["pop", "wobble"]),
   dict(k="emoji", ch="💦", x=260, y=410, size=90, at="w:mud", anim=["pop", "bounce"]),
   dict(k="pill", text="FREE SUNSCREEN!", y=710, size=42, color="#e8590c", at="w:sunscreen", pulse=True),
 ]),
 dict(bg=("#3b2f63", "#14112b"), fx=["stars"], items=[
   dict(k="title", text="6:00 PM", y=275, size=64, at="s"),
   dict(k="emoji", ch=EL, x=270, y=470, size=190, at="s", anim=["pop", "shake"]),
   dict(k="emoji", ch="〰️", x=120, y=620, size=90, at="w:feel", anim=["pop", "pulse"]),
   dict(k="emoji", ch="〰️", x=420, y=620, size=90, at="w:feel+0.15", anim=["pop", "pulse"]),
   dict(k="emoji", ch="🦶", x=270, y=630, size=80, at="w:feel+0.3", anim=["pop", "pulse"]),
   dict(k="pill", text="FEET FEEL RUMBLES", y=720, size=42, color="#7a2cff", at="w:feet", pulse=True),
 ], sfx=[("riser", "s", 0.8)]),
 dict(bg=("#ff9a3c", "#ff3b6b"), fx=["rays"], items=[
   dict(k="flash", color="#ffffff", at="s"),
   dict(k="title", text="PLOT TWIST!", y=275, size=70, color="#ffd23f", at="s"),
   dict(k="emoji", ch=EL, x=150, y=500, size=160, at="s", anim=["pop", "wobble"]),
   dict(k="emoji", ch=EL, x=400, y=500, size=160, at="w:scientists", anim=["pop", "wobble"]),
   dict(k="speech", text="HEY, YOU!", x=230, y=370, w=190, h=70, size=32, at="w:name"),
   dict(k="stamp", text="NAMES?!", y=700, size=66, color="#7a2cff", at="w:name", until="l:2"),
   dict(k="emoji", ch="🏷️", x=400, y=380, size=90, at="l:2", anim=["pop", "wobble"]),
   dict(k="pill", text="ONE JUST FOR YOU", y=700, size=42, color="#7a2cff", at="w:just", pulse=True),
 ], sfx=[("riser", "s", 1.0)]),
 dict(bg=("#a5d8ff", "#4c6ef5"), fx=["speed"], items=[
   dict(k="emoji", ch=EL, x=270, y=520, size=290, at="s", anim=["pop", "wobble"]),
   dict(k="pill", text="NEXT UP: PENGUIN", y=190, size=34, color="#1d1a2b", at="w:penguin", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=250, size=24, color="#7a4cff", at="w:follow", pulse=True, sfx="ding"),
   dict(k="pill", text="YES", x=175, y=730, size=38, color="#2fbf71", at="w:yes", pulse=True),
   dict(k="pill", text="NO", x=365, y=730, size=38, color="#ff3b3b", at="w:yes+0.35", pulse=True),
   dict(k="X", x=270, y=520, r=170, at="w:remember"),
 ]),
]
