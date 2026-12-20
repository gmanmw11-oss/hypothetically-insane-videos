exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 52; MUSIC_BPM = 124

OPTS = [("🌳", "UNDER TREE", hexc("#e63946")), ("🛌", "LIE FLAT", hexc("#7a4cff")), ("🚗", "RUN TO CAR", hexc("#2fbf71"))]
def DIM(g, t): stormy_field(g, t); tree(g, 400, 640, 1.2); dim(g)
def close(g, t):
    stormy_field(g, t); face_big(g, 270, 520, 1.1, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
    bolt(g, 120, 0, 400, t, 1.0); bolt(g, 430, 0, 380, t, 2.6)
def friend(g, t):
    stormy_field(g, t); tree(g, 380, 700, 1.4); kid(g, 120, 930, 1.9, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1)
def w1(g, t):
    stormy_field(g, t); tree(g, 270, 760, 1.5); kid(g, 420, 900, 1.5, hexc("#3a86ff"), t, mood="scared")
    hit = A(2, "w:hits"); jmp = A(2, "w:jump")
    for t0 in (hit, hit + 0.5, jmp - 0.2):
        bolt(g, 270, 0, 400, t, t0, 0.45)
    if t > hit: g.circle(270, 400, 40 + 10 * math.sin(t * 20), fill=hexc("#ffd23f")[:3] + (150,))
    if t > jmp - 0.2:
        pts = [(300, 470), (350, 560), (330, 620), (400, 700)]
        if int(t * 12) % 2 == 0: g.line(pts, (255, 255, 255, 255), 12); g.line(pts, hexc("#ffd23f"), 6)
def w2(g, t):
    stormy_field(g, t); belly_slide(g, t, 270, 760, 1.6, coat=hexc("#3a86ff")); bolt(g, 470, 0, 600, t, A(3, "w:spreads") - 0.1, 0.4)
    for k in range(3):
        r = ((t * 1.2 + k / 3) % 1.0); g.ellipse(270, 790, 60 + 220 * r, 20 + 60 * r, outline=hexc("#ffd23f")[:3] + (int(230 * (1 - r)),), w=5)
def s4(g, t, a):
    if t < A(4, "w:building"): 
        if t < A(4, "w:car") + 0.6: right_cards(g, t, DIM, OPTS, 2, A(4, "w:car"))
        else:
            stormy_field(g, t, 0.6); car_side(g, 270, 760, 1.5, t, face=True); kid(g, 470, 900, 1.2, hexc("#3a86ff"), t, mood="happy")
    elif t < A(4, "l:1"):
        stormy_field(g, t, 0.6); draw_emoji(g, "🏢", 150, 600, 220); car_side(g, 380, 780, 1.0, t, face=True)
    else:
        stormy_field(g, t, 0.6); car_side(g, 270, 720, 1.6, t, face=True)
        mt = A(4, "w:metal")
        bolt(g, 270, 0, 560, t, mt - 0.2, 0.5)
        if t > mt:
            u = (t * 2) % 1.0
            g.ellipse(270, 690, 240 + 20 * u, 110 + 10 * u, outline=hexc("#ffd23f")[:3] + (int(255 * (1 - u)),), w=8)
        if t > A(4, "w:tires"):
            for tx in (270 - 110 * 1.6 * 0.9, 270 + 110 * 1.6 * 0.9): pass
            X(g, 270, 840, 45, t, A(4, "w:tires"))
            g.text(270, 905, "NOT THE TIRES", 34, fill=hexc("#e63946"), sw=0.12)
def s5(g, t, a):
    l1, sf = A(5, "l:1"), A(5, "w:safe")
    if t < l1:
        stormy_field(g, t)
        for k, t0 in enumerate((A(5, "s"), A(5, "w:struck") - 0.2, A(5, "w:ten"))): bolt(g, 120 + k * 150, 0, 520, t, t0, 0.4)
        u = smooth(sp(t, 5, "w:lightning", "w:away"))
        g.circle(270, 700, 40 + 200 * u, outline=hexc("#ffd23f"), w=8); draw_emoji(g, "⛈️", 270, 700, 110)
        if t > A(5, "w:ten"): g.text(270, 950 - 40, "10 MILES", 46, fill=hexc("#ffd23f"), sw=0.12)
    else:
        car_inside_dry(g, t, sf)
def car_inside_dry(g, t, sf):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#2b2d42"))
    g.rrect(10, 120, 530, 700, 40, fill=hexc("#3d4a5c"), outline=OUTL, w=6)
    rnd = random.Random(4)
    for k in range(50):
        x = (rnd.uniform(10, 530)); y = (rnd.uniform(0, 600) + t * 500) % 580 + 120
        g.line([(x, y), (x - 4, y + 18)], (200, 220, 255, 170), 3)
    face_big(g, 270, 470, 1.0, t, mood="happy" if t > sf else "calm", water=False, shirt=hexc("#3a86ff"))
    g.rrect(-20, 690, 560, 980, 0, fill=hexc("#343a40"), outline=OUTL, w=4)
    g.ellipse(270, 760, 150, 150, outline=OUTL, w=26); g.ellipse(270, 760, 150, 150, outline=hexc("#495057"), w=18)
    stopwatch(g, 440, 210, 60, "30 MIN", sp(t, 5, "l:1", "w:thunder#2"), hexc("#2fbf71"))
SCENES = [
 hook_scene(close, friend, "LIGHTNING STORM?", "HIDE UNDER THE TREE!!", bx=300, by=560, bw=360, tail=(170, 650), sfx=[("thunder", "s", 2.0)]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="SIDE FLASH", sfx=[("thunder", "w:hits", 1.5), ("zap", "w:jump")]),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="ALSO BAD", pill="GROUND CURRENT", sfx=[("zap", "w:ground"), ("thunder", "w:spreads", 1.2)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:car"), dict(k="title", text="GET IN THE CAR!", y=250, size=58, color="#2fbf71", at="w:car", until="w:building"), dict(k="pill", text="BUILDING = EVEN BETTER", y=230, size=30, color="#2fbf71", at="w:building", until="l:1"), dict(k="pill", text="THE METAL SHELL PROTECTS YOU", y=230, size=28, color="#2fbf71", at="w:metal")], sfx=[("ding", "w:car"), ("buzz", "w:tires"), ("thunder", "w:metal", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="HEAR THUNDER = TOO CLOSE", y=230, size=30, color="#ffd23f", at="s", until="l:1"), dict(k="stamp", text="SAFE!", y=600, size=84, color="#2fbf71", at="w:safe")], sfx=[("thunder", "s", 1.5), ("thunder", "w:ten", 1.5), ("ticking", "l:1", 2.0), ("ding", "w:safe"), ("relief", "w:safe")]),
 end_scene(6, DIM, OPTS, "UNDER THE TREE!!"),
]
