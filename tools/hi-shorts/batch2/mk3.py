import os
HEAD = 'exec(open("/home/user/hi-engine2/toon.py").read())\nexec(open("/home/user/hi-engine2/quizfmt.py").read())\nTWIST_SCENE = 4; MUSIC_ROOT = %d; MUSIC_BPM = 124\n'
SV = 'RATE = "+12%"\nSAME = dict(rate="+12%", pitch="+12Hz")\nVOICE = [\n%s\n]\nVOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]\n'
def mk(name, voice, spec, root=57):
    os.makedirs(name, exist_ok=True)
    open(f"{name}/script.py", "w").write(SV.replace("%s", voice))
    open(f"{name}/spec.py", "w").write(HEAD.replace("%d", str(root)) + spec)

# ---------- 1 CAR INTO A LAKE ----------

# ---------- 8 PENNY ----------
mk("08-million-or-a-penny", '''
 [("A million dollars right now, or one penny, doubled every day for thirty days?", .05), ("Your friend yells: take the million!", .3)],
 [("The million, the penny, or is it about the same?", .05), ("Pick one. Now!", .05)],
 [("Took the million? Big mistake.", .05), ("Yes, on day ten the penny is only five dollars and twelve cents. But keep watching.", .08)],
 [("About the same? Not even close.", .05), ("Day twenty: over five thousand dollars. And it keeps doubling.", .08)],
 [("The right answer? The penny!", .05), ("On day twenty eight, it passes one point three million.", .08)],
 [("And on day thirty? Over five point three million dollars.", .05), ("The penny wins by more than four million. Rich!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one who takes the wrong deal.", .3)],''', '''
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
    stage(g, t); face_big(g, 270, 600, 1.05, t, mood="scared", water=False, shirt=hexc("#7a4cff"))
    draw_emoji(g, "💰", 110, 340, 120); draw_emoji(g, "🪙", 430, 340, 100)
    g.text(270, 340, "OR", 44, fill=WHITE, sw=0.12)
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
def s4(g, t, a):
    if t < A(4, "l:1"): right_cards(g, t, DIM, OPTS, 1, A(4, "w:penny"))
    else:
        stage(g, t); d = daycount(4, "l:1", 20, "w:passes", 28)(t); board(g, t, d); money_pile(g, 270, 880, 10 + d, t)
        if d >= 28: g.text(270, 620, "> $1,000,000", 40, fill=hexc("#ffd23f"), sw=0.12)
def s5(g, t, a):
    stage(g, t); d = daycount(5, "s", 28, "w:thirty", 30)(t); board(g, t, d, y=380); money_pile(g, 270, 900, 40, t)
    if t > A(5, "l:1"):
        g.rrect(60, 540, 480, 640, 18, fill=hexc("#e63946"), outline=OUTL, w=3); g.text(270, 590, "MILLION: $1,000,000", 30, fill=WHITE, sw=0.1, shadow=False)
SCENES = [
 hook_scene(close, friend, "$1 MILLION OR 1 PENNY?", "TAKE THE MILLION!!", bx=290, by=540, bw=360, tail=(380, 630), sfx=[("cash", "s")]),
 cards_scene(1, DIM, OPTS, title="WHICH DO YOU TAKE?"),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="DAY 10: $5.12", pill_at="w:ten", sfx=[("count", "l:1", "w:ten")]),
 wrong_scene(3, DIM, OPTS, 2, w2, stamp="NOT EVEN CLOSE", pill="DAY 20: $5,242.88", pill_at="w:twenty", sfx=[("count", "l:1", "w:twenty")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:penny"), dict(k="title", text="TAKE THE PENNY!", y=250, size=58, color="#2fbf71", at="w:penny", until="l:1"), dict(k="pill", text="DAY 28: MILLIONAIRE", y=230, size=32, color="#2fbf71", at="w:passes")], sfx=[("ding", "w:penny"), ("count", "l:1", "w:passes"), ("cash", "w:passes")]),
 dict(bg=("#000000","#000000"), fx=["confetti"], items=[dict(k="custom", fn=s5), dict(k="pill", text="DAY 30: $5,368,709.12", y=230, size=30, color="#2fbf71", at="w:thirty"), dict(k="pill", text="PENNY WINS BY $4.3M+", y=700, size=32, color="#ffd23f", at="w:wins"), dict(k="stamp", text="RICH!", y=800, size=84, color="#2fbf71", at="w:rich")], sfx=[("count", "s", "w:thirty"), ("cash", "w:thirty"), ("ding", "w:rich"), ("relief", "w:rich")]),
 end_scene(6, DIM, OPTS, "THE MILLION!!"),
]
''', 60)

# ---------- 9 THREE DOORS ----------
mk("09-three-doors-game-show", '''
 [("Game show. Three doors. One car, two goats.", .05), ("You pick door one. The host, who knows where the car is, opens door three. A goat.", .05), ("Your friend yells: it's fifty fifty, just stay!", .3)],
 [("Stay, switch, or does it not matter?", .05), ("Pick one. Now!", .05)],
 [("Staying? Big mistake.", .05), ("Your first pick only had a one in three chance. That doesn't change.", .08)],
 [("And it's not fifty fifty.", .05), ("The host always opens a goat door, so the other two in three chances move to door two.", .08)],
 [("The right answer? Switch!", .05), ("Switching wins two out of three times.", .08)],
 [("Still not sure? Imagine a hundred doors. You pick one, and the host opens ninety eight goats.", .05), ("Would you stay? Switch! Car!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one driving home a goat.", .3)],''', '''
OPTS = [("✋", "STAY", hexc("#e63946")), ("🔄", "SWITCH", hexc("#2fbf71")), ("🤷", "DOESN'T MATTER", hexc("#7a4cff"))]
def DIM(g, t): stage(g, t); doors3(g, t, open_set=(2,), contents=("🐐", "🚗", "🐐"), pick=0); dim(g)
def s0(g, t, a):
    stage(g, t)
    if t < A(0, "l:2"):
        op = (2,) if t > A(0, "w:opens") + 0.4 else ()
        doors3(g, t, open_set=op, contents=("🐐", "🚗", "🐐"), pick=0 if t > A(0, "w:pick") else None, t_pick=A(0, "w:pick"))
        if t < A(0, "w:pick"):
            for k, em in enumerate(["🚗", "🐐", "🐐"]):
                if t > A(0, "w:car") + k * 0.3 * 0 and t > A(0, ["w:car", "w:goats", "w:goats"][k]): draw_emoji(g, em, 100 + k * 170, 830, 70)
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
    for k in range(100):
        r, c = divmod(k, 10); x = 63 + c * 46; y = 330 + r * 46
        mine = k == 0; other = k == 57
        opened = (not mine and not other) and (k / 100.0) < op
        g.rrect(x - 19, y - 19, x + 19, y + 19, 4, fill=(hexc("#2fbf71") if other and t > A(5, "w:switch") else hexc("#ffd23f") if mine else hexc("#e63946")), outline=OUTL, w=1.5)
        if opened: draw_emoji(g, "🐐", x, y, 26, shadow=False)
        if other and t > A(5, "w:car"): draw_emoji(g, "🚗", x, y, 34, shadow=False)
    if t > A(5, "w:pick"): g.text(63, 285, "YOU", 18, fill=hexc("#ffd23f"), sw=0.12)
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
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="100 DOORS", y=230, size=36, color="#ff7a3b", at="w:imagine", until="l:1"), dict(k="pill", text="STAY OR SWITCH?", y=230, size=36, color="#ff7a3b", at="l:1"), dict(k="stamp", text="CAR!", y=860, size=90, color="#2fbf71", at="w:car")], sfx=[("pop", "w:opens", 1.0), ("ding", "w:switch"), ("crowd", "w:car", 2.0), ("relief", "w:car")]),
 end_scene(6, DIM, OPTS, "IT'S 50/50, STAY!!"),
]
''', 57)

# ---------- 10 BIRTHDAY ----------
mk("10-birthday-paradox", '''
 [("There are twenty three kids in your class.", .05), ("Your friend says: no way two share a birthday. There are 365 days!", .3)],
 [("What are the odds two kids match? Under ten percent, about fifty percent, or ninety nine percent?", .05), ("Pick one. Now!", .05)],
 [("Under ten percent? Big mistake.", .05), ("It's not just about YOUR birthday. Any two kids can match.", .08)],
 [("Ninety nine percent? Too high, for now.", .05), ("You'd need about fifty seven kids for that.", .08)],
 [("The right answer? About fifty percent!", .05), ("Twenty three kids make two hundred fifty three pairs. That's a lot of chances to match.", .08)],
 [("With fifty kids? Ninety seven percent.", .05), ("With seventy, it's over ninety nine point nine percent. Match!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("and tell us your birthday below.", .3)],''', '''
OPTS = [("🎂", "UNDER 10%", hexc("#e63946")), ("🎉", "ABOUT 50%", hexc("#2fbf71")), ("🎈", "99%", hexc("#7a4cff"))]
def DIM(g, t): classroom(g, t, board_text="23 KIDS"); dim(g)
def close(g, t):
    classroom(g, t, board_text="23 KIDS"); face_big(g, 270, 600, 1.05, t, mood="scared", water=False, shirt=hexc("#2fbf71"))
    draw_emoji(g, "🎂", 110, 360, 100); draw_emoji(g, "🎂", 430, 360, 100); g.text(270, 360, "=?", 50, fill=WHITE, sw=0.12)
def friend(g, t):
    classroom(g, t, board_text="365 DAYS"); classroom_kids(g, t, mood="happy")
def pairs_web(g, t, n, frac, cx=270, cy=560, r=200):
    pts = [(cx + r * math.cos(2 * math.pi * k / n - 1.57), cy + r * math.sin(2 * math.pi * k / n - 1.57)) for k in range(n)]
    allp = [(a, b) for a in range(n) for b in range(a + 1, n)]
    m = int(len(allp) * clamp(frac))
    for (a_, b_) in allp[:m]: g.line([pts[a_], pts[b_]], (255, 210, 63, 120), 2)
    for k, p in enumerate(pts): g.circle(*p, 13, fill=hexc(["#e63946", "#3a86ff", "#2fbf71", "#ff7a3b", "#7a4cff"][k % 5]), outline=OUTL, w=2)
    return m
def w1(g, t):
    classroom(g, t, board_text="23 KIDS"); dim(g, 90)
    u = sp(t, 2, "w:any", "e"); pairs_web(g, t, 23, 0.04 if t < A(2, "w:any") else 0.04 + 0.96 * u)
    if t < A(2, "w:any"): g.text(270, 330, "YOU vs 22", 34, fill=WHITE, sw=0.12)
    else: g.text(270, 330, "EVERYONE vs EVERYONE", 30, fill=hexc("#ffd23f"), sw=0.12)
def w2(g, t):
    classroom(g, t, board_text="57 KIDS"); dim(g, 90)
    pairs_web(g, t, 57, sp(t, 3, "l:1", "e"), r=220)
    g.text(270, 860, "57 KIDS = 99%", 44, fill=hexc("#ffd23f"), sw=0.12)
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < l1: right_cards(g, t, DIM, OPTS, 1, A(4, "w:fifty"))
    else:
        classroom(g, t, board_text="23 KIDS"); dim(g, 90)
        m = pairs_web(g, t, 23, sp(t, 4, "l:1", "w:pairs+0.3"))
        g.text(270, 860, f"{m} PAIRS", 50, fill=hexc("#ffd23f"), sw=0.12)
def meter(g, t, v, y=420):
    g.rrect(70, y - 40, 470, y + 40, 20, fill=WHITE, outline=OUTL, w=4)
    if v > 0.01: g.rrect(76, y - 34, 76 + 388 * v, y + 34, 16, fill=hexc("#2fbf71"))
def s5(g, t, a):
    l1, mt = A(5, "l:1"), A(5, "w:match")
    classroom(g, t, board_text="50 KIDS" if t < l1 else "70 KIDS"); dim(g, 90)
    v = 0.507 + (0.970 - 0.507) * smooth(sp(t, 5, "s", "w:seven")) if t < l1 else 0.970 + 0.0292 * smooth(sp(t, 5, "l:1", "w:point"))
    meter(g, t, v); g.text(270, 520, ("%.1f%%" % (v * 100)) if t < l1 else ("%.1f%%" % (v * 100)), 60, fill=WHITE, sw=0.12)
    if t > mt:
        draw_emoji(g, "🎂", 180, 720, 110); draw_emoji(g, "🎂", 360, 720, 110); g.text(270, 720, "=", 60, fill=hexc("#2fbf71"), sw=0.12)
SCENES = [
 hook_scene(close, friend, "23 KIDS. SAME BIRTHDAY?", "NO WAY! 365 DAYS!!", bx=270, by=300, bw=360, tail=(330, 390)),
 cards_scene(1, DIM, OPTS, title="ODDS OF A MATCH?"),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="ANY 2 KIDS CAN MATCH", pill_at="w:any"),
 wrong_scene(3, DIM, OPTS, 2, w2, stamp="TOO HIGH", pill="NEEDS ~57 KIDS", sfx=[("count", "l:1", 2.0)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:fifty"), dict(k="title", text="ABOUT 50%!", y=250, size=64, color="#2fbf71", at="w:fifty", until="l:1"), dict(k="pill", text="50.7% TO BE EXACT", y=230, size=32, color="#2fbf71", at="l:1")], sfx=[("ding", "w:fifty"), ("count", "l:1", "w:pairs")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="50 KIDS", y=230, size=36, color="#ff7a3b", at="s", until="l:1"), dict(k="pill", text="70 KIDS", y=230, size=36, color="#ff7a3b", at="l:1"), dict(k="stamp", text="MATCH!", y=860, size=84, color="#2fbf71", at="w:match")], sfx=[("count", "s", "w:seven"), ("ding", "w:match"), ("relief", "w:match")]),
 end_scene(6, DIM, OPTS, "UNDER 10%!!"),
]
''', 55)
