"""Wrong Century painting kit: layered, softly lit 'firelight silhouette' scenes drawn with numpy + PIL.

Painters work in screen coordinates (0..1080 x 0..1920). The static canvas has a margin so the
camera can push in, and is supersampled for smooth edges.
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1920
M = 1.12                       # margin factor for camera push
SS = 2                         # supersample for static layers
LW, LH = int(W * M), int(H * M)
OX, OY = (LW - W) / 2, (LH - H) / 2
KIT = os.path.dirname(os.path.abspath(__file__))
F_SERIF = os.path.join(KIT, "fonts", "Cinzel.ttf")
F_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
F_BOLD = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"


def hx(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


class Canvas:
    """Float RGB canvas at supersampled resolution, painted through soft masks."""

    def __init__(self, seed=1):
        self.w, self.h = LW * SS, LH * SS
        self.a = np.zeros((self.h, self.w, 3), np.float32)
        self.rng = np.random.default_rng(seed)
        ys = (np.arange(self.h, dtype=np.float32) / SS - OY)
        xs = (np.arange(self.w, dtype=np.float32) / SS - OX)
        self.Y, self.X = ys[:, None], xs[None, :]

    # --- coordinate helpers
    def p(self, x, y): return ((x + OX) * SS, (y + OY) * SS)

    def mask(self):
        return _Mask(self)

    # --- fills
    def vgrad(self, stops):
        """stops: list of (y, '#hex') in screen coords; fills whole canvas."""
        ys = np.array([s[0] for s in stops], np.float32)
        cs = np.stack([hx(s[1]) for s in stops])
        yy = self.Y[:, 0]
        col = np.stack([np.interp(yy, ys, cs[:, k]) for k in range(3)], -1)
        self.a[:] = col[:, None, :]

    def glow(self, x, y, r, color, k=1.0, add=True):
        d2 = (self.X - x) ** 2 + (self.Y - y) ** 2
        g = np.exp(-d2 / (2 * (r * 0.5) ** 2))[..., None] * k
        c = hx(color)
        if add:
            self.a += g * c
        else:
            self.a[:] = self.a * (1 - g) + c * g

    def paint(self, m, color, alpha=1.0, tex=0.0, grad=None):
        """Paint mask m with color; grad=(y0,'#c0',y1,'#c1') for a vertical gradient; tex adds mottling."""
        if isinstance(m, _Mask):
            m = m.arr()
        a = (m * alpha)[..., None]
        if grad:
            y0, c0, y1, c1 = grad
            u = np.clip((self.Y - y0) / (y1 - y0), 0, 1)[..., None]
            col = hx(c0) * (1 - u) + hx(c1) * u
        else:
            col = hx(color)
        if tex:
            n = self.noise()[..., None]
            col = col * (1 + tex * n)
        self.a[:] = self.a * (1 - a) + col * a

    _noise = None

    def noise(self):
        if self._noise is None:
            small = self.rng.standard_normal((self.h // 24 + 2, self.w // 24 + 2)).astype(np.float32)
            im = Image.fromarray(((small * 40) + 128).clip(0, 255).astype(np.uint8)).resize((self.w, self.h), Image.BICUBIC)
            fine = self.rng.standard_normal((self.h // 4 + 1, self.w // 4 + 1)).astype(np.float32)
            im2 = Image.fromarray(((fine * 40) + 128).clip(0, 255).astype(np.uint8)).resize((self.w, self.h), Image.BILINEAR)
            self._noise = ((np.asarray(im, np.float32) - 128) / 40 * 0.7 + (np.asarray(im2, np.float32) - 128) / 40 * 0.3) * 0.5
        return self._noise

    def haze(self, y0, y1, color, k=0.5):
        u = np.clip((self.Y - y0) / (y1 - y0), 0, 1)
        u = (np.sin(u * math.pi)) * k
        self.paint(np.broadcast_to(u, (self.h, self.w)).copy(), color)

    def finish(self, vignette=0.55, warm=None):
        a = self.a
        if warm:
            a *= hx(warm) / 255.0
        cx, cy = W / 2, H * 0.48
        d = np.sqrt(((self.X - cx) / (W * 0.75)) ** 2 + ((self.Y - cy) / (H * 0.62)) ** 2)
        v = np.clip(1 - vignette * np.clip(d - 0.35, 0, 1) ** 1.4, 0, 1)[..., None]
        a *= v
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        return im.resize((LW, LH), Image.LANCZOS)


class _Mask:
    def __init__(self, cv):
        self.cv = cv
        self.im = Image.new("L", (cv.w, cv.h), 0)
        self.d = ImageDraw.Draw(self.im)
        self.blur = 0

    def poly(self, pts, v=255):
        self.d.polygon([self.cv.p(x, y) for x, y in pts], fill=v); return self

    def ellipse(self, x, y, rx, ry, v=255):
        (a, b), (c, d) = self.cv.p(x - rx, y - ry), self.cv.p(x + rx, y + ry)
        self.d.ellipse([a, b, c, d], fill=v); return self

    def rect(self, x0, y0, x1, y1, v=255):
        (a, b), (c, d) = self.cv.p(x0, y0), self.cv.p(x1, y1)
        self.d.rectangle([a, b, c, d], fill=v); return self

    def line(self, pts, w, v=255):
        self.d.line([self.cv.p(x, y) for x, y in pts], fill=v, width=int(w * SS), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.ellipse(x, y, w / 2, w / 2, v)
        return self

    def ring(self, x, y, rx, ry, w, v=255):
        (a, b), (c, d) = self.cv.p(x - rx, y - ry), self.cv.p(x + rx, y + ry)
        self.d.ellipse([a, b, c, d], outline=v, width=int(w * SS)); return self

    def soft(self, r):
        self.blur = r; return self

    def arr(self):
        im = self.im.filter(ImageFilter.GaussianBlur(self.blur * SS)) if self.blur else self.im
        return np.asarray(im, np.float32) / 255.0


# ---------------------------------------------------------------- reusable scene parts

def vesuvius(cv, base_y, peak_x, peak_y, color, grad=None, rim=None):
    rng = np.random.default_rng(7)
    pts = [(-OX - 10, base_y + 40)]
    for i in range(41):
        u = i / 40
        x = -OX + u * (W + 2 * OX)
        dist = abs(x - peak_x) / (W * 0.62)
        y = peak_y + (base_y - peak_y) * min(1, dist ** 0.85) + rng.normal(0, 4)
        if abs(x - peak_x) < 40:
            y = peak_y + 6 * math.cos((x - peak_x) / 40 * math.pi) * 0.5
        pts.append((x, y))
    pts.append((W + OX + 10, base_y + 40))
    m = cv.mask().poly(pts)
    cv.paint(m, color, grad=grad, tex=0.05)
    if rim:
        cv.paint(cv.mask().poly(pts).soft(10).arr() - m.arr(), rim, alpha=0.6)


def rooftops(cv, base_y, seed, roof="#6e3424", wall="#2a1a16", n=9, hmin=110, hmax=260, light=None):
    rng = np.random.default_rng(seed)
    cv.paint(cv.mask().rect(-OX, base_y - hmin * 0.7, W + OX, base_y + 400), wall, tex=0.12)
    x = -OX - 20
    while x < W + OX:
        bw = rng.uniform(110, 230)
        bh = rng.uniform(hmin, hmax)
        top = base_y - bh
        cv.paint(cv.mask().rect(x, top, x + bw, base_y + 400), wall, tex=0.12)
        pitch = rng.uniform(18, 34)
        cv.paint(cv.mask().poly([(x - 12, top + 4), (x + bw / 2, top - pitch), (x + bw + 12, top + 4)]), roof, tex=0.15)
        if light:
            cv.paint(cv.mask().rect(x + bw * 0.62, top + 6, x + bw, base_y + 400), light, alpha=0.18)
        # windows / doors
        if rng.random() < 0.6:
            wx = x + rng.uniform(20, bw - 50)
            cv.paint(cv.mask().rect(wx, top + bh * 0.35, wx + 26, top + bh * 0.35 + 38), "#0b0706", alpha=0.85)
        x += bw - rng.uniform(4, 14)


def colonnade(cv, base_y, x0, x1, h, color="#2b1d18", n=6):
    step = (x1 - x0) / (n - 1)
    cv.paint(cv.mask().rect(x0 - 30, base_y - h - 40, x1 + 30, base_y - h), color)
    cv.paint(cv.mask().poly([(x0 - 40, base_y - h - 40), ((x0 + x1) / 2, base_y - h - 120), (x1 + 40, base_y - h - 40)]), color)
    for i in range(n):
        cx = x0 + i * step
        cv.paint(cv.mask().rect(cx - 14, base_y - h, cx + 14, base_y), color)


def person(cv, x, feet, h, pose="stand", color="#120c0a", flip=1, carry=False, alpha=1.0):
    """Simple robed silhouette. pose: stand | point | run | walk"""
    s = h / 300.0
    m = cv.mask()
    hr = 18 * s
    lean = {"run": 26, "walk": 8}.get(pose, 0) * s * flip
    hx_, hy = x + lean, feet - h + hr
    m.ellipse(hx_, hy, hr, hr * 1.08)
    neck = hy + hr
    sh = 42 * s
    m.poly([(hx_ - sh, neck + 14 * s), (hx_ + sh, neck + 14 * s), (x + 50 * s, feet - 90 * s), (x - 50 * s, feet - 90 * s)])
    if pose == "run":
        m.line([(x - 10 * s * flip, feet - 95 * s), (x - 60 * s * flip, feet - 30 * s), (x - 95 * s * flip, feet)], 22 * s)
        m.line([(x + 10 * s * flip, feet - 95 * s), (x + 55 * s * flip, feet - 50 * s), (x + 70 * s * flip, feet)], 22 * s)
        m.line([(hx_ - 30 * s * flip, neck + 24 * s), (x - 70 * s * flip, neck + 90 * s)], 18 * s)
        m.line([(hx_ + 30 * s * flip, neck + 24 * s), (x + 85 * s * flip, neck + 40 * s)], 18 * s)
    else:
        m.line([(x - 18 * s, feet - 95 * s), (x - 24 * s, feet)], 24 * s)
        m.line([(x + 18 * s, feet - 95 * s), (x + 28 * s, feet)], 24 * s)
        if pose == "point":
            m.line([(hx_ + 28 * s * flip, neck + 26 * s), (x + 150 * s * flip, neck - 40 * s)], 19 * s)
            m.line([(hx_ - 30 * s * flip, neck + 26 * s), (x - 52 * s * flip, neck + 110 * s)], 19 * s)
        else:
            m.line([(hx_ - 36 * s, neck + 26 * s), (x - 56 * s, neck + 120 * s)], 19 * s)
            m.line([(hx_ + 36 * s, neck + 26 * s), (x + 56 * s, neck + 120 * s)], 19 * s)
    if carry:
        px_, py_ = hx_ + 46 * s * flip, neck - 26 * s
        m.ellipse(px_, py_, 30 * s, 38 * s)
        m.rect(px_ - 9 * s, py_ - 62 * s, px_ + 9 * s, py_ - 30 * s)
        m.line([(hx_ + 30 * s * flip, neck + 24 * s), (px_, py_ + 10 * s)], 16 * s)
    cv.paint(m, color, alpha=alpha)


def pot(cv, x, base, r, col="#7a3b22", dark="#1a0d08", light="#c06a3c"):
    m = cv.mask().ellipse(x, base - r, r, r * 1.05)
    m.rect(x - r * 0.42, base - r * 2.25, x + r * 0.42, base - r * 1.6)
    cv.paint(m, col, tex=0.18, grad=(base - r * 2.3, light, base, dark))
    cv.paint(cv.mask().ellipse(x, base - r * 2.25, r * 0.55, r * 0.16), "#3b1a10")
    cv.paint(cv.mask().ellipse(x, base - r * 2.23, r * 0.40, r * 0.10), "#090403")
    cv.paint(cv.mask().ellipse(x - r * 0.35, base - r * 1.25, r * 0.18, r * 0.45).soft(6), "#ffd9a0", alpha=0.25)
    cv.paint(cv.mask().ellipse(x, base + 2, r * 1.05, r * 0.18).soft(6), "#000000", alpha=0.5)


def cobbles(cv, y0, y1, seed=3, col="#3a302a"):
    rng = np.random.default_rng(seed)
    cv.paint(cv.mask().rect(-OX, y0, W + OX, y1 + 200), "#221b17", tex=0.2)
    y = y0
    while y < y1 + 150:
        persp = 0.4 + 0.6 * (y - y0) / max(1, (y1 - y0))
        rh = 26 * persp
        x = -OX + rng.uniform(-40, 0)
        while x < W + OX:
            rw = rng.uniform(60, 110) * persp
            sh = rng.uniform(-0.12, 0.12)
            c = "#%02x%02x%02x" % tuple(int(v * (1 + sh)) for v in (58, 49, 43))
            cv.paint(cv.mask().ellipse(x + rw / 2, y + rh / 2, rw / 2 - 3, rh / 2 - 2), c, tex=0.2)
            x += rw
        y += rh


# ---------------------------------------------------------------- dynamic (per frame) helpers

def frame_from(static, z, pan=(0, 0)):
    """Crop the static layer for camera zoom z>=1 (1 = full margin view) and pan in screen px."""
    cw, ch = LW / (M * z), LH / (M * z)
    cx = LW / 2 + pan[0] * (LW / W)
    cy = LH / 2 + pan[1] * (LH / H)
    box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
    return static.resize((W, H), Image.BILINEAR, box=box)


_fonts = {}


def font(path, size, var=None):
    k = (path, int(size), var)
    if k not in _fonts:
        f = ImageFont.truetype(path, int(size))
        if var:
            f.set_variation_by_name(var)
        _fonts[k] = f
    return _fonts[k]


def text(d, x, y, s, f, fill=(255, 255, 255), stroke=8, sfill=(0, 0, 0), anchor="mm", shadow=True, alpha=255):
    if shadow:
        d.text((x + 4, y + 6), s, font=f, anchor=anchor, fill=(0, 0, 0, int(140 * alpha / 255)), stroke_width=stroke, stroke_fill=(0, 0, 0, int(140 * alpha / 255)))
    d.text((x, y), s, font=f, anchor=anchor, fill=tuple(fill[:3]) + (alpha,), stroke_width=stroke, stroke_fill=tuple(sfill[:3]) + (alpha,))


def ease_out(u):
    u = min(1, max(0, u)); return 1 - (1 - u) ** 3


def out_back(u):
    u = min(1, max(0, u)); c1 = 1.7; c3 = c1 + 1
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2
