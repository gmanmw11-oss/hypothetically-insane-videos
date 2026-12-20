exec(open("/home/user/hi-engine2/toon.py").read())
CAPSTYLE = "top"
TWIST_SCENE = 6; MUSIC_ROOT = 60; MUSIC_BPM = 128; HUD = None
SKY = ("#8ecae6", "#caf0f8")
OPTS = [("🏖", "TO SHORE", hexc("#e63946")), ("↔", "SIDEWAYS", hexc("#2fbf71")), ("🤿", "DIVE UNDER", hexc("#7a4cff"))]

def s0(g, t, a):
    if t < A(0, "l:1"):
        sea_bg(g, t, horizon=330)
        flow_arrows(g, t, 60, 900, 60, 380, n=3, col=(255, 90, 90, 230), speed=0.9)
        flow_arrows(g, t, 480, 900, 480, 380, n=3, col=(255, 90, 90, 230), speed=0.9)
        face_big(g, 270, 610, 1.18, t, mood="scared")
        energy_bar(g, 270, 880, 330, 1.0 - 0.15 * prog(t, 0, 3), t)
    else:
        beach(g, t, tower=False)
        swimmer(g, 300, 470 - 30 * prog(t, A(0, "l:1"), BOUNDS[0][1]), 0.9, t, mood="scared")
        flow_arrows(g, t, 300, 640, 300, 450, n=3, col=(255, 90, 90, 230), speed=0.9)
        friend_shore(g, t, x=140, y=940, s=1.8)

def s1(g, t, a):
    option_cards(g, t, 0.0, OPTS, y=470)

def s2(g, t, a):
    if t < A(2, "l:1"):
        option_cards(g, t, -5, OPTS, y=470)
        card_mark(g, t, A(2, "w:shore"), 0, False, y=470)
    else:
        overhead(g, t, rip=True, path=([(270, 720), (270, 560), (270, 400), (270, 280)], 3.5), t0=A(2, "l:1"))

def s4(g, t, a):
    sea_bg(g, t, horizon=330)
    flow_arrows(g, t, 60, 900, 60, 380, n=3, col=(255, 90, 90, 230), speed=0.9)
    flow_arrows(g, t, 480, 900, 480, 380, n=3, col=(255, 90, 90, 230), speed=0.9)
    face_big(g, 270, 610, 1.18, t, mood="tired" if t > A(4, "w:energy") else "scared")
    energy_bar(g, 270, 880, 330, 0.8 - 0.7 * smooth(prog(t, A(4, "w:energy") - 0.3, BOUNDS[4][1])), t)

def s6(g, t, a):
    if t < A(6, "l:1"):
        option_cards(g, t, -5, OPTS, y=520)
        card_mark(g, t, A(6, "w:sideways"), 1, True, y=520)
    else:
        overhead(g, t, rip=True, path=([(270, 420), (370, 420), (470, 420), (500, 590), (470, 760)], BOUNDS[6][1] - A(6, "l:1") - 0.3), t0=A(6, "l:1"))

SCENES = [
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s0),
   dict(k="title", text="PULLED OUT TO SEA?", y=215, size=52, color="#ffffff", at="s", until="l:1", nopop=True, sfx=False),
   dict(k="speech", text="SWIM BACK!!", x=350, y=600, w=260, h=86, size=38, color="#e63946", tail=(220, 690), at="w:swim"),
 ], sfx=[("splash", "s"), ("wind", "s", 3.0), ("boom", "w:swim")]),
 dict(bg=("#ffb703", "#fb8500"), fx=[], items=[
   dict(k="title", text="WHAT DO YOU DO?", y=240, size=54, color="#ffffff", at="s"),
   dict(k="custom", fn=s1),
   dict(k="cd321", y=740, size=140, at="l:1", until="e"),
 ]),
 dict(bg=("#ffb703", "#fb8500"), fx=[], items=[
   dict(k="custom", fn=s2),
   dict(k="stamp", text="BIG MISTAKE", y=250, size=56, color="#e63946", at="w:big", until="l:1"),
   dict(k="pill", text="RIP CURRENT", y=230, size=36, color="#e63946", at="l:1"),
 ], sfx=[("buzz", "w:big"), ("whoosh", "l:1")]),
 dict(bg=("#023e8a", "#0077b6"), fx=["bubbles"], items=[
   dict(k="title", text="HOW FAST?", y=240, size=64, color="#ffd23f", at="s"),
   dict(k="custom", fn=lambda g, t, a: speed_bars(g, t, A(3, "w:eight") - 0.3, [("RIP CURRENT", 8, hexc("#e63946"), "🌊"), ("OLYMPIC SWIMMER", 7, hexc("#2fbf71"), "🏊")], y=420)),
   dict(k="stamp", text="FASTER!", y=760, size=56, color="#ffd23f", at="w:faster"),
 ], sfx=[("riser", "w:eight", 1.0), ("boom", "w:faster")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s4),
   dict(k="stamp", text="EXHAUSTED", y=230, size=58, color="#e63946", at="w:drains"),
 ], sfx=[("heartbeat", "s", 2.5)]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: beach(g, t)),
   dict(k="custom", fn=lambda g, t, a: swimmer(g, 240, 560, 1.3, t, mood="scared", wave=True)),
   dict(k="emoji", ch="🛟", x=330, y=600, size=90, at="w:rescues", anim=["pop", "float"]),
   dict(k="counter", a=0, b=80, suf="%", y=270, size=110, color="#ffffff", at="s", end="w:percent"),
   dict(k="pill", text="OF SURF BEACH RESCUES", y=370, size=28, color="#e63946", at="w:surf"),
 ], sfx=[("alarm", "w:rescues", 1.2)]),
 dict(bg=("#2fbf71", "#1b9e5a"), fx=[], items=[
   dict(k="flash", color="#2fbf71", at="w:sideways"),
   dict(k="title", text="THE ANSWER:", y=250, size=54, color="#ffffff", at="s", until="l:1"),
   dict(k="custom", fn=s6),
   dict(k="pill", text="1. SWIM SIDEWAYS", y=230, size=32, color="#2fbf71", at="l:1"),
   dict(k="pill", text="2. ANGLE BACK IN", y=290, size=28, color="#ff7a3b", at="l:2"),
 ], sfx=[("ding", "w:sideways"), ("whoosh", "l:1"), ("ding", "l:2")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: (sea_bg(g, t, horizon=330), face_big(g, 270, 620, 1.1, t, mood="calm", wave=t > A(7, "w:wave")))),
   dict(k="pill", text="FLOAT + WAVE FOR HELP", y=230, size=30, color="#7a4cff", at="w:float"),
 ], sfx=[("relief", "w:float")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: overhead(g, t, rip=True, labels=t >= A(8, "w:gap"))),
   dict(k="pill", text="SPOT IT FIRST", y=230, size=34, color="#ff7a3b", at="s"),
   dict(k="emoji", ch="🔍", x=380, y=500, size=120, at="s", anim=["pop", "float"]),
 ], sfx=[("ding", "w:gap")]),
 dict(bg=("#ffb703", "#fb8500"), fx=["confetti"], items=[
   dict(k="title", text="DID YOU GET IT?", y=250, size=56, color="#ffffff", at="s"),
   dict(k="pill", text="YES", x=170, y=470, size=60, color="#2fbf71", at="s+0.1", pulse=True),
   dict(k="pill", text="NO", x=370, y=470, size=60, color="#e63946", at="s+0.3", pulse=True),
   dict(k="custom", fn=lambda g, t, a: comment(g, 270, 660, "SIDEWAYS! YES", t, A(9, "w:comment"), w=420)),
 ], sfx=[("boom", "s"), ("ding", "w:comment")]),
]
