exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 60; MUSIC_BPM = 124

OPTS = [("💰", "$1 MILLION", hexc("#e63946")), ("📈", "THE PENNY", hexc("#2fbf71")), ("🤷", "ABOUT SAME", hexc("#7a4cff"))]
def pen(d): return 0.01 * 2 ** (d - 1)
def money(v): return "${:,.2f}".format(v)
def DIM(g, t): stage(g, t); dim(g)
def board(g, t, day, y=420, big=False):
    g.rrect(60, y - 120, 480, y + 120, 22, fill=WHITE, outline=OUTL, w=4)
    g.text(270, y - 70, "DAY " + str(day), 40, fill=hexc("#7a4cff"), stroke=WHITE, sw=0, shadow=False)
    v = money(pen(day)); fs = min(64, 64 * 380 / max(1, g.text_w(v, 64)))
    g.text(270, y + 30, v, fs, fill=hexc("#2fbf71"), sw=0.1)
def close(g, t):
    stage(g, t); face_big(g, 270, 650, 1.0, t, mood="scared", water=False, shirt=hexc("#7a4cff"))
    tp = A(0, "w:penny")
    a1 = 1.0 + 0.25 * abs(math.sin(t * 6)) if t < tp else 0.85
    a2 = 1.0 + 0.25 * abs(math.sin(t * 6)) if t >= tp else 0.85
    draw_emoji(g, "💰", 110, 340, 120 * a1); draw_emoji(g, "🪙", 430, 340, 100 * a2)
    g.text(270, 340, "OR", 44, fill=WHITE, sw=0.12)
    if t < tp: g.text(110, 420, "$1,000,000", 26, fill=hexc("#2fbf71"), sw=0.12)
    else:
        g.text(430, 420, "1 CENT", 28, fill=hexc("#ffd23f"), sw=0.12)
        if t > A(0, "w:doubled"): g.text(430, 452, "x2 EVERY DAY", 20, fill=hexc("#ffd23f"), sw=0.12)
def friend(g, t):
    stage(g, t); money_pile(g, 400, 800, 18, t)
    kid(g, 150, 920, 1.8, hexc("#7a4cff"), t, mood="scared"); kid(g, 380, 920, 1.8, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1)
def daycount(i, a0, d0, a1, d1):
    def f(t): return int(round(d0 + (d1 - d0) * smooth(sp(t, i, a0, a1))))
    return f
def w1(g, t):
    stage(g, t); d = daycount(2, "l:1", 1, "w:ten", 10)(t); board(g, t, d)
    money_pile(g, 270, 860, 2 if d < 8 else 4, t)
def w2(g, t):
    stage(g, t); d = daycount(3, "l:1", 10, "w:twenty", 20)(t); board(g, t, d); money_pile(g, 270, 860, 6 + d // 3, t)
def reactor(g, t, mood, x=440, y=800, sc=0.5):
    face_big(g, x, y, sc, t, mood=mood, water=False, shirt=hexc("#7a4cff"))
def s4(g, t, a):
    if t < A(4, "l:1"):
        if t < A(4, "w:scary"): right_cards(g, t, DIM, OPTS, 1, A(4, "w:penny"))
        else: stage(g, t); board(g, t, 20); money_pile(g, 270, 880, 16, t); reactor(g, t, "scared")
    else:
        stage(g, t); d = daycount(4, "l:1", 20, "w:seven", 27)(t); board(g, t, d); money_pile(g, 270, 880, 10 + d, t)
        if t > A(4, "w:million"):
            g.rrect(60, 560, 480, 650, 18, fill=hexc("#e63946"), outline=OUTL, w=3); g.text(270, 605, "MILLION STILL AHEAD", 32, fill=WHITE, sw=0.1, shadow=False)
        reactor(g, t, "scared")
def s5(g, t, a):
    stage(g, t); l1 = A(5, "l:1")
    if t < l1: d = daycount(5, "s", 27, "w:eight", 28)(t)
    else: d = daycount(5, "l:1", 28, "w:thirty", 30)(t)
    sh = 6 * math.exp(-max(0, t - A(5, "w:doubles")) * 3) if t > A(5, "w:doubles") else 0
    board(g, t, d, y=380 + math.sin(t * 50) * sh); money_pile(g, 270, 900, 20 + (d - 27) * 8, t)
    if d >= 30 and t < A(5, "w:rich"):
        g.rrect(60, 540, 480, 640, 18, fill=hexc("#e63946"), outline=OUTL, w=3); g.text(270, 590, "MILLION: $1,000,000", 30, fill=WHITE, sw=0.1, shadow=False)
    reactor(g, t, "happy" if d >= 28 else "scared", y=820, sc=0.55)
SCENES = [
 hook_scene(close, friend, "$1 MILLION OR 1 PENNY?", "TAKE THE MILLION!!", bx=290, by=540, bw=360, tail=(380, 630), sfx=[("cash", "s")]),
 cards_scene(1, DIM, OPTS, title="WHICH DO YOU TAKE?"),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="DAY 10: $5.12", pill_at="w:ten", sfx=[("count", "l:1", "w:ten")]),
 wrong_scene(3, DIM, OPTS, 2, w2, stamp="NOT EVEN CLOSE", pill="DAY 20: $5,242.88", pill_at="w:twenty", sfx=[("count", "l:1", "w:twenty")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:penny"), dict(k="title", text="TAKE THE PENNY!", y=250, size=58, color="#2fbf71", at="w:penny", until="w:scary"), dict(k="pill", text="DAY 27: $671,088.64", y=230, size=32, color="#e63946", at="w:seven")], sfx=[("ding", "w:penny"), ("heartbeat", "w:scary", 1.5), ("count", "l:1", "w:seven"), ("buzz", "w:million")]),
 dict(bg=("#000000","#000000"), fx=["confetti"], items=[dict(k="custom", fn=s5), dict(k="pill", text="DAY 28: $1,342,177.28", y=230, size=30, color="#2fbf71", at="w:eight", until="l:1"), dict(k="pill", text="DAY 30: $5,368,709.12", y=230, size=30, color="#2fbf71", at="w:thirty"), dict(k="pill", text="PENNY WINS BY $4.3M+", y=690, size=32, color="#ffd23f", at="w:wins"), dict(k="stamp", text="RICH!", y=590, size=96, color="#2fbf71", at="w:rich")], sfx=[("riser", "s", "w:eight"), ("cash", "w:eight"), ("count", "l:1", "w:thirty"), ("cash", "w:thirty"), ("ding", "w:rich"), ("relief", "w:rich")]),
 end_scene(6, DIM, OPTS, "THE MILLION!!"),
]
