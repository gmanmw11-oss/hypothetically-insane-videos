exec(open("/home/user/hi-engine2/toon.py").read())
CAPSTYLE = "top"
TWIST_SCENE = 4; MUSIC_ROOT = 60; MUSIC_BPM = 126; HUD = None
SKY = ("#8ecae6", "#caf0f8")
SCENES = [
 # 0 hook: swimmer being pulled out, big text on frame 0
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: beach(g, t)),
   dict(k="custom", fn=lambda g, t, a: swimmer(g, 230, 640 - 160 * smooth(prog(t, 0, 4)), 1.5 - 0.5 * smooth(prog(t, 0, 4)), t, mood="scared")),
   dict(k="custom", fn=lambda g, t, a: flow_arrows(g, t, 230, 700, 230, 470, n=3, col=(255, 90, 90, 230))),
   dict(k="title", text="PULLED OUT TO SEA?", y=330, size=50, color="#e63946", at="s", until="w:not", nopop=True, sfx=False),
   dict(k="stamp", text="DON'T SWIM TO SHORE", y=330, size=46, color="#e63946", at="w:not"),
   dict(k="pill", text="THIS COULD SAVE YOUR LIFE", y=400, size=26, color="#2fbf71", at="w:save"),
 ], sfx=[("wind", "s", 3.0)]),
 # 1 what a rip is: top-down map
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: overhead(g, t, rip=True, path=([(270, 740), (270, 600), (270, 420), (270, 300)], 5.0), t0=a)),
   dict(k="pill", text="RIP CURRENT", y=230, size=34, color="#e63946", at="w:rip"),
   dict(k="pill", text="BEACH", y=880, size=28, color="#e9c46a", at="s"),
 ], sfx=[("whoosh", "w:rushing")]),
 # 2 speed race
 dict(bg=("#023e8a", "#0077b6"), fx=["bubbles"], items=[
   dict(k="title", text="HOW FAST?", y=240, size=64, color="#ffd23f", at="s"),
   dict(k="custom", fn=lambda g, t, a: speed_bars(g, t, A(2, "w:eight") - 0.3, [("RIP CURRENT", 8, hexc("#e63946"), "🌊"), ("OLYMPIC SWIMMER", 7, hexc("#2fbf71"), "🏊")], y=420)),
   dict(k="stamp", text="FASTER THAN THE BEST", y=760, size=40, color="#ffd23f", at="w:olympic"),
 ], sfx=[("riser", "w:eight", 1.2), ("boom", "w:faster")]),
 # 3 panic: swimmer exhausted
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: beach(g, t)),
   dict(k="custom", fn=lambda g, t, a: swimmer(g, 270, 600, 1.5, t, mood="scared")),
   dict(k="custom", fn=lambda g, t, a: flow_arrows(g, t, 200, 700, 200, 480, n=3, col=(255, 90, 90, 230))),
   dict(k="custom", fn=lambda g, t, a: flow_arrows(g, t, 340, 700, 340, 480, n=3, col=(255, 90, 90, 230))),
   dict(k="stamp", text="EXHAUSTED", y=330, size=60, color="#e63946", at="w:exhausted", until="l:1"),
   dict(k="title", text="80%", y=320, size=110, color="#ffffff", at="l:1"),
   dict(k="pill", text="OF SURF BEACH RESCUES", y=410, size=28, color="#e63946", at="w:rescues"),
 ], sfx=[("heartbeat", "s", 2.0)]),
 # 4 the trick: swim sideways
 dict(bg=SKY, fx=[], items=[
   dict(k="flash", color="#2fbf71", at="s"),
   dict(k="custom", fn=lambda g, t, a: overhead(g, t, rip=True, path=([(270, 420), (370, 420), (470, 420), (470, 600), (470, 760)], 5.0), t0=A(4, "w:sideways"))),
   dict(k="pill", text="SWIM SIDEWAYS", y=230, size=34, color="#2fbf71", at="w:sideways", until="l:3"),
   dict(k="custom", fn=lambda g, t, a: X(g, 270, 600, 70, t, A(4, "w:sideways"))),
   dict(k="pill", text="TOO TIRED? FLOAT + WAVE", y=230, size=28, color="#7a4cff", at="l:3"),
 ], sfx=[("ding", "w:sideways"), ("ding", "w:float")]),
 # 5 spot it
 dict(bg=SKY, fx=[], items=[
   dict(k="custom", fn=lambda g, t, a: overhead(g, t, rip=True, labels=t >= A(5, "w:gap"))),
   dict(k="pill", text="HOW TO SPOT ONE", y=230, size=32, color="#ff7a3b", at="s"),
   dict(k="emoji", ch="🔍", x=270, y=520, size=150, at="s", until="w:gap", anim=["pop", "wobble"]),
 ]),
 # 6 pop quiz
 dict(bg=("#ffb703", "#fb8500"), fx=["confetti"], items=[
   dict(k="title", text="POP QUIZ!", y=230, size=72, color="#ffffff", at="s"),
   dict(k="custom", fn=lambda g, t, a: option_cards(g, t, A(6, "w:swim") - 0.2, y=500, opts=[("🏖", "TO SHORE", hexc("#e63946")), ("↔", "SIDEWAYS", hexc("#2fbf71")), ("🤿", "DIVE UNDER", hexc("#7a4cff"))])),
   dict(k="pill", text="COMMENT YOUR ANSWER", y=690, size=30, color="#2b2d42", at="w:comment", pulse=True),
   dict(k="pill", text="TAG A BEACH FRIEND", y=760, size=28, color="#e63946", at="w:tag", pulse=True),
   dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=830, size=22, color="#7a4cff", at="w:tag", pulse=True),
 ], sfx=[("boom", "s"), ("ding", "w:comment")]),
]
