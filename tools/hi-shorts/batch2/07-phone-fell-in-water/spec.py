exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 57; MUSIC_BPM = 124

OPTS = [("🍚", "RICE", hexc("#e63946")), ("💨", "HAIR DRYER", hexc("#7a4cff")), ("📴", "OFF + AIR DRY", hexc("#2fbf71"))]
def DIM(g, t): room(g, t, wall="#d8f3dc", floor="#b08968"); phone(g, 270, 800, 0.8, t, wet=True); dim(g)
def close(g, t):
    room(g, t, wall="#d8f3dc", floor="#b08968")
    face_big(g, 270, 500, 1.0, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
    g.rrect(-20, 720, 560, 980, 0, fill=hexc("#2a6f97")[:3] + (235,))
    sink = smooth(prog(t, 0.0, 1.8)); phone(g, 400, 700 + 150 * sink, 0.75, t, on=True, wet=True)
    g.rrect(-20, 760, 560, 980, 0, fill=hexc("#2a6f97")[:3] + (150,))
    for xx in range(-20, 580, 40): g.circle(xx + (t * 30) % 40, 724 + math.sin(xx * 0.05 + t * 3) * 5, 10, fill=(255, 255, 255, 170))
    for k in range(8):
        u = (t * 0.7 + k / 8) % 1.0; g.circle(400 + 50 * math.sin(k * 2.1), 960 - 220 * u, 6 + 5 * (k % 3), outline=(255, 255, 255, 200), w=3)
def friend(g, t):
    room(g, t, wall="#d8f3dc", floor="#b08968"); kid(g, 150, 920, 1.8, hexc("#3a86ff"), t, mood="scared"); phone(g, 220, 760, 0.35, t, wet=True)
    kid(g, 390, 920, 1.8, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1); rice_bowl(g, 450, 760, 0.45)
def w1(g, t):
    room(g, t, wall="#d8f3dc", floor="#b08968")
    sink = smooth(sp(t, 2, "l:1", "l:1+1.0"))
    phone(g, 250, 360 + 160 * sink + 6 * math.sin(t * 9), 1.3, t, on=False, wet=True, rot=0); rice_bowl(g, 270, 870, 1.2)
    face_big(g, 460, 330, 0.42, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
    for k in range(8):
        u = (t * 0.9 + k / 8) % 1.0; g.ellipse(230 + k * 10, 860 - 140 * u, 6, 3, fill=WHITE, outline=OUTL, w=1.5)
    if t > A(3 - 1, "w:tiny"):
        g.circle(270, 520 + 1.4 * 125, 70, outline=hexc("#e63946"), w=8)
        for k in range(6): g.ellipse(250 + k * 8, 520 + 1.4 * 130 - (k % 2) * 8, 6, 3, fill=WHITE, outline=OUTL, w=1.5)
def w2(g, t):
    room(g, t, wall="#d8f3dc", floor="#b08968"); phone(g, 330 + 5 * math.sin(t * 30), 560, 1.3, t, on=False, wet=False)
    draw_emoji(g, "💨", 120 + 10 * math.sin(t * 20), 560, 120)
    face_big(g, 120, 860, 0.42, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
    for k in range(4):
        u = (t * 1.5 + k / 4) % 1.0; g.line([(170 + 120 * u, 520 + k * 25), (200 + 120 * u, 520 + k * 25)], hexc("#ff7a3b")[:3] + (int(240 * (1 - u)),), 7)
    if t > A(3, "w:battery"):
        g.rrect(285, 520, 375, 690, 12, fill=hexc("#e63946"), outline=OUTL, w=4); g.rrect(310, 505, 350, 522, 4, fill=OUTL)
        for k in range(3):
            u = (t * 1.5 + k / 3) % 1.0; g.line([(300 + k * 30, 500 - 50 * u), (310 + k * 30, 470 - 50 * u)], hexc("#ff7a3b")[:3] + (int(240 * (1 - u)),), 7)
        g.text(330, 730, "TOO HOT", 34, fill=hexc("#e63946"), sw=0.12)
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < l1: right_cards(g, t, DIM, OPTS, 2, A(4, "w:off"))
    else:
        room(g, t, wall="#d8f3dc", floor="#b08968")
        if t < A(4, "w:air"):
            tap = abs(math.sin(t * 8)) * 25; phone(g, 270, 470 - tap, 1.2, t, on=False, wet=True)
            arrow(g, 270, 680, 270, 760, hexc("#2fbf71"), 10); draw_emoji(g, "✋", 270, 820, 110)
            g.text(420, 640, "PORT DOWN", 34, fill=hexc("#2fbf71"), sw=0.12)
        else:
            phone(g, 300, 560, 1.2, t, on=False, wet=sp(t, 4, "w:air", "e") < 0.5)
            face_big(g, 420, 860, 0.45, t, mood="calm", water=False, shirt=hexc("#3a86ff"))
            flow_arrows(g, t, 20, 500, 140, 520, n=3); flow_arrows(g, t, 20, 620, 140, 600, n=3)
def s5(g, t, a):
    l1, sf = A(5, "l:1"), A(5, "w:best")
    room(g, t, wall="#d8f3dc", floor="#b08968")
    if t < l1:
        phone(g, 270, 540, 1.2, t, on=False); draw_emoji(g, "🔌", 430, 780, 90); X(g, 430, 780, 55, t, A(5, "w:charge"))
        face_big(g, 130, 860, 0.45, t, mood="tired", water=False, shirt=hexc("#3a86ff"))
    else:
        phone(g, 200, 500, 1.0, t, on=t > A(5, "w:try")); stopwatch(g, 430, 440, 60, "1 DAY", sp(t, 5, "l:1", "w:try"), hexc("#2fbf71"))
        face_big(g, 300, 800, 0.7, t, mood="happy" if t > A(5, "w:try") else "calm", water=False, shirt=hexc("#3a86ff"))
SCENES = [
 hook_scene(close, friend, "DROPPED IT IN WATER?", "PUT IT IN RICE!!", bx=300, by=560, bw=320, tail=(410, 650), sfx=[("splash", "s+0.4")]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="RICE GETS INSIDE", pill_at="w:tiny"),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="ALSO BAD", pill="HEAT DAMAGE", sfx=[("wind", "l:1", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:off"), dict(k="title", text="TURN IT OFF!", y=250, size=58, color="#2fbf71", at="w:off", until="l:1"), dict(k="pill", text="TAP, PORT FACING DOWN", y=230, size=30, color="#2fbf71", at="l:1", until="w:air"), dict(k="pill", text="AIR DRY + BREEZE", y=230, size=32, color="#2fbf71", at="w:air")], sfx=[("ding", "w:off"), ("wind", "w:air", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="NO CHARGING TILL DRY", y=230, size=30, color="#e63946", at="w:charge", until="l:1"), dict(k="stamp", text="BEST CHANCE!", y=230, size=64, color="#2fbf71", at="w:best")], sfx=[("ding", "w:try"), ("ding", "w:best"), ("relief", "w:best")]),
 end_scene(6, DIM, OPTS, "RICE!!"),
]
