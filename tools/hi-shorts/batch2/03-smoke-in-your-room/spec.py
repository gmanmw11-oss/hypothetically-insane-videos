exec(open("/home/user/hi-engine2/toon.py").read())
exec(open("/home/user/hi-engine2/quizfmt.py").read())
TWIST_SCENE = 4; MUSIC_ROOT = 55; MUSIC_BPM = 124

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
    bedroom(g, t, 0.6); draw_emoji(g, "👀", 150, 690, 60, shadow=False); draw_emoji(g, "🚒", 400, 840, 110)
    g.text(380, 760, "WHERE ARE YOU?", 28, fill=WHITE, sw=0.12)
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
    for k in range(9):
        u = (t * 0.35 + k / 9) % 1.0
        g.circle(380 + 40 * math.sin(k * 1.7 + t), 470 - 420 * u, 40 + 60 * u, fill=(90, 90, 100, int(200 * (1 - u))))
    draw_emoji(g, "🏠", 380, 560, 240)
    for k in range(3): draw_emoji(g, "🔥", 330 + k * 50, 520 + (k % 2) * 20, 60 + 10 * math.sin(t * 9 + k), shadow=False)
    draw_emoji(g, "🚒", 440, 800, 130)
    kid(g, 150, 920, 1.9, hexc("#7a4cff"), t, mood="happy"); draw_emoji(g, "📞", 230, 700, 70)
    energy_bar(g, 270, 320, 330, 0.3 + 0.7 * smooth(sp(t, 5, "s", "w:safe")), t, label="CLEAN AIR")
SCENES = [
 hook_scene(close, friend, "SMOKE IN YOUR ROOM?", "OPEN THE DOOR + RUN!!", bx=240, by=560, bw=380, tail=(360, 650), sfx=[("alarm", "s", 2.5)]),
 cards_scene(1, DIM, OPTS),
 wrong_scene(2, DIM, OPTS, 0, w1, pill="SMOKE RISES", sfx=[("hiss", "l:1", 2.0)]),
 wrong_scene(3, DIM, OPTS, 2, w2, stamp="NEVER", pill="AS LITTLE AS 2 MINUTES", sfx=[("ticking", "l:1", 3.0)]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s4), dict(k="flash", color="#2fbf71", at="s"), dict(k="title", text="GET LOW + CRAWL!", y=250, size=56, color="#2fbf71", at="s", until="l:1"), dict(k="pill", text="BACK OF HAND ON DOOR", y=230, size=30, color="#ff7a3b", at="l:1", until="l:2"), dict(k="pill", text="HOT? USE ANOTHER WAY", y=230, size=30, color="#e63946", at="l:2")], sfx=[("ding", "s"), ("ding", "l:1")]),
 dict(bg=("#000000","#000000"), fx=[], items=[dict(k="custom", fn=s5), dict(k="pill", text="GET OUT. STAY OUT. CALL 911.", y=230, size=28, color="#2fbf71", at="s"), dict(k="stamp", text="SAFE!", y=420, size=84, color="#2fbf71", at="w:safe")], sfx=[("alarm", "s", 1.0), ("ding", "w:safe")]),
 end_scene(6, DIM, OPTS, "RUN TALL!!"),
]
