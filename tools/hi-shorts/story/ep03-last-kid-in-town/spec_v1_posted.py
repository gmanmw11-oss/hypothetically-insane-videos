exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
EPISODE = 3
exec(open("/home/user/hi-shorts/story/storykit.py").read())
exec(open("/home/user/hi-shorts/story/ep02-last-kid-in-town/spec.py").read().split("SCENES = [")[0].split('exec(open("/home/user/hi-shorts/story/storykit.py").read())')[1])
TWIST_SCENE = 3; MUSIC_ROOT = 38; MUSIC_BPM = 70; MOOD = "horror"
BADGE_AFTER = 3.0

def glow_eyes(g, x, y, s, t, al=255):   # Ep 3+: monsters have RED eyes (yellow = real Mom's night-light glint)
    bl = 0.15 if (t % 2.7) < 0.12 else 1.0
    for side in (-1, 1):
        ex = x + side * 26 * s
        for rr, aa in ((26, 40), (18, 70)): g.ellipse(ex, y, rr * s, rr * s * 0.7 * bl, fill=(255, 40, 30, int(aa * al / 255)))
        g.ellipse(ex, y, 12 * s, 7 * s * bl, fill=(255, 60, 40, al))
        if bl > 0.5: g.ellipse(ex, y, 2.5 * s, 6 * s, fill=(20, 0, 0, al))
_badge0 = badge
def badge(g, t=None):
    if t is not None and t < BADGE_AFTER: return
    _badge0(g)

def nice_mom(g, cx, cy, fs, t, worried=True):
    ms = 1.3 * fs; hcol = HAIR[0]
    g.rrect(cx - 170 * ms, cy - 130 * ms, cx + 170 * ms, cy + 175 * ms, int(70 * ms), fill=hcol, outline=OUTL, w=3)
    face_big(g, cx, cy, ms, t, mood="scared" if worried else "happy", water=False, shirt=hexc("#e5989b"), hair=0)
    for side in (-1, 1):
        g.poly([(cx + side * 140 * ms, cy - 60 * ms), (cx + side * 175 * ms, cy + 170 * ms), (cx + side * 120 * ms, cy + 150 * ms), (cx + side * 128 * ms, cy - 20 * ms)], fill=hcol, outline=OUTL, w=3)

def nightlight(g, x, y, t, a=1.0):
    for r, al in ((90, 30), (55, 55), (30, 90)): g.circle(x, y, r, fill=(255, 220, 60, int(al * a)))
    g.rrect(x - 16, y - 14, x + 16, y + 18, 8, fill=hexc("#ffe066"), outline=OUTL, w=3)

def monster_kitchen(g, t):
    kitchen_doorway(g, t, shadow=0.0); fridge(g, 6, 420)
    g.d.rectangle([0, 0, W * K, H * K], fill=(0, 0, 0, 110))
    silhouette(g, 290 + math.sin(t * 9) * 4, 360, 2.3 + 0.05 * math.sin(t * 5), t, grin=1.3, eyes=True)
    for k in range(5):
        fy = 520 + min(380, (t + 0.15) ** 2 * 900) + k * 8; fx = 190 + k * 48
        draw_emoji(g, "🍪", fx, fy, 50, rot=t * 300 * (1 if k % 2 else -1))
    dread(g, t, 35)

def s0(g, t, a):   # frame 0 = the monster reveal; then the payoff
    if t < A(0, "l:1") + 0.02: monster_kitchen(g, t)
    else:
        bedroom(g, t); g.d.rectangle([0, 0, W * K, H * K], fill=(10, 15, 40, 80))
        nice_mom(g, 270, 520, 0.62 + 0.04 * (t - A(0, "l:1")), t, worried=False); vignette(g)
    badge(g, t)

def s1(g, t, a):   # run, then bedroom + lock
    tm = A(1, "l:1")
    if t < tm:
        staircase(g, t, shadow=0.0)
        u = smooth(prog(t, A(1, "s"), tm)); x = 70 + 260 * u; y = 940 - 380 * u
        kid(g, x, y + math.sin(t * 28) * 4, 1.45, MILO, t, mood="scared", run=1.0)
        v = prog(t, A(1, "s"), tm)   # shadow hand chasing
        g.rrect(-20, 960 - 300 * v, 40 + 200 * v, 990 - 300 * v, 14, fill=(6, 4, 8, 235))
        for k_ in range(4): g.rrect(20 + 200 * v + k_ * 4, 940 - 300 * v + k_ * 14, 80 + 200 * v, 952 - 300 * v + k_ * 14, 5, fill=(6, 4, 8, 235))
        dread(g, t, 25)
    else:
        bedroom(g, t); g.d.rectangle([0, 0, W * K, H * K], fill=(10, 15, 40, 110)); nightlight(g, 480, 700, t, 1.3)
        nice_mom(g, 190, 520, 0.5, t); kid(g, 400, 900, 1.5, MILO, t, mood="scared")
        if t > A(1, "w:Lock"):
            g.rrect(355, 420, 445, 500, 10, fill=hexc("#adb5bd"), outline=OUTL, w=4)
            g.text(400, 395, "LOCKED", 22, fill=WHITE, sw=0.1, scale=pop(t, A(1, "w:Lock")))
        vignette(g)
    badge(g, t)

def s2(g, t, a):   # push-in on mom + fridge-note flashback inset
    u = prog(t, A(2, "s"), A(2, "e"))
    bedroom(g, t); g.d.rectangle([0, 0, W * K, H * K], fill=(10, 15, 40, 90))
    nice_mom(g, 270, 470, 0.7 + 0.25 * u, t, worried=False)
    if t > A(2, "l:2") - 0.05:
        nightlight(g, 420, 740, t, 2.2); g.circle(420, 740, 150, fill=(255, 220, 60, 40))
        g.rrect(330, 830, 510, 866, 14, fill=(0, 0, 0, 190)); g.text(420, 848, "NIGHT-LIGHT", 20, fill=hexc("#ffd23f"), sw=0.0, shadow=False)
        ms = 1.3 * (0.7 + 0.25 * u)
        for side in (-1, 1): g.circle(270 + side * 46 * ms - 8, 470 - 14 * ms, 9, fill=(255, 225, 80, 230))
        vignette(g); badge(g, t); return
    g.rrect(300, 640, 520, 840, 12, fill=(0, 0, 0, 200), outline=WHITE, w=3)
    g.text(410, 662, "EP 2 FLASHBACK", 15, fill=hexc("#ffd23f"), sw=0.0, shadow=False)
    fridge_s = 0.42
    g.rrect(330, 680, 490, 830, 6, fill=hexc("#dfe6ea"), outline=OUTL, w=3)
    g.rrect(345, 720, 475, 805, 4, fill=hexc("#fff3a8"), outline=OUTL, w=2)
    g.text(410, 745, "MILO:", 18, fill=OUTL, sw=0.0, shadow=False)
    g.text(410, 780, "NO PEANUTS!", 16, fill=hexc("#c1121f"), sw=0.0, shadow=False)
    vignette(g); badge(g, t)

def s3(g, t, a):   # scratching; eyes in the gap under the door
    if t > A(3, "l:1") - 0.1:
        door_gap(g, t, feet_x=None, light=0.9)
        g.rrect(-20, 500, 560, 545, 0, fill=(6, 4, 8, 255))
        for side in (-1, 1): g.rrect(270 + side * 150 - 60, 500, 270 + side * 150 + 60, 545, 0, fill=(255, 225, 150, 230))
        glow_eyes(g, 270, 522, 2.6, t)
        for r_, al in ((120, 30), (70, 50)): g.ellipse(270, 600, r_ * 2, r_ * 0.5, fill=(255, 40, 30, al))
        for k in range(5): g.line([(140 + k * 60, 130), (160 + k * 60, 460)], (20, 10, 8, 255), 7)
        vignette(g); badge(g, t); return
    door(g, t, shake=0.6 if t > A(3, "l:1") else 0.2)
    g.d.rectangle([0, 0, W * K, H * K], fill=(10, 10, 25, 130))
    g.rrect(120, 808, 420, 830, 0, fill=(255, 225, 150, 230))
    fx = 270 + math.sin(t * 1.3) * 30
    for k in (-1, 1): g.rrect(fx + k * 60 - 30, 808, fx + k * 60 + 30, 830, 4, fill=(6, 4, 8, 255))
    nsc = int(min(5, max(0, (t - A(3, "s")) * 3)))
    for k in range(nsc): g.line([(180 + k * 40, 600), (200 + k * 40, 760)], (40, 20, 15, 255), 6)
    if t > A(3, "l:1"):
        g.rrect(150, 812, 390, 828, 0, fill=(6, 4, 8, 255)); glow_eyes(g, 270, 820, 0.55, t)
    vignette(g); badge(g, t)

def window_panel(g, x0, y0, x1, y1, t, lurk=True):
    g.rrect(x0, y0, x1, y1, 0, fill=hexc("#1d2340"))
    g.rrect(x0 + 30, y0 + 40, x1 - 30, y1 - 60, 6, fill=hexc("#0b1030"), outline=hexc("#d9d0c1"), w=8)
    g.circle(x0 + 170, y0 + 110, 34, fill=hexc("#f1f1d6"))
    g.rrect(x0 + 40, y1 - 170, x1 - 40, y1 - 60, 0, fill=hexc("#2d6a4f"))
    if lurk:   # a figure standing on the lawn below
        fx = x0 + 95; fy = y1 - 75; z = lurk if isinstance(lurk, float) else 1.0
        g.circle(fx, fy - 120 * z, 28 * z, fill=(6, 4, 8, 255))
        for k in (-1, 1): g.ellipse(fx + k * 24 * z, fy - 95 * z, 14 * z, 40 * z, fill=(6, 4, 8, 255))
        g.poly([(fx - 24 * z, fy - 95 * z), (fx + 24 * z, fy - 95 * z), (fx + 46 * z, fy), (fx - 46 * z, fy)], fill=(6, 4, 8, 255))
        glow_eyes(g, fx, fy - 122 * z, 0.55 * z, t)
    g.line([((x0 + x1) / 2, y0 + 40), ((x0 + x1) / 2, y1 - 60)], hexc("#d9d0c1"), 8)
    g.text((x0 + x1) / 2, y1 - 35, "LONG WAY DOWN", 16, fill=hexc("#ffd23f"), sw=0.0, shadow=False)
def attic_panel(g, x0, y0, x1, y1, t, eyes=True):
    g.rrect(x0, y0, x1, y1, 0, fill=hexc("#2e2b38"))
    g.rrect(x0 + 50, y0 + 30, x1 - 50, y0 + 110, 4, fill=hexc("#05050a"), outline=hexc("#7d5a46"), w=6)
    cx = (x0 + x1) / 2
    for side in (-1, 1): g.line([(cx + side * 50, y0 + 110), (cx + side * 80, y1 - 20)], hexc("#a0612f"), 10)
    for k in range(6):
        yy = y0 + 150 + k * (y1 - y0 - 170) / 6; w_ = 50 + 30 * (yy - y0 - 110) / (y1 - y0 - 130)
        g.line([(cx - w_, yy), (cx + w_, yy)], hexc("#a0612f"), 8)
    if eyes:
        bl = 0.15 if (t % 1.9) < 0.15 else 1.0
        for k in (-1, 1): g.ellipse(cx + k * 16, y0 + 72, 8, 8 * bl, fill=(240, 240, 240, 255))
def s4(g, t, a):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#0b0a10"))
    if t < A(4, "l:1"):   # zoom on the window; figure appears on "drop"
        z = 1 + 0.15 * prog(t, A(4, "s"), A(4, "l:1"))
        window_panel(g, 0, 160, 540, 900, t, lurk=(1.6 * z) if t > A(4, "w:long") - 0.1 else False); vignette(g); badge(g, t); return
    window_panel(g, 0, 250, 268, 840, t, lurk=t > A(4, "w:down")); attic_panel(g, 272, 250, 540, 840, t, eyes=t > A(4, "w:attic") - 0.2)
    for x, s_ in ((134, "WINDOW"), (406, "ATTIC")):
        g.rrect(x - 70, 160, x + 70, 196, 14, fill=(0, 0, 0, 190)); g.text(x, 178, s_, 20, fill=WHITE, sw=0.0, shadow=False)
    vignette(g); badge(g, t)
def s5(g, t, a):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#0b0a10"))
    window_panel(g, 0, 250, 268, 600, t); attic_panel(g, 272, 250, 540, 600, t)
    for o in [(134, "🪟", "A: WINDOW", hexc("#3a86ff")), (406, "🪜", "B: ATTIC", hexc("#e63946"))]: vote_cards(g, t, A(5, "s"), [o], y=650)
    if t > A(5, "le:1") + 0.15:
        g.rrect(-20, -20, 560, 1000, 0, fill=(0, 0, 0, 255))
        if t < A(5, "le:1") + 0.6: glow_eyes(g, 270, 480, 2.4, 0.5)

SCENES = [
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s0),
   dict(k="title", text="KITCHEN MOM", y=190, size=62, color="#ffffff", at="s", nopop=True, sfx=False, until="l:1+0.02"),
   dict(k="title", text="WAS THE FAKE", y=255, size=54, color="#e63946", at="s", nopop=True, sfx=False, until="l:1+0.02"),
   dict(k="pill", text="EVERYONE VANISHED · 2 MOMS CAME HOME", y=860, size=24, color="#2b2d42", at="s", sfx=False, until="l:1+0.02"),
   dict(k="pill", text="YOU VOTED B: UPSTAIRS MOM", y=200, size=30, color="#2fbf71", at="l:1+0.02"),
   dict(k="pill", text="YOU WERE RIGHT", y=860, size=40, color="#2fbf71", at="l:1+0.02", pulse=True, sfx="ding", until="e")],
   sfx=[("growl", "s", 1.5), ("glass", "s+0.3"), ("drone", "s", 4.0), ("relief", "w:right")], shake=[("s", 10, 0.4)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s1)],
   sfx=[("footsteps", "s", 1.4), ("heartbeat", "s", 2.0), ("bang", "l:2"), ("clunk", "w:Lock")]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s2)],
   sfx=[("drone", "s", 3.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s3)],
   sfx=[("scratch", "s"), ("scratch", "s+0.5"), ("scratch", "s+1.0"), ("rattle", "l:1"), ("heartbeat", "l:1", 3.0)]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s4)],
   sfx=[("riser", "s", "l:1"), ("hit", "w:down"), ("growl", "w:attic", 1.0), ("bang", "e-0.2")]),
 dict(bg=("#000000", "#000000"), fx=[], items=[dict(k="custom", fn=s5),
   dict(k="title", text="WINDOW OR ATTIC?", y=200, size=50, color="#ffffff", at="s", until="le:1+0.15"),
   dict(k="pill", text="COMMENT A OR B + WHY", y=775, size=30, color="#ffd23f", at="s+0.6", pulse=True, until="le:1+0.15"),
   dict(k="pill", text="FOLLOW FOR EP 4", y=260, size=26, color="#e63946", at="l:1", until="le:1+0.15")],
   sfx=[("boom", "s"), ("scratch", "s+1.0"), ("knock", "l:1"), ("heartbeat", "l:1", 1.5), ("bang", "le:1+0.15")]),
]
