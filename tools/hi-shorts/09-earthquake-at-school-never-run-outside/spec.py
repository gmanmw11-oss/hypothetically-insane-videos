exec(open("/home/user/hi-engine2/toon.py").read())
CAPSTYLE = "top"
TWIST_SCENE = 4; MUSIC_ROOT = 57; MUSIC_BPM = 128; HUD = None
CL = lambda sh=0.0, lamp=True, txt="ABC 123": (lambda g, t, a: classroom(g, t, sh, lamp, txt))
SCENES = [
 # 0 hook
 dict(bg=("#f6d7a7", "#c98b52"), fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: (classroom(g, t, 0.8), classroom_kids(g, t, 0.8))),
   dict(k="custom", fn=lambda g, t, a: falling(g, t, 0.3, (90, 210, 340, 470), "book", y1=700)),
   dict(k="title", text="EARTHQUAKE", y=400, size=72, color="#e63946", at="s", until="w:never", nopop=True, sfx=False),
   dict(k="title", text="AT SCHOOL?", y=470, size=60, color="#ffffff", at="s", until="w:never", nopop=True, sfx=False),
   dict(k="stamp", text="NEVER RUN OUTSIDE", y=420, size=48, color="#e63946", at="w:never"),
   dict(k="pill", text="DO THIS INSTEAD", y=500, size=30, color="#2fbf71", at="w:instead"),
 ], sfx=[("rumble", "s", 3.0)]),
 # 1 shaking, run instinct
 dict(bg=("#f6d7a7", "#c98b52"), fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: classroom(g, t, 1.0)),
   dict(k="custom", fn=lambda g, t, a: kid(g, 200 + 160 * smooth(prog(t, A(1, "w:run"), A(1, "w:run") + 1.2)), 880, 1.45, hexc("#ff7a3b"), t, mood="scared", run=1.0 if t >= A(1, "w:run") else 0.0)),
   dict(k="custom", fn=lambda g, t, a: falling(g, t, A(1, "w:falling"), (120, 250, 380, 450, 180), "book", y1=740, seed=7)),
   dict(k="custom", fn=lambda g, t, a: X(g, 360, 690, 150, t, A(1, "w:but"))),
   dict(k="stamp", text="MOST INJURIES", y=470, size=52, color="#e63946", at="w:injuries"),
 ], sfx=[("rumble", "s", 4.0), ("whoosh", "w:run")]),
 # 2 outside danger zone
 dict(bg=("#8ecae6", "#bde0fe"), fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: school(g, t, 0.9, cracked=1.0)),
   dict(k="custom", fn=lambda g, t, a: falling(g, t, A(2, "w:glass"), (90, 170, 250, 330, 410, 470), "glass", y0=330, y1=700, speed=600)),
   dict(k="custom", fn=lambda g, t, a: falling(g, t, A(2, "w:bricks"), (110, 300, 440), "brick", y0=300, y1=690, speed=600, seed=9)),
   dict(k="custom", fn=lambda g, t, a: danger_zone(g, t, A(2, "w:right"))),
   dict(k="custom", fn=lambda g, t, a: kid(g, 400, 920, 1.3, hexc("#ff6fa8"), t, mood="scared", skin=3, hair=2)),
   dict(k="pill", text="OUTSIDE ISN'T SAFER", y=230, size=30, color="#e63946", at="s"),
 ], sfx=[("rumble", "s", 3.0), ("hit", "w:crashing")]),
 # 3 comment bait: doorway
 dict(bg=("#f6d7a7", "#c98b52"), fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: classroom(g, t, 0.0, lamp=False, board_text="?")),
   dict(k="custom", fn=lambda g, t, a: doorway(g, t, 270, 640)),
   dict(k="custom", fn=lambda g, t, a: kid(g, 400, 900, 1.35, hexc("#2f8fff"), t, mood="flat", skin=1, hair=1)),
   dict(k="custom", fn=lambda g, t, a: comment(g, 270, 330, "Under the doorway!", t, A(3, "w:thinking"))),
 ], sfx=[("type", "w:thinking", 1.2)]),
 # 4 wrong: door swings
 dict(bg=("#f6d7a7", "#c98b52"), fx=[], items=[
   dict(k="flash", color="#e63946", at="s"),
   dict(k="custom", fn=lambda g, t, a: classroom(g, t, 0.9, lamp=False, board_text="?")),
   dict(k="custom", fn=lambda g, t, a: doorway(g, t, 270, 640, swing_t0=A(4, "w:swing"), shake=0.9)),
   dict(k="custom", fn=lambda g, t, a: kid(g, 410, 900, 1.35, hexc("#2f8fff"), t, mood="scared", skin=1, hair=1)),
   dict(k="stamp", text="WRONG!", y=300, size=90, color="#e63946", at="s"),
   dict(k="pill", text="NOT STRONGER", y=420, size=32, color="#7a4cff", at="w:stronger", until="l:2"),
   dict(k="stamp", text="SLAM!", y=480, size=70, color="#e63946", at="w:slam"),
 ], sfx=[("hit", "w:slam")]),
 # 5 drop cover hold on
 dict(bg=("#f6d7a7", "#c98b52"), fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: classroom(g, t, 0.8)),
   dict(k="custom", fn=lambda g, t, a: [kid_cover(g, x, 880, 1.7, c, t, skin=i, hair=i) for i, (x, c) in enumerate(((135, hexc("#ff7a3b")), (405, hexc("#2f8fff"))))] if t >= A(5, "w:drop") else kid(g, 270, 900, 1.4, hexc("#3fd17a"), t, mood="happy", skin=2, hair=3)),
   dict(k="custom", fn=lambda g, t, a: checklist(g, 270, 300, "IN AN EARTHQUAKE", ["DROP", "COVER", "HOLD ON"], [A(5, "w:drop"), A(5, "w:cover"), A(5, "w:hold")], t, w=340)),
 ], sfx=[("rumble", "s", 4.0), ("ding", "w:drop"), ("ding", "w:cover"), ("ding", "w:hold")]),
 # 6 timer + walk out
 dict(bg=("#f6d7a7", "#c98b52"), fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: classroom(g, t, 0.0)),
   dict(k="custom", fn=lambda g, t, a: stopwatch(g, 270, 400, 110, "0:%02d" % max(0, int(59 - (t - a) * 20)), clamp((t - a) / 3.0)), until="l:1"),
   dict(k="custom", fn=lambda g, t, a: [kid(g, 75 + k * 130 + 50 * prog(t, a, a + 4), 900, 1.15, c, t, mood="flat", run=0.4, skin=k, hair=k) for k, c in enumerate((hexc("#ff7a3b"), hexc("#2f8fff"), hexc("#3fd17a"), hexc("#ff6fa8")))], at="l:1"),
   dict(k="pill", text="WATCH FOR AFTERSHOCKS", y=420, size=30, color="#e63946", at="w:aftershocks"),
 ], sfx=[("ticking", "s", 2.0)]),
 # 7 ending: 3-way comment bait
 dict(bg=("#3a0ca3", "#10002b"), fx=["dots"], items=[
   dict(k="title", text="WHAT WOULD", y=230, size=54, at="s"),
   dict(k="title", text="YOU DO?", y=295, size=60, color="#ffd23f", at="s"),
   dict(k="custom", fn=lambda g, t, a: option_cards(g, t, a, y=520, opts=[("🏃", "RUN", hexc("#e63946")), ("🚪", "DOORWAY", hexc("#7a4cff")), ("🪑", "DESK", hexc("#2fbf71"))])),
   dict(k="pill", text="COMMENT BELOW", y=700, size=32, color="#ff7a3b", at="w:comment", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=770, size=22, color="#7a4cff", at="w:comment", pulse=True),
 ], sfx=[("ding", "w:comment")]),
]
