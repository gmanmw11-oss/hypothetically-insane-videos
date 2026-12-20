exec(open("/home/user/hi-engine2/toon.py").read())
CAPSTYLE = "top"
TWIST_SCENE = 6; MUSIC_ROOT = 57; MUSIC_BPM = 124; HUD = None
SKY = ("#b8c6d6", "#e3ecf5")
OPTS = [("🧗", "STAND UP", hexc("#e63946")), ("🐧", "SLIDE FLAT", hexc("#2fbf71")), ("🧥", "COAT OFF", hexc("#7a4cff"))]
HOLE = (270, 600, 120, 45)

def lake_dim(g, t, a=110):
    frozen_lake(g, t, hole=HOLE); snowfall(g, t, n=25)
    g.d.rectangle([0, 0, W * K, H * K], fill=(10, 20, 40, a))

def s0(g, t, a):
    l1 = A(0, "l:1")
    if t < l1:
        icy_closeup(g, t, "scared", heat=1.0 - 0.15 * prog(t, 0, l1))
    else:
        frozen_lake(g, t, hole=HOLE, cracks=1.0); snowfall(g, t, n=25)
        swimmer(g, 270, 600, 2.2, t, mood="scared")
        kid(g, 110, 940, 1.8, hexc("#ff7a3b"), t, mood="scared", hair=2, skin=1)
        energy_bar(g, 270, 230 + 60, 330, 0.85, t, label="BODY HEAT")

def s1(g, t, a):
    lake_dim(g, t); option_cards(g, t, 0.0, OPTS, y=470)

def s2(g, t, a):
    if t < A(2, "l:1"):
        lake_dim(g, t); option_cards(g, t, -5, OPTS, y=470); card_mark(g, t, A(2, "w:stood"), 0, False, y=470)
    else:
        u = prog(t, A(2, "l:1"), A(2, "w:breaks"))
        frozen_lake(g, t, hole=HOLE, cracks=u); snowfall(g, t, n=25)
        kid(g, 270, 560, 1.7, hexc("#e63946"), t, mood="scared")
        if t > A(2, "w:breaks"): swimmer(g, 270, 600, 1.6, t, mood="scared")

def s3(g, t, a):
    if t < A(3, "l:1"):
        lake_dim(g, t, 70); option_cards(g, t, -5, OPTS, y=470); card_mark(g, t, A(3, "w:keep"), 2, False, y=470)
    else:
        icy_closeup(g, t, "calm", heat=0.75)

def s4(g, t, a):
    icy_closeup(g, t, "scared" if t < A(4, "l:1") else "tired", heat=0.7)

def s5(g, t, a):
    icy_closeup(g, t, "tired", heat=0.65 - 0.4 * smooth(prog(t, 0.3, BOUNDS[5][1] - BOUNDS[5][0])))

def s6(g, t, a):
    l1, l2 = A(6, "l:1"), A(6, "l:2")
    if t < l1:
        frozen_lake(g, t, hole=HOLE); snowfall(g, t, n=25)
        swimmer(g, 270, 600, 1.4, t, mood="scared")
        arrow(g, 270, 520, 270, 420, hexc("#2fbf71"), 10)
        g.text(270, 395, "CAME FROM HERE", 26, fill=hexc("#2fbf71"), sw=0.12, shadow=False)
    elif t < l2:
        icy_closeup(g, t, "scared", heat=0.3, arms_on_ice=True)
        card_mark(g, t, l1 + 0.2, 1, True, y=330) if False else None
    else:
        frozen_lake(g, t, hole=HOLE); snowfall(g, t, n=25)
        u = smooth(prog(t, l2, l2 + 1.6))
        belly_slide(g, t, 280 + 100 * u, 520 - 60 * u, 1.9)
        energy_bar(g, 270, 300, 330, 0.3 + 0.5 * smooth(prog(t, l2 + 0.8, l2 + 2.0)), t, label="BODY HEAT")

SCENES = [
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s0),
   dict(k="title", text="FELL THROUGH THE ICE?", y=215, size=48, color="#ffffff", at="s", until="l:1", nopop=True, sfx=False),
   dict(k="speech", text="DITCH YOUR COAT!!", x=330, y=780, w=330, h=80, size=32, color="#e63946", tail=(200, 850), at="w:ditch"),
 ], sfx=[("splash", "s"), ("crack", "s"), ("wind", "s", 3.0), ("boom", "w:ditch")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s1),
   dict(k="title", text="WHAT DO YOU DO?", y=240, size=54, color="#ffffff", at="s"),
   dict(k="cd321", y=740, size=140, at="l:1", until="e"),
 ]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s2),
   dict(k="stamp", text="BIG MISTAKE", y=250, size=56, color="#e63946", at="w:big", until="l:1"),
   dict(k="stamp", text="CRACK!", y=250, size=70, color="#e63946", at="w:breaks"),
 ], sfx=[("buzz", "w:big"), ("crack", "w:breaks"), ("splash", "w:breaks")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s3),
   dict(k="stamp", text="KEEP IT ON", y=250, size=58, color="#2fbf71", at="w:keep", until="l:1"),
   dict(k="pill", text="TRAPPED AIR = FLOATS YOU", y=230, size=28, color="#2fbf71", at="w:traps"),
 ], sfx=[("buzz", "w:keep"), ("ding", "w:traps")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s4),
   dict(k="stamp", text="GASP!", y=230, size=66, color="#e63946", at="w:gasp", until="l:1"),
   dict(k="custom", fn=lambda g, t, a: stopwatch(g, 430, 250, 60, "1 MIN", prog(t, A(4, "l:1"), BOUNDS[4][1]), hexc("#3a86ff")) if t >= A(4, "l:1") else None),
   dict(k="pill", text="SLOW YOUR BREATHING", y=230, size=26, color="#3a86ff", x=200, at="w:slow"),
 ], sfx=[("gulp", "w:gasp"), ("ticking", "l:1", 2.0)]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s5),
   dict(k="custom", fn=lambda g, t, a: stopwatch(g, 270, 250, 70, "10 MIN", prog(t, A(5, "w:ten"), BOUNDS[5][1]), hexc("#e63946")) if t >= A(5, "w:ten") else None),
 ], sfx=[("heartbeat", "s", 3.0), ("ticking", "w:ten", 2.0)]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s6),
   dict(k="flash", color="#2fbf71", at="s"),
   dict(k="title", text="TURN AROUND!", y=250, size=58, color="#2fbf71", at="s", until="l:1"),
   dict(k="pill", text="ARMS UP + KICK", y=230, size=34, color="#2fbf71", at="l:1", until="l:2"),
   dict(k="pill", text="SLIDE + ROLL AWAY", y=230, size=34, color="#2fbf71", at="l:2"),
   dict(k="stamp", text="SAFE!", y=420, size=80, color="#2fbf71", at="w:safe"),
 ], sfx=[("ding", "s"), ("splash", "l:1"), ("whoosh", "l:2"), ("ding", "w:safe")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: icy_closeup(g, t, "tired", arms_on_ice=True, wave=t > A(7, "w:yell") - 0.3)),
   dict(k="pill", text="ARMS ON ICE + YELL", y=230, size=32, color="#7a4cff", at="w:arms"),
 ], sfx=[("relief", "w:yell")]),
 dict(bg=SKY, fx=["confetti"], items=[
   dict(k="custom", fn=lambda g, t, a: (lake_dim(g, t, 90), option_cards(g, t, 0.0, OPTS, y=500))),
   dict(k="title", text="WHAT DID YOU PICK?", y=250, size=52, color="#ffffff", at="s"),
   dict(k="custom", fn=lambda g, t, a: comment(g, 270, 720, "COAT OFF!!", t, A(8, "w:comment"), w=420)),
 ], sfx=[("boom", "s"), ("ding", "w:comment")]),
]
