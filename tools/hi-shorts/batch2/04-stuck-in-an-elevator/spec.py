exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 57; MUSIC_BPM = 124

OPTS = [("🚪", "PRY DOORS", hexc("#e63946")), ("🪜", "CLIMB OUT TOP", hexc("#7a4cff")), ("🔔", "PRESS ALARM", hexc("#2fbf71"))]
def DIM(g, t): elevator(g, t, light=0.7); dim(g)
def close(g, t):
    elevator(g, t, shake=6 * (1 - prog(t, 0.2, 1.2)), light=0.6 + 0.4 * (int(t * 5) % 2))
    face_big(g, 270, 560, 1.1, t, mood="scared", water=False, shirt=hexc("#ff7a3b"))
    energy_bar(g, 270, 900, 330, 0.9 - 0.3 * prog(t, 0, 2.5), t, label="CALM")
def friend(g, t):
    elevator(g, t, light=0.8)
    kid(g, 170, 900, 1.8, hexc("#ff7a3b"), t, mood="scared"); kid(g, 380, 900, 1.8, hexc("#2fbf71"), t, mood="happy", hair=2, skin=1)
    energy_bar(g, 270, 905, 330, 0.55, t, label="CALM")
def w1(g, t):
    u = smooth(sp(t, 2, "l:1", "w:moves"))
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#1b1b1b"))
    oy = 260 * smooth(sp(t, 2, "w:moves", "e"))
    g.rrect(60, 200 - oy, 480, 860 - oy, 8, fill=hexc("#c0c8d0"), outline=OUTL, w=4)
    gap = 30 + 110 * u
    g.rrect(270 - gap, 200 - oy, 270 + gap, 860 - oy, 0, fill=hexc("#0d0d0d"))
    kid(g, 270, 840 - oy, 1.5, hexc("#ff7a3b"), t, mood="scared")
    if t > A(2, "w:shaft"):
        arrow(g, 270, 880, 270, 960, hexc("#e63946"), 12); g.text(270, 930 - 60, "SHAFT", 34, fill=hexc("#e63946"), sw=0.12)
def w2(g, t):
    elevator(g, t, light=0.7)
    g.rrect(170, 160, 370, 240, 6, fill=hexc("#6c757d"), outline=OUTL, w=4); draw_emoji(g, "🔒", 270, 200, 64)
    if t > A(3, "w:moving"):
        for k, (x, y) in enumerate([(100, 380), (440, 420), (270, 560)]):
            draw_emoji(g, "⚙️", x, y, 90, rot=(t * 120 * (1 if k % 2 else -1)) % 360)
    kid(g, 270, 900, 1.5, hexc("#ff7a3b"), t, mood="scared")
def s4(g, t, a):
    if t < A(4, "w:alarm") + 0.2: right_cards(g, t, DIM, OPTS, 2, A(4, "w:alarm"))
    else:
        elevator(g, t, light=0.85); elevator_panel(g, 400, 520, t, alarm_t0=A(4, "w:alarm"))
        kid(g, 180, 900, 1.8, hexc("#ff7a3b"), t, mood="calm" if t > A(4, "w:calm") else "scared")
        if t > A(4, "w:phone"): draw_emoji(g, "☎️", 400, 300, 80)
        energy_bar(g, 270, 905, 330, 0.3 + 0.45 * smooth(sp(t, 4, "w:alarm", "e")), t, label="CALM")
def s5(g, t, a):
    l1, l2, sf = A(5, "l:1"), A(5, "l:2"), A(5, "w:safe")
    if t < l1:
        elevator(g, t, light=0.9); kid(g, 270, 900, 1.8, hexc("#ff7a3b"), t, mood="calm")
        for k in range(4): flow_arrows(g, t, 40 + k * 150, 980, 40 + k * 150, 250, n=3, col=(255, 255, 255, 150))
        calm_bar(g, t, 0.75)
    elif t < l2:
        g.rrect(-20, 0, 560, 980, 0, fill=hexc("#2b2d42"))
        cables(g, 270, -10, 420, n=4)
        g.rrect(130, 420, 410, 820, 10, fill=hexc("#c0c8d0"), outline=OUTL, w=4)
        kid(g, 270, 800, 1.4, hexc("#ff7a3b"), t, mood="calm")
        for k in range(4):
            if t > l1 + 0.6 + k * 0.35: g.text(225 + k * 30, 380, "✓", 26, fill=hexc("#2fbf71"))
        calm_bar(g, t, 0.85)
    else:
        g.rrect(-20, 0, 560, 980, 0, fill=hexc("#f6d7a7")); g.rrect(-20, 860, 560, 980, 0, fill=hexc("#5c6670"))
        g.rrect(60, 200, 480, 860, 8, fill=hexc("#fff3b0"), outline=OUTL, w=4)
        kid(g, 200, 880, 1.9, hexc("#ff7a3b"), t, mood="happy" if t > sf - 0.4 else "calm")
        draw_emoji(g, "🧑‍🔧", 370, 690, 170)
        u = smooth(sp(t, 5, "l:2", "w:open+0.3")); half = 210 * (1 - u)
        g.rrect(60, 200, 60 + half, 860, 0, fill=hexc("#c0c8d0"), outline=OUTL, w=4)
        g.rrect(480 - half, 200, 480, 860, 0, fill=hexc("#c0c8d0"), outline=OUTL, w=4)
        calm_bar(g, t, 0.85 + 0.15 * u)
def calm_bar(g, t, v, y=905):
    energy_bar(g, 270, y, 330, v, t, label="CALM")
SCENES = [
 hook_scene(close, friend, "ELEVATOR STOPS?", "PRY THE DOORS OPEN!!", bx=300, by=520, bw=360, tail=(380, 610), sfx=[("thud", "s"), ("creak", "s+0.3", 1.0)]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="IT CAN MOVE", sfx=[("creak", "l:1", 1.5), ("fall", "w:moves", 0.6)]),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="MOVIE STUFF", pill="LOCKED + MOVING PARTS", sfx=[("crack", "w:moving")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:alarm"), dict(k="title", text="PRESS THE ALARM!", y=250, size=56, color="#2fbf71", at="w:alarm", until="l:1"), dict(k="pill", text="STAY CALM. STAY PUT.", y=230, size=32, color="#2fbf71", at="w:calm")], sfx=[("alarm", "w:alarm", 1.2), ("radio", "w:phone", 1.0), ("ding", "w:calm")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="NOT AIRTIGHT", y=230, size=34, color="#3a86ff", at="w:airtight", until="l:1"), dict(k="pill", text="EACH CABLE CAN HOLD IT", y=230, size=30, color="#2fbf71", at="w:each", until="l:2"), dict(k="pill", text="HELP ARRIVES", y=230, size=34, color="#2fbf71", at="l:2", until="w:safe"), dict(k="stamp", text="SAFE!", y=330, size=90, color="#2fbf71", at="w:safe")], sfx=[("ding", "w:each"), ("ding", "l:2"), ("whoosh", "w:open"), ("ding", "w:safe"), ("relief", "w:safe")]),
 end_scene(6, DIM, OPTS, "PRY THE DOORS!!"),
]
