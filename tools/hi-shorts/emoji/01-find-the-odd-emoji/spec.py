exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 3; MUSIC_ROOT = 60; MUSIC_BPM = 118; MOOD = "happy"
CAPSTYLE = "top"
import random as _r

_ec = {}
def emo_px(g, ch, x, y, size):
    px = max(2, int(g.L(size)))
    key = (ch, px)
    if key not in _ec:
        b = emo_base(ch); _ec[key] = b.resize((px, max(2, int(px * b.height / b.width))), Image.LANCZOS)
    im = _ec[key]; X, Y = g.P(x, y)
    g.img.paste(im, (int(X - im.width / 2), int(Y - im.height / 2)), im)

def grid_geom(cols, rows):
    gap = min(460 / cols, 520 / rows)
    x0 = 270 - gap * (cols - 1) / 2; y0 = 555 - gap * (rows - 1) / 2
    return gap, x0, y0

def draw_board(g, t, base, odd, cols, rows, pos):
    gap, x0, y0 = grid_geom(cols, rows)
    g.rrect(x0 - gap * 0.62, y0 - gap * 0.62, x0 + gap * (cols - 0.38), y0 + gap * (rows - 0.38), 26, fill=(255, 255, 255, 235), outline=hexc("#ffd23f"), w=5)
    for r in range(rows):
        for c in range(cols):
            emo_px(g, odd if (r, c) == pos else base, x0 + c * gap, y0 + r * gap, gap * 0.8)
    g.rrect(150, 178, 390, 252, 22, fill=(20, 16, 45, 230), outline=hexc("#ffd23f"), w=3)
    g.text(222, 215, "FIND", 40, fill=hexc("#ffd23f"))
    emo_px(g, odd, 330, 215, 60 * (1 + 0.06 * math.sin(t * 6)))

def make_round(i, base, odd, cols, rows, pos, level, ask_line, rev_line, ask_at=None, pause_pill=False):
    def fn(g, t, a):
        gap, x0, y0 = grid_geom(cols, rows)
        T_ask = A(i, ask_at or f"le:{ask_line}"); T_rev = A(i, f"l:{rev_line}")
        # board
        g.rrect(x0 - gap * 0.62, y0 - gap * 0.62, x0 + gap * (cols - 0.38), y0 + gap * (rows - 0.38), 26,
                fill=(255, 255, 255, 235), outline=hexc("#ffd23f"), w=5)
        rnd = _r.Random(level)
        for r in range(rows):
            for c in range(cols):
                d = -1
                if t < d: continue
                sc = min(1.0, (t - d) / 0.18)
                sc = 1.0 + 0.25 * math.sin(math.pi * sc) if sc < 1 else 1.0
                ch = odd if (r, c) == pos else base
                emo_px(g, ch, x0 + c * gap, y0 + r * gap, gap * 0.8 * sc)
        # header: level + FIND target
        g.rrect(150, 178, 390, 252, 22, fill=(20, 16, 45, 230), outline=hexc("#ffd23f"), w=3)
        g.text(222, 215, "FIND", 40, fill=hexc("#ffd23f"))
        emo_px(g, odd, 330, 215, 60 * (1 + 0.06 * math.sin(t * 6)))
        # timer bar
        if t >= T_ask:
            p = max(0.0, 1 - (t - T_ask) / max(0.1, T_rev - T_ask))
            col = hexc("#3fd17a") if p > 0.5 else (hexc("#ffd23f") if p > 0.25 else hexc("#ff3b3b"))
            g.rrect(70, 872, 470, 900, 14, fill=(255, 255, 255, 50))
            if p > 0.01: g.rrect(70, 872, 70 + 400 * p, 900, 14, fill=col)
            if t < T_rev:
                if pause_pill: pill(g, 270, 838, "PAUSE IF YOU NEED MORE TIME", 27, hexc("#ff3b3b"), t, T_ask)
                else: g.text(270, 840, f"{max(0, T_rev - t):.0f}", 34, fill=col)
        # reveal
        if t >= T_rev:
            k = min(1.0, (t - T_rev) / 0.25)
            g.rrect(x0 - gap * 0.62, y0 - gap * 0.62, x0 + gap * (cols - 0.38), y0 + gap * (rows - 0.38), 26, fill=(10, 8, 25, int(150 * k)))
            ox, oy = x0 + pos[1] * gap, y0 + pos[0] * gap
            emo_px(g, odd, ox, oy, gap * 0.8 * (1 + 0.5 * k))
            rr = gap * (0.75 + 0.06 * math.sin(t * 10)) * (2.4 - 1.4 * k)
            g.circle(ox, oy, rr, outline=hexc("#ff3b3b"), w=7)
        # level dots
        for j in range(4):
            done = j < level - 1 or (j == level - 1 and t >= T_rev)
            g.circle(222 + j * 32, 935, 10, fill=hexc("#3fd17a") if done else (hexc("#ffd23f") if j == level - 1 else (255, 255, 255, 70)))
    return fn

def outro(g, t, a):
    if t >= A(4, "l:3"):
        draw_board(g, t, "🍎", "🍅", 6, 6, (4, 1)); return
    # quick recap grid of the 4 odd ones
    for j, ch in enumerate(["🍅", "🙃", "😑", "🕓"]):
        d = a + j * 0.18
        if t < d: continue
        sc = pop(t, d)
        x = 150 + (j % 2) * 240; y = 380 + (j // 2) * 215
        g.rrect(x - 100, y - 95, x + 100, y + 95, 26, fill=(255, 255, 255, 235), outline=hexc("#ffd23f"), w=4)
        emo_px(g, ch, x, y - 8, 120 * sc)
        g.text(x, y + 70, f"LEVEL {j + 1}", 26, fill=hexc("#7a4cff"), shadow=False)

BGR = ("#1b1040", "#3a1a6e")
SCENES = [
 dict(bg=BGR, fx=["rays"], items=[dict(k="custom", fn=make_round(0, "🍎", "🍅", 6, 6, (4, 1), 1, 1, 2, ask_at="s+0.15"))],
      sfx=[("ticking", "s+0.15", "l:2"), ("ding", "l:2")]),
 dict(bg=BGR, fx=["rays"], items=[dict(k="custom", fn=make_round(1, "🙂", "🙃", 6, 7, (2, 4), 2, 0, 1))],
      sfx=[("ticking", "le:0", "l:1"), ("ding", "l:1")]),
 dict(bg=BGR, fx=["rays"], items=[dict(k="custom", fn=make_round(2, "😐", "😑", 7, 8, (5, 2), 3, 0, 1))],
      sfx=[("ticking", "le:0", "l:1"), ("ding", "l:1")]),
 dict(bg=("#2a0a2e", "#5a1040"), fx=["rays"], items=[dict(k="custom", fn=make_round(3, "🕐", "🕓", 7, 8, (5, 5), 4, 1, 2, pause_pill=True)),
      dict(k="stamp", text="FINAL LEVEL", y=860, size=50, at="s", until="l:1")],
      sfx=[("ticking", "le:1", "l:2"), ("ding", "l:2"), ("hit", "l:2")]),
 dict(bg=BGR, fx=["rays"], items=[dict(k="custom", fn=outro),
      dict(k="title", text="HOW MANY DID YOU GET?", y=215, size=40, color="#ffffff", at="s", until="l:3"),
      dict(k="pill", text="COMMENT YOUR SCORE: _/4", y=815, size=32, color="#ff3b3b", at="l:1", until="l:3"),
      dict(k="pill", text="FOLLOW FOR HARDER ONES", y=895, size=30, color="#7a4cff", at="l:2", until="l:3", pulse=True)]),
]
