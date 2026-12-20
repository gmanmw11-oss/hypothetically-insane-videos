# Flat cartoon toolkit for survival-guide style videos (exec'd from spec.py).
WALL = hexc("#f6d7a7"); WALL2 = hexc("#e9c48c"); FLOOR = hexc("#c98b52"); FLOOR2 = hexc("#b57a44")
BOARD = hexc("#2f6b4f"); WOOD = hexc("#a0612f"); WOOD2 = hexc("#7d4823")
SKIN = [hexc("#f2c38b"), hexc("#c68642"), hexc("#8d5524"), hexc("#e0ac69")]
HAIR = [hexc("#3b2416"), hexc("#111111"), hexc("#7a4a1f"), hexc("#d9a441")]

def shk(t, amt, t0=0.0, t1=1e9):
    if not (t0 <= t < t1) or amt <= 0: return 0.0, 0.0
    return math.sin(t * 47) * 7 * amt, math.cos(t * 39) * 4 * amt

def kid(g, x, y, s, shirt, t, mood="scared", run=0.0, facing=1, skin=0, hair=0):
    """Big-head cartoon kid standing on (x, y)."""
    shadow(g, x, y + 2, 30 * s)
    ph = t * 14
    for side in (-1, 1):
        sw = math.sin(ph + (0 if side < 0 else math.pi)) * 18 * s * run
        g.line([(x + side * 8 * s, y - 50 * s), (x + side * 8 * s + sw * 0.5, y - 25 * s), (x + side * 9 * s + sw, y - 4 * s)], hexc("#2b3a67"), 10 * s)
        g.ellipse(x + side * 9 * s + sw + facing * 4 * s, y - 3 * s, 10 * s, 6 * s, fill=hexc("#e8454c"), outline=OUTL, w=1.6 * s)
    g.rrect(x - 22 * s, y - 104 * s, x + 22 * s, y - 44 * s, 14 * s, fill=shirt, outline=OUTL, w=2.6 * s)
    g.rrect(x - 5 * s, y - 104 * s, x + 5 * s, y - 44 * s, 3 * s, fill=hexc("#ffd23f"))
    sk = SKIN[skin % 4]
    for side in (-1, 1):
        sw = math.sin(ph + (math.pi if side < 0 else 0)) * 16 * s * run
        if mood == "scared" and run == 0:
            g.line([(x + side * 19 * s, y - 96 * s), (x + side * 38 * s, y - 118 * s), (x + side * 32 * s, y - 140 * s)], shirt, 9 * s)
            g.circle(x + side * 32 * s, y - 142 * s, 7 * s, fill=sk, outline=OUTL, w=1.6 * s)
        else:
            g.line([(x + side * 19 * s, y - 96 * s), (x + side * 28 * s + sw, y - 72 * s), (x + side * 26 * s + sw * 1.2, y - 52 * s)], shirt, 9 * s)
            g.circle(x + side * 26 * s + sw * 1.2, y - 50 * s, 7 * s, fill=sk, outline=OUTL, w=1.6 * s)
    hx, hy = x + facing * 2 * s, y - 136 * s
    g.circle(hx, hy, 34 * s, fill=sk, outline=OUTL, w=2.6 * s)
    hc = HAIR[hair % 4]
    g.ellipse(hx, hy - 22 * s, 33 * s, 15 * s, fill=hc)
    g.ellipse(hx - 22 * s, hy - 12 * s, 10 * s, 12 * s, fill=hc)
    for side in (-1, 1):
        g.ellipse(hx + side * 13 * s, hy + 1 * s, 10 * s, 12 * s, fill=WHITE, outline=OUTL, w=1.8 * s)
        g.circle(hx + side * 13 * s + facing * 2 * s, hy + 3 * s, 4.5 * s, fill=OUTL)
    if mood == "scared":
        g.ellipse(hx, hy + 20 * s, 7 * s, 8 * s, fill=hexc("#5a1e1e"), outline=OUTL, w=1.6 * s)
        for side in (-1, 1):
            g.line([(hx + side * 6 * s, hy - 15 * s), (hx + side * 20 * s, hy - 19 * s)], OUTL, 2.6 * s)
    elif mood == "happy":
        g.d.arc([*g.P(hx - 12 * s, hy + 6 * s), *g.P(hx + 12 * s, hy + 24 * s)], 20, 160, fill=OUTL, width=int(g.L(3 * s)))
    else:
        g.line([(hx - 8 * s, hy + 18 * s), (hx + 8 * s, hy + 18 * s)], OUTL, 3 * s)

def desk(g, x, y, s=1.0):
    """School desk whose legs stand on y."""
    for side in (-1, 1):
        g.rrect(x + side * 44 * s - 5 * s, y - 62 * s, x + side * 44 * s + 5 * s, y, 2, fill=hexc("#6c757d"), outline=OUTL, w=1.6 * s)
    g.rrect(x - 58 * s, y - 72 * s, x + 58 * s, y - 56 * s, 4 * s, fill=WOOD, outline=OUTL, w=2.2 * s)
    g.rrect(x - 58 * s, y - 60 * s, x + 58 * s, y - 56 * s, 2, fill=WOOD2)

def kid_cover(g, x, y, s, shirt, t, skin=0, hair=0, hold=True):
    """Kid crouched under a desk, hands over head."""
    k = 1.0 + (0.03 * math.sin(t * 30) if hold else 0)
    g.rrect(x - 26 * s, y - 40 * s, x + 26 * s, y - 2 * s, 16 * s, fill=shirt, outline=OUTL, w=2.4 * s)
    sk = SKIN[skin % 4]
    hx, hy = x - 14 * s, y - 34 * s * k
    g.circle(hx, hy, 22 * s, fill=sk, outline=OUTL, w=2.2 * s)
    g.ellipse(hx, hy - 12 * s, 22 * s, 11 * s, fill=HAIR[hair % 4])
    g.line([(x - 4 * s, y - 30 * s), (hx + 6 * s, hy - 20 * s), (hx - 16 * s, hy - 20 * s)], shirt, 8 * s)
    g.circle(hx - 16 * s, hy - 20 * s, 6 * s, fill=sk, outline=OUTL, w=1.4 * s)
    desk(g, x, y, s)

def classroom(g, t, shake=0.0, lamp=True, board_text="ABC 123"):
    ox, oy = shk(t, shake)
    g.rrect(-20, 150, 560, 640, 0, fill=WALL)
    for i in range(0, 600, 60): g.rrect(-20 + i, 150, 10 + i, 640, 0, fill=WALL2[:3] + (60,))
    g.rrect(-20, 610, 560, 640, 0, fill=hexc("#d98b4a"))
    g.rrect(-20, 640, 560, 980, 0, fill=FLOOR)
    for i in range(0, 600, 90): g.line([(i - 40, 640), (i - 120, 980)], FLOOR2, 3)
    g.rrect(110 + ox, 230 + oy, 430 + ox, 360 + oy, 8, fill=WOOD, outline=OUTL, w=3)
    g.rrect(122 + ox, 242 + oy, 418 + ox, 348 + oy, 4, fill=BOARD)
    g.text(270 + ox, 295 + oy, board_text, 38, fill=(255, 255, 255, 220), stroke=BOARD, sw=0.02, shadow=False)
    g.circle(470 + ox * 1.3, 220 + oy, 28, fill=WHITE, outline=OUTL, w=3)
    g.line([(470 + ox * 1.3, 220 + oy), (470 + ox * 1.3, 202 + oy)], OUTL, 3)
    g.line([(470 + ox * 1.3, 220 + oy), (484 + ox * 1.3, 220 + oy)], OUTL, 3)
    if lamp:
        sw = math.sin(t * 5) * 18 * shake
        g.line([(270, 150), (270 + sw, 186)], OUTL, 2)
        g.poly([(250 + sw, 186), (290 + sw, 186), (300 + sw, 204), (240 + sw, 204)], fill=hexc("#ffd23f"), outline=OUTL, w=2)

def classroom_kids(g, t, shake=0.0, mood="scared"):
    ox, oy = shk(t, shake)
    cols = [hexc("#2f8fff"), hexc("#ff6fa8"), hexc("#3fd17a"), hexc("#ff7a3b"), hexc("#7a4cff")]
    for r, (yy, s) in enumerate(((640, 0.8), (850, 1.08))):
        xs = (120, 270, 420)
        for c, xx in enumerate(xs):
            i = r * 3 + c
            kid(g, xx + ox * (1 + r * 0.3), yy + oy, s, cols[i % 5], t, mood=mood, skin=i, hair=i + 1)
            desk(g, xx + ox * (1 + r * 0.3), yy + 22 * s + oy, s * 0.95)

def falling(g, t, t0, xs, kind="book", speed=520, y0=160, y1=760, seed=3):
    if t < t0: return
    rnd = random.Random(seed)
    for j, x in enumerate(xs):
        d = rnd.uniform(0, 0.8); tt = t - t0 - d
        if tt < 0: continue
        y = min(y1, y0 + speed * tt * (1 + tt))
        rot = tt * 300 * (1 if j % 2 else -1)
        if kind == "book":
            g.rrect(x - 18, y - 12, x + 18, y + 12, 3, fill=[hexc("#e8454c"), hexc("#2f8fff"), hexc("#3fd17a")][j % 3], outline=OUTL, w=2)
        elif kind == "glass":
            a = math.radians(rot); r = 16
            pts = [(x + r * math.cos(a + k * 2.1), y + r * math.sin(a + k * 2.1)) for k in range(3)]
            g.poly(pts, fill=(190, 235, 255, 220), outline=hexc("#5aa9d6"), w=1.5)
        else:
            g.rrect(x - 20, y - 10, x + 20, y + 10, 2, fill=hexc("#b5523b"), outline=OUTL, w=2)

def school(g, t, shake=0.0, cracked=0.0):
    ox, oy = shk(t, shake)
    g.rrect(-20, 640, 560, 980, 0, fill=hexc("#8d99ae"))
    g.rrect(-20, 640, 560, 660, 0, fill=hexc("#6c757d"))
    x0, x1, y0, y1 = 60 + ox, 480 + ox, 330 + oy, 640
    g.rrect(x0, y0, x1, y1, 6, fill=hexc("#e76f51"), outline=OUTL, w=3)
    for r in range(3):
        for c in range(5):
            wx = x0 + 28 + c * 78; wy = y0 + 30 + r * 85
            g.rrect(wx, wy, wx + 52, wy + 56, 4, fill=hexc("#8fd8ff"), outline=OUTL, w=2.2)
            if cracked > 0 and (r + c) % 2 == 0:
                g.line([(wx + 10, wy + 8), (wx + 26, wy + 30), (wx + 18, wy + 48)], WHITE, 2)
    g.poly([(x0 - 20, y0), (270 + ox, y0 - 90 + oy), (x1 + 20, y0)], fill=hexc("#9d0208"), outline=OUTL, w=3)
    g.circle(270 + ox, y0 - 30 + oy, 26, fill=WHITE, outline=OUTL, w=3)
    g.line([(270 + ox, y0 - 30 + oy), (270 + ox, y0 - 46 + oy)], OUTL, 3)
    g.rrect(200 + ox, 560, 340 + ox, 640, 4, fill=hexc("#7d4823"), outline=OUTL, w=3)
    g.rrect(190 + ox, 528, 350 + ox, 556, 8, fill=hexc("#2f8fff"), outline=OUTL, w=2.5)
    g.text(270 + ox, 542, "SCHOOL", 20, fill=WHITE, sw=0.06, shadow=False)

def danger_zone(g, t, t0):
    if t < t0: return
    a = int(90 + 50 * math.sin(t * 8))
    g.rrect(20, 640, 520, 720, 10, fill=(230, 57, 70, a), outline=hexc("#e63946"), w=3)
    g.text(270, 680, "DANGER ZONE", 34, fill=WHITE, sw=0.1)

def doorway(g, t, x=270, y=640, swing_t0=None, shake=0.0):
    ox, oy = shk(t, shake)
    g.rrect(x - 90 + ox, y - 290 + oy, x + 90 + ox, y, 4, fill=hexc("#5c3d2e"), outline=OUTL, w=3)
    g.rrect(x - 74 + ox, y - 276 + oy, x + 74 + ox, y, 2, fill=hexc("#2b2d42"))
    ang = 0.0
    if swing_t0 is not None and t >= swing_t0: ang = 0.5 + 0.45 * math.sin((t - swing_t0) * 9)
    w = 148 * math.cos(ang * 1.3)
    x0 = x - 74 + ox
    g.poly([(x0, y - 276 + oy), (x0 + w, y - 276 + oy - 20 * ang), (x0 + w, y + oy + 10 * ang), (x0, y)], fill=hexc("#e63946"), outline=OUTL, w=3)
    g.circle(x0 + w * 0.85, y - 140 + oy, 6, fill=YEL, outline=OUTL, w=1.5)

def stopwatch(g, x, y, r, label, frac, col=hexc("#e63946")):
    g.rrect(x - 16, y - r - 26, x + 16, y - r - 6, 4, fill=hexc("#adb5bd"), outline=OUTL, w=2.5)
    g.circle(x, y, r + 10, fill=col, outline=OUTL, w=3)
    g.circle(x, y, r, fill=WHITE, outline=OUTL, w=2.5)
    a0 = -90; a1 = -90 + 360 * clamp(frac)
    if frac > 0.002:
        g.d.pieslice([*g.P(x - r + 6, y - r + 6), *g.P(x + r - 6, y + r - 6)], a0, a1, fill=col[:3] + (60,))
    g.text(x, y, label, r * 0.42, fill=OUTL, stroke=WHITE, sw=0.02, shadow=False)

def checklist(g, x, y, title, items, times, t, w=380):
    n = len(items); h = 90 + n * 62
    g.rrect(x - w / 2 + 6, y + 8, x + w / 2 + 6, y + h + 8, 18, fill=(0, 0, 0, 70))
    g.rrect(x - w / 2, y, x + w / 2, y + h, 18, fill=hexc("#fff8e7"), outline=OUTL, w=3)
    g.rrect(x - w / 2 + 20, y - 22, x + w / 2 - 20, y + 26, 12, fill=hexc("#e63946"), outline=OUTL, w=3)
    g.text(x, y + 2, title, 26, fill=WHITE, sw=0.08, shadow=False)
    for k, (txt, t0) in enumerate(zip(items, times)):
        yy = y + 70 + k * 62
        g.rrect(x - w / 2 + 26, yy - 20, x - w / 2 + 66, yy + 20, 8, fill=WHITE, outline=OUTL, w=2.5)
        if t >= t0:
            u = out_back(prog(t, t0, t0 + 0.25))
            g.line([(x - w / 2 + 34, yy), (x - w / 2 + 44, yy + 10 * u), (x - w / 2 + 44 + 18 * u, yy - 14 * u)], hexc("#2fbf71"), 6)
        g.text(x - w / 2 + 90 + g.text_w(txt, 32) / 2, yy, txt, 32, fill=OUTL if t >= t0 else (60, 60, 60, 150), stroke=WHITE, sw=0.0, shadow=False)

def comment(g, x, y, txt, t, t0, speed=14, w=400):
    if t < t0: return
    n = int(clamp((t - t0) * speed / max(1, len(txt))) * len(txt))
    sc = pop(t, t0)
    g.rrect(x - w / 2, y - 50 * sc, x + w / 2, y + 50 * sc, 16, fill=WHITE, outline=OUTL, w=3)
    g.text(x - w / 2 + 70, y - 26, "Comments", 20, fill=OUTL, stroke=WHITE, sw=0.0, shadow=False)
    g.circle(x - w / 2 + 36, y + 14, 20, fill=hexc("#ffb703"), outline=OUTL, w=2)
    g.rrect(x - w / 2 + 64, y - 6, x + w / 2 - 16, y + 34, 12, fill=hexc("#edf2f4"), outline=hexc("#adb5bd"), w=2)
    cur = "|" if int(t * 3) % 2 == 0 else ""
    g.text(x - w / 2 + 78 + g.text_w(txt[:n] + cur, 22) / 2, y + 14, txt[:n] + cur, 22, fill=OUTL, stroke=WHITE, sw=0.0, shadow=False, black=False)

def no_sign(g, x, y, r, t, t0):
    if t < t0: return
    sc = out_back(prog(t, t0, t0 + 0.25))
    g.circle(x, y, r * sc, outline=hexc("#e63946"), w=14)
    d = r * sc * 0.7
    g.line([(x - d, y - d), (x + d, y + d)], hexc("#e63946"), 14)

def option_cards(g, t, t0, opts, y=520):
    n = len(opts); w = 160; gap = 12; x0 = 270 - (n * w + (n - 1) * gap) / 2
    for k, (em, lab, col) in enumerate(opts):
        tk = t0 + k * 0.25
        if t < tk: continue
        sc = pop(t, tk); cx = x0 + k * (w + gap) + w / 2
        g.rrect(cx - w / 2 * sc, y - 95 * sc, cx + w / 2 * sc, y + 95 * sc, 18, fill=WHITE, outline=OUTL, w=3)
        draw_emoji(g, em, cx, y - 20, 90 * sc)
        g.rrect(cx - w / 2 * sc + 10, y + 45 * sc, cx + w / 2 * sc - 10, y + 82 * sc, 12, fill=col, outline=OUTL, w=2)
        fs = min(22.0, 22.0 * 132 / max(1, g.text_w(lab, 22)))
        g.text(cx, y + 63 * sc, lab, fs * sc, fill=WHITE, sw=0.08, shadow=False)

# ---------------- beach kit ----------------
SEA = hexc("#1d8fd1"); SEA2 = hexc("#0f6ba8"); SAND = hexc("#f4d58d"); SAND2 = hexc("#e9c46a")

def beach(g, t, horizon=430, shore=720, tower=True):
    g.circle(440, 250, 46, fill=hexc("#ffd23f"), outline=hexc("#ffb703"), w=4)
    for k in range(3):
        cx = (80 + k * 170 + t * 12) % 640 - 60
        for dx, r in ((0, 22), (24, 28), (52, 20)): g.circle(cx + dx, 200 + k * 40, r, fill=(255, 255, 255, 230))
    g.rrect(-20, horizon, 560, shore + 20, 0, fill=SEA)
    for r in range(6):
        y = horizon + 30 + r * 48
        off = (t * 40 + r * 37) % 80
        for x in range(-80, 600, 80):
            g.line([(x + off, y), (x + off + 24, y - 6), (x + off + 48, y)], (255, 255, 255, 120), 3)
    wy = shore + math.sin(t * 2) * 6
    g.poly([(-20, wy), (560, wy), (560, 980), (-20, 980)], fill=SAND)
    for x in range(-20, 580, 40): g.circle(x + 20, wy, 22, fill=(255, 255, 255, 200))
    if tower:
        tx, ty = 430, 880
        for side in (-1, 1): g.line([(tx + side * 40, ty), (tx + side * 22, ty - 120)], hexc("#7d4823"), 8)
        g.rrect(tx - 50, ty - 170, tx + 50, ty - 115, 6, fill=hexc("#e63946"), outline=OUTL, w=3)
        g.poly([(tx - 60, ty - 170), (tx, ty - 205), (tx + 60, ty - 170)], fill=WHITE, outline=OUTL, w=3)
        g.text(tx, ty - 142, "LIFEGUARD", 14, fill=WHITE, sw=0.06, shadow=False)
    draw_emoji(g, "⛱", 100, 870, 130)

def swimmer(g, x, y, s, t, mood="scared", wave=False, skin=0, hair=0):
    bob = math.sin(t * 4 + x) * 4 * s
    g.ellipse(x, y + 8 * s + bob, 46 * s, 12 * s, fill=(255, 255, 255, 120))
    sk = SKIN[skin % 4]
    if wave:
        wv = math.sin(t * 10) * 12 * s
        g.line([(x + 20 * s, y - 2 * s + bob), (x + 40 * s + wv, y - 50 * s + bob)], sk, 9 * s)
        g.circle(x + 40 * s + wv, y - 54 * s + bob, 8 * s, fill=sk, outline=OUTL, w=1.5 * s)
    g.circle(x, y - 18 * s + bob, 28 * s, fill=sk, outline=OUTL, w=2.4 * s)
    g.ellipse(x, y - 36 * s + bob, 27 * s, 12 * s, fill=HAIR[hair % 4])
    for side in (-1, 1):
        g.ellipse(x + side * 10 * s, y - 18 * s + bob, 8 * s, 9 * s, fill=WHITE, outline=OUTL, w=1.5 * s)
        g.circle(x + side * 10 * s, y - 16 * s + bob, 3.5 * s, fill=OUTL)
    if mood == "scared":
        g.ellipse(x, y - 2 * s + bob, 6 * s, 6 * s, fill=hexc("#5a1e1e"), outline=OUTL, w=1.2 * s)
    else:
        g.d.arc([*g.P(x - 9 * s, y - 10 * s + bob), *g.P(x + 9 * s, y + 2 * s + bob)], 20, 160, fill=OUTL, width=int(g.L(2.5 * s)))
    g.rrect(-20, y + 6 * s + bob, 560, y + 6 * s + bob + 1, 0, fill=(0, 0, 0, 0))

def flow_arrows(g, t, x0, y0, x1, y1, n=4, col=(255, 255, 255, 220), speed=0.6, w=8):
    for k in range(n):
        u = ((t * speed) + k / n) % 1.0
        x = x0 + (x1 - x0) * u; y = y0 + (y1 - y0) * u
        ang = math.atan2(y1 - y0, x1 - x0); L = 26
        bx, by = x - math.cos(ang) * L, y - math.sin(ang) * L
        g.line([(bx, by), (x, y)], col, w)
        for d in (2.5, -2.5):
            g.line([(x, y), (x - math.cos(ang + d / 6) * 18, y - math.sin(ang + d / 6) * 18)], col, w)

def overhead(g, t, rip=True, path=None, t0=0.0, sideways=False, labels=False):
    """Top-down beach: sand at bottom, waves breaking, rip channel in the middle."""
    g.rrect(-20, 150, 560, 760, 0, fill=SEA2)
    for r in range(7):
        y = 330 + r * 55; off = (t * 30 + r * 20) % 60
        for x in range(-60, 600, 60):
            if rip and 200 < x + off < 340: continue
            g.line([(x + off, y), (x + off + 40, y)], (255, 255, 255, 200), 6)
    if rip:
        g.rrect(205, 150, 335, 760, 30, fill=hexc("#0b4f7c")[:3] + (220,))
        flow_arrows(g, t, 270, 720, 270, 260, n=4, col=(255, 90, 90, 230))
    g.poly([(-20, 760), (560, 760), (560, 980), (-20, 980)], fill=SAND)
    for x in range(-20, 580, 36): g.circle(x + 18, 760, 18, fill=(255, 255, 255, 200))
    draw_emoji(g, "⛱", 90, 870, 120); draw_emoji(g, "🩴", 450, 900, 70)
    if labels:
        g.rrect(180, 380, 360, 424, 12, fill=WHITE, outline=OUTL, w=3)
        g.text(270, 402, "NO WAVES", 24, fill=OUTL, stroke=WHITE, sw=0, shadow=False)
        g.rrect(160, 560, 380, 604, 12, fill=WHITE, outline=OUTL, w=3)
        g.text(270, 582, "DARKER WATER", 22, fill=OUTL, stroke=WHITE, sw=0, shadow=False)
    if path:
        pts, d = path
        u = clamp((t - t0) / d) * (len(pts) - 1); i = min(int(u), len(pts) - 2); f = u - i
        x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
        trail = [pts[k] for k in range(i + 1)] + [(x, y)]
        if len(trail) > 1:
            for k in range(len(trail) - 1):
                g.line([trail[k], trail[k + 1]], (255, 210, 63, 200), 5)
        g.circle(x, y, 18, fill=hexc("#ff7a3b"), outline=OUTL, w=3)
        g.circle(x, y - 4, 8, fill=SKIN[0], outline=OUTL, w=1.5)

def speed_bars(g, t, t0, rows, y=380, maxv=10.0):
    for k, (lab, val, col, em) in enumerate(rows):
        yy = y + k * 150; tk = t0 + k * 0.5
        if t < tk: continue
        u = smooth(prog(t, tk, tk + 1.2))
        g.text(270, yy - 40, lab, 28, fill=WHITE, sw=0.12)
        g.rrect(40, yy - 8, 500, yy + 40, 20, fill=(255, 255, 255, 60), outline=OUTL, w=3)
        w = 460 * (val / maxv) * u
        if w > 30: g.rrect(40, yy - 8, 40 + w, yy + 40, 20, fill=col, outline=OUTL, w=3)
        draw_emoji(g, em, 40 + max(w, 30), yy + 16, 60)
        g.text(450, yy + 16, "%.0f FT/S" % (val * u), 22, fill=WHITE, sw=0.12)

# ---------------- close-up kit (rip v2) ----------------
def sea_bg(g, t, horizon=300, col=SEA):
    g.rrect(-20, horizon, 560, 980, 0, fill=col)
    for r in range(12):
        y = horizon + 20 + r * 55; off = (t * 50 + r * 31) % 90
        for x in range(-90, 620, 90):
            g.line([(x + off, y), (x + off + 30, y - 7), (x + off + 60, y)], (255, 255, 255, 110), 4)

def face_big(g, cx, cy, s, t, mood="scared", wave=False, skin=0, hair=0, splash=True, water=True, watercol=None, shirt=None, hat=None):
    """Huge head-and-shoulders swimmer in water. mood: scared / tired / calm / happy."""
    bob = math.sin(t * 3.2) * 8 * s
    if mood == "scared": bob += math.sin(t * 23) * 3 * s
    cy = cy + bob; sk = SKIN[skin % 4]; hc = HAIR[hair % 4]
    # arms
    for side in (-1, 1):
        if wave and side == 1:
            wv = math.sin(t * 9) * 22 * s
            g.line([(cx + 95 * s, cy + 120 * s), (cx + 170 * s + wv, cy - 40 * s), (cx + 185 * s + wv * 1.4, cy - 150 * s)], sk, 30 * s)
            g.circle(cx + 185 * s + wv * 1.4, cy - 165 * s, 26 * s, fill=sk, outline=OUTL, w=3 * s)
        elif mood == "scared":
            ph = math.sin(t * 13 + side) * 30 * s
            g.line([(cx + side * 100 * s, cy + 130 * s), (cx + side * 175 * s, cy + 60 * s + ph), (cx + side * 205 * s, cy - 20 * s + ph)], sk, 30 * s)
            g.circle(cx + side * 208 * s, cy - 32 * s + ph, 26 * s, fill=sk, outline=OUTL, w=3 * s)
    # neck/shoulders
    g.ellipse(cx, cy + 165 * s, 150 * s, 60 * s, fill=sk, outline=OUTL, w=3.5 * s)
    g.circle(cx, cy, 140 * s, fill=sk, outline=OUTL, w=4 * s)
    # wet hair
    g.ellipse(cx, cy - 92 * s, 136 * s, 58 * s, fill=hc)
    for k in range(5):
        hxp = cx - 100 * s + k * 50 * s
        g.poly([(hxp - 22 * s, cy - 80 * s), (hxp + 22 * s, cy - 80 * s), (hxp + 4 * s, cy - 30 * s)], fill=hc)
    # cheeks
    for side in (-1, 1): g.ellipse(cx + side * 80 * s, cy + 40 * s, 22 * s, 13 * s, fill=(255, 120, 120, 110))
    ex = 46 * s; ey = cy - 4 * s
    if mood == "scared":
        for side in (-1, 1):
            g.ellipse(cx + side * ex, ey, 34 * s, 40 * s, fill=WHITE, outline=OUTL, w=3.5 * s)
            g.circle(cx + side * ex + math.sin(t * 17) * 3 * s, ey + 4 * s, 9 * s, fill=OUTL)
            g.line([(cx + side * 20 * s, ey - 52 * s), (cx + side * 72 * s, ey - 66 * s)], OUTL, 7 * s)
        m = 1 + 0.15 * math.sin(t * 11)
        g.ellipse(cx, cy + 70 * s, 32 * s, 34 * s * m, fill=hexc("#5a1e1e"), outline=OUTL, w=3.5 * s)
        g.ellipse(cx, cy + 86 * s * m, 18 * s, 10 * s, fill=hexc("#ff6b81"))
        for k, dx in enumerate((-125, 128)):
            dy = ((t * 1.3 + k * 0.5) % 1.0) * 50 * s
            g.ellipse(cx + dx * s, cy - 60 * s + dy, 10 * s, 16 * s, fill=hexc("#8ecae6"), outline=OUTL, w=2 * s)
    elif mood == "tired":
        for side in (-1, 1):
            g.ellipse(cx + side * ex, ey, 32 * s, 30 * s, fill=WHITE, outline=OUTL, w=3.5 * s)
            g.circle(cx + side * ex, ey + 8 * s, 9 * s, fill=OUTL)
            g.rrect(cx + side * ex - 36 * s, ey - 34 * s, cx + side * ex + 36 * s, ey + 2 * s, 6 * s, fill=sk)
            g.line([(cx + side * ex - 32 * s, ey + 2 * s), (cx + side * ex + 32 * s, ey + 2 * s)], OUTL, 4 * s)
            g.d.arc([*g.P(cx + side * ex - 26 * s, ey + 20 * s), *g.P(cx + side * ex + 26 * s, ey + 44 * s)], 20, 160, fill=(120, 80, 140, 200), width=int(g.L(4 * s)))
        g.line([(cx - 30 * s, cy + 80 * s), (cx - 10 * s, cy + 72 * s), (cx + 10 * s, cy + 80 * s), (cx + 30 * s, cy + 72 * s)], OUTL, 5 * s)
        for k in range(3):
            dy = ((t * 0.9 + k / 3) % 1.0)
            g.ellipse(cx + (130 - k * 6) * s, cy - 70 * s + dy * 60 * s, 9 * s, 14 * s, fill=hexc("#8ecae6")[:3] + (int(255 * (1 - dy)),), outline=OUTL, w=2 * s)
    elif mood == "determined":
        for side in (-1, 1):
            g.ellipse(cx + side * ex, ey, 30 * s, 30 * s, fill=WHITE, outline=OUTL, w=3.5 * s)
            g.circle(cx + side * ex, ey + 4 * s, 12 * s, fill=OUTL)
            g.line([(cx + side * 18 * s, ey - 30 * s), (cx + side * 74 * s, ey - 50 * s)], OUTL, 9 * s)
        g.rrect(cx - 38 * s, cy + 62 * s, cx + 38 * s, cy + 88 * s, 8 * s, fill=WHITE, outline=OUTL, w=3.5 * s)
        g.line([(cx - 36 * s, cy + 75 * s), (cx + 36 * s, cy + 75 * s)], OUTL, 2.5 * s)
    else:
        for side in (-1, 1):
            g.ellipse(cx + side * ex, ey, 30 * s, 34 * s, fill=WHITE, outline=OUTL, w=3.5 * s)
            g.circle(cx + side * ex, ey + 4 * s, 14 * s, fill=OUTL)
            g.circle(cx + side * ex + 5 * s, ey - 3 * s, 5 * s, fill=WHITE)
        g.d.arc([*g.P(cx - 42 * s, cy + 30 * s), *g.P(cx + 42 * s, cy + 92 * s)], 15, 165, fill=OUTL, width=int(g.L(6 * s)))
    if hat is not None:
        g.ellipse(cx, cy - 118 * s, 140 * s, 66 * s, fill=hat, outline=OUTL, w=3.5 * s)
        g.rrect(cx - 148 * s, cy - 108 * s, cx + 148 * s, cy - 78 * s, 14 * s, fill=hexc("#ffffff"), outline=OUTL, w=3 * s)
        g.circle(cx, cy - 188 * s, 26 * s, fill=WHITE, outline=OUTL, w=3 * s)
    if not water:
        sh = shirt or hexc("#3a86ff")
        g.rrect(cx - 175 * s, cy + 125 * s, cx + 175 * s, cy + 420 * s, 70 * s, fill=sh, outline=OUTL, w=4 * s)
        g.rrect(cx - 40 * s, cy + 125 * s, cx + 40 * s, cy + 170 * s, 20 * s, fill=sk, outline=OUTL, w=3 * s)
        return
    # water in front (covers shoulders)
    wy = cy + 150 * s - bob
    pts = [(-20, 980), (-20, wy)]
    for x in range(-20, 580, 20): pts.append((x, wy + math.sin(x * 0.04 + t * 4) * 10))
    pts += [(560, wy), (560, 980)]
    g.poly(pts, fill=(watercol or SEA)[:3] + (235,))
    for x in range(-20, 580, 40): g.circle(x + (t * 30) % 40, wy + math.sin(x * 0.04 + t * 4) * 10, 12, fill=(255, 255, 255, 210))
    if splash and mood == "scared":
        for k in range(8):
            u = ((t * 2.2 + k / 8) % 1.0); side = -1 if k % 2 else 1
            px = cx + side * (200 + 30 * (k % 3)) * s; py = wy - 140 * u * s + 160 * u * u * s
            g.circle(px + side * 60 * u * s, py, 8 * s * (1 - u) + 2, fill=(255, 255, 255, 230))

def friend_shore(g, t, x=110, y=880, s=1.25):
    """Friend standing on the sand, hands cupped, yelling."""
    kid(g, x, y, s, hexc("#ff7a3b"), t, mood="scared", hair=2, skin=1)

def energy_bar(g, x, y, w, frac, t, label="ENERGY"):
    frac = clamp(frac)
    col = hexc("#2fbf71") if frac > 0.55 else (hexc("#ffb703") if frac > 0.28 else hexc("#e63946"))
    g.rrect(x - w / 2 - 4, y - 26, x + w / 2 + 4, y + 26, 22, fill=(20, 20, 35, 200), outline=OUTL, w=3)
    if frac > 0.02:
        fl = 0.55 + 0.45 * abs(math.sin(t * 9)) if frac < 0.28 else 1.0
        g.rrect(x - w / 2 + 6, y - 18, x - w / 2 + 6 + (w - 12) * frac, y + 18, 16, fill=col[:3] + (int(255 * fl),))
    draw_emoji(g, "⚡", x - w / 2 + 2, y, 54, shadow=False)
    g.text(x + 20, y, label, 24, fill=WHITE, sw=0.12, shadow=False)

def card_mark(g, t, t0, k, good, y=520, n=3):
    """Check or X over option card k (same layout as option_cards)."""
    if t < t0: return
    w = 160; gap = 12; x0 = 270 - (n * w + (n - 1) * gap) / 2; cx = x0 + k * (w + gap) + w / 2
    if good:
        sc = pop(t, t0); r = 55 * sc
        g.rrect(cx - w / 2 - 6, y - 101, cx + w / 2 + 6, y + 101, 22, outline=hexc("#2fbf71"), w=8)
        g.line([(cx - r, y - 20), (cx - r * 0.3, y - 20 + r * 0.7), (cx + r, y - 20 - r * 0.8)], WHITE, 26)
        g.line([(cx - r, y - 20), (cx - r * 0.3, y - 20 + r * 0.7), (cx + r, y - 20 - r * 0.8)], hexc("#2fbf71"), 16)
    else:
        X(g, cx, y - 10, 70, t, t0)

def beach_dim(g, t, alpha=110):
    beach(g, t, tower=False)
    g.d.rectangle([0, 0, W * K, H * K], fill=(10, 20, 40, alpha))

# ---------------- winter kit ----------------
ICE = hexc("#dff3ff"); ICE2 = hexc("#a9d6f5"); DARKW = hexc("#123a5c"); SNOWC = hexc("#f7fbff")

def snowfall(g, t, n=40, speed=90, seed=5, big=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x0 = rnd.uniform(-20, 560); y0 = rnd.uniform(0, 1000); r = rnd.uniform(2.5, 6) * big
        x = (x0 + math.sin(t * 1.3 + k) * 18 + t * 25) % 580 - 20; y = (y0 + t * speed * (0.6 + r / 8)) % 1000 - 20
        g.circle(x, y, r, fill=(255, 255, 255, 220))

def pines(g, y, xs, s=1.0, snow=True):
    for x in xs:
        g.rrect(x - 7 * s, y - 30 * s, x + 7 * s, y, 3, fill=hexc("#6b4226"))
        for k in range(3):
            w = (55 - k * 13) * s; yy = y - 25 * s - k * 32 * s
            g.poly([(x - w, yy), (x, yy - 55 * s), (x + w, yy)], fill=hexc("#1f6f4a"), outline=OUTL, w=2)
            if snow: g.poly([(x - w * 0.55, yy - 26 * s), (x, yy - 55 * s), (x + w * 0.55, yy - 26 * s)], fill=SNOWC)

def frozen_lake(g, t, horizon=380, hole=None, cracks=0.0, shore=True):
    """Side-ish view: grey sky, snowy trees, flat ice. hole=(x,y,rx,ry)."""
    if shore:
        g.poly([(-20, horizon), (560, horizon), (560, horizon - 40), (-20, horizon - 25)], fill=SNOWC)
        pines(g, horizon - 20, [40, 120, 430, 510], 0.9)
    g.rrect(-20, horizon, 560, 980, 0, fill=ICE)
    for k in range(9):
        y = horizon + 40 + k * 65
        g.line([(-20, y), (560, y + 8)], ICE2[:3] + (120,), 3)
    if hole:
        hx, hy, rx, ry = hole
        g.ellipse(hx, hy, rx + 10, ry + 8, fill=ICE2, outline=OUTL, w=3)
        g.ellipse(hx, hy, rx, ry, fill=DARKW)
        for k in range(5):
            off = (t * 20 + k * 30) % (2 * rx) - rx
            g.line([(hx + off - 20, hy + ry * 0.2 * math.sin(k)), (hx + off + 20, hy + ry * 0.2 * math.sin(k))], (255, 255, 255, 90), 3)
    if cracks > 0 and hole:
        hx, hy, rx, ry = hole; rnd = random.Random(2)
        for k in range(7):
            ang = rnd.uniform(0, 2 * math.pi); L = (rx + 40 + rnd.uniform(0, 140)) * cracks
            x1 = hx + math.cos(ang) * L; y1 = hy + math.sin(ang) * L * 0.55
            g.line([(hx + math.cos(ang) * rx, hy + math.sin(ang) * ry), ((hx + x1) / 2 + 10, (hy + y1) / 2 - 6), (x1, y1)], OUTL, 3)

def ice_edge(g, t, y, s=1.0):
    """Jagged ice shelf in front of a big face (for close-ups in icy water)."""
    pts = [(-20, 980), (-20, y)]
    for k, x in enumerate(range(-20, 600, 45)):
        pts.append((x, y + (14 if k % 2 else -10)))
    pts += [(560, y), (560, 980)]
    g.poly(pts, fill=ICE, outline=OUTL, w=3)
    for k in range(6):
        g.line([(30 + k * 90, y + 40), (60 + k * 90, y + 90)], ICE2, 4)

def icy_closeup(g, t, mood="scared", heat=None, wave=False, arms_on_ice=False):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#b8c6d6"))
    snowfall(g, t, n=30)
    g.rrect(-20, 330, 560, 980, 0, fill=DARKW)
    face_big(g, 270, 600, 1.15, t, mood=mood, wave=wave, watercol=DARKW, hat=hexc("#e63946"), splash=(mood == "scared"))
    ice_edge(g, t, 790)
    if arms_on_ice:
        for side in (-1, 1):
            g.rrect(270 + side * 120 - 45, 760, 270 + side * 120 + 45, 820, 25, fill=hexc("#e63946"), outline=OUTL, w=3)
            g.circle(270 + side * 120, 790, 24, fill=SKIN[0], outline=OUTL, w=3)
    if heat is not None: energy_bar(g, 270, 890, 330, heat, t, label="BODY HEAT")

def belly_slide(g, t, x, y, s=1.0, coat=hexc("#e63946")):
    """Kid lying flat on ice, kicking legs."""
    k = math.sin(t * 12) * 8 * s
    g.ellipse(x, y + 18 * s, 120 * s, 14 * s, fill=(0, 0, 0, 40))
    for side in (-1, 1):
        g.line([(x - 70 * s, y + side * 6 * s), (x - 130 * s, y + side * 10 * s + side * k)], hexc("#2b3a67"), 16 * s)
    g.rrect(x - 85 * s, y - 22 * s, x + 50 * s, y + 18 * s, 18 * s, fill=coat, outline=OUTL, w=3 * s)
    g.line([(x + 30 * s, y - 14 * s), (x + 105 * s, y - 24 * s)], coat, 14 * s)
    g.circle(x + 108 * s, y - 24 * s, 10 * s, fill=SKIN[0], outline=OUTL, w=2 * s)
    g.circle(x + 72 * s, y - 8 * s, 30 * s, fill=SKIN[0], outline=OUTL, w=3 * s)
    g.ellipse(x + 70 * s, y - 28 * s, 32 * s, 15 * s, fill=hexc("#e63946"))
    g.circle(x + 84 * s, y - 10 * s, 5 * s, fill=OUTL)

# ---- car in snow ----
def car_side(g, x, y, s, t, col=hexc("#3a86ff"), snow=0.0, flag=False, exhaust=0, face=None):
    """Car resting on y (wheels). snow 0..1 piles snow. exhaust: 0 none, 1 smoke, 2 blocked."""
    g.ellipse(x, y + 4 * s, 170 * s, 14 * s, fill=(0, 0, 0, 50))
    g.rrect(x - 170 * s, y - 85 * s, x + 170 * s, y - 20 * s, 26 * s, fill=col, outline=OUTL, w=3.5 * s)
    g.poly([(x - 100 * s, y - 85 * s), (x - 60 * s, y - 150 * s), (x + 70 * s, y - 150 * s), (x + 115 * s, y - 85 * s)], fill=col, outline=OUTL, w=3.5 * s)
    g.poly([(x - 85 * s, y - 88 * s), (x - 52 * s, y - 140 * s), (x + 2 * s, y - 140 * s), (x + 2 * s, y - 88 * s)], fill=hexc("#cfe8ff"), outline=OUTL, w=2.5 * s)
    g.poly([(x + 12 * s, y - 88 * s), (x + 12 * s, y - 140 * s), (x + 62 * s, y - 140 * s), (x + 100 * s, y - 88 * s)], fill=hexc("#cfe8ff"), outline=OUTL, w=2.5 * s)
    if face:
        g.circle(x - 30 * s, y - 108 * s, 22 * s, fill=SKIN[0], outline=OUTL, w=2 * s)
        g.circle(x - 38 * s, y - 110 * s, 3.5 * s, fill=OUTL); g.circle(x - 22 * s, y - 110 * s, 3.5 * s, fill=OUTL)
        g.ellipse(x - 30 * s, y - 97 * s, 5 * s, 5 * s, fill=hexc("#5a1e1e"))
    for wx in (-105, 105):
        g.circle(x + wx * s, y - 20 * s, 30 * s, fill=hexc("#222222"), outline=OUTL, w=3 * s)
        g.circle(x + wx * s, y - 20 * s, 12 * s, fill=hexc("#adb5bd"))
    g.rrect(x + 160 * s, y - 60 * s, x + 176 * s, y - 44 * s, 4, fill=hexc("#ffd23f"), outline=OUTL, w=2)
    # tailpipe at rear-left
    px, py = x - 178 * s, y - 28 * s
    g.rrect(px - 6 * s, py - 6 * s, px + 18 * s, py + 6 * s, 4, fill=hexc("#6c757d"), outline=OUTL, w=2)
    if exhaust == 1:
        for k in range(4):
            u = ((t * 0.8 + k / 4) % 1.0)
            g.circle(px - 20 * s - 50 * u * s, py - 30 * u * s, (8 + 18 * u) * s, fill=(200, 200, 210, int(170 * (1 - u))))
    if flag:
        g.line([(x + 120 * s, y - 85 * s), (x + 120 * s, y - 230 * s)], OUTL, 3 * s)
        wv = math.sin(t * 8) * 8 * s
        g.poly([(x + 120 * s, y - 230 * s), (x + 190 * s, y - 220 * s + wv), (x + 120 * s, y - 195 * s)], fill=hexc("#ff7a3b"), outline=OUTL, w=2.5 * s)
    if snow > 0:
        h = 120 * snow * s
        g.poly([(x - 260 * s, y + 10), (x - 200 * s, y - h * 0.9), (x - 120 * s, y - h), (x, y - h * 0.6), (x + 140 * s, y - h * 0.9), (x + 260 * s, y + 10)], fill=SNOWC, outline=hexc("#c9dff0"), w=3)
        g.ellipse(x - 10 * s, y - 152 * s, 95 * s, 14 * s * (0.5 + snow), fill=SNOWC)
        if exhaust == 2:
            g.ellipse(px - 4 * s, py - 4 * s, 34 * s, 26 * s, fill=SNOWC, outline=hexc("#7fa6c4"), w=4)
            for k in range(3): g.circle(px - 20 * s + k * 16 * s, py - 22 * s, 9 * s, fill=SNOWC)

def snow_road(g, t, horizon=430, storm=1.0):
    g.rrect(-20, 0, 560, horizon, 0, fill=hexc("#9aa8b8"))
    pines(g, horizon, [30, 110, 450, 520], 1.0)
    g.rrect(-20, horizon, 560, 980, 0, fill=SNOWC)
    g.rrect(-20, horizon + 220, 560, horizon + 300, 0, fill=hexc("#d8e4ee"))
    snowfall(g, t, n=int(70 * storm), speed=160 * storm, big=1.2)
    if storm > 0.6: g.d.rectangle([0, 0, W * K, H * K], fill=(255, 255, 255, int(60 * storm)))

def car_inside(g, t, mood="scared", heat=None, co=0.0, window=0.0, lake=None):
    """Driver close-up from the windshield: big face, steering wheel, snow on glass."""
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#2b2d42"))
    g.rrect(10, 120, 530, 700, 40, fill=hexc("#9aa8b8") if lake is None else hexc("#8ecae6"), outline=OUTL, w=6)
    if lake is None: snowfall(g, t, n=50, speed=140, big=1.3)
    else: lake_glass(g, t, lake)
    face_big(g, 270, 470, 1.0, t, mood=mood, water=False, shirt=hexc("#3a86ff") if lake is None else hexc("#e63946"), hat=hexc("#2fbf71") if lake is None else None, hair=0 if lake is None else 1)
    if co > 0:
        for k in range(10):
            u = ((t * 0.25 + k / 10) % 1.0)
            g.circle(60 + (k * 53) % 440, 680 - 480 * u, 40 + 30 * u, fill=(120, 120, 130, int(170 * co * math.sin(u * math.pi))))
        g.d.rectangle([0, 0, W * K, H * K], fill=(110, 110, 120, int(70 * co)))
    g.rrect(-20, 690, 560, 980, 0, fill=hexc("#343a40"), outline=OUTL, w=4)
    g.ellipse(270, 760, 150, 150, outline=OUTL, w=26); g.ellipse(270, 760, 150, 150, outline=hexc("#495057"), w=18)
    g.rrect(255, 640, 285, 760, 8, fill=hexc("#495057"))
    if window > 0:
        g.rrect(400, 130, 520, 130 + 30 * window, 6, fill=hexc("#1d1a2b"))
    if heat is not None: energy_bar(g, 270, 880, 330, heat, t, label="BODY HEAT")

def lake_glass(g, t, level):
    """Water outside the windshield: level 0..1 of the glass height."""
    wy = 700 - 580 * level
    g.poly([(14, 700), (14, wy)] + [(x, wy + math.sin(x * 0.04 + t * 3) * 10) for x in range(14, 530, 20)] + [(526, wy), (526, 700)], fill=hexc("#1d5c80")[:3] + (235,))
    for k in range(12):
        u = (t * 0.6 + k / 12) % 1.0; yy = 690 - (690 - wy) * u
        if yy > wy + 10: g.circle(40 + (k * 83) % 460, yy, 7 + 5 * (k % 3), outline=(255, 255, 255, 200), w=3)

def car_twoshot(g, t, driver="scared", friend="happy", heat=None, co=0.0, move=False, lake=None):
    """Inside the car: driver left, friend in passenger seat right."""
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#2b2d42"))
    g.rrect(10, 120, 530, 700, 40, fill=hexc("#9aa8b8"), outline=OUTL, w=6)
    if lake is None: snowfall(g, t, n=50, speed=140, big=1.3)
    else: lake_glass(g, t, lake)
    b1 = math.sin(t * 11) * 14 if move else 0; b2 = math.sin(t * 11 + 1.5) * 14 if move else 0
    if move:
        for cx0, bb, sh in ((150, b1, hexc("#3a86ff")), (395, b2, hexc("#ff7a3b"))):
            for side in (-1, 1):
                g.line([(cx0 + side * 80, 600), (cx0 + side * 120, 520 + bb * side), (cx0 + side * 110, 430 + bb * side)], sh, 26)
                g.circle(cx0 + side * 110, 425 + bb * side, 20, fill=SKIN[0 if cx0 < 270 else 1], outline=OUTL, w=3)
    face_big(g, 150, 470 + b1, 0.62, t, mood=driver, water=False, shirt=hexc("#3a86ff") if lake is None else hexc("#e63946"), hat=hexc("#2fbf71") if lake is None else None, hair=0 if lake is None else 1)
    face_big(g, 395, 490 + b2, 0.58, t, mood=friend, water=False, shirt=hexc("#ff7a3b") if lake is None else hexc("#ffd23f"), hat=hexc("#7a4cff") if lake is None else None, skin=1, hair=2)
    if co > 0:
        for k in range(10):
            u = ((t * 0.25 + k / 10) % 1.0)
            g.circle(60 + (k * 53) % 440, 680 - 480 * u, 40 + 30 * u, fill=(130, 130, 140, int(150 * co * math.sin(u * math.pi))))
    g.rrect(-20, 700, 560, 980, 0, fill=hexc("#343a40"), outline=OUTL, w=4)
    g.ellipse(150, 760, 110, 110, outline=OUTL, w=22); g.ellipse(150, 760, 110, 110, outline=hexc("#495057"), w=15)
    if heat is not None: energy_bar(g, 270, 890, 330, heat, t, label="BODY HEAT")

# ================= quiz-pack kit (10-video batch) =================
def room(g, t, wall="#f6d7a7", floor="#c98b52", horizon=640, wall2=None):
    g.rrect(-20, 0, 560, horizon, 0, fill=hexc(wall))
    if wall2:
        for k in range(0, 600, 60): g.rrect(k - 20, 0, k + 10, horizon, 0, fill=hexc(wall2)[:3] + (60,))
    g.rrect(-20, horizon, 560, 980, 0, fill=hexc(floor))
    g.rrect(-20, horizon - 14, 560, horizon, 0, fill=hexc("#ffffff")[:3] + (150,))

def dim(g, a=110):
    g.d.rectangle([0, 0, W * K, H * K], fill=(10, 20, 40, a))

def tree(g, x, y, s=1.0):
    g.rrect(x - 18 * s, y - 190 * s, x + 18 * s, y, 6, fill=hexc("#7d4823"), outline=OUTL, w=3)
    for dx, dy, r in ((0, -260, 95), (-70, -210, 70), (70, -210, 70), (0, -180, 80)):
        g.circle(x + dx * s, y + dy * s, r * s, fill=hexc("#2f8f4e"), outline=OUTL, w=3)

def bolt(g, x, y0, y1, t, t0, dur=0.35):
    if not (t0 <= t < t0 + dur): return
    rnd = random.Random(int(t0 * 10)); pts = [(x, y0)]; n = 7
    for k in range(1, n + 1):
        pts.append((x + rnd.uniform(-40, 40), y0 + (y1 - y0) * k / n))
    g.line(pts, (255, 255, 255, 255), 14); g.line(pts, hexc("#ffd23f"), 7)
    g.d.rectangle([0, 0, W * K, H * K], fill=(255, 255, 255, int(150 * (1 - (t - t0) / dur))))

def stormy_field(g, t, rain=1.0, horizon=560):
    g.rrect(-20, 0, 560, horizon, 0, fill=hexc("#3d4a5c"))
    for k in range(4):
        cx = (k * 160 + t * 15) % 700 - 80
        for dx, r in ((0, 50), (45, 60), (95, 45)): g.circle(cx + dx, 150 + (k % 2) * 40, r, fill=hexc("#5b6878"))
    g.rrect(-20, horizon, 560, 980, 0, fill=hexc("#4e8f3a"))
    rnd = random.Random(9)
    for k in range(int(60 * rain)):
        x = (rnd.uniform(0, 560) + t * 80) % 580 - 20; y = (rnd.uniform(0, 980) + t * 900) % 1000 - 20
        g.line([(x, y), (x - 6, y + 22)], (200, 220, 255, 150), 2)

def lake_scene(g, t, level=0.5, car=True, x=270, s=1.4, face=True):
    """Car floating/sinking in a lake. level 0 (floating) .. 1 (under)."""
    g.rrect(-20, 0, 560, 400, 0, fill=hexc("#8ecae6"))
    pines(g, 400, [40, 130, 420, 510], 0.8, snow=False)
    g.rrect(-20, 400, 560, 980, 0, fill=hexc("#2a6f97"))
    wy = 640 - 120 * level
    if car:
        car_side(g, x, 700 + 60 * level, s, t, face=face)
    g.rrect(-20, wy, 560, 980, 0, fill=hexc("#1d5c80")[:3] + (205,))
    for xx in range(-20, 580, 40): g.circle(xx + (t * 30) % 40, wy + math.sin(xx * 0.05 + t * 3) * 5, 10, fill=(255, 255, 255, 170))

def water_rise(g, t, level):
    """Water filling an inside view; level 0..1 of screen height (from bottom)."""
    if level <= 0: return
    wy = 980 - 760 * level
    pts = [(-20, 980), (-20, wy)] + [(x, wy + math.sin(x * 0.05 + t * 4) * 8) for x in range(-20, 580, 20)] + [(560, wy), (560, 980)]
    g.poly(pts, fill=hexc("#2a6f97")[:3] + (170,))

def bedroom(g, t, smoke=0.0, door_hot=False):
    room(g, t, wall="#c9d7f2", floor="#8d6e63")
    g.rrect(330, 300, 470, 640, 8, fill=hexc("#a0612f"), outline=OUTL, w=4)
    g.circle(350, 470, 9, fill=YEL, outline=OUTL, w=2)
    if door_hot:
        for k in range(3):
            u = (t * 1.2 + k / 3) % 1.0
            g.line([(360 + k * 40, 300 - 10 - 40 * u), (370 + k * 40, 280 - 40 * u)], hexc("#e63946")[:3] + (int(220 * (1 - u)),), 6)
    g.rrect(20, 560, 280, 680, 14, fill=hexc("#3a86ff"), outline=OUTL, w=3)
    g.rrect(20, 520, 90, 580, 14, fill=WHITE, outline=OUTL, w=3)
    g.rrect(30, 680, 50, 720, 4, fill=hexc("#7d4823")); g.rrect(250, 680, 270, 720, 4, fill=hexc("#7d4823"))
    if smoke > 0:
        h = 120 + 420 * smoke
        for k in range(14):
            x = (k * 47 + t * 25) % 620 - 40
            g.circle(x, h - 60 + math.sin(t + k) * 15, 90, fill=(90, 90, 100, int(110 + 60 * smoke)))
        g.rrect(-20, 0, 560, h - 40, 0, fill=(80, 80, 90, int(150 + 80 * smoke)))

def elevator(g, t, shake=0.0, light=1.0):
    ox, oy = shk(t, shake)
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#9aa5b1"))
    for k in range(6): g.line([(k * 100 - 10, 0), (k * 100 - 10, 980)], (255, 255, 255, 50), 3)
    g.rrect(60 + ox, 200 + oy, 480 + ox, 860 + oy, 8, fill=hexc("#c0c8d0"), outline=OUTL, w=4)
    g.line([(270 + ox, 200 + oy), (270 + ox, 860 + oy)], OUTL, 4)
    g.rrect(-20, 860, 560, 980, 0, fill=hexc("#5c6670"))
    if light < 1.0: g.d.rectangle([0, 0, W * K, H * K], fill=(0, 0, 10, int(170 * (1 - light))))

def elevator_panel(g, x, y, t, alarm_t0=None):
    g.rrect(x - 60, y - 150, x + 60, y + 150, 12, fill=hexc("#6c757d"), outline=OUTL, w=3)
    for k in range(4):
        for j in range(2):
            g.circle(x - 25 + j * 50, y - 110 + k * 55, 18, fill=hexc("#dee2e6"), outline=OUTL, w=2)
            g.text(x - 25 + j * 50, y - 110 + k * 55, str(k * 2 + j + 1), 16, fill=OUTL, stroke=WHITE, sw=0, shadow=False)
    on = alarm_t0 is not None and t >= alarm_t0 and int(t * 6) % 2 == 0
    g.circle(x, y + 115, 26, fill=hexc("#ff3b3b") if on else hexc("#b02a37"), outline=OUTL, w=3)
    draw_emoji(g, "🔔", x, y + 115, 30, shadow=False)

def blood_drip(g, cx, cy, s, t, flow=1.0):
    if flow <= 0: return
    for side in (-1, 1):
        x = cx + side * 10 * s
        g.line([(x, cy + 40 * s), (x, cy + (60 + 40 * flow) * s)], hexc("#c1121f"), 9 * s)
        u = (t * 1.5 + (side + 1) * 0.3) % 1.0
        g.circle(x, cy + (100 + 120 * u) * s, 8 * s, fill=hexc("#c1121f")[:3] + (int(255 * (1 - u)),))

def pinch(g, cx, cy, s, sk=0):
    g.line([(cx + 140 * s, cy + 260 * s), (cx + 40 * s, cy + 40 * s)], hexc("#3a86ff"), 34 * s)
    g.ellipse(cx + 10 * s, cy + 30 * s, 34 * s, 26 * s, fill=SKIN[sk], outline=OUTL, w=3 * s)

def kitchen(g, t, faucet=False):
    room(g, t, wall="#fff3d6", floor="#b08968", horizon=600)
    for x in range(0, 560, 60):
        for y in range(0, 420, 60): g.rrect(x - 28, y + 10, x + 28, y + 66, 4, fill=hexc("#ffffff")[:3] + (90,))
    g.rrect(-20, 520, 560, 600, 6, fill=hexc("#adb5bd"), outline=OUTL, w=3)
    g.rrect(60, 470, 230, 520, 10, fill=hexc("#343a40"), outline=OUTL, w=3)
    g.line([(230, 490), (300, 470)], hexc("#343a40"), 14)
    for k in range(3):
        u = (t * 0.8 + k / 3) % 1.0
        g.circle(110 + k * 40, 450 - 80 * u, 14 + 10 * u, fill=(255, 255, 255, int(150 * (1 - u))))
    g.rrect(400, 380, 420, 520, 4, fill=hexc("#ced4da"), outline=OUTL, w=2)
    g.line([(410, 385), (410, 360), (470, 360), (470, 395)], hexc("#ced4da"), 16)
    if faucet:
        for k in range(10):
            yy = 405 + ((t * 300 + k * 30) % 300)
            g.line([(470, yy), (470, yy + 18)], hexc("#8ecae6"), 12)

def hand_burn(g, x, y, s, t, red=1.0, under_water=False):
    g.rrect(x - 160 * s, y - 40 * s, x + 20 * s, y + 40 * s, 30 * s, fill=hexc("#3a86ff"), outline=OUTL, w=3)
    g.ellipse(x + 70 * s, y, 70 * s, 48 * s, fill=SKIN[0], outline=OUTL, w=3)
    for k in range(4): g.rrect(x + 110 * s, y - 40 * s + k * 22 * s, x + 170 * s, y - 22 * s + k * 22 * s, 9 * s, fill=SKIN[0], outline=OUTL, w=2)
    if red > 0: g.ellipse(x + 75 * s, y - 5 * s, 38 * s, 26 * s, fill=hexc("#e63946")[:3] + (int(200 * red),))
    if under_water:
        for k in range(12):
            yy = y - 260 * s + ((t * 400 + k * 40) % 480) * s
            g.line([(x + 80 * s, yy), (x + 80 * s, yy + 25 * s)], hexc("#8ecae6"), 14 * s)

def phone(g, x, y, s, t, on=True, wet=False, rot=0.0):
    g.rrect(x - 70 * s, y - 135 * s, x + 70 * s, y + 135 * s, 22 * s, fill=hexc("#212529"), outline=OUTL, w=4)
    g.rrect(x - 58 * s, y - 118 * s, x + 58 * s, y + 118 * s, 14 * s, fill=hexc("#8ecae6") if on else hexc("#343a40"))
    if on: g.text(x, y - 60 * s, "12:00", 30 * s, fill=WHITE, sw=0.06, shadow=False)
    if wet:
        for k in range(6):
            u = (t * 0.9 + k / 6) % 1.0
            g.ellipse(x - 50 * s + k * 20 * s, y - 100 * s + 220 * u * s, 7 * s, 11 * s, fill=hexc("#8ecae6")[:3] + (int(230 * (1 - u)),), outline=OUTL, w=1.5)

def rice_bowl(g, x, y, s):
    g.ellipse(x, y - 40 * s, 130 * s, 40 * s, fill=WHITE, outline=OUTL, w=3)
    for k in range(30):
        rnd = random.Random(k); g.ellipse(x + rnd.uniform(-110, 110) * s, y - 40 * s + rnd.uniform(-25, 25) * s, 6 * s, 3 * s, fill=hexc("#e9ecef"))
    g.poly([(x - 130 * s, y - 40 * s), (x + 130 * s, y - 40 * s), (x + 90 * s, y + 60 * s), (x - 90 * s, y + 60 * s)], fill=hexc("#e63946"), outline=OUTL, w=3)

def stage(g, t):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#3c096c"))
    for k in range(9):
        a = -1.2 + k * 0.3 + math.sin(t) * 0.05
        g.poly([(270, -40), (270 + math.sin(a) * 900, 1100), (270 + math.sin(a + 0.12) * 900, 1100)], fill=(255, 220, 120, 25))
    g.rrect(-20, 760, 560, 980, 0, fill=hexc("#7b2cbf"))

def doors3(g, t, open_set=(), contents=("🐐", "🚗", "🐐"), y=560, pick=None, t_pick=0.0, highlight=None):
    for k in range(3):
        x = 100 + k * 170
        g.rrect(x - 70, y - 170, x + 70, y + 170, 8, fill=hexc("#240046"), outline=OUTL, w=4)
        if k in open_set:
            draw_emoji(g, contents[k], x, y + 40, 110)
            g.poly([(x - 70, y - 170), (x - 110, y - 150), (x - 110, y + 190), (x - 70, y + 170)], fill=hexc("#e63946"), outline=OUTL, w=3)
        else:
            col = hexc("#e63946") if k != highlight else hexc("#2fbf71")
            g.rrect(x - 62, y - 162, x + 62, y + 162, 6, fill=col, outline=OUTL, w=3)
            g.circle(x + 45, y + 10, 8, fill=YEL, outline=OUTL, w=2)
        g.text(x, y - 205, str(k + 1), 44, fill=WHITE, sw=0.12)
        if pick == k and t >= t_pick:
            draw_emoji(g, "👆", x, y + 230, 70)

def money_pile(g, x, y, n, t):
    for k in range(min(n, 40)):
        rnd = random.Random(k)
        draw_emoji(g, "💵", x + rnd.uniform(-140, 140), y - rnd.uniform(0, 40) - k * 4, 70, rot=rnd.uniform(-20, 20), shadow=False)
