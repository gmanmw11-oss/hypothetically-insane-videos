exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 57; MUSIC_BPM = 124

OPTS = [("✋", "STAY", hexc("#e63946")), ("🔄", "SWITCH", hexc("#2fbf71")), ("🤷", "DOESN'T MATTER", hexc("#7a4cff"))]
def DIM(g, t): stage(g, t); doors3(g, t, open_set=(2,), contents=("🐐", "🚗", "🐐"), pick=0); dim(g)
def s0(g, t, a):
    stage(g, t)
    if t < A(0, "l:2"):
        op = (2,) if t > A(0, "w:opens") + 0.4 else ()
        doors3(g, t, open_set=op, contents=("🐐", "🚗", "🐐"), pick=0 if t > A(0, "w:pick") else None, t_pick=A(0, "w:pick"), y=510)
        face_big(g, 270, 870, 0.55, t, mood="scared", water=False, shirt=hexc("#7a4cff"))
        if t < A(0, "w:pick"):
            for k, em in enumerate(["🚗", "🐐", "🐐"]):
                if t > A(0, "w:car") + k * 0.3 * 0 and t > A(0, ["w:car", "w:goats", "w:goats"][k]): draw_emoji(g, em, 100 + k * 170, 510, 90)
    else:
        doors3(g, t, open_set=(2,), contents=("🐐", "🚗", "🐐"), pick=0, y=430)
        kid(g, 380, 930, 1.6, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1)
def p13(g, x, y, txt, col):
    g.rrect(x - 70, y - 34, x + 70, y + 34, 14, fill=col, outline=OUTL, w=3); g.text(x, y, txt, 34, fill=WHITE, sw=0.1, shadow=False)
def w1(g, t):
    stage(g, t); doors3(g, t, contents=("🐐", "🚗", "🐐"), pick=0, y=520)
    if t > A(2, "w:one"): p13(g, 100, 810, "1/3", hexc("#e63946"))
def w2(g, t):
    stage(g, t); doors3(g, t, open_set=(2,), contents=("🐐", "🚗", "🐐"), pick=0, y=520)
    p13(g, 100, 810, "1/3", hexc("#e63946"))
    if t > A(3, "w:move"):
        u = smooth(sp(t, 3, "w:move", "w:move+0.8")); p13(g, 440 - 170 * u, 810, "2/3", hexc("#2fbf71"))
    elif t > A(3, "w:other"): p13(g, 355, 810, "2/3", hexc("#2fbf71"))
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < l1: right_cards(g, t, DIM, OPTS, 1, A(4, "w:switch"))
    else:
        stage(g, t); op = (1, 2) if t > A(4, "w:wins") else (2,)
        doors3(g, t, open_set=op, contents=("🐐", "🚗", "🐐"), pick=1, y=480, t_pick=l1)
        for k in range(3):
            x = 120 + k * 150; won = k < 2
            if t > A(4, "w:wins") + k * 0.3:
                draw_emoji(g, "🚗" if won else "🐐", x, 830, 80)
                g.text(x, 900, "WIN" if won else "LOSE", 26, fill=hexc("#2fbf71") if won else hexc("#e63946"), sw=0.12)
def s5(g, t, a):
    stage(g, t); l1 = A(5, "l:1")
    op = smooth(sp(t, 5, "w:opens", "w:goats"))
    big = smooth(sp(t, 5, "w:goats", "w:goats+0.7"))
    for k in range(100):
        r, c = divmod(k, 10); x = 63 + c * 46; y = 330 + r * 46
        mine = k == 0; other = k == 57
        if mine or other:
            if big > 0.99: continue
        opened = (not mine and not other) and (k / 100.0) < op
        al = int(255 * (1 - 0.8 * big)) if opened or not (mine or other) else 255
        col = hexc("#ffd23f") if mine else hexc("#2fbf71") if other else hexc("#e63946")
        g.rrect(x - 19, y - 19, x + 19, y + 19, 4, fill=col[:3] + (al if not (mine or other) else 255,), outline=OUTL[:3] + (al,), w=1.5)
        if opened and big < 0.5: draw_emoji(g, "🐐", x, y, 26, shadow=False)
    if big > 0:
        for (x0, x1, lab, col) in ((63, 160, "YOU", "#ffd23f"), (63 + 7 * 46, 390, "LAST ONE", "#2fbf71")):
            cx = x0 + (x1 - x0) * big; cy = 330 + (0 if lab == "YOU" else 5 * 46) + (600 - (330 + (0 if lab == "YOU" else 5 * 46))) * big
            w = 19 + 81 * big; h = 19 + 161 * big
            g.rrect(cx - w, cy - h, cx + w, cy + h, 8, fill=hexc(col), outline=OUTL, w=4)
            g.circle(cx + w * 0.7, cy + 10, 8 * big + 2, fill=YEL, outline=OUTL, w=2)
            if big > 0.9: g.text(cx, cy + h + 32, lab, 34, fill=hexc(col), sw=0.12)
        if t > A(5, "w:switch"): arrow(g, 215, 880, 335, 880, hexc("#2fbf71"), 12)
        if t > A(5, "w:car"):
            sc = pop(t, A(5, "w:car")); draw_emoji(g, "🚗", 390, 600, 170 * sc)
SCENES = [
 dict(bg=("#000000","#000000"), fx=[], items=[
   dict(k="custom", fn=s0),
   dict(k="title", text="3 DOORS. 1 CAR.", y=215, size=52, color="#ffffff", at="s", until="l:2", nopop=True, sfx=False),
   dict(k="speech", text="IT'S 50/50, JUST STAY!!", x=270, y=760, w=400, h=80, size=30, color="#e63946", tail=(380, 850), at="l:2+0.15"),
 ], sfx=[("crowd", "s", 1.5), ("creak", "w:opens"), ("boing", "w:goat"), ("boom", "l:2+0.15")]),
 cards_scene(1, DIM, OPTS, title="SWITCH TO DOOR 2?"),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="ONLY 1 IN 3", pill_at="w:one"),
 wrong_scene(3, DIM, OPTS, 2, w2, stamp="NOT 50/50", pill="HOST ALWAYS SHOWS A GOAT", pill_at="w:always", sfx=[("whoosh", "w:move")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:switch"), dict(k="title", text="SWITCH!", y=250, size=70, color="#2fbf71", at="w:switch", until="l:1"), dict(k="pill", text="WINS 2 OUT OF 3", y=230, size=36, color="#2fbf71", at="w:wins")], sfx=[("ding", "w:switch"), ("crowd", "w:wins", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="100 DOORS", y=230, size=36, color="#ff7a3b", at="w:imagine", until="l:1"), dict(k="pill", text="STAY OR SWITCH?", y=230, size=36, color="#ff7a3b", at="l:1", until="w:car"), dict(k="stamp", text="CAR!", y=320, size=96, color="#2fbf71", at="w:car")], sfx=[("pop", "w:opens", 1.0), ("ding", "w:switch"), ("crowd", "w:car", 2.0), ("relief", "w:car")]),
 end_scene(6, DIM, OPTS, "IT'S 50/50, STAY!!"),
]
