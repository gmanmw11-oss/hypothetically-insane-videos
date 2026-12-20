exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 55; MUSIC_BPM = 124

OPTS = [("🎂", "UNDER 10%", hexc("#e63946")), ("🎉", "ABOUT 50%", hexc("#2fbf71")), ("🎈", "99%", hexc("#7a4cff"))]
def DIM(g, t): classroom(g, t, board_text=""); dim(g)
def close(g, t):
    classroom(g, t, board_text=""); dim(g, 80); face_big(g, 270, 600, 1.05, t, mood="scared", water=False, shirt=hexc("#2fbf71"))
    draw_emoji(g, "🎂", 110, 360, 100); draw_emoji(g, "🎂", 430, 360, 100); g.text(270, 360, "=?", 50, fill=WHITE, sw=0.12)
def friend(g, t):
    classroom(g, t, board_text=""); classroom_kids(g, t, mood="happy")
def pairs_web(g, t, n, frac, cx=270, cy=560, r=200):
    pts = [(cx + r * math.cos(2 * math.pi * k / n - 1.57), cy + r * math.sin(2 * math.pi * k / n - 1.57)) for k in range(n)]
    allp = [(a, b) for a in range(n) for b in range(a + 1, n)]
    m = int(len(allp) * clamp(frac))
    for (a_, b_) in allp[:m]: g.line([pts[a_], pts[b_]], (255, 210, 63, 120), 2)
    for k, p in enumerate(pts): g.circle(*p, 13, fill=hexc(["#e63946", "#3a86ff", "#2fbf71", "#ff7a3b", "#7a4cff"][k % 5]), outline=OUTL, w=2)
    return m
def w1(g, t):
    classroom(g, t, board_text=""); dim(g, 90)
    u = sp(t, 2, "w:any", "e"); pairs_web(g, t, 23, 0.04 if t < A(2, "w:any") else 0.04 + 0.96 * u)
    if t < A(2, "w:any"): g.text(270, 860, "YOU vs 22", 44, fill=WHITE, sw=0.12)
    else: g.text(270, 860, "EVERYONE vs EVERYONE", 36, fill=hexc("#ffd23f"), sw=0.12)
def w2(g, t):
    classroom(g, t, board_text=""); dim(g, 90)
    pairs_web(g, t, 57, sp(t, 3, "l:1", "e"), r=220)
    g.text(270, 860, "57 KIDS = 99%", 44, fill=hexc("#ffd23f"), sw=0.12)
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < l1: right_cards(g, t, DIM, OPTS, 1, A(4, "w:fifty"))
    else:
        classroom(g, t, board_text=""); dim(g, 90)
        m = pairs_web(g, t, 23, sp(t, 4, "l:1", "w:pairs+0.3"))
        g.text(270, 860, f"{m} PAIRS", 50, fill=hexc("#ffd23f"), sw=0.12)
def meter(g, t, v, y=420):
    g.rrect(70, y - 40, 470, y + 40, 20, fill=WHITE, outline=OUTL, w=4)
    if v > 0.01: g.rrect(76, y - 34, 76 + 388 * v, y + 34, 16, fill=hexc("#2fbf71"))
def s5(g, t, a):
    l1, mt = A(5, "l:1"), A(5, "w:match")
    classroom(g, t, board_text=""); dim(g, 90)
    v = 0.507 + (0.970 - 0.507) * smooth(sp(t, 5, "s", "w:ninety")) if t < l1 else 0.970 + 0.0292 * smooth(sp(t, 5, "l:1", "w:point"))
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
