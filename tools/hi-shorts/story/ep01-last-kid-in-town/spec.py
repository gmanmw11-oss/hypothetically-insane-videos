exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 5; MUSIC_ROOT = 38; MUSIC_BPM = 70; MOOD = "horror"
MILO = hexc("#2fbf71")
BLK = (8, 8, 14, 255)

def eerie(g, a=60, _m=1.8): g.d.rectangle([0, 0, W * K, H * K], fill=(20, 25, 50, min(200, int(a * _m))))

def milo_face(g, t, mood="scared", x=270, y=560, s=1.1):
    face_big(g, x, y, s, t, mood=mood, water=False, shirt=MILO)

def tv(g, x0, y0, x1, y1, t, msg=None, on=True):
    g.rrect(x0 - 12, y0 - 12, x1 + 12, y1 + 12, 14, fill=hexc("#212529"), outline=OUTL, w=4)
    g.rrect(x0, y0, x1, y1, 8, fill=hexc("#495057"))
    if on:
        rnd = random.Random(int(t * 14))
        for k in range(70):
            xx = rnd.uniform(x0, x1 - 20); yy = rnd.uniform(y0, y1 - 8); c = rnd.randint(110, 230)
            g.rrect(xx, yy, xx + rnd.uniform(8, 30), yy + 5, 0, fill=(c, c, c, 220))
    if msg:
        fl = 0.6 + 0.4 * (int(t * 10) % 3 != 0)
        g.rrect(x0, y0, x1, y1, 8, fill=(10, 0, 0, int(230 * fl)))
        lines = msg.split("|"); h = (y1 - y0) / (len(lines) + 1)
        for k, ln in enumerate(lines):
            fs = min(56, 56 * (x1 - x0 - 40) / max(1, g.text_w(ln, 56)))
            g.text((x0 + x1) / 2 + math.sin(t * 40) * 2, y0 + h * (k + 1), ln, fs, fill=hexc("#ff2b2b"), sw=0.1)

def home(g, t, msg=None, tv_on=True):
    room(g, t, wall="#cdbf9f", floor="#7d5a46", horizon=660)
    g.rrect(370, 190, 510, 360, 6, fill=hexc("#bcd4e6"), outline=OUTL, w=4); g.line([(440, 190), (440, 360)], OUTL, 4)
    tv(g, 60, 210, 300, 380, t, msg, tv_on)
    g.rrect(40, 610, 500, 640, 8, fill=hexc("#a0612f"), outline=OUTL, w=3)
    for x in (70, 470): g.rrect(x - 8, 640, x + 8, 760, 3, fill=hexc("#7d4823"), outline=OUTL, w=2)
    # mug + steam
    g.rrect(320, 540, 378, 610, 8, fill=WHITE, outline=OUTL, w=3); g.circle(388, 572, 16, outline=OUTL, w=6)
    for k in range(3):
        u = (t * 0.6 + k / 3) % 1.0; x = 336 + k * 14 + math.sin(t * 3 + k) * 6
        g.line([(x, 530 - 70 * u), (x + 6, 510 - 70 * u)], (255, 255, 255, int(200 * (1 - u))), 6)

def town_house(g, x, y, w, h, col):
    g.rrect(x - w / 2, y - h, x + w / 2, y, 4, fill=hexc(col), outline=OUTL, w=3)
    g.poly([(x - w / 2 - 14, y - h), (x, y - h - w * 0.45), (x + w / 2 + 14, y - h)], fill=hexc("#6d3b2b"), outline=OUTL, w=3)
    for dx in (-w * 0.25, w * 0.25): g.rrect(x + dx - 16, y - h * 0.75, x + dx + 16, y - h * 0.45, 3, fill=hexc("#2b2d42"), outline=OUTL, w=2)
    g.rrect(x - 14, y - 50, x + 14, y, 3, fill=hexc("#5c3d2e"), outline=OUTL, w=2)

def street(g, t):
    g.rrect(-20, 0, 560, 640, 0, fill=hexc("#7d8597"))
    for k, (x, c) in enumerate([(70, "#e9c46a"), (200, "#8ecae6"), (330, "#f4a261"), (470, "#cdb4db")]):
        town_house(g, x, 560, 110, 120, c)
    g.rrect(-20, 560, 560, 620, 0, fill=hexc("#ced4da")); g.rrect(-20, 620, 560, 900, 0, fill=hexc("#495057"))
    for x in range(-20, 560, 90): g.rrect(x, 755, x + 50, 765, 2, fill=hexc("#ffd23f"))
    g.rrect(-20, 900, 560, 980, 0, fill=hexc("#ced4da"))
    for k in range(4):  # drifting leaves
        u = (t * 0.25 + k / 4) % 1.0; g.ellipse(-20 + 600 * u, 700 + 40 * math.sin(t * 2 + k), 9, 5, fill=hexc("#bc6c25"))

def car_open(g, x, y, s, t, col):
    car_side(g, x, y, s, t, col=hexc(col), exhaust=1)
    g.poly([(x + 5 * s, y - 85 * s), (x + 75 * s, y - 110 * s), (x + 75 * s, y - 20 * s), (x + 5 * s, y - 15 * s)], fill=shade(hexc(col), 0.8), outline=OUTL, w=3)

def clock(g, x, y, r, t, spin_until):
    g.circle(x, y, r + 10, fill=hexc("#343a40"), outline=OUTL, w=4); g.circle(x, y, r, fill=WHITE, outline=OUTL, w=3)
    for k in range(12):
        a = math.radians(k * 30); g.line([(x + math.sin(a) * r * 0.85, y - math.cos(a) * r * 0.85), (x + math.sin(a) * r * 0.95, y - math.cos(a) * r * 0.95)], OUTL, 5)
    if t < spin_until:
        mn = (t * 900) % 360; hr = (t * 75) % 360
    else:
        mn = 198; hr = 106.5
    for ang, L, wd in ((hr, 0.5, 12), (mn, 0.8, 8)):
        a = math.radians(ang); g.line([(x, y), (x + math.sin(a) * r * L, y - math.cos(a) * r * L)], OUTL, wd)
    g.circle(x, y, 10, fill=hexc("#e63946"), outline=OUTL, w=2)

def digital(g, x, y, label, em):
    g.rrect(x - 80, y - 45, x + 80, y + 45, 12, fill=hexc("#111111"), outline=OUTL, w=3)
    g.text(x, y, "3:33", 46, fill=hexc("#ff2b2b"), stroke=BLK, sw=0.0, shadow=False)
    draw_emoji(g, em, x, y - 85, 60)

def door(g, t, shake=0.0):
    room(g, t, wall="#cdbf9f", floor="#7d5a46", horizon=820)
    ox = math.sin(t * 70) * 6 * shake
    g.rrect(120 + ox, 200, 420 + ox, 820, 10, fill=hexc("#6d3b2b"), outline=OUTL, w=5)
    for yy in (260, 520): g.rrect(160 + ox, yy, 380 + ox, yy + 220, 8, outline=shade(hexc("#6d3b2b"), 0.7), w=5)
    g.circle(380 + ox, 540, 16, fill=YEL, outline=OUTL, w=3); g.circle(270 + ox, 330, 12, fill=hexc("#adb5bd"), outline=OUTL, w=3)

_VG = {}
def vignette(g, strength=200):
    key = (g.img.size, strength)
    if key not in _VG:
        import numpy as _np
        w_, h_ = g.img.size; yy, xx = _np.mgrid[0:h_, 0:w_]
        d = _np.sqrt(((xx - w_ / 2) / (w_ / 2)) ** 2 + ((yy - h_ / 2) / (h_ / 2)) ** 2)
        al = (_np.clip((d - 0.55) / 0.6, 0, 1) ** 1.5 * strength).astype(_np.uint8)
        arr = _np.zeros((h_, w_, 4), _np.uint8); arr[..., 3] = al
        _VG[key] = Image.fromarray(arr, "RGBA")
    v = _VG[key]
    if g.img.mode == "RGBA": g.img.alpha_composite(v)
    else: g.img.paste(v, (0, 0), v)

def dread(g, t, a=70):
    rnd = random.Random(int(t * 8)); fl = 40 if rnd.random() < 0.07 else 0
    eerie(g, a + fl); vignette(g)

def badge(g):
    txt = "LAST KID IN TOWN · EP 1"; fs = 20; w_ = g.text_w(txt, fs) + 28
    g.rrect(270 - w_ / 2, 918, 270 + w_ / 2, 950, 16, fill=(0, 0, 0, 170))
    g.text(270, 934, txt, fs, fill=WHITE, sw=0.0, shadow=False)

def peephole(g, t, stare=0.0, cy=520, r=230, fs=1.0, cx=270):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#6f8582"))
    ms = (1.15 + 0.15 * stare) * fs; my = cy + 20 * fs - 10 * stare * fs; hcol = HAIR[0]; tt = 0.0 if stare > 0 else t
    if False:
        sa = int(255 * min(1, (stare - 0.3) / 0.7))
        g.ellipse(cx + 200 * ms, my - 120 * ms, 70 * ms, 90 * ms, fill=(15, 15, 20, sa))
        g.rrect(cx + 120 * ms, my - 40 * ms, cx + 290 * ms, my + 400 * ms, int(60 * ms), fill=(15, 15, 20, sa))
        for side in (-1, 1): g.circle(cx + 200 * ms + side * 22 * ms, my - 125 * ms, 6 * ms, fill=(255, 255, 255, sa))
    g.rrect(cx - 170 * ms, my - 130 * ms, cx + 170 * ms, my + 175 * ms, int(70 * ms), fill=hcol, outline=OUTL, w=4)
    face_big(g, cx, my, ms, tt, mood="happy", water=False, shirt=hexc("#e5989b"), hair=0)
    for side in (-1, 1):
        g.poly([(cx + side * 140 * ms, my - 60 * ms), (cx + side * 175 * ms, my + 170 * ms), (cx + side * 120 * ms, my + 150 * ms), (cx + side * 128 * ms, my - 20 * ms)], fill=hcol, outline=OUTL, w=3)
        g.circle(cx + side * 142 * ms, my + 40 * ms, 9 * ms, fill=YEL, outline=OUTL, w=2)
    if stare > 0:
        g.d.rectangle([0, 0, W * K, H * K], fill=(200, 210, 220, int(40 * stare)))  # pale
        for side in (-1, 1):
            g.ellipse(cx + side * 46 * ms, my - 4 * ms, 30 * ms + 12 * stare * fs, 34 * ms + 16 * stare * fs, fill=WHITE, outline=OUTL, w=4)
            g.circle(cx + side * 46 * ms, my - 4 * ms, 5 * fs, fill=OUTL)
            for k in range(3):  # red veins
                g.line([(cx + side * (46 + 26 * (k - 1)) * ms, my + 22 * ms), (cx + side * (46 + 14 * (k - 1)) * ms, my + 8 * ms)], (220, 40, 40, int(200 * stare)), 2)
        # grin that stretches too wide
        gw = (42 + 50 * stare) * ms; gy = my + 52 * ms
        g.d.chord([*g.P(cx - gw, gy - 30 * ms), *g.P(cx + gw, gy + 40 * ms)], 0, 180, fill=hexc("#3a0d0d"), outline=OUTL, width=int(g.L(4)))
        for k in range(1, 9):
            xx = cx - gw + k * 2 * gw / 9; g.line([(xx, gy + 5 * ms), (xx, gy + 22 * ms)], WHITE, 6 * fs)
        g.d.rectangle([0, 0, W * K, H * K], fill=(120, 0, 0, int(60 * stare)))
    ring = [(cx + r * math.cos(math.radians(a_)), cy + r * math.sin(math.radians(a_))) for a_ in range(180, 541, 6)]
    g.poly([(-20, -20), (560, -20), (560, 980), (-20, 980), (-20, cy)] + ring + [(-20, cy)], fill=BLK)
    g.circle(cx, cy, r, outline=hexc("#343a40"), w=10)

def glow_eyes(g, x, y, s, t, al=255):
    bl = 0.15 if (t % 2.7) < 0.12 else 1.0
    for side in (-1, 1):
        ex = x + side * 26 * s
        for rr, aa in ((26, 40), (18, 70)): g.ellipse(ex, y, rr * s, rr * s * 0.7 * bl, fill=(255, 220, 60, int(aa * al / 255)))
        g.ellipse(ex, y, 12 * s, 7 * s * bl, fill=(255, 235, 90, al))
        if bl > 0.5: g.ellipse(ex, y, 2.5 * s, 6 * s, fill=(20, 0, 0, al))

def mini_backdoor(g, t, x0=285, y0=330, x1=515, y1=610):
    g.rrect(x0, y0, x1, y1, 10, fill=hexc("#5a5446"), outline=hexc("#343a40"), w=8)
    g.rrect(x0 + 40, y0 + 30, x1 - 40, y1, 4, fill=hexc("#05050a"), outline=OUTL, w=4)
    ww = (x1 - x0 - 80) * 0.25
    g.poly([(x0 + 40, y0 + 30), (x0 + 40 + ww, y0 + 18), (x0 + 40 + ww, y1 + 6), (x0 + 40, y1)], fill=hexc("#6d3b2b"), outline=OUTL, w=4)
    glow_eyes(g, (x0 + x1) / 2 + 18, y0 + 120, 1.1, t)

def vote_cards(g, t, t0, opts, y=745):
    for k, (cx, em, lab, col) in enumerate(opts):
        tk = t0 + k * 0.25
        if t < tk: continue
        sc = pop(t, tk); w = 210
        g.rrect(cx - w / 2 * sc, y - 90 * sc, cx + w / 2 * sc, y + 90 * sc, 18, fill=WHITE, outline=OUTL, w=3)
        draw_emoji(g, em, cx, y - 25 * sc, 80 * sc)
        g.rrect(cx - w / 2 * sc + 10, y + 35 * sc, cx + w / 2 * sc - 10, y + 80 * sc, 12, fill=col, outline=OUTL, w=2)
        fs = min(30.0, 30.0 * 180 / max(1, g.text_w(lab, 30)))
        g.text(cx, y + 58 * sc, lab, fs * sc, fill=WHITE, stroke=BLK, sw=0.1, shadow=False)

def backdoor(g, t, op):
    room(g, t, wall="#9a917c", floor="#5e4535", horizon=820)
    g.rrect(150, 240, 390, 820, 6, fill=hexc("#05050a"), outline=OUTL, w=5)
    for k in range(3):
        g.circle(250 + k * 30, 420, 5, fill=(255, 255, 255, 140 if k != 1 else 0))
    ww = 240 * (1 - 0.8 * op)
    g.poly([(150, 240), (150 + ww, 240 - 30 * op), (150 + ww, 820 + 30 * op), (150, 820)], fill=hexc("#6d3b2b"), outline=OUTL, w=5)
    if op > 0.6:
        glow_eyes(g, 280, 440, 2.2, t, int(255 * min(1, (op - 0.6) / 0.4)))
    kid(g, 420, 930, 1.5, MILO, t, mood="scared")

def s0(g, t, a):
    street(g, t); dread(g, t, 40); kid(g, 270, 900, 1.9, MILO, t, mood="scared"); badge(g)
def s1(g, t, a):
    home(g, t); dread(g, t)
    kid(g, 430, 930, 1.7, MILO, t, mood="scared")
    badge(g)
def s2(g, t, a):
    street(g, t)
    car_open(g, 170, 760, 1.0, t, "#e63946"); car_open(g, 420, 860, 1.1, t, "#3a86ff")
    kid(g, 480, 640, 1.0, MILO, t, mood="scared"); dread(g, t); badge(g)
def s3(g, t, a):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#2b2d42"))
    stop = A(3, "w:stopped")
    if t < A(3, "l:1"): clock(g, 270, 540, 190, t, stop + 0.15)
    else:
        clock(g, 270, 420, 130, t, -1)
        digital(g, 140, 760, "", "📱"); digital(g, 400, 760, "", "⏰")
    vignette(g); badge(g)
def s4(g, t, a):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#1b1b1b"))
    msg = "DON'T LET|THEM IN" if t > A(4, "w:appeared") else None
    tv(g, 40, 300, 500, 640, t, msg)
    vignette(g); badge(g)
def s5(g, t, a):
    l1 = A(5, "l:1")
    if t < l1:
        kn = A(5, "w:knocked"); sh = max([max(0, 1 - abs(t - (kn + k * 0.35)) * 6) for k in range(3)])
        door(g, t, sh); dread(g, t)
        for k in range(3):
            if t > kn + k * 0.35: g.text(120 + k * 150, 210 + 40 * (k % 2), "KNOCK", 40, fill=WHITE, sw=0.12, scale=pop(t, kn + k * 0.35))
    else:
        peephole(g, t, smooth(sp(t, 5, "w:blinking-0.3", "w:blinking+0.6")))
    badge(g)
def s6(g, t, a):
    l3 = A(6, "l:2")
    if t < l3:
        z = sp(t, 6, "s", "l:3")
        peephole(g, t, 1.0, fs=1.0 + 0.12 * z)
    else:
        backdoor(g, t, smooth(sp(t, 6, "w:creaked-0.2", "w:open"))); dread(g, t)
    badge(g)
def s7(g, t, a):
    peephole(g, t, 1.0, cy=470, r=125, fs=0.5, cx=145)
    mini_backdoor(g, t)
    g.text(145, 625, "FRONT DOOR", 22, fill=WHITE, sw=0.1); g.text(400, 635, "BACK DOOR", 22, fill=WHITE, sw=0.1)
    vote_cards(g, t, A(7, "s"), [(145, "🚪", "A: LET HER IN", hexc("#2fbf71")), (400, "🙈", "B: HIDE", hexc("#e63946"))])
    if t < A(7, "l:3"): badge(g)

SCENES = [
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s0),
   dict(k="title", text="EVERYONE VANISHED", y=225, size=56, color="#ffffff", at="s", nopop=True, sfx=False),
   dict(k="pill", text="EXCEPT MILO", y=290, size=32, color="#e63946", at="s", sfx=False)], sfx=[("drone", "s", 6.0), ("wind", "s", 3.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s1),
   dict(k="pill", text="STILL WARM", y=470, size=28, color="#ff7a3b", at="w:warm"),
   dict(k="pill", text="NO ONE HOME", y=230, size=32, color="#2b2d42", at="s+0.8")], sfx=[("footsteps", "s", 1.6), ("static", "l:1", 1.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s2),
   dict(k="pill", text="ENGINES STILL RUNNING", y=230, size=30, color="#e63946", at="w:running")], sfx=[("engine", "s", 3.6), ("carding", "s+0.4", 3.0), ("wind", "s+1.5", 2.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s3),
   dict(k="stamp", text="3:33", y=230, size=80, color="#e63946", at="l:1")], sfx=[("ticking", "s", "w:stopped"), ("clunk", "w:stopped"), ("stamp", "l:1"), ("heartbeat", "l:1", 2.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s4)],
   glitch=[("w:flickered", "w:flickered+0.5"), ("l:2", "l:2+0.4")], sfx=[("tvon", "w:flickered"), ("hit", "w:appeared"), ("static", "l:2", 2.0), ("drone", "l:2", 2.5)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s5),
   dict(k="stamp", text="NOT BLINKING", y=230, size=64, color="#e63946", at="w:blinking")],
   sfx=[("knock", "w:knocked"), ("knock", "w:knocked+0.35"), ("bang", "w:knocked+0.7"), ("footsteps", "l:1", 1.2), ("peephole", "w:peephole"), ("riser", "l:3", "w:blinking"), ("hit", "w:blinking"), ("heartbeat", "w:blinking", 3.0)],
   shake=[("w:knocked", 8, 0.25), ("w:knocked+0.35", 8, 0.25), ("w:knocked+0.7", 8, 0.25)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s6),
   dict(k="speech", text="THE TV IS LYING. LET ME IN.", x=270, y=230, w=440, size=30, at="s", until="l:2"),
   dict(k="pill", text="THE BACK DOOR IS OPEN", y=230, size=30, color="#e63946", at="w:open")],
   sfx=[("heartbeat", "s", 3.5), ("rattle", "w:here+0.1", 0.9), ("bang", "w:here+0.6"), ("doorcreak", "w:creaked", 2.0), ("hit", "w:open+0.2"), ("growl", "w:open+0.3", 2.2), ("drone", "l:2", 3.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s7),
   dict(k="title", text="WHAT SHOULD MILO DO?", y=205, size=46, color="#ffffff", at="s"),
   dict(k="pill", text="MOST VOTES DECIDES EP 2", y=930, size=26, color="#ffd23f", at="l:3"),
   dict(k="pill", text="FOLLOW TO FIND OUT", y=870, size=30, color="#e63946", at="l:5", pulse=True)],
   sfx=[("boom", "s"), ("bang", "l:2"), ("bang", "l:2+0.35"), ("rattle", "l:2+0.8", 0.8), ("growl", "l:4", 1.8), ("ding", "l:5")]),
]
