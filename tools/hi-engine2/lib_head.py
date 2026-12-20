#!/usr/bin/env python3
"""Colorful, shaded 'pseudo-3D' cartoon renderer for the ants what-if short. 1080x1920 @30fps."""
import json, math, subprocess, sys, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool

W, H, K, FPS = 540, 960, 4, 30           # logical canvas, supersample factor; output = 2x logical
OUTW, OUTH = W * 2, H * 2
FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"

LINES = json.load(open("audio/lines.json"))
_t = float(__import__("os").environ.get("HI_LEAD","0.3"))
for sc in LINES:
    for l in sc:
        l["start"] = _t; _t += l["dur"] + l["pause"]
TOTAL = _t + 0.3
starts = [sc[0]["start"] for sc in LINES]
BOUNDS = [(0.0 if i == 0 else starts[i] - 0.15, starts[i + 1] - 0.15 if i + 1 < len(starts) else TOTAL) for i in range(len(starts))]

def wt(i, word, nth=1):
    n = 0
    for l in LINES[i]:
        for w in l["words"]:
            parts = [p.strip(".,?!:'") for p in w["w"].lower().split()]
            if w["w"].lower().strip(".,?!:'") == word.lower() or word.lower() in parts:
                n += 1
                if n == nth: return l["start"] + w["s"]
    raise KeyError((i, word))
def lt(i, j): return LINES[i][j]["start"]
def le(i, j): return LINES[i][j]["start"] + LINES[i][j]["dur"]

EVENTS = []   # (time, kind) for the sound mix
def ev(t, kind, dur=0.0): EVENTS.append((round(t, 3), kind, round(dur, 3))); return t

# ---------------- easing ----------------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def out_back(u):
    u = clamp(u); c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2
def smooth(u): u = clamp(u); return u * u * (3 - 2 * u)
def pop(t, t0, d=0.38): return 0.0 if t < t0 else 0.85 + 0.15 * out_back((t - t0) / d)
def prog(t, t0, t1): return clamp((t - t0) / (t1 - t0))

# ---------------- colours ----------------
def hexc(h, a=255):
    h = h.lstrip("#"); return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)
def shade(c, f):
    return tuple(int(clamp(v * f, 0, 255)) for v in c[:3]) + (c[3] if len(c) > 3 else 255,)
def mix(c1, c2, u):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * u) for i in range(3)) + (255,)
OUTL = hexc("#1d1a2b")
ANT = hexc("#3a1c12"); ANT_HI = hexc("#8c4a2f")
FIRE = hexc("#c8391a"); FIRE_HI = hexc("#ff8a4c")
YEL = hexc("#ffd23f"); RED = hexc("#ff3b3b"); WHITE = hexc("#ffffff")

# ---------------- graphics context ----------------
_fonts = {}
def font(size, black=True):
    key = (int(size), black)
    if key not in _fonts: _fonts[key] = ImageFont.truetype(FONT_BLACK if black else FONT_BOLD, max(4, int(size)))
    return _fonts[key]

class G:
    def __init__(self, img, zoom=1.0, focus=(270, 400), off=(0.0, 0.0)):
        self.img = img; self.d = ImageDraw.Draw(img, "RGBA"); self.z = zoom; self.f = focus; self.o = off
    def P(self, x, y):
        return ((self.f[0] + (x - self.f[0]) * self.z + self.o[0]) * K, (self.f[1] + (y - self.f[1]) * self.z + self.o[1]) * K)
    def L(self, v): return v * self.z * K
    def ellipse(self, x, y, rx, ry, fill=None, outline=None, w=2.2):
        (x0, y0), (x1, y1) = self.P(x - rx, y - ry), self.P(x + rx, y + ry)
        if x1 - x0 < 1 or y1 - y0 < 1: return
        self.d.ellipse([x0, y0, x1, y1], fill=fill, outline=outline, width=int(self.L(w)) if outline else 0)
    def circle(self, x, y, r, fill=None, outline=None, w=2.2): self.ellipse(x, y, r, r, fill, outline, w)
    def poly(self, pts, fill=None, outline=None, w=2.2):
        P = [self.P(*p) for p in pts]
        self.d.polygon(P, fill=fill)
        if outline: self.line(pts + [pts[0]], outline, w)
    def line(self, pts, color, w=2.2):
        P = [self.P(*p) for p in pts]; lw = max(1, int(self.L(w)))
        self.d.line(P, fill=color, width=lw, joint="curve")
        r = lw / 2
        for (x, y) in (P[0], P[-1]): self.d.ellipse([x - r, y - r, x + r, y + r], fill=color)
    def rrect(self, x0, y0, x1, y1, r, fill=None, outline=None, w=2.2):
        (a, b), (c, d) = self.P(x0, y0), self.P(x1, y1)
        if c - a < 2 or d - b < 2: return
        self.d.rounded_rectangle([a, b, c, d], radius=self.L(r), fill=fill, outline=outline, width=int(self.L(w)) if outline else 0)
    def text(self, x, y, s, size, fill=WHITE, stroke=OUTL, sw=0.12, shadow=True, scale=1.0, black=True):
        if scale <= 0.02: return
        f = font(self.L(size * scale), black)
        X, Y = self.P(x, y)
        swpx = max(1, int(self.L(size * scale) * sw))
        if shadow:
            off = self.L(size * scale) * 0.07
            self.d.text((X + off, Y + off), s, font=f, anchor="mm", fill=(0, 0, 0, 90), stroke_width=swpx, stroke_fill=(0, 0, 0, 90))
        self.d.text((X, Y), s, font=f, anchor="mm", fill=fill, stroke_width=swpx, stroke_fill=stroke)
    def text_w(self, s, size):
        return font(self.L(size)).getlength(s) / (self.z * K)

# ---------------- primitives with depth ----------------
def shadow(g, x, y, rx, ry=None, a=70):
    g.ellipse(x, y, rx, ry if ry else rx * 0.28, fill=(20, 10, 30, a))

def sphere(g, x, y, r, col, outline=True, hi=True):
    g.circle(x, y, r, fill=col, outline=OUTL if outline else None, w=max(1.2, r * 0.07))
    g.ellipse(x + r * 0.22, y + r * 0.25, r * 0.72, r * 0.68, fill=shade(col, 0.78)[:3] + (110,))
    if hi:
        g.ellipse(x - r * 0.32, y - r * 0.35, r * 0.30, r * 0.22, fill=(255, 255, 255, 120))
        g.circle(x - r * 0.42, y - r * 0.45, r * 0.09, fill=(255, 255, 255, 200))

def box3d(g, x0, y0, x1, y1, dx, dy, col, top=None, side=None, outline=True):
    """Front face + top + right side; gives a solid feel."""
    top = top or shade(col, 1.18); side = side or shade(col, 0.72)
    o = OUTL if outline else None
    g.poly([(x0, y0), (x0 + dx, y0 - dy), (x1 + dx, y0 - dy), (x1, y0)], fill=top, outline=o)
    g.poly([(x1, y0), (x1 + dx, y0 - dy), (x1 + dx, y1 - dy), (x1, y1)], fill=side, outline=o)
    g.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=col, outline=o)
    g.poly([(x0, y1 - (y1 - y0) * 0.18), (x1, y1 - (y1 - y0) * 0.18), (x1, y1), (x0, y1)], fill=shade(col, 0.88)[:3] + (90,))

def ant(g, x, y, s, heading, phase, body=ANT, hi=ANT_HI, detail=True, carry=None):
    """Ant facing `heading` (radians); s = body unit; phase drives walking legs."""
    hx, hy = math.cos(heading), math.sin(heading); px, py = -hy, hx
    th = (x, y); hd = (x + hx * s * 1.25, y + hy * s * 1.25); ab = (x - hx * s * 1.55, y - hy * s * 1.55)
    lw = max(0.6, s * 0.28)
    for k, off in enumerate((-0.55, 0.0, 0.55)):
        sw = math.sin(phase + k * 2.1) * 0.45
        for side in (-1, 1):
            sw2 = sw * side
            fx = x + hx * s * (off + sw2) ; fy = y + hy * s * (off + sw2)
            kx, ky = x + hx * s * off * 0.6 + px * side * s * 1.0, y + hy * s * off * 0.6 + py * side * s * 1.0
            ex, ey = fx + px * side * s * 1.9, fy + py * side * s * 1.9
            g.line([(x + hx * off * s * 0.3, y + hy * off * s * 0.3), (kx, ky - s * 0.3), (ex, ey)], body, lw)
    if detail:
        for side in (-1, 1):
            g.line([hd, (hd[0] + hx * s * 0.9 + px * side * s * 0.7, hd[1] + hy * s * 0.9 + py * side * s * 0.7 - s * 0.3),
                    (hd[0] + hx * s * 1.5 + px * side * s * 1.1, hd[1] + hy * s * 1.5 + py * side * s * 1.1)], body, lw * 0.8)
    for (cx, cy), r in ((ab, s * 1.05), (th, s * 0.62), (hd, s * 0.72)):
        g.circle(cx, cy, r, fill=body)
        if detail and s > 2.2:
            g.circle(cx - r * 0.3, cy - r * 0.35, r * 0.33, fill=hi[:3] + (210,))
    if carry is not None:
        g.circle(hd[0] + hx * s * 0.9, hd[1] + hy * s * 0.9 - s * 0.8, s * 0.95, fill=carry, outline=OUTL, w=max(0.6, s * 0.2))

def walkers(g, t, path, n, speed, s, t_start=0.0, spacing=None, body=ANT, hi=ANT_HI, detail=None, jitter=4.0, vanish_at_end=True, carry=None, seed=1):
    """n ants walking along polyline `path`, entering from its start after t_start."""
    L = [0.0]
    for i in range(len(path) - 1):
        L.append(L[-1] + math.hypot(path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]))
    total = L[-1]; spacing = spacing or total / max(1, n)
    rnd = random.Random(seed)
    offs = [(rnd.uniform(-jitter, jitter), rnd.uniform(0, 6.28)) for _ in range(n)]
    det = (s > 2.4) if detail is None else detail
    for k in range(n):
        dist = (t - t_start) * speed - k * spacing
        if dist < 0: continue
        if dist > total:
            if vanish_at_end: continue
            dist = total - (k % 6) * 3
        j = max(0, min(len(L) - 2, next((i for i in range(len(L) - 1) if L[i + 1] >= dist), len(L) - 2)))
        u = (dist - L[j]) / max(1e-6, L[j + 1] - L[j])
        x = path[j][0] + (path[j + 1][0] - path[j][0]) * u; y = path[j][1] + (path[j + 1][1] - path[j][1]) * u
        hd = math.atan2(path[j + 1][1] - path[j][1], path[j + 1][0] - path[j][0])
        o, ph = offs[k]
        ant(g, x - math.sin(hd) * o, y + math.cos(hd) * o, s, hd, t * 22 + ph, body, hi, det, carry=carry)

def person(g, x, y, s, shirt, t, mood="happy", run=0.0, facing=1):
    """Cartoon person standing on (x, y). run>0 animates a run cycle."""
    shadow(g, x, y + 2, 26 * s)
    ph = t * 14
    for side in (-1, 1):
        sw = math.sin(ph + (0 if side < 0 else math.pi)) * 16 * s * run
        g.line([(x + side * 6 * s, y - 42 * s), (x + side * 6 * s + sw * 0.5, y - 20 * s), (x + side * 7 * s + sw, y - 2 * s)], hexc("#2b3a67"), 7 * s)
        g.ellipse(x + side * 7 * s + sw + facing * 3 * s, y - 2 * s, 7 * s, 4 * s, fill=hexc("#222222"))
    g.rrect(x - 17 * s, y - 88 * s, x + 17 * s, y - 38 * s, 10 * s, fill=shirt, outline=OUTL, w=2.2 * s)
    g.rrect(x + 4 * s, y - 86 * s, x + 16 * s, y - 40 * s, 8 * s, fill=shade(shirt, 0.78)[:3] + (150,))
    for side in (-1, 1):
        sw = math.sin(ph + (math.pi if side < 0 else 0)) * 14 * s * run
        if mood == "scared" and run == 0:
            g.line([(x + side * 15 * s, y - 80 * s), (x + side * 30 * s, y - 100 * s), (x + side * 26 * s, y - 118 * s)], shirt, 6.5 * s)
            g.circle(x + side * 26 * s, y - 120 * s, 5 * s, fill=hexc("#f2c38b"), outline=OUTL, w=1.4 * s)
        else:
            g.line([(x + side * 15 * s, y - 80 * s), (x + side * 22 * s + sw, y - 60 * s), (x + side * 20 * s + sw * 1.2, y - 44 * s)], shirt, 6.5 * s)
            g.circle(x + side * 20 * s + sw * 1.2, y - 43 * s, 5 * s, fill=hexc("#f2c38b"), outline=OUTL, w=1.4 * s)
    hx, hy = x + facing * 2 * s, y - 110 * s
    sphere(g, hx, hy, 22 * s, hexc("#f2c38b"))
    g.ellipse(hx, hy - 16 * s, 21 * s, 9 * s, fill=hexc("#3b2416"))
    eo = 8 * s
    for side in (-1, 1):
        g.ellipse(hx + side * eo + facing * 2 * s, hy - 1 * s, 5.5 * s, 6.5 * s, fill=WHITE, outline=OUTL, w=1.2 * s)
        g.circle(hx + side * eo + facing * 3.5 * s, hy, 2.6 * s, fill=OUTL)
    if mood == "happy":
        g.d.arc([*g.P(hx - 9 * s, hy + 2 * s), *g.P(hx + 9 * s, hy + 14 * s)], 20, 160, fill=OUTL, width=int(g.L(2.2 * s)))
    elif mood == "scared":
        g.ellipse(hx + facing * 2 * s, hy + 11 * s, 5 * s, 6.5 * s, fill=hexc("#5a1e1e"), outline=OUTL, w=1.2 * s)
        for side in (-1, 1):
            g.line([(hx + side * 4 * s, hy - 10 * s), (hx + side * 12 * s, hy - 13 * s + 2 * s)], OUTL, 1.8 * s)
        g.ellipse(hx + 24 * s, hy - 6 * s + (t * 30 % 10) * s, 3 * s, 4.5 * s, fill=hexc("#7fd3ff"), outline=OUTL, w=1 * s)
    else:
        g.line([(hx - 6 * s, hy + 10 * s), (hx + 6 * s, hy + 10 * s)], OUTL, 2.2 * s)

def earth(g, x, y, r, t=0.0):
    shadow(g, x, y + r * 1.05, r * 0.8, a=50)
    g.circle(x, y, r, fill=hexc("#2f8fff"), outline=OUTL, w=r * 0.06)
    sh = math.sin(t * 0.8) * r * 0.1
    for (ox, oy, rx, ry) in ((-0.35, -0.2, 0.32, 0.25), (0.25, 0.25, 0.35, 0.22), (0.1, -0.5, 0.2, 0.12), (-0.2, 0.55, 0.25, 0.12)):
        g.ellipse(x + ox * r + sh, y + oy * r, rx * r, ry * r, fill=hexc("#44c767"))
    g.ellipse(x + r * 0.22, y + r * 0.25, r * 0.72, r * 0.68, fill=(0, 0, 60, 70))
    g.ellipse(x - r * 0.32, y - r * 0.38, r * 0.3, r * 0.2, fill=(255, 255, 255, 110))

def house(g, x0, y0, x1, y1, t, dx=60, dy=34):
    shadow(g, (x0 + x1) / 2 + dx / 2, y1 + 4, (x1 - x0) * 0.75, 22, a=80)
    box3d(g, x0, y0, x1, y1, dx, dy, hexc("#ffe7b8"))
    mid = (x0 + x1) / 2; rh = (x1 - x0) * 0.45
    g.poly([(mid, y0 - rh), (mid + dx, y0 - rh - dy), (x1 + 14 + dx, y0 - dy + 4), (x1 + 14, y0 + 4)], fill=hexc("#c9343a"), outline=OUTL)
    g.poly([(x0 - 14, y0 + 4), (mid, y0 - rh), (x1 + 14, y0 + 4)], fill=hexc("#ffe7b8"), outline=OUTL)
    g.poly([(x0 - 14, y0 + 4), (mid, y0 - rh), (mid + 10, y0 - rh + 8), (x0 - 2, y0 + 8)], fill=hexc("#e8454c"), outline=OUTL)
    dw = (x1 - x0) * 0.2
    g.rrect(mid - dw / 2, y1 - (y1 - y0) * 0.55, mid + dw / 2, y1, 4, fill=hexc("#8a4b2a"), outline=OUTL)
    g.circle(mid + dw * 0.3, y1 - (y1 - y0) * 0.28, 2.5, fill=YEL)
    for wx in (x0 + (x1 - x0) * 0.17, x1 - (x1 - x0) * 0.17 - (x1 - x0) * 0.18):
        g.rrect(wx, y0 + (y1 - y0) * 0.2, wx + (x1 - x0) * 0.18, y0 + (y1 - y0) * 0.48, 3, fill=hexc("#8fd8ff"), outline=OUTL)
        g.line([(wx + 5, y0 + (y1 - y0) * 0.42), (wx + 14, y0 + (y1 - y0) * 0.26)], (255, 255, 255, 170), 2)

def bg(img, top, bottom, vignette=0.35):
    a = np.linspace(0, 1, img.height)[:, None, None]
    c = np.array(top[:3])[None, None, :] * (1 - a) + np.array(bottom[:3])[None, None, :] * a
    c = np.broadcast_to(c, (img.height, img.width, 3)).copy()
    if vignette:
        yy, xx = np.mgrid[0:img.height:8, 0:img.width:8]
        r = np.sqrt(((xx / img.width) - 0.5) ** 2 + ((yy / img.height) - 0.45) ** 2 * 0.6)
        v = 1 - vignette * np.clip(r - 0.25, 0, 1) ** 1.2
        v = np.kron(v, np.ones((8, 8)))[: img.height, : img.width]
        c *= v[:, :, None]
    return Image.fromarray(c.astype(np.uint8))

def stamp(g, x, y, txt, t, t0, size=50, col=RED, angle_wobble=True):
    if t < t0: return
    u = prog(t, t0, t0 + 0.18)
    sc = 1.6 - 0.6 * smooth(u)
    g.text(x, y, txt, size, fill=col, stroke=WHITE, sw=0.1, scale=sc)

def pill(g, x, y, txt, size, col, t, t0, pulse=False):
    sc = pop(t, t0)
    if sc <= 0: return
    if pulse and t > t0 + 0.5: sc *= 1 + 0.05 * math.sin((t - t0) * 7)
    fw = g.text_w(txt, size) + 46
    if fw > 500: size *= 500 / fw
    w = g.text_w(txt, size) * sc + 46 * sc; h = size * 1.7 * sc
    g.rrect(x - w / 2 + 4, y - h / 2 + 6, x + w / 2 + 4, y + h / 2 + 6, h / 2, fill=(0, 0, 0, 80))
    g.rrect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h / 2, fill=col, outline=OUTL, w=2.5)
    g.text(x, y, txt, size, fill=WHITE, stroke=OUTL, sw=0.08, scale=sc, shadow=False)

def X(g, x, y, r, t, t0):
    if t < t0: return
    u = out_back(prog(t, t0, t0 + 0.25)); rr = r * u
    for a in (45, 135):
        dx, dy = math.cos(math.radians(a)) * rr, math.sin(math.radians(a)) * rr
        g.line([(x - dx, y - dy), (x + dx, y + dy)], WHITE, 22)
        g.line([(x - dx, y - dy), (x + dx, y + dy)], RED, 14)

