import json as _j
TWIST_SCENE = 1; MUSIC_ROOT = 62; MUSIC_BPM = 140; MOOD = "happy"
RACE = _j.load(open("race.json")); CRS = RACE["course"]; FR = RACE["frames"]; FIN = CRS["finish"]
BALLS = [("🐙", "#ff6b9d", "OCTOPUS"), ("🐧", "#4dabf7", "PENGUIN"), ("🐘", "#adb5bd", "ELEPHANT"), ("🐦‍⬛", "#845ef7", "CROW")]
T0 = starts[1]; RB = 24
def rf(t):
    k = int((t - T0) * 30)
    return FR[max(0, min(len(FR) - 1, k))]
# smoothed camera (world y at screen y=500)
CAM = []; c = CRS["start_y"]
for f in FR:
    lead = max(min(p[1], FIN + 40) for p in f); c += (lead - c) * 0.2; CAM.append(c)
def cam(t):
    if t < T0: return CRS["start_y"]
    k = int((t - T0) * 30); return CAM[max(0, min(len(CAM) - 1, k))]
SY = 500
def race_draw(g, t, a):
    cy = cam(t)
    W2 = lambda y: y - cy + SY
    # moving stripes for speed feel
    for k in range(-2, 14):
        yy = (k * 90 - cy * 0.6) % 1260 - 150
        g.rrect(0, yy, 540, yy + 40, 0, fill=(255, 255, 255, 18))
    # finish line (checkered)
    fy = W2(FIN + RB)
    if -40 < fy < 1000:
        for k in range(18):
            for r_ in range(2):
                col = (255, 255, 255, 255) if (k + r_) % 2 == 0 else (29, 26, 43, 255)
                g.rrect(k * 30, fy + r_ * 14, k * 30 + 30, fy + r_ * 14 + 14, 0, fill=col)
    for (x0, y0, x1, y1) in CRS["segs"]:
        if x0 == x1: continue
        if max(W2(y0), W2(y1)) < -60 or min(W2(y0), W2(y1)) > 1020: continue
        g.line([(x0, W2(y0)), (x1, W2(y1))], OUTL, 14)
        g.line([(x0, W2(y0)), (x1, W2(y1))], hexc("#ffd23f"), 8)
    rt = max(0.0, t - T0)
    for (sx, sy0, L, w, th0) in CRS.get("spins", []):
        sy = W2(sy0)
        if -120 < sy < 1080:
            th = th0 + w * rt; ca, sa = math.cos(th), math.sin(th)
            g.line([(sx - L * ca, sy - L * sa), (sx + L * ca, sy + L * sa)], OUTL, 18)
            g.line([(sx - L * ca, sy - L * sa), (sx + L * ca, sy + L * sa)], hexc("#2fbf71"), 11)
            g.circle(sx, sy, 10, fill=hexc("#ffffff"), outline=OUTL, w=3)
    for (px, py, pr) in CRS["pegs"]:
        sy = W2(py)
        if -50 < sy < 1010:
            sphere(g, px, sy, pr, hexc("#ff7a3b") if pr > 20 else hexc("#ffffff"))
    # gate
    if t < T0:
        gy = W2(CRS["start_y"]) + RB + 4
        g.rrect(20, gy, 520, gy + 12, 6, fill=hexc("#ff3b3b"), outline=OUTL, w=3)
    f = rf(t)
    for i, (ch, col, nm) in enumerate(BALLS):
        x, y, ang = f[i]
        if t < T0: x += math.sin(t * 9 + i) * 3
        sy = W2(y)
        s_ = 1.75 if t < T0 else 1.75 - 0.2 * smooth(prog(t, T0, T0 + 0.6))
        if -60 < sy < 1020:
            g.circle(x, sy, (RB + 2) * s_, fill=hexc(col), outline=OUTL, w=3)
            draw_emoji(g, ch, x, sy, 38 * s_, rot=ang, shadow=False)
            if t < T0:
                g.text(x, sy + 30 * s_ + 16, nm, 21, fill=WHITE, shadow=False, sw=0.25)
    # live leaderboard
    if t >= T0 - 0.01:
        prog_ = [(RACE["fins"][i] if RACE["fins"][i] is not None and (t - T0) >= RACE["fins"][i] else 999, -min(f[i][1], FIN)) for i in range(4)]
        order = sorted(range(4), key=lambda i: prog_[i])
        g.rrect(40, 92, 500, 172, 20, fill=(10, 8, 25, 190), outline=(255, 255, 255, 110), w=2)
        for r_, i in enumerate(order):
            x = 95 + r_ * 115
            g.text(x - 32, 132, str(r_ + 1), 28, fill=hexc("#ffd23f") if r_ == 0 else WHITE, shadow=False, sw=0.2)
            g.circle(x + 14, 132, 30, fill=hexc(BALLS[i][1]), outline=OUTL, w=3)
            draw_emoji(g, BALLS[i][0], x + 14, 132, 44, shadow=False)
        li = order[0]; lx, ly = f[li][0], W2(f[li][1])
        if -40 < ly < 1000 and (t - T0) < RACE["fins"][0] + 0.05 if False else (t - T0) < min(RACE["fins"]) + 0.05:
            draw_emoji(g, "👑", lx, ly - 52, 38, rot=math.sin(t * 6) * 8, shadow=False)
# sfx from sim
for k, (tl, i) in enumerate(RACE["leads"]):
    ev(T0 + tl, "pop")
ev(T0, "whoosh"); ev(T0 + min(RACE["fins"]) - 3.0, "riser", 3.0)
ev(T0 + min(x for x in RACE["fins"] if x is not None), "ding"); ev(T0 + min(x for x in RACE["fins"] if x is not None), "clap")
SCENES = [
 dict(bg=("#ff9ac1", "#7a4cff"), fx=[], items=[
   dict(k="custom", fn=race_draw, at="s"),
   dict(k="title", text="PICK ONE.", y=200, size=84, color="#ffffff", at="s", nopop=True, sfx=False),
   dict(k="title", text="QUICK!", y=285, size=84, color="#ffd23f", at="s", nopop=True, sfx=False),
   dict(k="emoji", ch="👇", x=270, y=380, size=70, at="s", anim=["bounce"]),
 ]),
 dict(bg=("#4dabf7", "#1d3a8a"), fx=[], items=[
   dict(k="custom", fn=race_draw, at="s"),
   dict(k="emoji", ch="🏁", x=270, y=300, size=130, at="s", until="s+0.9", anim=["pop", "wobble"]),
 ]),
 dict(bg=("#ffd23f", "#ff7a3b"), fx=["confetti"], items=[
   dict(k="emoji", ch="🏆", x=270, y=300, size=120, at="s", anim=["pop", "bounce"]),
   dict(k="emoji", ch="🐙", x=270, y=470, size=200, at="s", anim=["pop", "wobble"]),
   dict(k="emoji", ch="🐧", x=440, y=560, size=90, at="s+0.3", anim=["pop", "shake"]),
   dict(k="pill", text="OCTOPUS WINS BY A TENTACLE!", y=200, size=36, color="#ff6b9d", at="s", pulse=True),
   dict(k="pill", text="LIKE IF YOURS WON", y=640, size=40, color="#ff3b3b", at="s+0.2", pulse=True),
   dict(k="pill", text="COMMENT IF IT GOT ROBBED", y=705, size=32, color="#1d1a2b", at="s+0.5", pulse=True),
   dict(k="pill", text="FOLLOW FOR THE REMATCH", y=765, size=28, color="#7a4cff", at="w:follow", pulse=True, sfx="ding"),
 ]),
]
