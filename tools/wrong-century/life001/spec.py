# Wrong Century, Life #001 (fuller, Pompeii, 79 AC): scenes, motion and sound cues.
# Loaded by wc_render.py, which already has wc_kit's names in scope.
import math
import numpy as np
from PIL import ImageDraw, ImageFilter, Image

EPISODE = dict(
    number="001",
    title=["YOU ARE A FULLER.", "POMPEII · 79 AC"],
    cover_text="YOUR JOB.",
    odds="6/10",
    odds_note="ONLY IF YOU RAN",
    odds_beat=14,
    tease_beat=15,
)

# ------------------------------------------------------------------ static painters


def p_vat(cv):
    cv.vgrad([(0, "#1d140e"), (1920, "#0d0906")])
    cv.paint(cv.mask().rect(-OX, -OY, W + OX, H + OY), "#2e231c", tex=0.45)
    for y in (380, 1500, 1760):
        cv.paint(cv.mask().line([(-OX, y), (W + OX, y + 30)], 5), "#120d0a", alpha=0.7)
    cv.glow(260, 260, 1500, "#6a4220", 0.55)
    # vat
    cv.paint(cv.mask().ellipse(540, 1010, 520, 350).soft(18), "#000000", alpha=0.7)
    cv.paint(cv.mask().ellipse(540, 1000, 505, 335), "#6a5d52", tex=0.3, grad=(660, "#8d7d6e", 1340, "#3e352e"))
    cv.paint(cv.mask().ellipse(540, 1012, 448, 286), "#b88a2a", tex=0.08, grad=(726, "#e0b347", 1300, "#6d4f12"))
    cv.paint(cv.mask().ring(540, 1012, 448, 286, 26).soft(10), "#2a1e08", alpha=0.55)
    cv.paint(cv.mask().ellipse(430, 900, 200, 70).soft(30), "#ffe9a8", alpha=0.35)
    # wool floating
    for (wx, wy, s) in ((735, 930, 1.0), (330, 1090, 0.8), (600, 1180, 0.55)):
        m = cv.mask()
        for k in range(7):
            a = k / 7 * math.tau
            m.ellipse(wx + math.cos(a) * 40 * s, wy + math.sin(a) * 16 * s, 62 * s, 26 * s)
        cv.paint(m.soft(3), "#d9ccb0", alpha=0.92, tex=0.35)
        cv.paint(cv.mask().ellipse(wx - 20 * s, wy - 10 * s, 50 * s, 14 * s).soft(6), "#fff6e0", alpha=0.4)
    # submerged feet (refracted, tinted)
    for sx in (-1, 1):
        cx = 540 + sx * 125
        m = cv.mask().poly([(cx - 44, 1270), (cx + 44, 1270), (cx + 36 + sx * 6, 1120), (cx - 36 + sx * 6, 1120)])
        m.ellipse(cx + sx * 6, 1080, 52, 78)
        for k in range(5):
            m.ellipse(cx + sx * 6 - 36 + k * 18, 1004 + abs(k - 2) * 7, 11, 14)
        cv.paint(m.soft(4), "#a8743e", alpha=0.78)
    # front rim (over the submerged legs)
    # shins above the surface
    for sx in (-1, 1):
        top_c = 540 + sx * 125
        bot_c = 540 + sx * 320
        m = cv.mask().poly([(bot_c - 150, 2050), (bot_c + 150, 2050), (top_c + 47, 1272), (top_c - 47, 1272)])
        m.ellipse(top_c, 1272, 47, 14)
        cv.paint(m, "#b57a55", tex=0.18, grad=(1270, "#8f5a3a", 2050, "#d39a70"))
        cv.paint(cv.mask().poly([(bot_c + sx * 150, 2050), (bot_c + sx * 110, 2050), (top_c + sx * 34, 1272), (top_c + sx * 47, 1272)]).soft(6), "#2a160c", alpha=0.45)
        cv.paint(cv.mask().poly([(bot_c - sx * 150, 2050), (bot_c - sx * 120, 2050), (top_c - sx * 40, 1272), (top_c - sx * 47, 1272)]).soft(8), "#ffd0a0", alpha=0.25)
        cv.paint(cv.mask().ellipse(top_c, 1290, 70, 18).soft(8), "#3a2508", alpha=0.6)
    # tunic hem at the bottom of frame
    pts = [(-OX, 2100), (-OX, 1830)]
    for i in range(13):
        x = -OX + i * (W + 2 * OX) / 12
        pts.append((x, 1800 + 40 * math.sin(i * 1.7) + (60 if i in (5, 6, 7) else 0)))
    pts.append((W + OX, 2100))
    cv.paint(cv.mask().poly(pts), "#4b3a2c", tex=0.35, grad=(1780, "#6b5440", 2000, "#2a2018"))


def p_dawn(cv):
    cv.vgrad([(0, "#141a36"), (600, "#4f3d62"), (1000, "#c9785a"), (1230, "#f6b26b")])
    cv.glow(300, 1180, 700, "#ff9a4a", 0.8)
    vesuvius(cv, 1270, 640, 760, "#3b2d48", grad=(760, "#4e3d5d", 1270, "#2b2236"), rim="#f0a070")
    cv.haze(1080, 1320, "#e7a073", 0.45)
    colonnade(cv, 1500, 70, 330, 270, "#1b1210")
    rooftops(cv, 1500, 2, roof="#4b2219", wall="#1b1210", light="#ffb070")
    cobbles(cv, 1500, 1920)
    cv.paint(cv.mask().rect(-OX, 1490, W + OX, 1530), "#3d2f26", tex=0.3)
    for x in (300, 540, 780):
        cv.paint(cv.mask().ellipse(x, 1720, 95, 34), "#6a5a4c", tex=0.3, grad=(1690, "#8a7866", 1750, "#3a3028"))
    cv.glow(300, 1250, 900, "#ff8a3a", 0.25)


def p_pots(cv):
    cv.vgrad([(0, "#2a1d16"), (1920, "#140d0a")])
    cv.paint(cv.mask().rect(-OX, -OY, W + OX, 1560), "#8a5e3e", tex=0.35, grad=(0, "#5e3e2a", 1560, "#a8754c"))
    cv.paint(cv.mask().rect(-OX, 1180, W + OX, 1560), "#7a2318", tex=0.3)
    cv.paint(cv.mask().rect(-OX, 1170, W + OX, 1185), "#2c120c")
    cv.paint(cv.mask().rect(640, 520, 940, 1560), "#120a07")
    cv.paint(cv.mask().rect(625, 505, 955, 525), "#3a2418")
    cv.glow(1000, 300, 1300, "#ffb469", 0.45)
    cv.paint(cv.mask().rect(-OX, 1560, W + OX, 1650), "#4a3a30", tex=0.3)
    cobbles(cv, 1650, 1920, seed=5)
    for (x, r) in ((150, 72), (330, 86), (520, 70)):
        pot(cv, x, 1585, r)
    person(cv, 860, 1640, 700, pose="walk", color="#0d0806", flip=-1)
    cv.glow(1050, 900, 700, "#ffc27a", 0.25)


def p_wool(cv):
    cv.vgrad([(0, "#1a120c"), (1920, "#0d0805")])
    cv.paint(cv.mask().ellipse(540, 980, 900, 760), "#b4862a", tex=0.1, grad=(300, "#e8bb4f", 1700, "#5d420f"))
    rng = np.random.default_rng(11)
    for (wx, wy, s) in ((420, 800, 1.6), (700, 1130, 1.3), (330, 1330, 1.0)):
        m = cv.mask()
        for k in range(16):
            a = rng.uniform(0, math.tau); rr = rng.uniform(0, 70) * s
            m.ellipse(wx + math.cos(a) * rr, wy + math.sin(a) * rr * 0.5, rng.uniform(40, 80) * s, rng.uniform(16, 30) * s)
        cv.paint(m.soft(2), "#dccfb4", tex=0.45)
        f = cv.mask()
        for k in range(40):
            a = rng.uniform(0, math.tau); rr = rng.uniform(30, 120) * s
            x0, y0 = wx + math.cos(a) * rr * 0.6, wy + math.sin(a) * rr * 0.3
            f.line([(x0, y0), (x0 + math.cos(a) * 60 * s, y0 + math.sin(a) * 25 * s)], 2.5)
        cv.paint(f, "#efe4cc", alpha=0.6)
    cv.paint(cv.mask().ellipse(600, 560, 300, 80).soft(40), "#fff1c0", alpha=0.3)
    cv.paint(cv.mask().ring(540, 980, 900, 760, 120).soft(40), "#1a1006", alpha=0.6)


def p_tax(cv):
    cv.vgrad([(0, "#120c08"), (1920, "#070504")])
    cv.glow(540, 860, 1200, "#5a3a14", 0.7)
    cx, cy, r = 540, 860, 330
    cv.paint(cv.mask().ellipse(cx + 18, cy + 26, r, r).soft(20), "#000000", alpha=0.7)
    cv.paint(cv.mask().ellipse(cx, cy, r, r), "#c9962e", tex=0.2, grad=(cy - r, "#f3cf6a", cy + r, "#7a5414"))
    cv.paint(cv.mask().ring(cx, cy, r - 30, r - 30, 10), "#7a5414", alpha=0.7)
    # generic laureate profile (not a specific coin)
    m = cv.mask().ellipse(cx + 10, cy - 30, 120, 140)
    m.poly([(cx - 70, cy + 70), (cx + 80, cy + 60), (cx + 100, cy + 200), (cx - 90, cy + 210)])
    m.poly([(cx + 120, cy - 40), (cx + 160, cy + 10), (cx + 118, cy + 30)])
    cv.paint(m, "#a77a22", tex=0.15)
    lm = cv.mask()
    for k in range(9):
        a = -2.4 + k * 0.26
        lm.ellipse(cx + 10 + math.cos(a) * 128, cy - 40 + math.sin(a) * 140, 24, 10)
    cv.paint(lm, "#5e420e")
    cv.paint(cv.mask().ellipse(cx - 120, cy - 170, 90, 40).soft(30), "#fff5c8", alpha=0.45)
    for (x, y, s) in ((200, 1450, 1.0), (330, 1500, 0.8), (820, 1470, 0.9), (700, 1530, 0.7)):
        cv.paint(cv.mask().ellipse(x, y, 90 * s, 26 * s), "#b8862a", grad=(y - 26, "#e8c060", y + 26, "#6a4a12"))
    cv.paint(cv.mask().rect(-OX, 1520, W + OX, H + OY).soft(30), "#000000", alpha=0.4)


def p_workshop(cv):
    cv.vgrad([(0, "#2b1b12"), (1920, "#120b08")])
    cv.paint(cv.mask().rect(-OX, -OY, W + OX, 1450), "#6a4630", tex=0.35, grad=(0, "#3e2a1c", 1450, "#7e5638"))
    for ax in (170, 540, 910):
        cv.paint(cv.mask().rect(ax - 120, 700, ax + 120, 1450).ellipse(ax, 700, 120, 120), "#1a100b")
    cv.paint(cv.mask().rect(470, 600, 610, 830).ellipse(540, 600, 70, 70), "#ffd59a", alpha=0.85)
    cv.paint(cv.mask().poly([(470, 640), (610, 640), (900, 1920), (180, 1920)]).soft(30), "#ffcf8a", alpha=0.22)
    cols = ["#8c2a1e", "#c79a3c", "#d9cfbd", "#7a3a5a", "#c45a26", "#d9cfbd"]
    for row, y in enumerate((260, 470)):
        cv.paint(cv.mask().line([(-OX, y), (W + OX, y + 20)], 4), "#1a100b")
        x = -40 + row * 70
        i = row
        while x < W + 40:
            w = 120 + (i * 37) % 60
            h = 300 + (i * 53) % 160
            c = cols[i % len(cols)]
            m = cv.mask().poly([(x, y + 2), (x + w, y + 6), (x + w - 8, y + h), (x + 6, y + h - 14)])
            cv.paint(m, c, tex=0.35)
            cv.paint(cv.mask().rect(x + w * 0.65, y, x + w, y + h).soft(10), "#000000", alpha=0.25)
            x += w + 26; i += 1
    cv.paint(cv.mask().rect(-OX, 1450, W + OX, H + OY), "#2a1f18", tex=0.35)
    for (x, y, s) in ((230, 1640, 1.0), (840, 1700, 1.15)):
        cv.paint(cv.mask().ellipse(x, y, 190 * s, 80 * s), "#6a5d52", tex=0.3)
        cv.paint(cv.mask().ellipse(x, y + 6, 160 * s, 60 * s), "#b0822a", grad=(y - 60, "#d9a840", y + 60, "#6a4c10"))
    person(cv, 560, 1640, 520, "stand", "#120b08")


def p_noon(cv):
    cv.vgrad([(0, "#2e6bb0"), (1100, "#9cc4e4"), (1350, "#d8e6ee")])
    cv.glow(900, 200, 600, "#ffffff", 0.35)
    vesuvius(cv, 1350, 720, 880, "#5d6447", grad=(880, "#6c7352", 1350, "#3f4434"))
    cv.haze(1200, 1400, "#dfe8ec", 0.4)
    rooftops(cv, 1560, 4, roof="#8e4632", wall="#b08a66", light="#fff0d0", hmin=90, hmax=200)
    cv.paint(cv.mask().rect(-OX, 1560, W + OX, H + OY), "#5a4a3c", tex=0.3)
    person(cv, 300, 2000, 1050, pose="point", color="#140e0b", flip=1)


def p_stops(cv):
    cv.vgrad([(0, "#1f5fa8"), (1300, "#8db8dc"), (1650, "#c9dce8")])
    vesuvius(cv, 1680, 540, 1150, "#4c5340", grad=(1150, "#596048", 1680, "#30342a"))
    cv.haze(1550, 1720, "#d6e2ea", 0.35)
    rooftops(cv, 1820, 6, roof="#2a1612", wall="#170d0a", hmin=80, hmax=170)


def p_column(cv):
    cv.vgrad([(0, "#2c241f"), (900, "#5a4636"), (1500, "#8a6a4e")])
    vesuvius(cv, 1480, 620, 1060, "#2a221d", grad=(1060, "#33291f", 1480, "#1c1613"))
    cv.haze(1350, 1550, "#7a5e46", 0.4)
    rooftops(cv, 1700, 8, roof="#24130f", wall="#140c09", hmin=120, hmax=280)
    cv.paint(cv.mask().rect(-OX, 1700, W + OX, H + OY), "#3a322c", tex=0.4)


def p_choice(cv):
    # top: the road out
    cv.vgrad([(0, "#2a221e"), (900, "#5e4a3a"), (960, "#5e4a3a"), (961, "#3a2418"), (1920, "#1a0f0a")])
    top = cv.mask().rect(-OX, -OY, W + OX, 960)
    cv.paint(cv.mask().poly([(380, 960), (700, 960), (600, 640), (480, 640)]), "#3a312a", tex=0.4)
    cv.paint(cv.mask().rect(300, 380, 780, 660), "#1a120e")
    cv.paint(cv.mask().rect(450, 470, 630, 660).ellipse(540, 470, 90, 90), "#8a6a50")
    for x, h_ in ((500, 120), (560, 100), (610, 110), (440, 90)):
        person(cv, x, 700 + (x % 50), h_, "run", "#0e0806", flip=-1 if x > 540 else 1)
    cv.paint(cv.mask().rect(-OX, 640, 300, 960), "#1a120e", tex=0.2)
    cv.paint(cv.mask().rect(780, 640, W + OX, 960), "#1a120e", tex=0.2)
    # bottom: the door you'd guard
    cv.paint(cv.mask().rect(-OX, 960, W + OX, H + OY), "#6a4630", tex=0.35, grad=(960, "#4a2f20", 1920, "#2a1a10"))
    cv.paint(cv.mask().rect(330, 1180, 750, 1920), "#2a170c")
    cv.glow(540, 1500, 600, "#ffb060", 0.6)
    for (x, y, s) in ((440, 1760, 1.0), (640, 1780, 0.9), (540, 1660, 0.8)):
        cv.paint(cv.mask().ellipse(x, y, 110 * s, 70 * s), "#d8cbb0", tex=0.4)
    cv.paint(cv.mask().rect(-OX, 955, W + OX, 965), "#d4a84a")


def p_crowd(cv):
    cv.vgrad([(0, "#1c1714"), (1100, "#3e3026"), (1500, "#5a3e2a")])
    cv.glow(850, 1150, 700, "#b0502a", 0.35)
    rooftops(cv, 1380, 9, roof="#1a100c", wall="#120b08", hmin=140, hmax=320)
    cv.paint(cv.mask().rect(-OX, 1380, W + OX, H + OY), "#5c5750", tex=0.4, grad=(1380, "#4a453f", 1920, "#77706a"))
    rng = np.random.default_rng(4)
    for k in range(14):
        depth = rng.uniform(0, 1)
        y = 1420 + depth * 420
        h_ = 160 + depth * 420
        x = rng.uniform(-40, W + 40)
        rng.random()
        person(cv, x, y, h_, "run", "#0b0806", flip=-1, alpha=0.75 + 0.25 * depth)


def p_surge(cv):
    cv.vgrad([(0, "#0e0b0a"), (900, "#2a1f19"), (1400, "#4a3426")])
    rng = np.random.default_rng(12)
    for k in range(60):
        x = rng.uniform(-100, W + 100); y = rng.uniform(800, 1350)
        r = rng.uniform(90, 220)
        cv.paint(cv.mask().ellipse(x, y, r, r * 0.8).soft(14), "#6a5a50" if rng.random() < 0.5 else "#4a3e38", alpha=0.85, tex=0.2)
    cv.glow(540, 1380, 1100, "#e0602a", 0.55)
    rooftops(cv, 1560, 13, roof="#0d0907", wall="#0a0705", hmin=160, hmax=330)
    colonnade(cv, 1560, 620, 960, 330, "#0b0806")
    cv.paint(cv.mask().rect(-OX, 1560, W + OX, H + OY), "#1a1512", tex=0.4)


def _facade(cv, y0, y1, ruined):
    if not ruined:
        cv.paint(cv.mask().rect(-OX, y0, W + OX, y1), "#b07a50", tex=0.3)
        cv.paint(cv.mask().rect(-OX, y0 + (y1 - y0) * 0.62, W + OX, y1), "#7a2318", tex=0.3)
        cv.paint(cv.mask().rect(330, y0 + 180, 750, y1), "#1a0f0a")
        cv.glow(540, y1 - 160, 380, "#ffb060", 0.6)
        cv.paint(cv.mask().poly([(260, y0 + 150), (820, y0 + 150), (880, y0 + 230), (200, y0 + 230)]), "#8c2a1e", tex=0.3)
        for x, r in ((170, 52), (900, 58)):
            pot(cv, x, y1 - 30, r)
        person(cv, 470, y1 - 20, 300, "stand", "#120b08")
    else:
        cv.paint(cv.mask().rect(-OX, y0, W + OX, y1), "#78a6d6", grad=(y0, "#4f86c4", y1, "#b5d0e8"))
        m = cv.mask().poly([(-OX, y1), (-OX, y0 + 300), (120, y0 + 260), (200, y0 + 330), (330, y0 + 290), (330, y1)])
        m.poly([(750, y1), (750, y0 + 320), (860, y0 + 250), (980, y0 + 300), (W + OX, y0 + 280), (W + OX, y1)])
        cv.paint(m, "#a8988a", tex=0.4, grad=(y0 + 250, "#c4b4a4", y1, "#7a6c60"))
        cv.paint(cv.mask().rect(-OX, y0 + (y1 - y0) * 0.75, W + OX, y1), "#8a3a2a", alpha=0.35, tex=0.5)
        cv.paint(cv.mask().rect(330, y0 + 400, 750, y1), "#bfae96", alpha=0.6, tex=0.3)
        cv.paint(cv.mask().rect(-OX, y1 - 70, W + OX, y1), "#6a6a3a", tex=0.6)
        cv.paint(cv.mask().ellipse(540, y1 - 90, 150, 50), "#8a7c6c", tex=0.4)


def p_today(cv):
    cv.vgrad([(0, "#2a1a10"), (1920, "#2a1a10")])
    cv.paint(cv.mask().rect(-OX, -OY, W + OX, 960), "#4a2a18", grad=(-OY, "#e08a4a", 960, "#4a2a18"))
    _facade(cv, 120, 960, False)
    _facade(cv, 960, 1920 + OY, True)
    cv.paint(cv.mask().rect(-OX, 955, W + OX, 965), "#d4a84a")


def p_odds(cv):
    cv.vgrad([(0, "#0f0c0a"), (1920, "#1c140f")])
    cv.glow(540, 1700, 1300, "#7a2a10", 0.5)
    cv.paint(cv.mask().rect(-OX, -OY, W + OX, H + OY), "#1a1410", alpha=0.3, tex=0.6)


def p_next(cv):
    cv.vgrad([(0, "#050404"), (1920, "#0b0807")])
    cv.glow(760, 1050, 700, "#a8641c", 0.55)
    # throne + seated king (left) and the taster (right)
    cv.paint(cv.mask().rect(140, 820, 470, 1500).ellipse(305, 820, 165, 90), "#140d08")
    person(cv, 305, 1480, 560, "stand", "#060403")
    person(cv, 740, 1520, 680, "stand", "#060403", flip=-1)
    cv.paint(cv.mask().poly([(640, 1100), (700, 1100), (690, 1160), (650, 1160)]).ellipse(670, 1100, 30, 8), "#d4a040")
    cv.paint(cv.mask().ellipse(305, 830, 60, 14), "#d4a040", alpha=0.8)
    cv.paint(cv.mask().rect(-OX, 1500, W + OX, H + OY), "#0d0a08", tex=0.3)


# ------------------------------------------------------------------ dynamic layers (screen space)

def d_vat(L, t, u, c):
    d = L.draw
    for sx in (-1, 1):
        x, y = c.tr(540 + sx * 125, 1280)
        for k in range(3):
            ph = (t * 0.7 + k / 3 + (0.5 if sx > 0 else 0)) % 1.0
            rx, ry = (60 + 110 * ph) * c.z, (16 + 30 * ph) * c.z
            a = int(120 * (1 - ph))
            d.ellipse([x - rx, y - ry, x + rx, y + ry], outline=(255, 236, 170, a), width=3)
    L.steam(t, (300, 760), n=7)


def d_dust(L, t, u, c):
    L.motes(t, 40, (255, 210, 150))


def d_dawn(L, t, u, c):
    L.motes(t, 30, (255, 200, 150))


def d_wool(L, t, u, c):
    L.steam(t, (200, 880), n=11, big=True)


def d_tax(L, t, u, c):
    rng = np.random.default_rng(5)
    d = L.draw
    for k in range(9):
        x0 = rng.uniform(80, 1000); sp = rng.uniform(900, 1500); ph = rng.uniform(0, 1)
        y = -100 + ((t * sp / 1000 + ph) % 1.0) * 1500
        w = 50 * abs(math.cos(t * 6 + k))
        d.ellipse([x0 - w - 6, y - 50, x0 + w + 6, y + 50], fill=(222, 170, 60, 220), outline=(120, 80, 20, 255), width=3)


def plume_puffs(g, peak, scale=1.0, umbrella=0.0, seed=1, t=0.0):
    """Return list of (x, y, r, shade) puffs for an eruption column grown to g (0..1)."""
    rng = np.random.default_rng(seed)
    px, py = peak
    hmax = 1100 * scale
    puffs = []
    n = 80
    for k in range(n):
        f = k / n
        if f > g:
            break
        y = py - f * hmax
        r = (40 + 170 * f ** 0.75) * scale
        cx = px + math.sin(f * 5 + t * 0.5) * 25 * scale
        for j in range(3):
            puffs.append((cx + rng.normal(0, 0.45) * r, y + rng.normal(0, 0.3) * r, r * rng.uniform(0.45, 0.8), f))
    if umbrella > 0 and g > 0.95:
        top = py - hmax
        for k in range(36):
            a = rng.uniform(-1, 1)
            x = px + a * 520 * umbrella * scale
            y = top + rng.normal(0, 40) * scale + abs(a) * 60 * scale
            puffs.append((x, y, (90 + rng.uniform(0, 90)) * scale * (0.6 + 0.4 * umbrella), 1.0))
    return puffs


def draw_plume(L, c, puffs, dark=(52, 47, 44), light=(150, 138, 126)):
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hi = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    db, dh, ds = ImageDraw.Draw(base), ImageDraw.Draw(hi), ImageDraw.Draw(sh)
    for (x, y, r, f) in puffs:
        X, Y = c.tr(x, y); R = r * c.z
        db.ellipse([X - R, Y - R, X + R, Y + R], fill=dark + (255,))
        dh.ellipse([X - R * 0.75, Y - R * 0.9, X + R * 0.25, Y - R * 0.1], fill=light + (255,))
        ds.ellipse([X - R * 0.3, Y - R * 0.1, X + R * 0.8, Y + R * 0.9], fill=(14, 12, 11, 255))
    a = base.getchannel("A")
    for lay, k in ((sh, 0.35), (hi, 0.28)):
        m = Image.fromarray((np.asarray(lay.getchannel("A"), np.float32) * k).astype(np.uint8))
        m = Image.fromarray(np.minimum(np.asarray(m), np.asarray(a)))
        lay.putalpha(m)
        base.alpha_composite(lay)
    L.img.alpha_composite(base.filter(ImageFilter.GaussianBlur(5)))


def d_noon(L, t, u, c):
    ts = c.word("points")
    if t >= ts:
        g = min(1, (t - ts) / 4.0) * 0.18
        draw_plume(L, c, plume_puffs(g, (720, 885), 0.8, t=t))


def d_stops(L, t, u, c):
    g = 0.15 + 0.85 * min(1, u * 1.1)
    draw_plume(L, c, plume_puffs(g, (540, 1155), 1.0, umbrella=min(1, max(0, u * 3 - 1.8)), seed=2, t=t),
               dark=(48, 44, 42), light=(170, 160, 150))


def d_column(L, t, u, c):
    draw_plume(L, c, plume_puffs(1.0, (620, 1065), 0.95, umbrella=1.0, seed=3, t=t), dark=(34, 30, 27), light=(110, 98, 86))
    L.fall(t, 70, (190, 180, 170), size=(5, 13), speed=(700, 1300))
    L.darken(0.35 * u)


def d_choice(L, t, u, c):
    L.fall(t, 40, (160, 150, 140), size=(3, 7), speed=(500, 900))


def d_crowd(L, t, u, c):
    L.fall(t, 90, (150, 140, 130), size=(3, 8), speed=(600, 1100))


def d_surge(L, t, u, c):
    L.fall(t, 120, (120, 110, 100), size=(3, 9), speed=(500, 1000))
    L.glow_flicker(t, (540, 1300), (255, 120, 50))
    L.darken(0.25 * u)


def d_odds(L, t, u, c):
    L.embers(t, 40)


def d_next(L, t, u, c):
    L.candle(t, (760, 1050))


# ------------------------------------------------------------------ scenes (one per narration beat)
# z = camera zoom from..to (1 = full frame), pan = (x, y) in screen px from..to, cap_y = caption height
SCENES = [
    dict(paint=p_vat, dyn=d_vat, z=(1.0, 1.05), hook_text=True),
    dict(paint=p_vat, dyn=d_vat, z=(1.06, 1.11), pan=((0, 0), (0, 60)), captions=False, title_card=True),
    dict(paint=p_dawn, dyn=d_dawn, z=(1.0, 1.06), pan=((-30, 0), (30, 0)), odds_tease=True),
    dict(paint=p_pots, dyn=d_dust, z=(1.02, 1.08), pan=((40, 0), (-20, 0))),
    dict(paint=p_wool, dyn=d_wool, z=(1.0, 1.08)),
    dict(paint=p_tax, dyn=d_tax, z=(1.0, 1.05), stamp=("TAXED", "taxes")),
    dict(paint=p_workshop, dyn=d_dust, z=(1.0, 1.06), pan=((0, -30), (0, 20))),
    dict(paint=p_noon, dyn=d_noon, z=(1.0, 1.05), pan=((0, 0), (40, -30))),
    dict(paint=p_stops, dyn=d_stops, z=(1.0, 1.0), captions_y=1560),
    dict(paint=p_column, dyn=d_column, z=(1.0, 1.07), shake=3),
    dict(paint=p_choice, dyn=d_choice, z=(1.0, 1.02), labels=[("RUN", 300, "s"), ("STAY", 1240, "w:stay")], captions_y=1700),
    dict(paint=p_crowd, dyn=d_crowd, z=(1.04, 1.08), pan=((40, 0), (-40, 0))),
    dict(paint=p_surge, dyn=d_surge, z=(1.0, 1.1), shake=4),
    dict(paint=p_today, dyn=None, z=(1.0, 1.03), labels=[("79 AC", 300, "s"), ("TODAY", 1140, "w:today")], captions_y=1700),
    dict(paint=p_odds, dyn=d_odds, z=(1.0, 1.0), captions=False),
    dict(paint=p_next, dyn=d_next, z=(1.0, 1.06), next_title=True),
]

# sound cues: (kind, anchor, length) — anchor "s" = beat start, "w:word" = that word, "e" = beat end
SFX = {
    0: [("slosh", "s", 3.0)],
    1: [("slosh", "s", 4.0), ("whoosh", "s", 0.5)],
    2: [("whoosh", "s", 0.6), ("birds", "s", 3.0)],
    3: [("whoosh", "s", 0.5), ("clay", "w:pots", 0.4), ("street", "s", 4.0)],
    4: [("whoosh", "s", 0.5), ("slosh", "s", 2.4)],
    5: [("coins", "s", 1.2), ("thud", "w:taxes", 0.6)],
    6: [("whoosh", "s", 0.5), ("street", "s", 3.8)],
    7: [("whoosh", "s", 0.5), ("rumble", "w:points", 2.5)],
    9: [("boom", "s", 3.0), ("rumble", "s", 4.6), ("pebbles", "w:stones", 3.0)],
    10: [("whoosh", "s", 0.6), ("heartbeat", "s", 4.0)],
    11: [("whoosh", "s", 0.6), ("crowd", "s", 3.2), ("rumble", "s", 3.2)],
    12: [("whoosh", "s", 0.6), ("roar", "w:burning", 3.5)],
    13: [("whoosh", "s", 0.6), ("wind", "w:today", 2.5)],
    14: [("stamp", "w:six", 2.0)],
    15: [("whoosh", "s", 0.6), ("crackle", "s", 3.2)],
}
# music: "calm" until the silence, cut at beat 8, "dread" from beat 9, drop to "low" at the odds, "eerie" for the tease
MUSIC = [("calm", 0, 8), ("dread", 9, 14), ("low", 14, 15), ("eerie", 15, 16)]
