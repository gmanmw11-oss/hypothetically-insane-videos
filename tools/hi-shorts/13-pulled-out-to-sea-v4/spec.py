exec(open("/home/user/hi-engine2/toon.py").read())
CAPSTYLE = "top"
TWIST_SCENE = 6; MUSIC_ROOT = 60; MUSIC_BPM = 128; HUD = None
SKY = ("#8ecae6", "#caf0f8")
OPTS = [("🏖", "TO SHORE", hexc("#e63946")), ("↔", "SIDEWAYS", hexc("#2fbf71")), ("🤿", "DIVE UNDER", hexc("#7a4cff"))]
RED_A = (255, 90, 90, 230)

def struggle(g, t, mood, e):
    sea_bg(g, t, horizon=330)
    flow_arrows(g, t, 60, 900, 60, 380, n=3, col=RED_A, speed=0.9)
    flow_arrows(g, t, 480, 900, 480, 380, n=3, col=RED_A, speed=0.9)
    face_big(g, 270, 610, 1.18, t, mood=mood)
    energy_bar(g, 270, 880, 330, e, t)

def s0(g, t, a):
    l1 = A(0, "l:1")
    if t < l1:
        struggle(g, t, "scared", 1.0 - 0.15 * prog(t, 0, l1))
    else:
        beach(g, t, tower=False)
        swimmer(g, 340, 500 - 30 * prog(t, l1, BOUNDS[0][1]), 2.2, t, mood="scared")
        flow_arrows(g, t, 330, 660, 330, 470, n=3, col=RED_A, speed=0.9)
        friend_shore(g, t, x=140, y=940, s=1.8)
        energy_bar(g, 270, 300, 330, 0.85, t)

def s1(g, t, a):
    beach_dim(g, t)
    option_cards(g, t, 0.0, OPTS, y=470)

def s2(g, t, a):
    if t < A(2, "l:1"):
        beach_dim(g, t)
        option_cards(g, t, -5, OPTS, y=470)
        card_mark(g, t, A(2, "w:shore"), 0, False, y=470)
    else:
        overhead(g, t, rip=True, path=([(270, 720), (270, 560), (270, 400), (270, 280)], 3.0), t0=A(2, "l:1"))
        energy_bar(g, 270, 310, 330, 0.8, t)

def s4(g, t, a):
    if t < A(4, "l:1"):
        struggle(g, t, "tired" if t > A(4, "w:energy") else "scared", 0.8 - 0.6 * smooth(prog(t, A(4, "w:energy") - 0.3, A(4, "l:1"))))
    else:
        beach_dim(g, t, 70)
        option_cards(g, t, -5, OPTS, y=470)
        card_mark(g, t, A(4, "w:diving"), 2, False, y=470)
        energy_bar(g, 270, 880, 330, 0.2, t)

def s6(g, t, a):
    l1, l2 = A(7, "l:1"), A(7, "l:2")
    if t < l1:
        sea_bg(g, t, horizon=150, col=SEA2)
        flow_arrows(g, t, 270, 940, 270, 700, n=3, col=RED_A, speed=1.2)
        face_big(g, 270, 820, 0.75, t, mood="scared")
        option_cards(g, t, -5, OPTS, y=480)
        card_mark(g, t, A(7, "w:sideways"), 1, True, y=480)
    elif t < l2:
        overhead(g, t, rip=True, path=([(270, 420), (370, 420), (470, 420), (500, 590), (470, 760)], l2 - l1 + 0.4), t0=l1)
    else:
        beach(g, t, tower=False)
        kid(g, 340, 900, 2.0, hexc("#3a86ff"), t, mood="happy")
        kid(g, 120, 930, 1.6, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1)
        energy_bar(g, 270, 300, 330, 0.2 + 0.8 * smooth(prog(t, l2, l2 + 1.0)), t)

SCENES = [
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s0),
   dict(k="title", text="PULLED OUT TO SEA?", y=215, size=52, color="#ffffff", at="s", until="l:1", nopop=True, sfx=False),
   dict(k="speech", text="SWIM BACK!!", x=350, y=600, w=260, h=86, size=38, color="#e63946", tail=(220, 690), at="w:swim"),
 ], sfx=[("splash", "s"), ("wind", "s", 3.0), ("boom", "w:swim")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s1),
   dict(k="title", text="WHAT DO YOU DO?", y=240, size=54, color="#ffffff", at="s"),
   dict(k="title", text="COMMENT YOUR PICK!", y=640, size=48, color="#ffd23f", at="l:1"),
   dict(k="cd321", y=790, size=130, at="l:1", until="e"),
 ]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s2),
   dict(k="stamp", text="BIG MISTAKE", y=250, size=56, color="#e63946", at="w:big", until="l:1"),
   dict(k="pill", text="RIP CURRENT", y=230, size=36, color="#e63946", at="l:1"),
 ], sfx=[("buzz", "w:big"), ("whoosh", "l:1")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: (sea_bg(g, t, horizon=150, col=SEA2), flow_arrows(g, t, 270, 940, 270, 640, n=3, col=RED_A, speed=1.2), face_big(g, 270, 820, 0.75, t, mood="scared"))),
   dict(k="title", text="HOW FAST?", y=240, size=64, color="#ffd23f", at="s"),
   dict(k="custom", fn=lambda g, t, a: speed_bars(g, t, A(3, "w:eight") - 0.6, [("RIP CURRENT", 8, hexc("#e63946"), "🌊"), ("OLYMPIC SWIMMER", 7, hexc("#2fbf71"), "🏊")], y=380)),
   dict(k="stamp", text="FASTER!", y=640, size=56, color="#ffd23f", at="w:faster"),
 ], sfx=[("riser", "w:eight", 1.0), ("boom", "w:faster")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s4),
   dict(k="stamp", text="EXHAUSTED", y=230, size=58, color="#e63946", at="w:drains", until="l:1"),
   dict(k="stamp", text="STILL PULLED OUT", y=240, size=50, color="#e63946", at="w:carries"),
 ], sfx=[("heartbeat", "s", 2.5), ("buzz", "w:diving")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: (sea_bg(g, t, horizon=330), face_big(g, 250, 680, 0.95, t, mood="scared", wave=True))),
   dict(k="emoji", ch="🛟", x=440, y=560, size=90, at="w:rescues", anim=["pop", "float"]),
   dict(k="title", text="80%", y=270, size=120, color="#ffffff", at="w:eighty"),
   dict(k="pill", text="OF SURF BEACH RESCUES", y=370, size=28, color="#e63946", at="w:surf"),
 ], sfx=[("alarm", "w:rescues", 1.2)]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: (sea_bg(g, t, horizon=330), face_big(g, 270, 620, 1.1, t, mood="tired", wave=t > A(6, "w:wave") - 0.6))),
   dict(k="pill", text="FLOAT + WAVE FOR HELP", y=230, size=30, color="#7a4cff", at="w:float"),
 ]),
 dict(bg=SKY, fx=[], items=[
   dict(k="flash", color="#2fbf71", at="w:sideways"),
   dict(k="custom", fn=s6),
   dict(k="title", text="SWIM SIDEWAYS!", y=250, size=56, color="#2fbf71", at="w:sideways", until="l:1"),
   dict(k="pill", text="SLIP OUT THE SIDE", y=230, size=32, color="#2fbf71", at="l:1", until="l:2"),
   dict(k="stamp", text="SAFE!", y=420, size=80, color="#2fbf71", at="w:safe"),
 ], sfx=[("ding", "w:sideways"), ("whoosh", "l:1"), ("relief", "l:2"), ("ding", "w:safe")]),
 dict(bg=SKY, fx=["confetti"], items=[
   dict(k="custom", fn=lambda g, t, a: (beach_dim(g, t, 90), option_cards(g, t, 0.0, OPTS, y=500))),
   dict(k="title", text="WHAT DID YOU PICK?", y=250, size=52, color="#ffffff", at="s"),
   dict(k="custom", fn=lambda g, t, a: comment(g, 270, 720, "TO SHORE!!", t, A(8, "w:comment"), w=420)),
 ], sfx=[("boom", "s"), ("ding", "w:comment")]),
]
