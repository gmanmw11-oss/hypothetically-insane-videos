exec(open("/home/user/hi-engine2/toon.py").read())
CAPSTYLE = "top"
TWIST_SCENE = 4; MUSIC_ROOT = 55; MUSIC_BPM = 124; HUD = None
SKY = ("#9aa8b8", "#dfe7ef")
OPTS = [("🚶", "WALK", hexc("#e63946")), ("🚗", "STAY IN CAR", hexc("#2fbf71")), ("🔥", "HEATER ON", hexc("#7a4cff"))]

def road_dim(g, t, a=110):
    snow_road(g, t, storm=0.5); car_side(g, 270, 760, 1.1, t, snow=0.4)
    g.d.rectangle([0, 0, W * K, H * K], fill=(10, 20, 40, a))

def s0(g, t, a):
    l1 = A(0, "l:1")
    if t < l1:
        car_inside(g, t, "scared", heat=1.0 - 0.15 * prog(t, 0, l1))
    else:
        snow_road(g, t, storm=1.0)
        car_side(g, 300, 720, 1.25, t, snow=0.4, face=True)
        kid(g, 100, 930, 1.7, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1)
        energy_bar(g, 270, 290, 330, 0.85, t, label="BODY HEAT")

def s1(g, t, a):
    road_dim(g, t); option_cards(g, t, 0.0, OPTS, y=470)

def s2(g, t, a):
    if t < A(2, "l:1"):
        road_dim(g, t); option_cards(g, t, -5, OPTS, y=470); card_mark(g, t, A(2, "w:walk"), 0, False, y=470)
    else:
        u = smooth(prog(t, A(2, "l:1"), BOUNDS[2][1]))
        snow_road(g, t, storm=1.0)
        car_side(g, 120, 720, 0.9, t, snow=0.4)
        kid(g, 300 + 120 * u, 900, 1.5, hexc("#3a86ff"), t, mood="scared", run=0.4)
        g.d.rectangle([0, 0, W * K, H * K], fill=(255, 255, 255, int(170 * u)))
        if t > A(2, "w:lost"): g.text(270, 520, "WHERE'S THE CAR?", 40, fill=hexc("#e63946"), sw=0.12)

def s3(g, t, a):
    l1 = A(3, "l:1")
    if t < A(3, "w:snow"):
        road_dim(g, t, 70); option_cards(g, t, -5, OPTS, y=470); card_mark(g, t, A(3, "w:heater"), 2, False, y=470)
    elif t < l1:
        snow_road(g, t, storm=0.8)
        car_side(g, 300, 760, 1.4, t, snow=0.45, exhaust=2)
        ring = (300 - 178 * 1.4, 760 - 28 * 1.4)
        g.circle(ring[0] + 10, ring[1], 60, outline=hexc("#e63946"), w=8); arrow(g, ring[0] + 130, ring[1] - 130, ring[0] + 50, ring[1] - 50, hexc("#e63946"), 10)
    else:
        car_inside(g, t, "tired", heat=0.5, co=smooth(prog(t, l1, l1 + 1.5)))

def s4(g, t, a):
    l1, l2 = A(4, "l:1"), A(4, "l:2")
    if t < l1:
        road_dim(g, t, 70); option_cards(g, t, -5, OPTS, y=520); card_mark(g, t, A(4, "w:stay"), 1, True, y=520)
    elif t < l2:
        snow_road(g, t, storm=0.6)
        car_side(g, 290, 760, 1.4, t, snow=0.35, exhaust=1, face=True)
        stopwatch(g, 270, 300, 70, "10 MIN", prog(t, l1, l2), hexc("#2fbf71"))
    else:
        car_inside(g, t, "calm", heat=0.6, window=smooth(prog(t, A(4, "w:crack"), A(4, "w:crack") + 0.6)))

def s5(g, t, a):
    l1 = A(5, "l:1")
    if t < l1:
        snow_road(g, t, storm=0.5)
        car_side(g, 250, 760, 1.4, t, snow=0.35, exhaust=1, flag=t > A(5, "w:tie"), face=True)
        if t > A(5, "w:rescuers"): draw_emoji(g, "🚒", 90, 560, 100)
    else:
        car_inside(g, t, "happy", heat=0.6 + 0.4 * smooth(prog(t, l1, BOUNDS[5][1])))

SCENES = [
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s0),
   dict(k="title", text="STUCK IN A BLIZZARD?", y=215, size=46, color="#ffffff", at="s", until="l:1", nopop=True, sfx=False, x=270),
   dict(k="speech", text="LET'S WALK FOR HELP!", x=330, y=780, w=340, h=78, size=30, color="#e63946", tail=(190, 850), at="w:walk"),
 ], sfx=[("wind", "s", 4.0), ("boom", "w:walk")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s1),
   dict(k="title", text="WHAT DO YOU DO?", y=240, size=54, color="#ffffff", at="s"),
   dict(k="cd321", y=740, size=140, at="l:1", until="e"),
 ]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s2),
   dict(k="stamp", text="BIG MISTAKE", y=250, size=56, color="#e63946", at="w:big", until="l:1"),
   dict(k="pill", text="WHITEOUT", y=230, size=36, color="#e63946", at="w:whiteout"),
 ], sfx=[("buzz", "w:big"), ("wind", "l:1", 3.0)]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s3),
   dict(k="pill", text="BLOCKED TAILPIPE", y=230, size=32, color="#e63946", at="w:snow", until="l:1"),
   dict(k="stamp", text="CARBON MONOXIDE", y=240, size=44, color="#e63946", at="w:carbon"),
   dict(k="pill", text="NO COLOR. NO SMELL.", y=760, size=28, color="#2b2d42", at="w:see"),
 ], sfx=[("buzz", "w:heater"), ("hiss", "l:1", 2.5), ("alarm", "w:carbon", 1.0)]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s4),
   dict(k="flash", color="#2fbf71", at="w:stay"),
   dict(k="title", text="STAY IN THE CAR!", y=250, size=54, color="#2fbf71", at="w:stay", until="l:1"),
   dict(k="pill", text="ENGINE: 10 MIN / HOUR", y=180, size=28, color="#2fbf71", at="l:1", until="l:2"),
   dict(k="pill", text="CLEAR PIPE + CRACK WINDOW", y=760, size=26, color="#2fbf71", at="l:2"),
 ], sfx=[("ding", "w:stay"), ("ticking", "l:1", 2.0), ("ding", "w:crack")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s5),
   dict(k="pill", text="BRIGHT FLAG = GET SPOTTED", y=230, size=28, color="#ff7a3b", at="w:tie", until="l:1"),
   dict(k="pill", text="KEEP MOVING", y=760, size=34, color="#3a86ff", at="l:1"),
   dict(k="stamp", text="SAFE!", y=230, size=80, color="#2fbf71", at="w:safe"),
 ], sfx=[("ding", "w:tie"), ("relief", "l:1"), ("ding", "w:safe")]),
 dict(bg=SKY, fx=["confetti"], items=[
   dict(k="custom", fn=lambda g, t, a: (road_dim(g, t, 90), option_cards(g, t, 0.0, OPTS, y=500))),
   dict(k="title", text="WHAT DID YOU PICK?", y=250, size=52, color="#ffffff", at="s"),
   dict(k="custom", fn=lambda g, t, a: comment(g, 270, 720, "WALK!!", t, A(6, "w:comment"), w=420)),
 ], sfx=[("boom", "s"), ("ding", "w:comment")]),
]
