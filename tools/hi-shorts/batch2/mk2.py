import os
HEAD = 'exec(open("/home/user/hi-engine2/toon.py").read())\nexec(open("/home/user/hi-engine2/quizfmt.py").read())\nTWIST_SCENE = 4; MUSIC_ROOT = %d; MUSIC_BPM = 124\n'
SV = 'RATE = "+12%"\nSAME = dict(rate="+12%", pitch="+12Hz")\nVOICE = [\n%s\n]\nVOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]\n'
def mk(name, voice, spec, root=57):
    os.makedirs(name, exist_ok=True)
    open(f"{name}/script.py", "w").write(SV.replace("%s", voice))
    open(f"{name}/spec.py", "w").write(HEAD.replace("%d", str(root)) + spec)

# ---------- 1 CAR INTO A LAKE ----------

# ---------- 4 ELEVATOR ----------
mk("04-stuck-in-an-elevator", '''
 [("The elevator jolts, and stops between floors.", .05), ("Your friend says: let's pry the doors open!", .3)],
 [("Pry the doors, climb out the top, or press the alarm button?", .05), ("Pick one. Now!", .05)],
 [("Prying the doors? Big mistake.", .05), ("If the elevator suddenly moves, you could fall into the shaft.", .08)],
 [("Climbing out the top? That's movie stuff.", .05), ("The roof hatch usually only opens from outside, and the shaft is full of moving parts.", .08)],
 [("The right answer? Press the alarm, and wait.", .05), ("The alarm or phone connects you to help. Stay calm, and stay put.", .08)],
 [("And you won't run out of air. Elevators aren't airtight.", .05), ("They hang on several steel cables, and each one can hold the car on its own. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one stuck in the elevator.", .3)],''', '''
OPTS = [("🚪", "PRY DOORS", hexc("#e63946")), ("⬆️", "CLIMB OUT TOP", hexc("#7a4cff")), ("🔔", "PRESS ALARM", hexc("#2fbf71"))]
def DIM(g, t): elevator(g, t, light=0.7); dim(g)
def close(g, t):
    elevator(g, t, shake=6 * (1 - prog(t, 0.2, 1.2)), light=0.6 + 0.4 * (int(t * 5) % 2))
    face_big(g, 270, 560, 1.1, t, mood="scared", water=False, shirt=hexc("#ff7a3b"))
def friend(g, t):
    elevator(g, t, light=0.8)
    kid(g, 170, 900, 1.8, hexc("#ff7a3b"), t, mood="scared"); kid(g, 380, 900, 1.8, hexc("#2fbf71"), t, mood="happy", hair=2, skin=1)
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
def s5(g, t, a):
    l1, sf = A(5, "l:1"), A(5, "w:safe")
    if t < l1:
        elevator(g, t, light=0.9); kid(g, 270, 900, 1.8, hexc("#ff7a3b"), t, mood="calm")
        for k in range(4): flow_arrows(g, t, 40 + k * 150, 980, 40 + k * 150, 250, n=3, col=(255, 255, 255, 150))
    else:
        g.rrect(-20, 0, 560, 980, 0, fill=hexc("#2b2d42"))
        cables(g, 270, -10, 420, n=4)
        g.rrect(130, 420, 410, 820, 10, fill=hexc("#c0c8d0"), outline=OUTL, w=4)
        kid(g, 270, 800, 1.4, hexc("#ff7a3b"), t, mood="happy" if t > sf else "calm")
        for k in range(4):
            if t > l1 + 0.6 + k * 0.35: g.text(225 + k * 30, 380, "✓", 26, fill=hexc("#2fbf71"))
SCENES = [
 hook_scene(close, friend, "ELEVATOR STOPS?", "PRY THE DOORS OPEN!!", bx=300, by=520, bw=360, tail=(380, 610), sfx=[("thud", "s"), ("creak", "s+0.3", 1.0)]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="IT CAN MOVE", sfx=[("creak", "l:1", 1.5), ("fall", "w:moves", 0.6)]),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="MOVIE STUFF", pill="LOCKED + MOVING PARTS", sfx=[("crack", "w:moving")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:alarm"), dict(k="title", text="PRESS THE ALARM!", y=250, size=56, color="#2fbf71", at="w:alarm", until="l:1"), dict(k="pill", text="STAY CALM. STAY PUT.", y=230, size=32, color="#2fbf71", at="w:calm")], sfx=[("alarm", "w:alarm", 1.2), ("radio", "w:phone", 1.0), ("ding", "w:calm")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="NOT AIRTIGHT", y=230, size=34, color="#3a86ff", at="w:airtight", until="l:1"), dict(k="pill", text="EACH CABLE CAN HOLD IT", y=230, size=30, color="#2fbf71", at="w:each"), dict(k="stamp", text="SAFE!", y=900, size=84, color="#2fbf71", at="w:safe")], sfx=[("ding", "w:each"), ("ding", "w:safe"), ("relief", "w:safe")]),
 end_scene(6, DIM, OPTS, "PRY THE DOORS!!"),
]
''', 57)

# ---------- 5 NOSEBLEED ----------
mk("05-sudden-nosebleed", '''
 [("Your nose suddenly starts bleeding. A lot.", .05), ("Your friend says: tilt your head back!", .3)],
 [("Head back, lean forward and pinch, or lie down?", .05), ("Pick one. Now!", .05)],
 [("Head back? Big mistake.", .05), ("The blood runs down your throat, and swallowing it can make you throw up.", .08)],
 [("Lying down? Same problem.", .05), ("The blood still drains into your throat.", .08)],
 [("The right answer? Sit up, and lean forward.", .05), ("Pinch the soft part of your nose, and breathe through your mouth.", .08)],
 [("Hold it for ten to fifteen minutes, and don't let go to check.", .05), ("Still bleeding after twenty minutes? Get medical help. Stopped!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one with the nosebleed.", .3)],''', '''
OPTS = [("🙃", "HEAD BACK", hexc("#e63946")), ("🤏", "LEAN + PINCH", hexc("#2fbf71")), ("🛌", "LIE DOWN", hexc("#7a4cff"))]
def DIM(g, t): room(g, t, wall="#cde7f0", floor="#a47551"); face_big(g, 270, 560, 1.0, t, mood="scared", water=False, shirt=hexc("#3a86ff")); dim(g)
def close(g, t):
    room(g, t, wall="#cde7f0", floor="#a47551"); face_big(g, 270, 540, 1.15, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
    blood_drip(g, 270, 540, 1.15, t, flow=0.6 + 0.4 * prog(t, 0, 2))
def friend(g, t):
    room(g, t, wall="#cde7f0", floor="#a47551")
    kid(g, 160, 900, 1.8, hexc("#3a86ff"), t, mood="scared"); blood_drip(g, 160, 900 - 1.8 * 118, 0.5, t)
    kid(g, 390, 900, 1.8, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1)
def w1(g, t):
    room(g, t, wall="#cde7f0", floor="#a47551")
    side_head(g, 250, 420, 1.15, t, tilt=-0.5, blood=sp(t, 2, "w:blood", "w:throat") * 0.7 + 0.3 * sp(t, 2, "w:throat", "w:up"))
    if t > A(2, "w:up"): draw_emoji(g, "🤢", 430, 330, 110)
def w2(g, t):
    room(g, t, wall="#cde7f0", floor="#a47551"); g.rrect(20, 600, 540, 700, 20, fill=hexc("#7a4cff"), outline=OUTL, w=3)
    side_head(g, 330, 520, 0.9, t, lying=True, blood=sp(t, 3, "l:1", "w:throat"))
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < A(4, "w:sit"): right_cards(g, t, DIM, OPTS, 1, A(4, "w:answer"))
    else:
        room(g, t, wall="#cde7f0", floor="#a47551")
        side_head(g, 250, 430, 1.15, t, tilt=0.35 * smooth(sp(t, 4, "w:lean", "w:lean+0.6")))
        if t > A(4, "w:pinch"):
            hx_, hy_ = 250 + 1.15 * (140 * math.cos(0.35) - (-55) * math.sin(0.35)), 0
            draw_emoji(g, "🤏", 410, 340, 110)
        if t > A(4, "w:breathe"): flow_arrows(g, t, 400, 430, 500, 470, n=2)
def s5(g, t, a):
    l1, sf = A(5, "l:1"), A(5, "w:stopped")
    room(g, t, wall="#cde7f0", floor="#a47551")
    if t < l1:
        side_head(g, 160, 520, 0.8, t, tilt=0.35); draw_emoji(g, "🤏", 280, 460, 80)
        stopwatch(g, 390, 470, 90, "10-15 MIN", sp(t, 5, "w:hold", "l:1"), hexc("#2fbf71"))
    elif t < sf:
        draw_emoji(g, "🏥", 270, 560, 200); stopwatch(g, 270, 820, 60, "20+ MIN", 1.0, hexc("#e63946"))
    else:
        face_big(g, 270, 560, 1.1, t, mood="happy", water=False, shirt=hexc("#3a86ff"))
SCENES = [
 hook_scene(close, friend, "SUDDEN NOSEBLEED?", "TILT YOUR HEAD BACK!!", bx=290, by=520, bw=380, tail=(380, 610)),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="DOWN YOUR THROAT", pill_at="w:throat", sfx=[("gulp", "w:swallowing")]),
 wrong_scene(3, DIM, OPTS, 2, w2, stamp="SAME PROBLEM", pill="STILL INTO YOUR THROAT", sfx=[("gulp", "w:throat")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:answer"), dict(k="title", text="SIT UP + LEAN FORWARD!", y=250, size=50, color="#2fbf71", at="w:sit", until="l:1"), dict(k="pill", text="PINCH THE SOFT PART", y=230, size=32, color="#2fbf71", at="w:pinch", until="w:breathe"), dict(k="pill", text="BREATHE THROUGH MOUTH", y=230, size=30, color="#2fbf71", at="w:breathe")], sfx=[("ding", "w:answer"), ("ding", "w:pinch")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="DON'T LET GO TO CHECK", y=230, size=30, color="#ff7a3b", at="w:check", until="l:1"), dict(k="pill", text="20+ MIN? GET HELP", y=230, size=34, color="#e63946", at="l:1", until="w:stopped"), dict(k="stamp", text="STOPPED!", y=860, size=84, color="#2fbf71", at="w:stopped")], sfx=[("ticking", "w:hold", 2.5), ("ding", "w:stopped"), ("relief", "w:stopped")]),
 end_scene(6, DIM, OPTS, "HEAD BACK!!"),
]
''', 55)

# ---------- 6 BURN ----------
mk("06-burned-your-hand", '''
 [("You just burned your hand on the stove.", .05), ("Your friend says: put butter on it!", .3)],
 [("Butter, ice, or cool running water?", .05), ("Pick one. Now!", .05)],
 [("Butter? Big mistake.", .05), ("It traps the heat in your skin, and can raise the risk of infection.", .08)],
 [("Ice? Also bad.", .05), ("It's so cold it can damage your skin even more.", .08)],
 [("The right answer? Cool running water!", .05), ("Keep it under for twenty minutes, and take off any rings before it swells.", .08)],
 [("Big blisters, or a burn bigger than your hand? See a doctor.", .05), ("Small burn? Cool it, cover it loosely, and you're good. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one who gets burned.", .3)],''', '''
OPTS = [("🧈", "BUTTER", hexc("#e63946")), ("🧊", "ICE", hexc("#7a4cff")), ("🚰", "COOL WATER", hexc("#2fbf71"))]
def DIM(g, t): kitchen(g, t); dim(g)
def close(g, t):
    kitchen(g, t); face_big(g, 270, 600, 1.1, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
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
        g.text(280, 725, "FROSTBITE RISK", 26, fill=WHITE, sw=0.12, shadow=False)
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < l1: right_cards(g, t, DIM, OPTS, 2, A(4, "w:cool"))
    else:
        kitchen(g, t, faucet=True)
        hand_burn(g, 330, 640, 1.0, t, red=1.0 - 0.7 * sp(t, 4, "l:1"), under_water=True)
        stopwatch(g, 140, 330, 80, "20 MIN", sp(t, 4, "l:1"), hexc("#2fbf71"))
        if t > A(4, "w:rings"):
            draw_emoji(g, "💍", 140, 760, 80); X(g, 140, 760, 50, t, A(4, "w:rings") + 0.2)
def s5(g, t, a):
    l1, sf = A(5, "l:1"), A(5, "w:safe")
    kitchen(g, t)
    if t < l1:
        dim(g, 60); draw_emoji(g, "🏥", 270, 560, 190)
    else:
        hand_burn(g, 230, 640, 1.3, t, red=0.25)
        if t > A(5, "w:cover"): g.ellipse(330, 635, 60, 44, fill=(255, 255, 255, 150), outline=OUTL, w=2)
        if t > sf: face_big(g, 270, 380, 0.7, t, mood="happy", water=False, shirt=hexc("#3a86ff"))
SCENES = [
 hook_scene(close, friend, "BURNED YOUR HAND?", "PUT BUTTER ON IT!!", bx=280, by=560, bw=360, tail=(380, 650), sfx=[("sizzle", "s", 1.5)]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="RISK OF INFECTION", pill_at="w:infection", sfx=[("sizzle", "l:1", 2.0)]),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="ALSO BAD", pill="DAMAGES SKIN MORE", pill_at="w:damage", sfx=[("freeze", "l:1", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:cool"), dict(k="title", text="COOL RUNNING WATER!", y=250, size=54, color="#2fbf71", at="w:cool", until="l:1"), dict(k="pill", text="20 MINUTES", y=230, size=36, color="#2fbf71", at="l:1", until="w:rings"), dict(k="pill", text="RINGS OFF BEFORE IT SWELLS", y=230, size=26, color="#ff7a3b", at="w:rings")], sfx=[("ding", "w:cool"), ("splash", "l:1", 1.0)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="BIGGER THAN YOUR HAND = DOCTOR", y=230, size=24, color="#e63946", at="w:bigger", until="l:1"), dict(k="pill", text="COOL IT. COVER IT LOOSELY.", y=230, size=28, color="#2fbf71", at="w:cool"), dict(k="stamp", text="SAFE!", y=860, size=84, color="#2fbf71", at="w:safe")], sfx=[("ding", "w:cool"), ("ding", "w:safe"), ("relief", "w:safe")]),
 end_scene(6, DIM, OPTS, "BUTTER!!"),
]
''', 52)

# ---------- 7 WET PHONE ----------
mk("07-phone-fell-in-water", '''
 [("Your phone just fell in the water.", .05), ("Your friend says: put it in rice!", .3)],
 [("Rice, a hair dryer, or turn it off and let it air dry?", .05), ("Pick one. Now!", .05)],
 [("Rice? Big mistake.", .05), ("Even a major phone maker warns against it. Tiny bits of rice can get stuck inside.", .08)],
 [("A hair dryer? Also bad.", .05), ("Heat can damage the battery and the parts inside.", .08)],
 [("The right answer? Turn it off.", .05), ("Gently tap it with the charging port facing down, then let it air dry where there's a breeze.", .08)],
 [("And don't charge it until it's fully dry.", .05), ("That can take up to a day. Then turn it on. Saved!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOUR phone is the one that drowns.", .3)],''', '''
OPTS = [("🍚", "RICE", hexc("#e63946")), ("💨", "HAIR DRYER", hexc("#7a4cff")), ("📴", "OFF + AIR DRY", hexc("#2fbf71"))]
def DIM(g, t): room(g, t, wall="#d8f3dc", floor="#b08968"); phone(g, 270, 600, 1.2, t, wet=True); dim(g)
def close(g, t):
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#8ecae6")); g.rrect(-20, 420, 560, 980, 0, fill=hexc("#2a6f97"))
    sink = smooth(prog(t, 0.2, 1.6)); phone(g, 270, 300 + 380 * sink, 1.1, t, on=True, wet=True, rot=0)
    g.rrect(-20, 420, 560, 980, 0, fill=hexc("#2a6f97")[:3] + (140,))
    for k in range(10):
        u = (t * 0.7 + k / 10) % 1.0; g.circle(200 + 140 * math.sin(k * 2.1), 900 - 480 * u, 8 + 6 * (k % 3), outline=(255, 255, 255, 200), w=3)
    face_big(g, 270, 260, 0.55, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
def friend(g, t):
    room(g, t, wall="#d8f3dc", floor="#b08968"); kid(g, 150, 920, 1.8, hexc("#3a86ff"), t, mood="scared"); phone(g, 220, 760, 0.35, t, wet=True)
    kid(g, 390, 920, 1.8, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1); rice_bowl(g, 450, 760, 0.45)
def w1(g, t):
    room(g, t, wall="#d8f3dc", floor="#b08968")
    phone(g, 270, 520, 1.4, t, on=False, wet=True); rice_bowl(g, 270, 870, 1.2)
    if t > A(3 - 1, "w:tiny"):
        g.circle(270, 520 + 1.4 * 125, 70, outline=hexc("#e63946"), w=8)
        for k in range(6): g.ellipse(250 + k * 8, 520 + 1.4 * 130 - (k % 2) * 8, 6, 3, fill=WHITE, outline=OUTL, w=1.5)
def w2(g, t):
    room(g, t, wall="#d8f3dc", floor="#b08968"); phone(g, 330, 560, 1.3, t, on=False, wet=False)
    draw_emoji(g, "💨", 120, 560, 120)
    for k in range(4):
        u = (t * 1.5 + k / 4) % 1.0; g.line([(170 + 120 * u, 520 + k * 25), (200 + 120 * u, 520 + k * 25)], hexc("#ff7a3b")[:3] + (int(240 * (1 - u)),), 7)
    if t > A(3, "w:battery"): draw_emoji(g, "🔋", 330, 600, 90); g.text(330, 700, "TOO HOT", 30, fill=hexc("#e63946"), sw=0.12)
def s4(g, t, a):
    l1 = A(4, "l:1")
    if t < l1: right_cards(g, t, DIM, OPTS, 2, A(4, "w:off"))
    else:
        room(g, t, wall="#d8f3dc", floor="#b08968")
        if t < A(4, "w:air"):
            tap = abs(math.sin(t * 8)) * 25; phone(g, 270, 470 - tap, 1.2, t, on=False, wet=True)
            arrow(g, 270, 680, 270, 760, hexc("#2fbf71"), 10); draw_emoji(g, "✋", 270, 820, 110)
            g.text(420, 640, "PORT DOWN", 26, fill=hexc("#2fbf71"), sw=0.12)
        else:
            phone(g, 300, 560, 1.2, t, on=False, wet=sp(t, 4, "w:air", "e") < 0.5)
            flow_arrows(g, t, 20, 500, 140, 520, n=3); flow_arrows(g, t, 20, 620, 140, 600, n=3)
def s5(g, t, a):
    l1, sf = A(5, "l:1"), A(5, "w:saved")
    room(g, t, wall="#d8f3dc", floor="#b08968")
    if t < l1:
        phone(g, 270, 540, 1.2, t, on=False); draw_emoji(g, "🔌", 430, 780, 90); X(g, 430, 780, 55, t, A(5, "w:charge"))
    else:
        phone(g, 270, 520, 1.2, t, on=t > A(5, "w:turn")); stopwatch(g, 430, 260, 60, "1 DAY", sp(t, 5, "l:1", "w:turn"), hexc("#2fbf71"))
SCENES = [
 hook_scene(close, friend, "PHONE IN THE WATER?", "PUT IT IN RICE!!", bx=300, by=560, bw=320, tail=(410, 650), sfx=[("splash", "s+0.4")]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="RICE GETS INSIDE", pill_at="w:tiny"),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="ALSO BAD", pill="HEAT DAMAGE", sfx=[("wind", "l:1", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:off"), dict(k="title", text="TURN IT OFF!", y=250, size=58, color="#2fbf71", at="w:off", until="l:1"), dict(k="pill", text="TAP, PORT FACING DOWN", y=230, size=30, color="#2fbf71", at="l:1", until="w:air"), dict(k="pill", text="AIR DRY + BREEZE", y=230, size=32, color="#2fbf71", at="w:air")], sfx=[("ding", "w:off"), ("wind", "w:air", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="NO CHARGING TILL DRY", y=230, size=30, color="#e63946", at="w:charge", until="l:1"), dict(k="stamp", text="SAVED!", y=860, size=84, color="#2fbf71", at="w:saved")], sfx=[("ding", "w:turn"), ("ding", "w:saved"), ("relief", "w:saved")]),
 end_scene(6, DIM, OPTS, "RICE!!"),
]
''', 57)
