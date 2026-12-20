
# ================= JUPITER: scene library =================
SKY = hexc("#05040f")
rs = random.Random(42)
STARS = [(rs.uniform(0, 540), rs.uniform(0, 960), rs.uniform(0.6, 2.0), rs.uniform(0, 6.28)) for _ in range(170)]

def stars(g, t, drift=0.0):
    for (x, y, r, ph) in STARS:
        yy = (y - t * drift) % 960
        a = int(140 + 110 * math.sin(t * 2 + ph))
        g.circle(x, yy, r, fill=(255, 255, 255, a))

BANDS = [(-1.0, -0.78, "#c9a27a"), (-0.78, -0.55, "#f3e0c2"), (-0.55, -0.35, "#b9773f"), (-0.35, -0.12, "#f6e7cf"),
         (-0.12, 0.08, "#c98a52"), (0.08, 0.3, "#f1dcbc"), (0.3, 0.5, "#a9643a"), (0.5, 0.72, "#ecd3ae"), (0.72, 1.0, "#c19a74")]

def seg(cx, cy, r, y0, y1, n=18):
    right = [(cx + r * math.sqrt(max(0, 1 - v * v)), cy + r * v) for v in np.linspace(y0, y1, n)]
    left = [(cx - r * math.sqrt(max(0, 1 - v * v)), cy + r * v) for v in np.linspace(y1, y0, n)]
    return right + left

def jupiter(g, x, y, r, t, spot=True, glow=True):
    if glow:
        for k in range(4): g.circle(x, y, r * (1.04 + k * 0.03), fill=(255, 190, 120, 18))
    for (a, b, c) in BANDS:
        g.poly(seg(x, y, r, a, b), fill=hexc(c))
    # wavy streaks
    for k, v in enumerate((-0.45, -0.02, 0.4, 0.62)):
        pts = []
        for u in np.linspace(-0.95, 0.95, 26):
            xx = x + u * r * math.sqrt(max(0, 1 - v * v)); yy = y + r * v + math.sin(u * 9 + t * 0.8 + k) * r * 0.012
            pts.append((xx, yy))
        g.line(pts, (255, 255, 255, 70), max(1.0, r * 0.012))
    if spot:
        sx = x + r * (0.28 + 0.05 * math.sin(t * 0.2)); sy = y + r * 0.38
        sw = r * 0.2 * math.sqrt(max(0, 1 - ((sx - x) / r) ** 2))
        g.ellipse(sx, sy, sw, r * 0.11, fill=hexc("#c8452e"), outline=hexc("#8c2a1e"), w=max(1, r * 0.01))
        g.ellipse(sx - sw * 0.15, sy - r * 0.02, sw * 0.55, r * 0.05, fill=hexc("#e2694a"))
    g.ellipse(x + r * 0.3, y + r * 0.22, r * 0.85, r * 0.85, fill=(40, 10, 0, 70))
    g.ellipse(x - r * 0.38, y - r * 0.42, r * 0.32, r * 0.2, fill=(255, 255, 255, 55))
    g.circle(x, y, r, outline=(60, 30, 10, 200), w=max(1.5, r * 0.012))

def astronaut(g, x, y, s, ang, t, flail=1.0, sy=1.0, crack=0.0, visor=hexc("#ffb43b")):
    ca, sa = math.cos(ang), math.sin(ang)
    def R(px, py):
        py *= sy
        return (x + (px * ca - py * sa) * s, y + (px * sa + py * ca) * s)
    f = flail
    limbs = [((-14, -12), (-34, -24 - 10 * math.sin(t * 7) * f), (-46, -10 - 14 * math.sin(t * 7 + 1) * f)),
             ((14, -12), (34, -26 + 10 * math.sin(t * 6 + 2) * f), (48, -42 + 12 * math.sin(t * 6) * f)),
             ((-8, 22), (-18, 44 + 6 * math.sin(t * 5) * f), (-14 - 10 * math.sin(t * 5 + 1) * f, 64)),
             ((8, 22), (22, 42 + 6 * math.sin(t * 5 + 2) * f), (30 + 8 * math.sin(t * 5) * f, 60))]
    # backpack
    g.line([R(0, -20), R(0, 16)], OUTL, 40 * s); g.line([R(0, -20), R(0, 16)], hexc("#9aa3b8"), 34 * s)
    for a, b, c in limbs:
        g.line([R(*a), R(*b), R(*c)], OUTL, 17 * s)
        g.line([R(*a), R(*b), R(*c)], hexc("#f2f4fa"), 12 * s)
        g.circle(*R(*c), 6.5 * s, fill=hexc("#e05a3a"), outline=OUTL, w=1.6 * s)
    g.line([R(0, -18), R(0, 22)], OUTL, 34 * s); g.line([R(0, -18), R(0, 22)], hexc("#ffffff"), 29 * s)
    g.line([R(5, -16), R(5, 20)], (180, 190, 215, 160), 9 * s)
    cx, cy = R(-3, 0); g.rrect(cx - 7 * s, cy - 5 * s, cx + 7 * s, cy + 5 * s, 2 * s, fill=hexc("#3fa7ff"), outline=OUTL, w=1.2 * s)
    hx, hy = R(0, -38)
    sphere(g, hx, hy, 21 * s, hexc("#f2f4fa"))
    vx, vy = R(2, -38)
    g.ellipse(vx, vy, 14 * s, 10 * s, fill=visor, outline=OUTL, w=1.8 * s)
    g.ellipse(vx - 5 * s, vy - 4 * s, 5 * s, 2.5 * s, fill=(255, 255, 255, 170))
    if crack > 0:
        pts = [(vx - 9 * s, vy - 6 * s), (vx - 3 * s, vy - 1 * s), (vx - 6 * s, vy + 4 * s), (vx + 2 * s, vy + 3 * s), (vx + 9 * s, vy + 8 * s)]
        n = max(2, int(len(pts) * crack)); g.line(pts[:n], WHITE, 1.6 * s)
        if crack > 0.6: g.line([(vx - 3 * s, vy - 1 * s), (vx + 4 * s, vy - 8 * s)], WHITE, 1.3 * s)

def clouds(g, t, cols, n=26, speed=260, seed=1, size=(40, 90), alpha=255, sideways=0.0):
    rnd = random.Random(seed)
    for k in range(n):
        x0 = rnd.uniform(-60, 600); y0 = rnd.uniform(0, 1300); r = rnd.uniform(*size); c = hexc(rnd.choice(cols))
        yy = (y0 - t * speed * (0.7 + r / size[1] * 0.6)) % 1300 - 170
        xx = (x0 + t * sideways * (0.7 + r / size[1])) % 700 - 80
        g.ellipse(xx, yy, r * 1.6, r * 0.55, fill=c[:3] + (alpha,))
        g.ellipse(xx - r * 0.3, yy - r * 0.18, r * 0.9, r * 0.35, fill=shade(c, 1.12)[:3] + (alpha,))

def speedlines(g, t, n=22, speed=1400, col=(255, 255, 255, 70), seed=3, horiz=False):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(0, 540); y0 = rnd.uniform(0, 1400); ln = rnd.uniform(60, 180)
        y = (y0 - t * speed) % 1400 - 200
        if horiz: g.line([(y * 0.4 - 100, x * 1.7), (y * 0.4 - 100 + ln, x * 1.7)], col, 2)
        else: g.line([(x, y), (x, y + ln)], col, 2)

def lightning(g, x, y, h, seed, t, t0, dur=0.18):
    if not (t0 <= t < t0 + dur): return
    rnd = random.Random(seed); pts = [(x, y)]
    for k in range(9): pts.append((pts[-1][0] + rnd.uniform(-22, 22), y + h * (k + 1) / 9))
    g.line(pts, (190, 220, 255, 90), 14); g.line(pts, (255, 255, 255, 255), 4)
    g.d.rectangle([0, 0, W * K, H * K], fill=(255, 255, 255, 60))

def thermometer(g, x, y, h, frac, col, label, t, t0):
    sc = pop(t, t0)
    if sc <= 0: return
    hh = h * sc
    g.rrect(x - 16, y - hh, x + 16, y, 16, fill=WHITE, outline=OUTL, w=3)
    g.rrect(x - 8, y - 12 - (hh - 30) * frac, x + 8, y, 8, fill=col)
    g.circle(x, y + 10, 26 * sc, fill=col, outline=OUTL, w=3)
    g.ellipse(x - 8, y + 2, 7, 5, fill=(255, 255, 255, 150))
    g.text(x, y - hh - 32, label, 30, fill=col if col != WHITE else WHITE, stroke=OUTL, scale=sc)

def gauge(g, x, y, r, frac, t, t0, label="PRESSURE"):
    sc = pop(t, t0)
    if sc <= 0: return
    R2 = r * sc
    g.circle(x, y, R2 + 10, fill=hexc("#1d1a2b"))
    for k, c in enumerate(("#3fd17a", "#ffd23f", "#ff8a1a", "#ff2b2b")):
        a0 = 180 + k * 45; a1 = a0 + 45
        bb = [*g.P(x - R2 * 0.86, y - R2 * 0.86), *g.P(x + R2 * 0.86, y + R2 * 0.86)]
        g.d.arc(bb, a0, a1, fill=hexc(c), width=int(g.L(R2 * 0.18)))
    a = math.radians(180 + 180 * frac + math.sin(t * 40) * 2 * frac)
    g.line([(x, y), (x + math.cos(a) * R2 * 0.8, y + math.sin(a) * R2 * 0.8)], WHITE, 5)
    g.circle(x, y, 10, fill=RED, outline=WHITE, w=2)
    g.text(x, y + R2 * 0.42, label, 20, fill=WHITE, scale=sc, shadow=False)

def earth_icon(g, x, y, r, t=0): earth(g, x, y, r, t)

# ---------- HUD: depth / temperature / suit integrity ----------
KEYS = None
def hud_keys():
    return [(starts[2], 0, -145, 100), (starts[4], 50, -100, 86), (le(4, 1), 150, 150, 66), (starts[6], 1000, 1700, 38),
            (starts[7], 15000, 8000, 14), (starts[8], 70000, 20000, 0)]
def hud_vals(t):
    ks = hud_keys()
    if t <= ks[0][0]: return ks[0][1:]
    for a, b in zip(ks, ks[1:]):
        if t <= b[0]:
            u = smooth((t - a[0]) / (b[0] - a[0]))
            d = math.exp(math.log(max(a[1], 1)) + (math.log(max(b[1], 1)) - math.log(max(a[1], 1))) * u) if a[1] > 0 else b[1] * u
            return d, a[2] + (b[2] - a[2]) * u, a[3] + (b[3] - a[3]) * u
    return ks[-1][1:]

def hud(g, t):
    if not (starts[2] - 0.15 <= t < starts[8] - 0.15): return
    d, tc, suit = hud_vals(t)
    g.rrect(300, 92, 528, 176, 14, fill=(10, 8, 25, 170), outline=(255, 255, 255, 90), w=2)
    g.text(316 + 52, 114, "DEPTH", 17, fill=hexc("#9fb4ff"), shadow=False, sw=0.0)
    g.text(316 + 150, 114, f"~{d:,.0f} km", 19, fill=WHITE, shadow=False, sw=0.0)
    g.text(316 + 52, 152, "TEMP", 17, fill=hexc("#9fb4ff"), shadow=False, sw=0.0)
    tcol = hexc("#7fd3ff") if tc < 0 else (hexc("#ffb43b") if tc < 3000 else hexc("#ff4b3b"))
    g.text(316 + 150, 152, f"~{tc:,.0f}°C", 19, fill=tcol, shadow=False, sw=0.0)
    # suit integrity
    g.rrect(12, 92, 250, 150, 14, fill=(10, 8, 25, 170), outline=(255, 255, 255, 90), w=2)
    g.text(131, 108, "SUIT INTEGRITY", 15, fill=hexc("#9fb4ff"), shadow=False, sw=0.0)
    col = hexc("#3fd17a") if suit > 60 else (hexc("#ffd23f") if suit > 30 else RED)
    blink = suit < 30 and int(t * 4) % 2 == 0
    g.rrect(26, 122, 236, 140, 9, fill=(255, 255, 255, 40))
    if suit > 0.5: g.rrect(26, 122, 26 + 210 * suit / 100, 140, 9, fill=col if not blink else WHITE)
    g.text(131, 131, f"{suit:.0f}%", 14, fill=WHITE, shadow=False, sw=0.25)
    # depth bar on the left edge
    g.rrect(14, 190, 26, 640, 6, fill=(255, 255, 255, 50))
    p = math.log10(max(1, d)) / math.log10(70000)
    g.circle(20, 190 + 450 * p, 9, fill=YEL, outline=OUTL, w=2)

def red_alert(g, t, strength):
    if strength <= 0: return
    a = int((70 + 50 * math.sin(t * 9)) * strength)
    for k in range(6):
        w2 = 22 - k * 3
        g.d.rectangle([0, 0, W * K, H * K], outline=(255, 30, 30, max(0, a - k * 10)), width=int(g.L(w2)))

