exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 55; MUSIC_BPM = 124

OPTS = [("📞", "CALL 911", hexc("#e63946")), ("⏳", "WAIT", hexc("#7a4cff")), ("🪟", "WINDOW NOW", hexc("#2fbf71"))]
def DIM(g, t): lake_scene(g, t, 0.2, face=False); dim(g)
def close(g, t): car_inside(g, t, "scared", lake=0.55 + 0.12 * prog(t, 0, 3)); water_rise(g, t, 0.1 + 0.05 * prog(t, 0, 3)); energy_bar(g, 270, 890, 330, 1.0 - 0.1 * prog(t, 0, 3), t, label="TIME LEFT")
def friend(g, t): car_twoshot(g, t, "scared", "happy", lake=0.7); water_rise(g, t, 0.18); energy_bar(g, 270, 890, 330, 0.85, t, label="TIME LEFT")
def w1(g, t):
    u = sp(t, 2, "l:1")
    lake_scene(g, t, 0.2 + 0.5 * u); stopwatch(g, 270, 330, 75, "60 SEC", u, hexc("#e63946")); energy_bar(g, 270, 900, 330, 0.8 - 0.3 * u, t, label="TIME LEFT")
def w2(g, t):
    car_inside(g, t, "tired", lake=1.0); water_rise(g, t, 0.55); energy_bar(g, 270, 890, 330, 0.4, t, label="TIME LEFT")
def s4(g, t, a):
    if t < A(4, "l:1"): right_cards(g, t, DIM, OPTS, 2, A(4, "w:window"))
    else:
        car_inside(g, t, "determined", lake=0.8, window=smooth(prog(t, A(4, "w:window#2"), A(4, "w:window#2") + 0.6))); water_rise(g, t, 0.35)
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
        else: safe_kid(g, t, 270, 950, 2.6, shirt="#e63946")
        energy_bar(g, 270, 320, 330, 0.3 + 0.7 * smooth(prog(t, sf, sf + 1)), t, label="TIME LEFT")
SCENES = [
 hook_scene(close, friend, "YOUR CAR IS SINKING?", "CALL 911!!", bx=300, by=250, bw=260, tail=(390, 340), sfx=[("splash", "s")]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="30-60 SECONDS", sfx=[("ticking", "l:1", 3.0)]),
 wrong_scene(3, DIM, OPTS, 1, w2, stamp="MYTH", pill="DOORS WON'T OPEN", sfx=[("thud", "w:doors")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="w:window"), dict(k="title", text="WINDOW NOW!", y=250, size=58, color="#2fbf71", at="w:window", until="l:1")], sfx=[("ding", "w:window"), ("ding", "w:kids")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="USE A TOOL ON A SIDE WINDOW", y=180, size=26, color="#ff7a3b", at="s", until="l:1"), dict(k="stamp", text="SAFE!", y=460, size=84, color="#2fbf71", at="w:safe")], sfx=[("glass", "w:tool"), ("splash", "l:1"), ("ding", "w:safe")]),
 end_scene(6, DIM, OPTS, "CALL 911!!"),
]
