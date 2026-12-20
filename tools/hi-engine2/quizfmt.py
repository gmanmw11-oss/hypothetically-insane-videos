# Shared quiz-format scene builders (exec'd after toon.py from a spec).
CAPSTYLE = "top"; HUD = None

def hook_scene(close_fn, friend_fn, title, bubble, bx=330, by=600, bw=300, tail=(220, 690), sfx=None, tsize=48):
    return dict(bg=("#000000", "#000000"), fx=[], items=[
        dict(k="custom", fn=lambda g, t, a: close_fn(g, t) if t < A(0, "l:1") else friend_fn(g, t)),
        dict(k="title", text=title, y=215, size=tsize, color="#ffffff", at="s", until="l:1", nopop=True, sfx=False),
        dict(k="speech", text=bubble, x=bx, y=by, w=bw, h=80, size=32, color="#e63946", tail=tail, at="l:1+0.15"),
    ], sfx=(sfx or []) + [("boom", "l:1+0.15")])

def cards_scene(i, dimbg, opts, title="WHAT DO YOU DO?", y=470, pre_lines=0):
    return dict(bg=("#000000", "#000000"), fx=[], items=[
        dict(k="custom", fn=lambda g, t, a: (dimbg(g, t), option_cards(g, t, A(i, f"l:{pre_lines}") if pre_lines else 0.0, opts, y=y))),
        dict(k="title", text=title, y=240, size=54, color="#ffffff", at="s"),
        dict(k="cd321", y=760, size=140, at=f"l:{pre_lines + 1}", until="e"),
    ])

def wrong_scene(i, dimbg, opts, k, visual_fn, stamp="BIG MISTAKE", pill=None, pill_at="l:1", sfx=None, y=470, xat="s+0.5", stamp2=None):
    def fn(g, t, a):
        if t < A(i, "l:1"):
            dimbg(g, t); option_cards(g, t, -5, opts, y=y); card_mark(g, t, A(i, xat), k, False, y=y)
        else:
            visual_fn(g, t)
    items = [dict(k="custom", fn=fn), dict(k="stamp", text=stamp, y=250, size=56, color="#e63946", at=xat, until="l:1")]
    if pill: items.append(dict(k="pill", text=pill, y=230, size=30, color="#e63946", at=pill_at))
    if stamp2: items.append(dict(k="stamp", text=stamp2[0], y=250, size=54, color="#e63946", at=stamp2[1]))
    return dict(bg=("#000000", "#000000"), fx=[], items=items, sfx=[("buzz", xat)] + (sfx or []))

def end_scene(i, dimbg, opts, comment_txt, y=500):
    return dict(bg=("#000000", "#000000"), fx=["confetti"], items=[
        dict(k="custom", fn=lambda g, t, a: (dimbg(g, t), option_cards(g, t, 0.0, opts, y=y))),
        dict(k="title", text="WHAT DID YOU PICK?", y=250, size=52, color="#ffffff", at="s"),
        dict(k="custom", fn=lambda g, t, a: comment(g, 270, 720, comment_txt, t, A(i, "w:comment"), w=420)),
    ], sfx=[("boom", "s"), ("ding", "w:comment")])

def right_cards(g, t, dimbg, opts, k, t0, y=520):
    dimbg(g, t); option_cards(g, t, -5, opts, y=y); card_mark(g, t, t0, k, True, y=y)

def safe_kid(g, t, x=270, y=900, s=2.1, shirt="#3a86ff"):
    kid(g, x, y, s, hexc(shirt), t, mood="happy")

def sp(t, i, a="s", b="e"): return prog(t, A(i, a), A(i, b))

def side_head(g, x, y, s, t, lying=False, blood=0.0, tilt=0.0, sk=0, lean=0.0, shirt="#3a86ff"):
    """Side-view head + torso in channel style. tilt>0 = head forward/down, <0 = head back.
    lean>0 tips whole upper body forward around the hips. lying rotates 90 deg."""
    cl, sl = math.cos(lean), math.sin(lean)
    def R(px, py):
        # lean around hip (0, 330)
        qy = py - 330; px, py = px * cl - qy * sl, px * sl + qy * cl + 330
        if lying: px, py = py, -px
        return (x + px * s, y + py * s)
    ca, sa = math.cos(tilt), math.sin(tilt)
    def H(px, py):
        return R(px * ca - (py + 30) * sa, px * sa + (py + 30) * ca - 30)
    # torso: rounded shirt blob
    body = [R(140 * math.cos(math.radians(a_)), 165 + 130 * math.sin(math.radians(a_))) for a_ in range(180, 361, 15)]
    body += [R(140, 380), R(-140, 380)]
    g.poly(body, fill=hexc(shirt), outline=OUTL, w=5)
    g.poly([R(-14, 40), R(14, 40), R(18, 380), R(-18, 380)], fill=hexc("#ffd23f"))
    g.line([R(60, 120), R(150, 230), R(120, 330)], OUTL, 40 * s); g.line([R(60, 120), R(150, 230), R(120, 330)], hexc(shirt), 30 * s)
    g.poly([R(-52, -20), R(52, -20), R(56, 60), R(-56, 60)], fill=SKIN[sk], outline=OUTL, w=3.5)
    hc = H(0, -110); g.circle(*hc, 112 * s, fill=SKIN[sk], outline=OUTL, w=4)
    g.poly([H(102, -132), H(150, -92), H(100, -76)], fill=SKIN[sk], outline=OUTL, w=3.5)
    outer = [H(120 * math.cos(math.radians(a_)), -110 + 120 * math.sin(math.radians(a_))) for a_ in range(150, 345, 12)]
    inner = [H(82 * math.cos(math.radians(a_)), -128 + 76 * math.sin(math.radians(a_))) for a_ in range(340, 145, -12)]
    g.poly(outer + inner, fill=hexc("#3b2416"), outline=OUTL, w=3.5)
    g.ellipse(*H(-20, -100), 20 * s, 26 * s, fill=SKIN[sk], outline=OUTL, w=3)
    g.ellipse(*H(58, -140), 16 * s, 19 * s, fill=WHITE, outline=OUTL, w=3); g.circle(*H(66, -137), 7 * s, fill=OUTL)
    g.line([H(38, -180), H(84, -170)], OUTL, 8 * s)
    g.ellipse(*H(-5, -195), 10 * s, 14 * s, fill=hexc("#8ecae6"), outline=OUTL, w=2)
    g.ellipse(*H(85, -52), 14 * s, 8 * s, fill=hexc("#5a1e1e"), outline=OUTL, w=2.5)
    g.ellipse(*H(55, -85), 18 * s, 11 * s, fill=(255, 120, 120, 110))
    if blood > 0:
        path = [H(118, -86), H(70, -82), H(25, -50), R(0, 30), R(0, 120), R(-5, 210)]
        n = max(2, int(len(path) * clamp(blood) + 0.999))
        g.line(path[:n], hexc("#c1121f"), 14 * s)
        if blood >= 1: g.circle(*R(-5, 230), 40 * s, fill=hexc("#c1121f")[:3] + (150,), outline=OUTL, w=2)

def cables(g, x, y0, y1, n=4, t=0.0):
    for k in range(n):
        xx = x - 45 + k * 30
        g.line([(xx, y0), (xx, y1)], hexc("#495057"), 8); g.line([(xx - 2, y0), (xx - 2, y1)], (255, 255, 255, 90), 2)

def side_point(x, y, s, px, py, tilt=0.0, lean=0.0):
    ca, sa = math.cos(tilt), math.sin(tilt)
    px, py = px * ca - (py + 30) * sa, px * sa + (py + 30) * ca - 30
    cl, sl = math.cos(lean), math.sin(lean); qy = py - 330
    px, py = px * cl - qy * sl, px * sl + qy * cl + 330
    return (x + px * s, y + py * s)
