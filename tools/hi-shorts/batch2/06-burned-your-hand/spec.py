exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 52; MUSIC_BPM = 124

OPTS = [("🧈", "BUTTER", hexc("#e63946")), ("🧊", "ICE", hexc("#7a4cff")), ("🚰", "COOL WATER", hexc("#2fbf71"))]
def DIM(g, t): kitchen(g, t); dim(g)
def close(g, t):
    kitchen(g, t); face_big(g, 270, 600, 1.1, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
    for k in range(3):
        u = (t * 1.4 + k / 3) % 1.0; g.line([(80 + k * 30, 780 - 60 * u), (90 + k * 30, 750 - 60 * u)], hexc("#e63946")[:3] + (int(230 * (1 - u)),), 7)
    hand_burn(g, 120, 840, 0.9, t, red=0.6 + 0.4 * math.sin(t * 6) ** 2)
def friend(g, t):
    kitchen(g, t); kid(g, 150, 920, 1.8, hexc("#3a86ff"), t, mood="scared")
    kid(g, 390, 920, 1.8, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1); draw_emoji(g, "🧈", 470, 760, 70)
def w1(g, t):
    kitchen(g, t); dim(g, 60); hand_burn(g, 230, 640, 1.4, t, red=1.0)
    draw_emoji(g, "🧈", 335, 620, 110)
    for k in range(3):
        u = (t * 1.3 + k / 3) % 1.0
        g.line([(300 + k * 35, 560 - 50 * u), (310 + k * 35, 530 - 50 * u)], hexc("#e63946")[:3] + (int(230 * (1 - u)),), 8)
    if t > A(2, "w:infection"): draw_emoji(g, "🦠", 420, 800, 90); draw_emoji(g, "🦠", 160, 790, 70)
    g.text(270, 470, "HEAT TRAPPED", 36, fill=hexc("#e63946"), sw=0.12)
def w2(g, t):
    kitchen(g, t); dim(g, 60); hand_burn(g, 230, 640, 1.4, t, red=0.8)
    draw_emoji(g, "🧊", 335, 600, 120)
    if t > A(3, "w:damage"):
        g.rrect(160, 690, 400, 760, 14, fill=hexc("#8ecae6")[:3] + (200,), outline=OUTL, w=3)
        g.text(280, 725, "DAMAGES SKIN", 26, fill=WHITE, sw=0.12, shadow=False)
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < l1: right_cards(g, t, DIM, OPTS, 2, A(4, "w:cool"))
    else:
        kitchen(g, t, faucet=True)
        hand_burn(g, 330, 640, 1.0, t, red=1.0 - 0.7 * sp(t, 4, "l:1"), under_water=True)
        stopwatch(g, 140, 330, 80, "20 MIN", sp(t, 4, "l:1"), hexc("#2fbf71"))
        face_big(g, 150, 820, 0.5, t, mood="tired" if sp(t, 4, "l:1") < 0.5 else "calm", water=False, shirt=hexc("#3a86ff"))
        if t > A(4, "w:rings"):
            draw_emoji(g, "💍", 140, 545, 80); X(g, 140, 545, 50, t, A(4, "w:rings") + 0.2)
def s5(g, t, a):
    l1, sf = A(5, "l:1"), A(5, "w:safe")
    kitchen(g, t)
    if t < l1:
        dim(g, 60); hand_burn(g, 200, 560, 1.3, t, red=0.0)
        g.ellipse(300, 555, 130, 80, fill=hexc("#e63946")[:3] + (200,), outline=OUTL, w=4)
        g.text(300, 555, "BIGGER?", 36, fill=WHITE, sw=0.12); draw_emoji(g, "🏥", 270, 800, 120)
    else:
        hand_burn(g, 230, 640, 1.3, t, red=0.25)
        if t > A(5, "w:cover"):
            g.rrect(250, 585, 410, 690, 20, fill=(240, 248, 255, 200), outline=OUTL, w=3)
            for k in range(4): g.line([(262, 600 + k * 24), (398, 600 + k * 24)], (180, 200, 220, 200), 3)
        face_big(g, 420, 330, 0.5, t, mood="happy" if t > l1 + 0.8 else "tired", water=False, shirt=hexc("#3a86ff"))
SCENES = [
 hook_scene(close, friend, "BURNED YOUR HAND?", "PUT BUTTER ON IT!!", bx=280, by=560, bw=360, tail=(380, 650), sfx=[("sizzle", "s", 1.5)]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="RISK OF INFECTION", pill_at="w:infection", sfx=[("sizzle", "l:1", 2.0)]),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="ALSO BAD", pill="DAMAGES SKIN MORE", pill_at="w:damage", sfx=[("freeze", "l:1", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:cool"), dict(k="title", text="COOL RUNNING WATER!", y=250, size=54, color="#2fbf71", at="w:cool", until="l:1"), dict(k="pill", text="20 MINUTES", y=230, size=36, color="#2fbf71", at="l:1", until="w:rings"), dict(k="pill", text="RINGS OFF BEFORE IT SWELLS", y=230, size=26, color="#ff7a3b", at="w:rings")], sfx=[("ding", "w:cool"), ("splash", "l:1", 1.0)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="BIGGER THAN YOUR HAND = DOCTOR", y=230, size=24, color="#e63946", at="w:bigger", until="l:1"), dict(k="pill", text="COOL IT. COVER IT LOOSELY.", y=230, size=28, color="#2fbf71", at="w:cool"), dict(k="stamp", text="SAFE!", y=860, size=84, color="#2fbf71", at="w:safe")], sfx=[("ding", "w:cool"), ("ding", "w:safe"), ("relief", "w:safe")]),
 end_scene(6, DIM, OPTS, "BUTTER!!"),
]
