exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 3; MUSIC_ROOT = 60; MUSIC_BPM = 118; MOOD = "happy"
CAPSTYLE = "top"
COLS = "ABCDEFGHIJK"

_ec = {}
def emo_px(g, ch, x, y, size):
    px = max(2, int(g.L(size))); key = (ch, px)
    if key not in _ec:
        b = emo_base(ch); _ec[key] = b.resize((px, max(2, int(px * b.height / b.width))), Image.LANCZOS)
    im = _ec[key]; X, Y = g.P(x, y)
    g.img.paste(im, (int(X - im.width / 2), int(Y - im.height / 2)), im)

def grid_geom(cols, rows):
    gap = min(450 / cols, 535 / rows)
    x0 = 287 - gap * (cols - 1) / 2; y0 = 572 - gap * (rows - 1) / 2
    return gap, x0, y0

def draw_board(g, t, base, odd, cols, rows, pos, level):
    gap, x0, y0 = grid_geom(cols, rows)
    bx0, by0 = x0 - gap * 0.55, y0 - gap * 0.55
    bx1, by1 = x0 + gap * (cols - 0.45), y0 + gap * (rows - 0.45)
    g.rrect(bx0, by0, bx1, by1, 20, fill=(255, 255, 255, 240), outline=hexc("#ffd23f"), w=5)
    for c in range(cols):
        g.text(x0 + c * gap, by0 - 19, COLS[c], 30, fill=hexc("#ffd23f"), sw=0.22)
    for r in range(rows):
        g.text(bx0 - 19, y0 + r * gap, str(r + 1), 27 if r < 9 else 22, fill=hexc("#ffd23f"), sw=0.22)
    for r in range(rows):
        for c in range(cols):
            emo_px(g, odd if (r, c) == pos else base, x0 + c * gap, y0 + r * gap, gap * 0.8)
    g.rrect(150, 172, 390, 236, 22, fill=(20, 16, 45, 230), outline=hexc("#ffd23f"), w=3)
    g.text(222, 204, "FIND", 38, fill=hexc("#ffd23f"))
    emo_px(g, odd, 330, 204, 54 * (1 + 0.06 * math.sin(t * 6)))
    for j in range(4):
        g.circle(222 + j * 32, 945, 10, fill=hexc("#3fd17a") if j < level - 1 else (hexc("#ffd23f") if j == level - 1 else (255, 255, 255, 70)))

def draw_covered(g, t, cols, rows, level, target):
    gap, x0, y0 = grid_geom(cols, rows)
    bx0, by0 = x0 - gap * 0.55, y0 - gap * 0.55
    bx1, by1 = x0 + gap * (cols - 0.45), y0 + gap * (rows - 0.45)
    g.rrect(bx0, by0, bx1, by1, 20, fill=(40, 30, 90, 240), outline=hexc("#ffd23f"), w=5)
    for c in range(cols):
        g.text(x0 + c * gap, by0 - 19, COLS[c], 30, fill=hexc("#ffd23f"), sw=0.22)
    for r in range(rows):
        g.text(bx0 - 19, y0 + r * gap, str(r + 1), 27 if r < 9 else 22, fill=hexc("#ffd23f"), sw=0.22)
        for c in range(cols):
            g.rrect(x0 + c * gap - gap * 0.4, y0 + r * gap - gap * 0.4, x0 + c * gap + gap * 0.4, y0 + r * gap + gap * 0.4, 8, fill=(90, 70, 170, 255))
    g.rrect(120, 510, 420, 630, 26, fill=(20, 16, 45, 235), outline=hexc("#ffd23f"), w=4)
    g.text(270, 570, "GET READY", 46 * (1 + 0.04 * math.sin(t * 6)), fill=hexc("#ffd23f"))
    g.rrect(150, 172, 390, 236, 22, fill=(20, 16, 45, 230), outline=hexc("#ffd23f"), w=3)
    g.text(222, 204, "FIND", 38, fill=hexc("#ffd23f"))
    if target: emo_px(g, target, 330, 204, 54 * (1 + 0.06 * math.sin(t * 6)))
    for j in range(4):
        g.circle(222 + j * 32, 945, 10, fill=hexc("#3fd17a") if j < level - 1 else (hexc("#ffd23f") if j == level - 1 else (255, 255, 255, 70)))

def make_round(i, base, odd, cols, rows, pos, level, ask_line, hint=None, clue=None):
    def fn(g, t, a):
        T_ask = A(i, f"le:{ask_line}"); T_end = A(i, "e-0.7")
        if t < T_ask:
            draw_covered(g, t, cols, rows, level, odd if t >= A(i, f"l:{ask_line}") else None)
            return
        draw_board(g, t, base, odd, cols, rows, pos, level)
        if t >= T_ask:
            p = max(0.0, 1 - (t - T_ask) / max(0.1, T_end - T_ask))
            col = hexc("#3fd17a") if p > 0.5 else (hexc("#ffd23f") if p > 0.25 else hexc("#ff3b3b"))
            g.rrect(70, 902, 470, 924, 11, fill=(255, 255, 255, 50))
            if p > 0.01: g.rrect(70, 902, 70 + 400 * p, 924, 11, fill=col)
        T_mid = (T_ask + T_end) / 2
        if hint and t >= A(i, f"l:{ask_line}") and t < T_mid:
            pill(g, 270, 866, hint, 24, hexc("#7a4cff"), t, A(i, f"l:{ask_line}"))
        if clue and T_mid <= t < T_end:
            pill(g, 270, 866, "HINT: " + clue, 28, hexc("#ff8c1a"), t, T_mid)
        if t >= T_end:
            stamp(g, 270, 866, "TIME! LOCK IT IN", t, T_end, 44, col=hexc("#ff3b3b"))
    return fn

def outro(g, t, a):
    if t >= A(4, "e-0.6"):
        draw_covered(g, t, 7, 8, 1, None); return
    g.rrect(70, 290, 470, 620, 28, fill=(255, 255, 255, 240), outline=hexc("#ffd23f"), w=5)
    for j, ch in enumerate(["🍎", "😺", "🙈", "😯"]):
        y = 335 + j * 80
        if j == 3: g.rrect(84, y - 36, 456, y + 36, 16, fill=(255, 225, 225, 255), outline=hexc("#ff3b3b"), w=4)
        emo_px(g, ch, 140, y, 58)
        g.text(250, y, f"LEVEL {j + 1}:", 30, fill=hexc("#2b2d42"), shadow=False, sw=0.0)
        g.rrect(345, y - 26, 430, y + 26, 12, fill=(235, 235, 245, 255), outline=hexc("#7a4cff"), w=3)
        g.text(387, y, "??", 28, fill=hexc("#7a4cff"), shadow=False, sw=0.0)

BGR = ("#1b1040", "#3a1a6e")
SCENES = [
 dict(bg=BGR, fx=["rays"], items=[dict(k="custom", fn=make_round(0, "🍅", "🍎", 7, 8, (5, 2), 1, 2, hint="LETTER + NUMBER  ·  LIKE B7"))],
      sfx=[("ticking", "le:2", "e-0.7"), ("hit", "e-0.7")]),
 dict(bg=BGR, fx=["rays"], items=[dict(k="custom", fn=make_round(1, "😸", "😺", 8, 9, (2, 6), 2, 0))],
      sfx=[("ticking", "le:0", "e-0.7"), ("hit", "e-0.7")]),
 dict(bg=BGR, fx=["rays"], items=[dict(k="custom", fn=make_round(2, "🙉", "🙈", 8, 10, (7, 1), 3, 0))],
      sfx=[("ticking", "le:0", "e-0.7"), ("hit", "e-0.7")]),
 dict(bg=("#2a0a2e", "#5a1040"), fx=["rays"], items=[dict(k="custom", fn=make_round(3, "😮", "😯", 9, 11, (9, 6), 4, 0, hint="FINAL LEVEL"))],
      sfx=[("ticking", "le:0", "e-0.7"), ("hit", "e-0.7")]),
 dict(bg=BGR, fx=["rays"], items=[dict(k="custom", fn=outro),
      dict(k="title", text="WHERE WAS LEVEL 4?", y=215, size=44, color="#ffffff", at="s", until="e-0.6"),
      dict(k="pill", text="COMMENT IT  ·  LIKE B7", y=690, size=32, color="#ff3b3b", at="s", until="e-0.6"),
      dict(k="pill", text="BONUS: ALL 4", y=770, size=28, color="#7a4cff", at="l:1", until="e-0.6"),
      dict(k="pill", text="FOLLOW FOR MORE PUZZLES", y=850, size=30, color="#ffd23f", at="l:2", until="e-0.6", pulse=True)]),
]
