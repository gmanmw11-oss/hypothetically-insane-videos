exec(open("/home/user/hi-engine2/toon.py").read())
CAPSTYLE = "top"
TWIST_SCENE = 4; MUSIC_ROOT = 55; MUSIC_BPM = 124; HUD = None
SKY = ("#9aa8b8", "#dfe7ef")
OPTS = [("🚶", "WALK", hexc("#e63946")), ("🚙", "STAY IN CAR", hexc("#2fbf71")), ("🔥", "ALL NIGHT", hexc("#7a4cff"))]

def road_dim(g, t, a=110):
    snow_road(g, t, storm=0.5); car_side(g, 270, 760, 1.1, t, snow=0.4)
    g.d.rectangle([0, 0, W * K, H * K], fill=(10, 20, 40, a))

def s0(g, t, a):
    l1 = A(0, "l:1")
    if t < l1:
        car_inside(g, t, "scared", heat=1.0 - 0.1 * prog(t, 0, l1))
    else:
        car_twoshot(g, t, "scared", "happy", heat=0.9)

def s1(g, t, a):
    road_dim(g, t); option_cards(g, t, 0.0, OPTS, y=470)

def s2(g, t, a):
    if True:
        u = smooth(prog(t, 0.0, BOUNDS[2][1] - BOUNDS[2][0]))
        snow_road(g, t, storm=1.0)
        car_side(g, 120, 720, 0.9, t, snow=0.4)
        kid(g, 300 + 120 * u, 900, 1.6, hexc("#3a86ff"), t, mood="scared", run=0.4)
        g.d.rectangle([0, 0, W * K, H * K], fill=(255, 255, 255, int(170 * u)))
        if t > A(2, "w:lost"): g.text(270, 520, "WHERE'S THE CAR?", 40, fill=hexc("#e63946"), sw=0.12)
        X(g, 420, 700, 80, t, A(2, "w:big"))
        energy_bar(g, 270, 300, 330, 0.85 - 0.4 * u, t, label="BODY HEAT")

def s3(g, t, a):
    l1 = A(3, "l:1")
    if t < A(3, "w:snow"):
        road_dim(g, t, 70); option_cards(g, t, -5, OPTS, y=470); card_mark(g, t, A(3, "w:running"), 2, False, y=470)
    elif t < l1:
        snow_road(g, t, storm=0.8)
        car_side(g, 470, 800, 2.1, t, snow=0.45, exhaust=2)
        px, py = 470 - 178 * 2.1, 800 - 28 * 2.1
        g.circle(px + 10, py, 70, outline=hexc("#e63946"), w=9)
        arrow(g, px + 150, py - 170, px + 60, py - 70, hexc("#e63946"), 12)
    else:
        u = smooth(prog(t, l1, l1 + 2.0))
        car_inside(g, t, "tired", co=0.4 + 0.6 * u)
        energy_bar(g, 270, 880, 330, 1.0 - 0.85 * u, t, label="CLEAN AIR")

def s4(g, t, a):
    l1, l2 = A(4, "l:1"), A(4, "l:2")
    if t < l1:
        road_dim(g, t, 70); option_cards(g, t, -5, OPTS, y=520)
        card_mark(g, t, A(4, "w:stay"), 1, True, y=520); X(g, 270 + 172, 510, 70, t, 0.0)
    elif t < l2:
        snow_road(g, t, storm=0.6)
        car_side(g, 290, 760, 1.4, t, snow=0.35, exhaust=1, face=True)
        stopwatch(g, 270, 320, 70, "10 MIN", prog(t, l1, l2), hexc("#2fbf71"))
        energy_bar(g, 270, 900, 330, 0.4, t, label="BODY HEAT")
    else:
        car_inside(g, t, "calm", heat=0.37, window=smooth(prog(t, A(4, "w:crack"), A(4, "w:crack") + 0.6)))

def s5(g, t, a):
    l1 = A(5, "l:1"); sf = A(5, "w:safe")
    if t < l1:
        car_twoshot(g, t, "determined", "determined", heat=0.3 - 0.15 * smooth(prog(t, 0, l1)), move=t > A(5, "w:keep") - 0.2)
    elif t < sf - 0.4:
        snow_road(g, t, storm=0.5)
        car_side(g, 250, 760, 1.4, t, snow=0.35, exhaust=1, flag=t > A(5, "w:tie"), face=True)
        energy_bar(g, 270, 300, 330, 0.15, t, label="BODY HEAT")
    else:
        snow_road(g, t, storm=0.3)
        draw_emoji(g, "🚒", 150, 640, 220)
        car_side(g, 400, 780, 0.9, t, snow=0.3, flag=True)
        kid(g, 300, 940, 2.1, hexc("#ff7a3b"), t, mood="happy", hair=1)
        energy_bar(g, 270, 300, 330, 0.15 + 0.85 * smooth(prog(t, sf, sf + 1.0)), t, label="BODY HEAT")

SCENES = [
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s0),
   dict(k="title", text="STUCK IN A BLIZZARD?", y=215, size=46, color="#ffffff", at="s", until="l:1", nopop=True, sfx=False, x=270),
   dict(k="speech", text="LET'S WALK FOR HELP!", x=300, y=230, w=380, h=80, size=32, color="#e63946", tail=(390, 330), at="w:walk"),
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
   dict(k="pill", text="BLOCKED TAILPIPE", y=230, size=34, color="#e63946", at="w:snow", until="l:1"),
   dict(k="stamp", text="CARBON MONOXIDE", y=230, size=46, color="#e63946", at="w:carbon"),
   dict(k="pill", text="NO COLOR. NO SMELL.", y=760, size=30, color="#2b2d42", at="w:see"),
 ], sfx=[("buzz", "w:running"), ("hiss", "l:1", 3.0), ("alarm", "w:carbon", 1.0), ("heartbeat", "w:see", 2.0)]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s4),
   dict(k="flash", color="#2fbf71", at="w:stay"),
   dict(k="title", text="STAY IN THE CAR!", y=250, size=54, color="#2fbf71", at="w:stay", until="l:1"),
   dict(k="pill", text="ENGINE: 10 MIN / HOUR", y=180, size=28, color="#2fbf71", at="l:1", until="l:2"),
   dict(k="pill", text="CLEAR PIPE + CRACK WINDOW", y=780, size=26, color="#2fbf71", at="l:2"),
 ], sfx=[("ding", "w:stay"), ("ticking", "l:1", 2.0), ("ding", "w:crack")]),
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=s5),
   dict(k="timer", secs=0, mode="up", rate=1800, hours=True, y=220, x=270, color="#ff7a3b", at="s", until="w:keep"),
   dict(k="pill", text="KEEP MOVING = BLOOD FLOWING", y=230, size=26, color="#3a86ff", at="w:keep", until="l:1"),
   dict(k="pill", text="BRIGHT FLAG = GET SPOTTED", y=230, size=28, color="#ff7a3b", at="w:tie"),
   dict(k="stamp", text="SAFE!", y=420, size=84, color="#2fbf71", at="w:safe"),
 ], sfx=[("ding", "w:tie"), ("alarm", "w:rescuers", 1.0), ("ding", "w:safe"), ("relief", "w:safe")]),
 dict(bg=SKY, fx=["confetti"], items=[
   dict(k="custom", fn=lambda g, t, a: (road_dim(g, t, 90), option_cards(g, t, 0.0, OPTS, y=500))),
   dict(k="title", text="WHAT DID YOU PICK?", y=250, size=52, color="#ffffff", at="s"),
   dict(k="custom", fn=lambda g, t, a: comment(g, 270, 720, "ALL NIGHT HEAT!!", t, A(6, "w:comment"), w=420)),
 ], sfx=[("boom", "s"), ("ding", "w:comment")]),
]
