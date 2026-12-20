exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 55; MUSIC_BPM = 124

OPTS = [("🙃", "HEAD BACK", hexc("#e63946")), ("🤏", "LEAN + PINCH", hexc("#2fbf71")), ("🛌", "LIE DOWN", hexc("#7a4cff"))]
def nosebleed(g, cx, cy, s, t):
    g.ellipse(cx, cy + 22 * s, 22 * s, 15 * s, fill=hexc("#f4a261"), outline=OUTL, w=3 * s)
    for side in (-1, 1):
        x = cx + side * 9 * s
        g.line([(x, cy + 30 * s), (x + side * 22 * s, cy + 48 * s), (x + side * 36 * s, cy + 100 * s), (x + side * 32 * s, cy + 130 * s)], hexc("#c1121f"), 11 * s)
        for k in range(2):
            u = (t * 1.4 + k * 0.5 + (side + 1) * 0.2) % 1.0
            g.circle(x + side * 30 * s, cy + (110 + 160 * u) * s, 9 * s, fill=hexc("#c1121f")[:3] + (int(255 * (1 - u)),))
def DIM(g, t): room(g, t, wall="#cde7f0", floor="#a47551"); dim(g)
def close(g, t):
    room(g, t, wall="#cde7f0", floor="#a47551"); face_big(g, 270, 540, 1.15, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
    nosebleed(g, 270, 540, 1.15, t)
def friend(g, t):
    room(g, t, wall="#cde7f0", floor="#a47551")
    kid(g, 160, 900, 1.8, hexc("#3a86ff"), t, mood="scared")
    kid(g, 390, 900, 1.8, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1)
def w1(g, t):
    room(g, t, wall="#cde7f0", floor="#a47551")
    side_head(g, 250, 470, 1.05, t, tilt=-0.5, blood=sp(t, 2, "w:blood", "w:throat") * 0.7 + 0.3 * sp(t, 2, "w:throat", "w:up"))
    if t > A(2, "w:up"): draw_emoji(g, "🤢", 430, 330, 110)
def w2(g, t):
    room(g, t, wall="#cde7f0", floor="#a47551"); g.rrect(20, 600, 540, 700, 20, fill=hexc("#7a4cff"), outline=OUTL, w=3)
    side_head(g, 330, 520, 0.9, t, lying=True, blood=sp(t, 3, "l:1", "w:throat"))
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < A(4, "w:sit"): right_cards(g, t, DIM, OPTS, 1, A(4, "w:answer"))
    else:
        room(g, t, wall="#cde7f0", floor="#a47551")
        u = 1.0; ln, tl = 0.22 * u, 0.25 * u
        side_head(g, 190, 450, 1.0, t, tilt=tl, lean=ln)
        nx, ny = side_point(190, 450, 1.0, 150, -92, tl, ln)
        if t > A(4, "w:pinch"): draw_emoji(g, "🤏", nx + 10, ny + 5, 100)
        else:
            for k in range(2):
                v = (t * 1.3 + k * 0.5) % 1.0; g.circle(nx, ny + 20 + 200 * v, 9, fill=hexc("#c1121f")[:3] + (int(255 * (1 - v)),))
        if t > A(4, "w:breathe"): flow_arrows(g, t, nx - 30, ny + 70, nx + 70, ny + 110, n=2)
def s5(g, t, a):
    l1, sf = A(5, "l:1"), A(5, "w:stopped")
    room(g, t, wall="#cde7f0", floor="#a47551")
    if t < l1:
        side_head(g, 170, 470, 0.85, t, tilt=0.25, lean=0.22)
        nx, ny = side_point(170, 470, 0.85, 150, -92, 0.25, 0.22); draw_emoji(g, "🤏", nx + 8, ny + 4, 85)
        stopwatch(g, 400, 800, 85, "10-15 MIN", sp(t, 5, "w:hold", "l:1"), hexc("#2fbf71"))
    elif t < sf:
        face_big(g, 270, 560, 1.0, t, mood="calm", water=False, shirt=hexc("#3a86ff"))
        stopwatch(g, 110, 330, 60, "20+ MIN", 1.0, hexc("#e63946")); draw_emoji(g, "🏥", 440, 330, 110)
    else:
        face_big(g, 270, 560, 1.1, t, mood="happy", water=False, shirt=hexc("#3a86ff"))
        draw_emoji(g, "🧻", 430, 820, 90)
SCENES = [
 hook_scene(close, friend, "SUDDEN NOSEBLEED?", "TILT YOUR HEAD BACK!!", bx=290, by=520, bw=380, tail=(380, 610)),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="DOWN YOUR THROAT", pill_at="w:throat", sfx=[("gulp", "w:swallowing")]),
 wrong_scene(3, DIM, OPTS, 2, w2, stamp="SAME PROBLEM", pill="STILL INTO YOUR THROAT", sfx=[("gulp", "w:throat")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:answer"), dict(k="title", text="SIT UP + LEAN FORWARD!", y=250, size=50, color="#2fbf71", at="w:sit", until="l:1"), dict(k="pill", text="PINCH THE SOFT PART", y=230, size=32, color="#2fbf71", at="w:pinch", until="w:breathe"), dict(k="pill", text="BREATHE THROUGH MOUTH", y=230, size=30, color="#2fbf71", at="w:breathe")], sfx=[("ding", "w:answer"), ("ding", "w:pinch")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="DON'T LET GO TO CHECK", y=230, size=30, color="#ff7a3b", at="w:check", until="l:1"), dict(k="pill", text="20+ MIN? GET HELP", y=230, size=34, color="#e63946", at="l:1", until="w:stopped"), dict(k="stamp", text="STOPPED!", y=330, size=84, color="#2fbf71", at="w:stopped")], sfx=[("ticking", "w:hold", 2.5), ("ding", "w:stopped"), ("relief", "w:stopped")]),
 end_scene(6, DIM, OPTS, "HEAD BACK!!"),
]
