import os
HEAD = 'exec(open("/home/user/hi-engine2/toon.py").read())\nexec(open("/home/user/hi-engine2/quizfmt.py").read())\nTWIST_SCENE = 4; MUSIC_ROOT = %d; MUSIC_BPM = 124\n'
SV = 'RATE = "+12%"\nSAME = dict(rate="+12%", pitch="+12Hz")\nVOICE = [\n%s\n]\nVOICE = [[(e[0], e[1], SAME) for e in sc] for sc in VOICE]\n'
def mk(name, voice, spec, root=57):
    os.makedirs(name, exist_ok=True)
    open(f"{name}/script.py", "w").write(SV.replace("%s", voice))
    open(f"{name}/spec.py", "w").write(HEAD.replace("%d", str(root)) + spec)

# ---------- 1 CAR INTO A LAKE ----------
mk("01-car-into-a-lake", '''
 [("Your car just rolled into a lake.", .05), ("Your friend screams: call 911!", .3)],
 [("Call 911, wait for it to sink, or open the window right now?", .05), ("Pick one. Now!", .05)],
 [("If you called first, big mistake.", .05), ("A floating car gives you only about thirty to sixty seconds.", .08)],
 [("And waiting for it to sink? That's a myth.", .05), ("Once water presses on the doors, they're almost impossible to open.", .08)],
 [("The right answer? Window, now!", .05), ("Seatbelt off. Window down. Kids out first. Then you.", .08)],
 [("Window stuck? Break a side window, not the windshield. It's built not to shatter.", .05), ("Swim to shore, then call 911. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one in the lake.", .3)],''', '''
OPTS = [("📞", "CALL 911", hexc("#e63946")), ("⏳", "WAIT", hexc("#7a4cff")), ("⬇️", "WINDOW NOW", hexc("#2fbf71"))]
def DIM(g, t): lake_scene(g, t, 0.2, face=False); dim(g)
def close(g, t): car_inside(g, t, "scared"); water_rise(g, t, 0.12 + 0.05 * prog(t, 0, 3)); energy_bar(g, 270, 890, 330, 1.0 - 0.1 * prog(t, 0, 3), t, label="TIME LEFT")
def friend(g, t): car_twoshot(g, t, "scared", "scared"); water_rise(g, t, 0.18); energy_bar(g, 270, 890, 330, 0.85, t, label="TIME LEFT")
def w1(g, t):
    u = sp(t, 2, "l:1")
    lake_scene(g, t, 0.2 + 0.5 * u); stopwatch(g, 270, 330, 75, "60 SEC", u, hexc("#e63946")); energy_bar(g, 270, 900, 330, 0.8 - 0.3 * u, t, label="TIME LEFT")
def w2(g, t):
    car_inside(g, t, "tired"); water_rise(g, t, 0.55); energy_bar(g, 270, 890, 330, 0.4, t, label="TIME LEFT")
def s4(g, t, a):
    if t < A(4, "l:1"): right_cards(g, t, DIM, OPTS, 2, A(4, "w:window"))
    else:
        car_inside(g, t, "determined", window=smooth(prog(t, A(4, "w:window#2"), A(4, "w:window#2") + 0.6))); water_rise(g, t, 0.35)
        checklist(g, 270, 300, "GET OUT", ["SEATBELT OFF", "WINDOW DOWN", "KIDS OUT FIRST"], [A(4, "w:seatbelt"), A(4, "w:window#2"), A(4, "w:kids")], t, w=400)
def s5(g, t, a):
    l1 = A(5, "l:1")
    if t < l1:
        lake_scene(g, t, 0.45)
        draw_emoji(g, "🔨", 150 + 20 * math.sin(t * 12), 560, 110); X(g, 400, 330, 60, t, A(5, "w:windshield"))
        g.text(400, 250, "NOT THE WINDSHIELD", 24, fill=WHITE, sw=0.12)
    else:
        sf = A(5, "w:safe")
        lake_scene(g, t, 0.9, face=False)
        g.rrect(-20, 760, 560, 980, 0, fill=hexc("#7cb342"))
        if t < sf: swimmer(g, 270, 700, 1.6, t, mood="scared")
        else: safe_kid(g, t, 300, 940, 2.0)
        energy_bar(g, 270, 320, 330, 0.3 + 0.7 * smooth(prog(t, sf, sf + 1)), t, label="TIME LEFT")
SCENES = [
 hook_scene(close, friend, "YOUR CAR IS SINKING?", "CALL 911!!", bx=300, by=250, bw=260, tail=(390, 340), sfx=[("splash", "s")]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="30-60 SECONDS", sfx=[("ticking", "l:1", 3.0)]),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="MYTH", pill="DOORS WON'T OPEN", sfx=[("thud", "w:doors")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:window"), dict(k="title", text="WINDOW NOW!", y=250, size=58, color="#2fbf71", at="w:window", until="l:1")], sfx=[("ding", "w:window"), ("ding", "w:kids")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="BREAK A SIDE WINDOW", y=180, size=30, color="#ff7a3b", at="s", until="l:1"), dict(k="stamp", text="SAFE!", y=460, size=84, color="#2fbf71", at="w:safe")], sfx=[("glass", "w:break"), ("splash", "l:1"), ("ding", "w:safe")]),
 end_scene(6, DIM, OPTS, "CALL 911!!"),
]
''', 55)

# ---------- 2 LIGHTNING ----------
mk("02-caught-in-a-lightning-storm", '''
 [("You're in an open field, and thunder is rumbling.", .05), ("Your friend yells: hide under that tree!", .3)],
 [("Hide under the tree, lie flat on the ground, or get inside right now?", .05), ("Pick one. Now!", .05)],
 [("The tree? Big mistake.", .05), ("Lightning hits tall things, and it can jump from the tree to you.", .08)],
 [("Lying flat? Also bad.", .05), ("Lightning spreads through the ground, and lying down gives it more of you.", .08)],
 [("The right answer? Get inside a building, or a hard-topped car.", .05), ("And it's not the rubber tires that protect you. It's the metal shell.", .08)],
 [("If you can hear thunder, you're close enough to be struck.", .05), ("Wait thirty minutes after the last thunder. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one stuck in the storm.", .3)],''', '''
OPTS = [("🌳", "UNDER TREE", hexc("#e63946")), ("⬇️", "LIE FLAT", hexc("#7a4cff")), ("🏠", "GET INSIDE", hexc("#2fbf71"))]
def DIM(g, t): stormy_field(g, t); tree(g, 400, 640, 1.2); dim(g)
def close(g, t):
    stormy_field(g, t); face_big(g, 270, 520, 1.1, t, mood="scared", water=False, shirt=hexc("#3a86ff"))
    bolt(g, 120, 0, 400, t, 1.0); bolt(g, 430, 0, 380, t, 2.6)
def friend(g, t):
    stormy_field(g, t); tree(g, 380, 700, 1.4); kid(g, 120, 930, 1.9, hexc("#ff7a3b"), t, mood="happy", hair=2, skin=1)
def w1(g, t):
    l1 = A(2, "l:1"); stormy_field(g, t); tree(g, 300, 760, 1.5); kid(g, 420, 900, 1.5, hexc("#3a86ff"), t, mood="scared")
    bolt(g, 300, 0, 440, t, A(2, "w:jump") - 0.3, 0.5)
    if t > A(2, "w:jump"): arrow(g, 330, 520, 410, 720, hexc("#ffd23f"), 10)
def w2(g, t):
    stormy_field(g, t); belly_slide(g, t, 270, 760, 1.6, coat=hexc("#3a86ff"))
    for k in range(3):
        r = ((t * 1.2 + k / 3) % 1.0); g.ellipse(270, 790, 60 + 220 * r, 20 + 60 * r, outline=hexc("#ffd23f")[:3] + (int(230 * (1 - r)),), w=5)
def s4(g, t, a):
    if t < A(4, "w:building"): right_cards(g, t, DIM, OPTS, 2, A(4, "w:inside"))
    elif t < A(4, "l:1"):
        stormy_field(g, t, 0.6); draw_emoji(g, "🏠", 150, 600, 200); car_side(g, 380, 760, 1.0, t, face=True)
    else:
        stormy_field(g, t, 0.6); car_side(g, 270, 720, 1.6, t, face=True)
        bolt(g, 270, 0, 480, t, A(4, "w:metal") - 0.2, 0.4)
        if t > A(4, "w:tires"): X(g, 100, 700, 50, t, A(4, "w:tires"))
def s5(g, t, a):
    l1 = A(5, "l:1"); sf = A(5, "w:safe")
    if t < l1:
        stormy_field(g, t); draw_emoji(g, "👂", 270, 520, 220)
        g.text(270, 300, "HEAR THUNDER = TOO CLOSE", 30, fill=hexc("#ffd23f"), sw=0.12)
    elif t < sf:
        room(g, t, wall="#c9d7f2", floor="#8d6e63"); stopwatch(g, 270, 420, 110, "30 MIN", prog(t, l1, sf), hexc("#2fbf71"))
    else:
        room(g, t, wall="#c9d7f2", floor="#8d6e63"); safe_kid(g, t)
SCENES = [
 hook_scene(close, friend, "LIGHTNING STORM?", "HIDE UNDER THE TREE!!", bx=300, by=560, bw=360, tail=(170, 650), sfx=[("thunder", "s", 2.0)]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="SIDE FLASH", sfx=[("thunder", "w:jump", 1.5)]),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="ALSO BAD", pill="GROUND CURRENT", sfx=[("zap", "w:ground")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:inside"), dict(k="title", text="GET INSIDE!", y=250, size=60, color="#2fbf71", at="w:inside", until="w:building"), dict(k="pill", text="METAL SHELL, NOT TIRES", y=230, size=30, color="#2fbf71", at="w:metal")], sfx=[("ding", "s"), ("thunder", "w:metal", 1.5)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="stamp", text="SAFE!", y=420, size=84, color="#2fbf71", at="w:safe")], sfx=[("ticking", "l:1", 2.0), ("ding", "w:safe")]),
 end_scene(6, DIM, OPTS, "UNDER THE TREE!!"),
]
''', 52)

# ---------- 3 SMOKE ----------
mk("03-smoke-in-your-room", '''
 [("You wake up, and your room is filling with smoke.", .05), ("Your brother yells: open the door and run!", .3)],
 [("Run out standing tall, crawl low, or hide under the bed?", .05), ("Pick one. Now!", .05)],
 [("Standing tall? Big mistake.", .05), ("Smoke and heat rise. The cleaner air is down low.", .08)],
 [("Hiding under the bed? Never.", .05), ("Firefighters can't find you, and you may have as little as two minutes to get out.", .08)],
 [("The right answer? Get low, and crawl.", .05), ("Before you open a door, touch it with the back of your hand.", .03), ("If it's hot, use another way out.", .08)],
 [("Get out, stay out, and call 911 from outside. Safe!", .7)],
 [("So what did YOU pick? Comment it,", .02), ("before YOU'RE the one waking up to smoke.", .3)],''', '''
OPTS = [("🏃", "RUN TALL", hexc("#e63946")), ("🐛", "CRAWL LOW", hexc("#2fbf71")), ("🛏", "UNDER BED", hexc("#7a4cff"))]
def DIM(g, t): bedroom(g, t, 0.4); dim(g)
def close(g, t):
    bedroom(g, t, 0.15); face_big(g, 270, 560, 1.1, t, mood="scared", water=False, shirt=hexc("#7a4cff"))
    g.d.rectangle([0, 0, W * K, int(H * K * 0.22)], fill=(80, 80, 90, 160)); energy_bar(g, 270, 890, 330, 1 - 0.1 * prog(t, 0, 3), t, label="CLEAN AIR")
def friend(g, t):
    bedroom(g, t, 0.3); kid(g, 400, 940, 1.8, hexc("#ff7a3b"), t, mood="scared", hair=2, skin=1); energy_bar(g, 270, 890, 330, 0.85, t, label="CLEAN AIR")
def w1(g, t):
    bedroom(g, t, 0.75); kid(g, 270, 900, 2.0, hexc("#7a4cff"), t, mood="scared")
    g.rrect(-20, 0, 560, 600, 0, fill=(70, 70, 80, 200)); arrow(g, 460, 820, 460, 660, hexc("#2fbf71"), 10)
    g.text(400, 870, "CLEAN AIR", 26, fill=hexc("#2fbf71"), sw=0.12)
def w2(g, t):
    bedroom(g, t, 0.6); draw_emoji(g, "👀", 150, 690, 60, shadow=False); draw_emoji(g, "🚒", 450, 840, 110)
    g.text(450, 760, "WHERE ARE YOU?", 22, fill=WHITE, sw=0.12)
    stopwatch(g, 270, 380, 80, "2 MIN", sp(t, 3, "l:1"), hexc("#e63946"))
def s4(g, t, a):
    l1, l2 = A(4, "l:1"), A(4, "l:2")
    if t < l1:
        bedroom(g, t, 0.6); belly_slide(g, t, 150 + 60 * prog(t, A(4, "s"), l1), 820, 1.5, coat=hexc("#7a4cff"))
    else:
        bedroom(g, t, 0.5, door_hot=t > l2); belly_slide(g, t, 230, 820, 1.4, coat=hexc("#7a4cff"))
        draw_emoji(g, "✋", 300, 460, 90)
        if t > l2: X(g, 400, 460, 60, t, l2 + 0.3)
def s5(g, t, a):
    sf = A(5, "w:safe")
    g.rrect(-20, 0, 560, 980, 0, fill=hexc("#1d3557")); g.rrect(-20, 760, 560, 980, 0, fill=hexc("#7cb342"))
    draw_emoji(g, "🏠", 380, 560, 240); draw_emoji(g, "🚒", 420, 760, 130)
    kid(g, 150, 920, 1.9, hexc("#7a4cff"), t, mood="happy"); draw_emoji(g, "📞", 230, 700, 70)
SCENES = [
 hook_scene(close, friend, "SMOKE IN YOUR ROOM?", "OPEN THE DOOR + RUN!!", bx=240, by=560, bw=380, tail=(360, 650), sfx=[("alarm", "s", 2.5)]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="SMOKE RISES", sfx=[("hiss", "l:1", 2.0)]),
 wrong_scene(3, DIM, OPTS, 2, w2, stamp="NEVER", pill="AS LITTLE AS 2 MINUTES", sfx=[("ticking", "l:1", 3.0)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="s"), dict(k="title", text="GET LOW + CRAWL!", y=250, size=56, color="#2fbf71", at="s", until="l:1"), dict(k="pill", text="BACK OF HAND ON DOOR", y=230, size=30, color="#ff7a3b", at="l:1", until="l:2"), dict(k="pill", text="HOT? USE ANOTHER WAY", y=230, size=30, color="#e63946", at="l:2")], sfx=[("ding", "s"), ("ding", "l:1")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="GET OUT. STAY OUT. CALL 911.", y=230, size=28, color="#2fbf71", at="s"), dict(k="stamp", text="SAFE!", y=380, size=84, color="#2fbf71", at="w:safe")], sfx=[("alarm", "s", 1.0), ("ding", "w:safe")]),
 end_scene(6, DIM, OPTS, "RUN TALL!!"),
]
''', 55)
