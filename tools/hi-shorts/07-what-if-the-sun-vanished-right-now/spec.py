TWIST_SCENE = 4; MUSIC_ROOT = 57; MUSIC_BPM = 128; HUD = None
SCENES = [
 dict(bg=("#ff9e00", "#ff4800"), fx=["rays"], items=[
   dict(k="title", text="THE SUN VANISHED", y=240, size=58, color="#ffffff", at="s", nopop=True, sfx=False),
   dict(k="emoji", ch="🌞", x=270, y=480, size=220, at="s", until="w:vanished+0.4", anim=["pulse"]),
   dict(k="emoji", ch="💨", x=270, y=480, size=200, at="w:vanished+0.4", until="l:2", anim=["pop"]),
   dict(k="emoji", ch="⏳", x=270, y=480, size=200, at="l:2", anim=["pop", "wobble"]),
   dict(k="pill", text="ONLY YOU KNOW", y=615, size=32, color="#2b1055", at="w:only"),
   dict(k="stamp", text="8 MINUTES", y=690, size=60, color="#2b1055", at="w:eight"),
 ], sfx=[("boom", "w:vanished+0.4")]),
 dict(bg=("#4cc9f0", "#4361ee"), fx=["sparkles"], items=[
   dict(k="title", text="STILL BRIGHT", y=240, size=60, at="s"),
   dict(k="emoji", ch="💡", x=100, y=430, size=100, at="s", to=(400, 470), dur=2.5, anim=["pop"]),
   dict(k="emoji", ch="🌍", x=430, y=480, size=130, at="s"),
   dict(k="pill", text="LIGHT TAKES 8 MIN", y=660, size=32, color="#ff7a3b", at="w:minutes"),
 ]),
 dict(bg=("#000000", "#0b090a"), fx=["stars"], items=[
   dict(k="flash", color="#000000", at="s"),
   dict(k="title", text="DARKNESS", y=240, size=66, at="s"),
   dict(k="emoji", ch="🌕", x=270, y=470, size=200, at="s", until="w:dark", anim=["pop"]),
   dict(k="emoji", ch="🌑", x=270, y=470, size=200, at="w:dark", anim=["pop"]),
   dict(k="stamp", text="MOON GOES DARK", y=670, size=56, color="#ff3b3b", at="w:sunlight"),
 ], sfx=[("hit", "s")]),
 dict(bg=("#03045e", "#000814"), fx=["stars"], items=[
   dict(k="title", text="FLUNG INTO SPACE", y=240, size=54, at="s"),
   dict(k="emoji", ch="🌍", x=120, y=380, size=130, at="s", to=(450, 380), move_at="w:straight", dur=1.5, anim=["pop", "spin"], spin=40),
   dict(k="emoji", ch="🥶", x=270, y=530, size=170, at="l:1", anim=["pop", "shake"]),
   dict(k="title", text="-100°F", y=670, size=80, color="#4cc9f0", at="l:1"),
 ], sfx=[("whoosh", "w:straight"), ("wind", "l:1", 2.0)]),
 dict(bg=("#9d0208", "#370617"), fx=["sparkles"], items=[
   dict(k="title", text="YOUR BEST SHOT?", y=240, size=58, color="#ffd23f", at="s"),
   dict(k="emoji", ch="🥶", x=270, y=470, size=190, at="s", until="w:shelters", anim=["pop", "shake"]),
   dict(k="emoji", ch="⛏", x=180, y=470, size=150, at="w:shelters", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🌋", x=370, y=470, size=150, at="w:heat", anim=["pop", "wobble"]),
   dict(k="pill", text="UNDERGROUND SHELTERS", y=630, size=30, color="#7a4cff", at="w:underground"),
   dict(k="stamp", text="EARTH'S OWN HEAT", y=700, size=44, color="#ff7a3b", at="w:inside"),
 ], sfx=[("riser", "s", 1.0), ("ding", "w:inside")]),
 dict(bg=("#ff4800", "#370617"), fx=["dots"], items=[
   dict(k="title", text="ONLY YOU KNOW", y=260, size=56, at="s"),
   dict(k="title", text="WHO DO YOU CALL?", y=330, size=54, color="#ffd23f", at="w:call"),
   dict(k="emoji", ch="📱", x=270, y=470, size=130, at="s", anim=["pop", "shake"]),
   dict(k="pill", text="TAG THEM", y=590, size=34, color="#ff3b3b", at="w:tag", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=660, size=22, color="#7a4cff", at="w:tag", pulse=True),
 ], sfx=[("ding", "w:tag")]),
]
