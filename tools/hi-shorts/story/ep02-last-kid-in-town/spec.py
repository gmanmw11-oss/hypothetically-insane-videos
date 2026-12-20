exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
EPISODE = 2
exec(open("/home/user/hi-shorts/story/storykit.py").read())
TWIST_SCENE = 3; MUSIC_ROOT = 38; MUSIC_BPM = 70; MOOD = "horror"
GR = WHITE

def silhouette(g, x, y, s, t, grin=1.0, eyes=None):
    al = 245
    g.circle(x, y, 44 * s, fill=(8, 6, 10, al))
    for k in (-1, 1): g.ellipse(x + k * 40 * s, y + 50 * s, 26 * s, 70 * s, fill=(8, 6, 10, al))      # long hair
    g.poly([(x - 38 * s, y + 40 * s), (x + 38 * s, y + 40 * s), (x + 95 * s, y + 260 * s), (x - 95 * s, y + 260 * s)], fill=(8, 6, 10, al))
    if eyes is None:
        for k in (-1, 1): g.circle(x + k * 16 * s, y - 6 * s, 5 * s, fill=(240, 240, 240, 255))
    else:
        glow_eyes(g, x, y - 6 * s, 0.55 * s, t, 255)
    if grin > 0:   # too-wide white grin
        gw = 30 * s * grin
        g.d.chord([*g.P(x - gw, y + 4 * s), *g.P(x + gw, y + 30 * s)], 0, 180, fill=(235, 235, 235, 255))


def creepy_mom(g, cx, cy, fs, t, glint=False):
    ms = 1.3 * fs; my = cy; hcol = HAIR[0]
    g.rrect(cx - 170 * ms, my - 130 * ms, cx + 170 * ms, my + 175 * ms, int(70 * ms), fill=hcol, outline=OUTL, w=3)
    face_big(g, cx, my, ms, 0.0, mood="happy", water=False, shirt=hexc("#e5989b"), hair=0)
    for side in (-1, 1):
        g.poly([(cx + side * 140 * ms, my - 60 * ms), (cx + side * 175 * ms, my + 170 * ms), (cx + side * 120 * ms, my + 150 * ms), (cx + side * 128 * ms, my - 20 * ms)], fill=hcol, outline=OUTL, w=3)
    for side in (-1, 1):
        ex = cx + side * 46 * ms; ey = my - 4 * ms
        if glint:
            g.ellipse(ex, ey, 42 * ms, 50 * ms, fill=(255, 226, 90), outline=OUTL, w=3)
            g.ellipse(ex, ey, 7 * ms, 40 * ms, fill=(30, 5, 5))
            g.ellipse(ex, ey, 70 * ms, 70 * ms, fill=(255, 220, 60, 50))
        else:
            g.ellipse(ex, ey, 42 * ms, 50 * ms, fill=WHITE, outline=OUTL, w=3)
            g.circle(ex, ey, max(2.5, 6 * fs), fill=OUTL)
            for k in range(3):
                g.line([(cx + side * (46 + 26 * (k - 1)) * ms, my + 22 * ms), (cx + side * (46 + 14 * (k - 1)) * ms, my + 8 * ms)], (220, 40, 40, 200), 2)
    gw = 92 * ms; gy = my + 52 * ms
    g.d.chord([*g.P(cx - gw, gy - 30 * ms), *g.P(cx + gw, gy + 40 * ms)], 0, 180, fill=hexc("#3a0d0d"), outline=OUTL, width=max(1, int(g.L(3))))
    for k in range(1, 11):
        xx = cx - gw + k * 2 * gw / 11; g.poly([(xx - 7 * ms, gy + 4 * ms), (xx + 7 * ms, gy + 4 * ms), (xx, gy + 24 * ms)], fill=WHITE)

def eye_slats(g, t, ey, big=True):
    g.rrect(-20, ey - 130, 560, ey + 130, 0, fill=hexc("#120d0b"))
    g.ellipse(270, ey, 130, 52, fill=WHITE, outline=OUTL, w=5)
    for k in range(4):
        a = -0.5 + k * 0.33; g.line([(270 + 120 * math.cos(a + 3.14 * (k % 2)), ey + 30 * math.sin(a)), (270 + 70 * math.cos(a + 3.14 * (k % 2)), ey + 12 * math.sin(a))], (220, 40, 40, 220), 3)
    dx = math.sin(t * 2.2) * 34 + math.sin(t * 31) * 3
    g.circle(270 + dx, ey, 32, fill=hexc("#5a3b1e")); g.circle(270 + dx, ey, 15, fill=OUTL); g.circle(262 + dx, ey - 10, 6, fill=WHITE)
    g.ellipse(170, ey + 60 + (t * 30) % 40, 7, 11, fill=hexc("#8ecae6"))   # tear
    for yy in (ey - 130, ey + 52):   # slat bars across the eye
        g.rrect(-20, yy, 560, yy + 78, 0, fill=hexc("#4a3226")); g.line([(-20, yy), (560, yy)], OUTL, 4); g.line([(-20, yy + 78), (560, yy + 78)], OUTL, 4)

def milo_hiding(g, t):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#120d0b"))
    s_ = 1.05; cx, cy = 270, 540 + math.sin(t * 23) * 2; sk = SKIN[0]
    face_big(g, cx, cy, s_, 0.0, mood="calm", water=False, shirt=MILO)
    for side in (-1, 1):   # wide terrified eyes
        ex = cx + side * 46 * s_; ey = cy - 4 * s_
        g.ellipse(ex, ey, 36 * s_, 42 * s_, fill=WHITE, outline=OUTL, w=4)
        g.circle(ex + math.sin(t * 2.5) * 6, ey + 2, 11 * s_, fill=OUTL); g.circle(ex + math.sin(t * 2.5) * 6 - 4, ey - 4, 4, fill=WHITE)
    g.ellipse(cx + 128 * s_, cy - 60 * s_, 10, 15, fill=hexc("#8ecae6"), outline=OUTL, w=2)   # sweat
    g.line([(cx + 150, cy + 300), (cx + 110, cy + 150), (cx + 40, cy + 85)], sk, 46)        # arm up to the mouth
    g.rrect(cx - 85, cy + 50, cx + 65, cy + 112, 30, fill=sk, outline=OUTL, w=4)            # hand flat over mouth
    for k in range(3): g.line([(cx - 70, cy + 66 + k * 15), (cx + 40, cy + 66 + k * 15)], shade(sk, 0.75), 3)
    g.ellipse(cx + 60, cy + 70, 22, 16, fill=sk, outline=OUTL, w=3)                         # thumb
    for y in (130, 260, 420, 700, 830):   # foreground slats, gaps over the eyes and the hand
        g.rrect(-20, y, 560, y + 62, 0, fill=hexc("#5c4033")); g.line([(-20, y), (560, y)], OUTL, 4); g.line([(-20, y + 62), (560, y + 62)], OUTL, 4)
    for y in (482, 762): g.d.rectangle([0, int(g.P(0, y)[1]), W * K, int(g.P(0, y + 40)[1])], fill=(255, 230, 170, 26))

def panel_kitchen(g, x0, y0, x1, y1, t, s=1.0, eyes=None):
    g.rrect(x0, y0, x1, y1, 0, fill=hexc("#2a2620"))
    cx = (x0 + x1) / 2
    g.rrect(cx - 85 * s, y0 + 40 * s, cx + 85 * s, y1, 4, fill=hexc("#f1d9a0"))
    creepy_mom(g, cx, y0 + 150 * s, 0.48 * s, t)

def panel_stairs(g, x0, y0, x1, y1, t, s=1.0, eyes=None):
    g.rrect(x0, y0, x1, y1, 0, fill=hexc("#24212e"))
    for k in range(7):
        yy = y1 - (k + 1) * (y1 - y0) / 8; xx = x0 + k * (x1 - x0) / 10
        g.rrect(xx, yy, x1, yy + (y1 - y0) / 8, 0, fill=hexc("#4a3428"), outline=OUTL, w=2)
    cx = (x0 + x1) / 2 + 30 * s
    creepy_mom(g, cx - 30 * s, y0 + 150 * s, 0.48 * s, t)

def split_moms(g, t, y0=250, y1=600, label=True, eye_center=True):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#0b0a10"))
    panel_kitchen(g, 0, y0, 268, y1, t); panel_stairs(g, 272, y0, 540, y1, t)
    g.rrect(266, y0, 274, y1, 0, fill=BLK)
    if label:
        for x, s_ in ((134, "KITCHEN"), (406, "UPSTAIRS")):
            g.rrect(x - 70, y1 - 46, x + 70, y1 - 10, 14, fill=(0, 0, 0, 190)); g.text(x, y1 - 28, s_, 20, fill=WHITE, sw=0.0, shadow=False)
    if eye_center:
        eye_slats(g, t, y1 + 130)

def fridge(g, x, y):
    g.rrect(x, y, x + 150, y + 420, 12, fill=hexc("#dfe6ea"), outline=OUTL, w=4)
    g.line([(x, y + 150), (x + 150, y + 150)], OUTL, 4)
    g.rrect(x + 125, y + 40, x + 135, y + 120, 4, fill=hexc("#9aa5ad")); g.rrect(x + 125, y + 180, x + 135, y + 300, 4, fill=hexc("#9aa5ad"))
    g.rrect(x + 8, y + 172, x + 142, y + 272, 4, fill=hexc("#fff3a8"), outline=OUTL, w=2)          # the clue note
    g.circle(x + 75, y + 176, 8, fill=hexc("#e63946"))
    g.text(x + 75, y + 202, "MILO:", 19, fill=OUTL, sw=0.0, shadow=False)
    g.text(x + 75, y + 238, "NO PEANUTS!", 16, fill=hexc("#c1121f"), sw=0.0, shadow=False)

def flash_recap(g, t, a0, a1):
    u = (t - a0) / max(0.01, a1 - a0); k = min(2, int(u * 3))
    if k == 0:
        street(g, t); dread(g, t, 50); kid(g, 270, 900, 1.6, MILO, t, mood="scared")
        g.text(270, 330, "3:33", 110, fill=hexc("#e63946"), sw=0.1)
    elif k == 1:
        g.rrect(-20, 0, 560, 980, 0, fill=hexc("#1b1b1b")); tv(g, 40, 330, 500, 650, t, "DON'T LET|THEM IN")
    else: peephole(g, t, 1.0)
    vignette(g)

def s0(g, t, a):
    split_moms(g, t); vignette(g); badge(g)
def s1(g, t, a):
    l1 = A(1, "l:1")
    if t < l1: flash_recap(g, t, A(1, "s"), l1)
    else: milo_hiding(g, t); vignette(g)
    badge(g)
def s2(g, t, a):
    l1 = A(2, "l:1")
    if t < l1: milo_hiding(g, t); vignette(g)
    else:
        u = smooth(min(1.0, sp(t, 2, "l:1", "l:2+0.3"))); door_gap(g, t, feet_x=-120 + 390 * u)
        if t > A(2, "l:2"): g.text(270, 330, "THEY'RE INSIDE.", 56, fill=hexc("#e63946"), sw=0.1, scale=pop(t, A(2, "l:2")))
    badge(g)
def s3(g, t, a):
    kitchen_doorway(g, t, shadow=0.0); creepy_mom(g, 290, 470, 0.95, t); fridge(g, 6, 420); dread(g, t, 30); badge(g)
def s4(g, t, a):
    gl = A(4, "w:her") - 0.1 < t < A(4, "w:her") + 0.55
    staircase(g, t, shadow=0.0); creepy_mom(g, 360, 330, 0.8, t, glint=gl); dread(g, t, 30); badge(g)
def s5(g, t, a):
    split_moms(g, t, eye_center=False, y0=270, y1=780); vignette(g); badge(g)
def stairs_icon(g, cx, cy, s=1.0):
    for k in range(4):
        g.rrect(cx - 40 * s + k * 20 * s, cy + 30 * s - k * 20 * s, cx + 40 * s, cy + 50 * s - k * 20 * s, 2, fill=hexc("#7d5a46"), outline=OUTL, w=2)
def s6(g, t, a):
    split_moms(g, t, eye_center=False, y0=260, y1=620)
    t0 = A(6, "s"); sc = pop(t, t0)
    for cx, lab, col, ic in ((134, "A: KITCHEN MOM", hexc("#2fbf71"), "🍪"), (406, "B: UPSTAIRS MOM", hexc("#e63946"), None)):
        w = 210
        g.rrect(cx - w / 2 * sc, 745 - 90 * sc, cx + w / 2 * sc, 745 + 90 * sc, 18, fill=WHITE, outline=OUTL, w=3)
        if ic: draw_emoji(g, ic, cx, 745 - 25 * sc, 80 * sc)
        else: stairs_icon(g, cx, 745 - 40 * sc, sc)
        g.rrect(cx - w / 2 * sc + 10, 745 + 35 * sc, cx + w / 2 * sc - 10, 745 + 80 * sc, 12, fill=col, outline=OUTL, w=2)
        fs = min(30.0, 30.0 * 180 / max(1, g.text_w(lab, 30)))
        g.text(cx, 745 + 58 * sc, lab, fs * sc, fill=WHITE, stroke=BLK, sw=0.1, shadow=False)
    if t < A(6, "l:2"): badge(g)

SCENES = [
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s0),
   dict(k="title", text="2 MOMS. 1 IS FAKE.", y=205, size=54, color="#ffffff", at="s", nopop=True, sfx=False),
   dict(k="pill", text="YOU VOTED: HIDE", y=850, size=30, color="#e63946", at="s", sfx=False)],
   sfx=[("bang", "s"), ("heartbeat", "s", 3.5), ("drone", "s", 5.0)], shake=[("s", 10, 0.3)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s1),
   dict(k="pill", text="EVERYONE VANISHED · MOM ISN'T BLINKING", y=230, size=24, color="#2b2d42", at="s", until="l:1"),
   dict(k="pill", text="LIKE IF YOU VOTED HIDE", y=230, size=28, color="#e63946", at="w:closet")],
   sfx=[("whoosh", "s"), ("hit", "s+0.6"), ("hit", "s+1.2"), ("heartbeat", "l:1", 3.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s2)],
   sfx=[("heartbeat", "s", 2.0), ("footsteps", "l:1", 2.2), ("hit", "l:2")]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s3),
   dict(k="pill", text="THE KITCHEN", y=880, size=30, color="#2b2d42", at="s")],
   sfx=[("creak", "s", 1.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s4),
   dict(k="pill", text="UPSTAIRS", y=880, size=30, color="#2b2d42", at="s")],
   sfx=[("footsteps", "s", 1.2), ("hit", "w:her-0.1"), ("growl", "w:her", 1.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s5),
   dict(k="title", text="BOTH SLIPPED UP", y=205, size=52, color="#ffffff", at="s"),
   dict(k="pill", text="ONLY ONE IS FAKE", y=860, size=34, color="#ffd23f", at="l:1")],
   sfx=[("riser", "s", "l:1"), ("hit", "l:1")]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s6),
   dict(k="title", text="WHICH MOM IS REAL?", y=205, size=46, color="#ffffff", at="s"),
   dict(k="pill", text="MOST VOTES DECIDES EP 3", y=930, size=26, color="#ffd23f", at="s"),
   dict(k="pill", text="FOLLOW TO FIND OUT", y=870, size=30, color="#e63946", at="l:2", pulse=True)],
   sfx=[("boom", "s"), ("knock", "l:1"), ("knock", "l:1+0.3"), ("ding", "l:2")]),
]
