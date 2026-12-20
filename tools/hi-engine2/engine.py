
# ================= Hypothetically Insane: data-driven scene engine =================
import re
from PIL import ImageOps

EMO_FONT = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
_emo = {}
def emo_base(ch, tint=None):
    key = (ch, tint)
    if key not in _emo:
        im = Image.new("RGBA", (220, 180), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((110, 90), ch, font=EMO_FONT, embedded_color=True, anchor="mm")
        bb = im.getbbox() or (0, 0, 2, 2); im = im.crop(bb)
        if tint:
            a = im.getchannel("A")
            tc = tuple(int(tint[i:i + 2], 16) for i in (1, 3, 5))
            g_ = ImageOps.colorize(im.convert("L"), black=tuple(int(c * 0.25) for c in tc), mid=tuple(int(c * 0.8) for c in tc),
                                   white=tuple(int(c + (255 - c) * 0.45) for c in tc))
            im = g_.convert("RGBA"); im.putalpha(a)
        _emo[key] = im
    return _emo[key]

def draw_emoji(g, ch, x, y, size, rot=0.0, alpha=1.0, shadow=True, tint=None):
    if size < 2 or alpha <= 0.01: return
    base = emo_base(ch, tint)
    px = max(2, int(g.L(size))); hg = max(2, int(px * base.height / base.width))
    im = base.resize((px, hg), Image.BICUBIC)
    if abs(rot) > 0.5: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 0.999: im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    if shadow: g.ellipse(x, y + size * 0.45, size * 0.4, size * 0.09, fill=(0, 0, 0, int(60 * alpha)))
    X, Y = g.P(x, y)
    g.img.paste(im, (int(X - im.width / 2), int(Y - im.height / 2)), im)

# ---------- anchors ----------
_anch = re.compile(r"^(.*?)([+-]\d+(?:\.\d+)?)?$")
def A(i, a):
    if a is None: return None
    if isinstance(a, (int, float)): return starts[i] + float(a)
    m = _anch.match(a); base, off = m.group(1), float(m.group(2) or 0)
    if base == "s": v = BOUNDS[i][0]
    elif base == "e": v = BOUNDS[i][1]
    elif base.startswith("le:"): v = le(i, int(base[3:]))
    elif base.startswith("l:"): v = lt(i, int(base[2:]))
    elif base.startswith("w:"):
        w = base[2:]; n = 1
        if "#" in w: w, n = w.split("#"); n = int(n)
        v = wt(i, w, n)
    else: raise ValueError(a)
    return v + off

def arrow(g, x0, y0, x1, y1, col, w=8):
    g.line([(x0, y0), (x1, y1)], OUTL, w + 5); g.line([(x0, y0), (x1, y1)], col, w)
    a = math.atan2(y1 - y0, x1 - x0); L_ = w * 3
    pts = [(x1 + math.cos(a) * L_ * 0.6, y1 + math.sin(a) * L_ * 0.6), (x1 + math.cos(a + 2.3) * L_, y1 + math.sin(a + 2.3) * L_), (x1 + math.cos(a - 2.3) * L_, y1 + math.sin(a - 2.3) * L_)]
    g.poly(pts, fill=col, outline=OUTL, w=2.5)

# ---------- standard ending ----------
def extend_scene(si, n, items):
    """Line n was appended to scene si: end open-ended items at it, then add new items."""
    for it in SCENES[si]["items"]:
        if it.get("until") is None and it["k"] not in ("title", "flash", "tint", "dark") and it.get("at") != "s":
            it["until"] = f"l:{n}"
    SCENES[si]["items"] += items

def rank_items(n, name, color="#7a4cff", name_at="l:1"):
    """Countdown header: big '#n' badge plus the entry's name pill."""
    return [dict(k="title", text=f"#{n}", y=275, size=96, color="#ffd23f", at="s", sfx="boom"),
            dict(k="pill", text=name, y=352, size=30, color=color, at=name_at)]

def quiz_items(real, ask="l:2", reveal="l:3", y=650):
    """Real-or-fake round: REAL/FAKE buttons + 3-2-1 countdown from `ask` to `reveal`, then the verdict."""
    col = "#2fbf71" if real else "#ff3b3b"
    return [dict(k="pill", text="REAL", x=170, y=y, size=40, color="#2fbf71", at=ask, until=reveal),
            dict(k="pill", text="FAKE", x=370, y=y, size=40, color="#ff3b3b", at=ask + "+0.15", until=reveal),
            dict(k="cd321", y=470, at=ask, until=reveal),
            dict(k="flash", color=col, at=reveal, sfx=False),
            dict(k="stamp", text="REAL!" if real else "FAKE!", y=y, size=80, color=col, at=reveal, sfx="ding" if real else "buzz")]

def seq_items(first, entries, ey=535, py=690, size=185):
    """entries[i] = (emoji, pill_text, color[, tint]) shown on line first+i (emoji until the next line; last stays)."""
    items = []
    for i, e in enumerate(entries):
        ln = first + i
        last = i == len(entries) - 1
        em = dict(k="emoji", ch=e[0], x=270, y=ey, size=size, at=f"l:{ln}", anim=["pop", ["bounce", "wobble", "pulse"][i % 3]])
        if len(e) > 3 and e[3]: em["tint"] = e[3]
        if not last: em["until"] = f"l:{ln + 1}"
        items.append(em)
        if e[1]:
            pl = dict(k="pill", text=e[1], y=py, size=34, color=e[2], at=f"l:{ln}+0.3")
            if not last: pl["until"] = f"l:{ln + 1}"
            items.append(pl)
    return items

def quiz_scene(n, real, bg, claim, explain, fx=("rays",)):
    """claim = (emoji, short pill text[, tint]); explain = entries for lines 4.. (see seq_items)."""
    col = "#2fbf71" if real else "#ff3b3b"
    em = dict(k="emoji", ch=claim[0], x=270, y=520, size=220, at="l:1", until="l:2", anim=["pop", "wobble"])
    em2 = dict(k="emoji", ch=claim[0], x=270, y=470, size=150, at="l:3", until="l:4", anim=["pop", "shake" if not real else "bounce"])
    if len(claim) > 2 and claim[2]: em["tint"] = em2["tint"] = claim[2]
    qi = quiz_items(real)
    qi[-1]["until"] = "l:4"
    items = [dict(k="title", text=f"QUESTION {n}", y=268, size=60, color="#ffffff", at="s", sfx="boom"),
             dict(k="pill", text=claim[1], y=350, size=32, color="#7a4cff", at="l:1"),
             em, em2,
             (dict(k="check", x=390, y=420, r=46, at="l:3", until="l:4") if real else dict(k="X", x=270, y=470, r=90, at="l:3", until="l:4"))]
    items += qi + seq_items(4, explain)
    return dict(bg=bg, fx=list(fx), items=items)

def duel_scene(n, question, A, B, win, verdict, pills, bg, fx=("rays",)):
    """Which-wins round. lines: 0 'Round n! question', 1 A, 2 B, 3 'Pick one!' (countdown), 4 verdict, 5.. pills.
    A/B = (emoji, label[, tint]); win = 'A' | 'B' | 'T'; pills = [(text, color), ...] for lines 5.."""
    items = [dict(k="title", text=f"ROUND {n}", y=268, size=60, at="s", sfx="boom"),
             dict(k="pill", text=question, y=350, size=34, color="#7a4cff", at="s+0.5")]
    for side, (e, x, ln) in (("A", (A, 145, 1)), ("B", (B, 395, 2))):
        em = dict(k="emoji", ch=e[0], x=x, y=560, size=165, at=f"l:{ln}", anim=["pop", "wobble" if side == "A" else "bounce"])
        if len(e) > 2 and e[2]: em["tint"] = e[2]
        items += [em, dict(k="pill", text=e[1], x=x, y=672, size=24, color="#2f8fff" if side == "A" else "#ff7a3b", at=f"l:{ln}+0.2")]
    items += [dict(k="title", text="VS", y=560, size=58, color="#ffd23f", at="l:2", until="l:3"),
              dict(k="cd321", y=560, size=120, at="l:3", until="l:4"),
              dict(k="title", text="VS", y=560, size=58, color="#ffd23f", at="l:4")]
    wins = [145, 395] if win == "T" else [145 if win == "A" else 395]
    for x in wins:
        items += [dict(k="emoji", ch="👑", x=x, y=450, size=76, at="l:4", anim=["pop", "bounce"]),
                  dict(k="check", x=x + 62, y=615, r=30, at="l:4+0.1")]
    items += [dict(k="flash", color="#ffd23f", at="l:4", sfx=False),
              dict(k="stamp", text=verdict, y=745, size=48, color="#2fbf71", at="l:4", until="l:5" if pills else None, sfx="ding")]
    for i, (t, c) in enumerate(pills):
        ln = 5 + i
        it = dict(k="pill", text=t, y=748, size=30, color=c, at=f"l:{ln}+0.2")
        if i < len(pills) - 1: it["until"] = f"l:{ln + 1}"
        items.append(it)
    return dict(bg=bg, fx=list(fx), items=items)

def ending_items(summary, question, mode="yesno", q_at="l:2", cta_word="follow"):
    """summary: list of (line_index, text, color); question: (top, bottom)."""
    items = []
    last = len(LINES[-1]) - 1
    def lw(word):
        n = sum(1 for l in LINES[-1][:-1] for w in l["words"] if w["w"].lower().strip(".,?!:'") == word) + 1
        return f"w:{word}#{n}"
    for j, (li, txt, col) in enumerate(summary):
        nxt = f"l:{summary[j + 1][0]}-0.1" if j + 1 < len(summary) else f"{q_at}-0.1"
        items.append(dict(k="stamp", text=txt, y=260, size=40, color=col, at=f"l:{li}-0.05", until=nxt))
    items += [dict(k="tint", color="#2b1055", alpha=175, fade=0.3, at=f"{q_at}-0.1", sfx="chime"),
              dict(k="title", text=question[0], y=290, size=46, at=f"{q_at}-0.1", sfx=False),
              dict(k="title", text=question[1], y=352, size=52, color="#ffd23f", at=f"{q_at}+0.4", sfx=False)]
    if mode == "yesno":
        items += [dict(k="pill", text="YES", x=175, y=480, size=34, color="#2fbf71", at=lw("yes") + "-0.1", pulse=True),
                  dict(k="pill", text="NO", x=365, y=480, size=34, color="#ff3b3b", at=lw("no") + "-0.1", pulse=True)]
    else:
        items += [dict(k="pill", text="COMMENT BELOW", y=480, size=30, color="#2f8fff", at=lw("comment") + "-0.1", pulse=True)]
    items += [dict(k="pill", text="FOLLOW HYPOTHETICALLY INSANE", y=600, size=22, color="#7a4cff", at=lw(cta_word) + "-0.1", pulse=True, sfx="ding")]
    return items


TWIST_SCENE = 7; MUSIC_ROOT = 60; MUSIC_BPM = 120; HUD = None; MOOD = "happy"; TIMELINE = None
exec(open("spec.py").read())

def hx(c): return hexc(c) if isinstance(c, str) else c

# ---------- background fx ----------
def fx_draw(g, t, fx):
    for f in fx:
        if f == "stars": stars(g, t, 5)
        elif f == "speed": speedlines(g, t, 22, 1300, (255, 255, 255, 60))
        elif f == "grid":
            for x in range(0, 541, 45): g.line([(x, 0), (x, 960)], (255, 255, 255, 18), 1.5)
            for y in range(0, 961, 45): g.line([(0, y), (540, y)], (255, 255, 255, 18), 1.5)
        elif f == "rays":
            for k in range(14):
                a = k / 14 * 6.283 + t * 0.15
                g.poly([(270, 470), (270 + math.cos(a) * 900, 470 + math.sin(a) * 900), (270 + math.cos(a + 0.18) * 900, 470 + math.sin(a + 0.18) * 900)], fill=(255, 255, 255, 16))
        elif f == "confetti":
            rnd = random.Random(2)
            for k in range(50):
                x = rnd.uniform(0, 540); y0 = rnd.uniform(0, 1100); c = rnd.choice(["#ff3b3b", "#ffd23f", "#2f8fff", "#2fbf71", "#ff6fa8"])
                y = (y0 + t * 160) % 1100 - 70
                g.poly([(x, y), (x + 10, y + 4 * math.sin(t * 5 + k)), (x + 8, y + 14), (x - 2, y + 10)], fill=hexc(c))
        elif f == "dots":
            rnd = random.Random(3)
            for k in range(60):
                x = rnd.uniform(0, 540); y = (rnd.uniform(0, 960) - t * 20) % 960
                g.circle(x, y, rnd.uniform(1.5, 4), fill=(255, 255, 255, 50))
        elif f == "sparkles":
            rnd = random.Random(7)
            for k in range(28):
                x = rnd.uniform(10, 530); y = rnd.uniform(20, 940); ph = rnd.uniform(0, 6.28)
                a_ = (math.sin(t * 3 + ph) + 1) / 2; r_ = 3 + 7 * a_
                col = (255, 255, 255, int(40 + 150 * a_))
                g.poly([(x, y - r_ * 2), (x + r_ * 0.5, y), (x, y + r_ * 2), (x - r_ * 0.5, y)], fill=col)
                g.poly([(x - r_ * 2, y), (x, y + r_ * 0.5), (x + r_ * 2, y), (x, y - r_ * 0.5)], fill=col)
        elif f == "bubbles":
            rnd = random.Random(8)
            for k in range(26):
                x = rnd.uniform(10, 530) + math.sin(t * 1.5 + k) * 10; r_ = rnd.uniform(6, 22)
                y = 1000 - ((rnd.uniform(0, 1100) + t * rnd.uniform(40, 90)) % 1100)
                g.circle(x, y, r_, fill=(255, 255, 255, 30), outline=(255, 255, 255, 110), w=2)
        elif f == "hearts":
            rnd = random.Random(9)
            for k in range(12):
                x = rnd.uniform(20, 520); y = 1000 - ((rnd.uniform(0, 1100) + t * 70) % 1100)
                draw_emoji(g, "💖", x, y, 30, rot=math.sin(t * 2 + k) * 15, alpha=0.45, shadow=False)
        elif f.startswith("rain:"):
            ch = f[5:]; rnd = random.Random(4)
            for k in range(16):
                x = rnd.uniform(20, 520); y = (rnd.uniform(0, 1100) + t * 220) % 1100 - 80
                draw_emoji(g, ch, x, y, 34, rot=math.sin(t * 2 + k) * 20, alpha=0.5, shadow=False)

# ---------- items ----------
def vis(i, it, t):
    a = A(i, it.get("at", "s")); u = A(i, it.get("until")) if it.get("until") is not None else BOUNDS[i][1] + 1
    return a, u, (a <= t < u)

def draw_item(g, i, it, t):
    k = it["k"]; a, u, on = vis(i, it, t)
    if not on: return
    if k == "title":
        sz = it.get("size", 50); tw = g.text_w(it["text"], sz) * 1.1
        if tw > 500: sz *= 500 / tw
        g.text(it.get("x", 270), it["y"], it["text"], sz, fill=hx(it.get("color", "#ffffff")), scale=1.0 if it.get("nopop") else pop(t, a))
    elif k == "text":
        g.text(it.get("x", 270), it["y"], it["text"], it.get("size", 22), fill=hx(it.get("color", "#ffffff")), scale=pop(t, a), shadow=False, sw=it.get("sw", 0.08))
    elif k == "stamp":
        sz = it.get("size", 52); tw = g.text_w(it["text"], sz) * 1.25
        if tw > 400: sz *= 400 / tw
        stamp(g, it.get("x", 270), it["y"], it["text"], t, a, sz, col=hx(it.get("color", "#ff3b3b")))
    elif k == "pill":
        pill(g, it.get("x", 270), it["y"], it["text"], it.get("size", 24), hx(it.get("color", "#7a4cff")), t, a, pulse=it.get("pulse", False))
    elif k == "emoji":
        x, y = it["x"], it["y"]; size = it.get("size", 90); rot = it.get("rot", 0.0); alpha = it.get("alpha", 1.0)
        if "to" in it:
            d = it.get("dur", 0.8); t0 = A(i, it["move_at"]) if "move_at" in it else a
            p = smooth(prog(t, t0, t0 + d)); x = x + (it["to"][0] - x) * p; y = y + (it["to"][1] - y) * p
        an = it.get("anim", ["pop"]); an = [an] if isinstance(an, str) else an
        sc = 1.0
        for m in an:
            if m == "pop": sc *= pop(t, a)
            elif m == "bounce": sc *= pop(t, a); y -= abs(math.sin((t - a) * 5)) * 12
            elif m == "float": y += math.sin(t * 2 + x) * 8
            elif m == "spin": rot += (t - a) * it.get("spin", 120)
            elif m == "shake": x += math.sin(t * 45) * 4; y += math.cos(t * 39) * 3
            elif m == "wobble": rot += math.sin(t * 3 + x) * 12
            elif m == "pulse": sc *= 1 + 0.08 * math.sin(t * 6)
            elif m == "fall": y = y - 520 * (1 - smooth(prog(t, a, a + 0.55)))
            elif m == "grow": sc *= smooth(prog(t, a, a + it.get("gdur", 1.2)))
            elif m == "fadein": alpha *= prog(t, a, a + 0.5)
            elif m == "fadeout": alpha *= 1 - prog(t, u - 0.5, u)
            elif m == "jump":
                for ja in it.get("jump_at", []):
                    j0 = A(i, ja); y -= it.get("jump_h", 70) * math.sin(math.pi * prog(t, j0, j0 + it.get("jump_d", 0.7)))
            elif m == "shrink": sc *= 1 - smooth(prog(t, A(i, it.get("shrink_at", "e-1")), A(i, it.get("shrink_at", "e-1")) + 0.8))
        draw_emoji(g, it["ch"], x, y, size * sc, rot=rot, alpha=alpha, shadow=it.get("shadow", True), tint=it.get("tint"))
    elif k == "scatter":
        rnd = random.Random(it.get("seed", 1)); n = it.get("n", 12); x0, y0, x1, y1 = it.get("area", (40, 300, 500, 700))
        dur = A(i, it["end"]) - a if "end" in it else 1.5
        for j in range(n):
            ch = it["chars"][j % len(it["chars"])]
            tj = a + dur * j / max(1, n)
            if t < tj: continue
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
            draw_emoji(g, ch, x, y + math.sin(t * 2 + j) * 5, it.get("size", 50) * pop(t, tj), rot=rnd.uniform(-20, 20), tint=it.get("tint"))
    elif k == "grid":
        n_total = it["cols"] * it["rows"]
        n = int(n_total * smooth(prog(t, a, A(i, it.get("end", "e-0.5")))))
        for j in range(n):
            r_, c_ = divmod(j, it["cols"])
            jy = 0.0
            for ja in it.get("jump_at", []):
                j0 = A(i, ja) + (j % 7) * 0.01; jy += it.get("jump_h", 50) * math.sin(math.pi * prog(t, j0, j0 + it.get("jump_d", 0.7)))
            draw_emoji(g, it["ch"], it["x0"] + c_ * it["gap"] + (r_ % 2) * it.get("stagger", 0), it["y0"] + r_ * it["gap"] - jy, it.get("size", 30), shadow=False, tint=it.get("tint"))
    elif k == "rain":
        rnd = random.Random(it.get("seed", 5))
        for j in range(it.get("n", 18)):
            x = rnd.uniform(20, 520); ph = rnd.uniform(0, 1100)
            y = (ph + (t - a) * it.get("speed", 300)) % 1100 - 80
            draw_emoji(g, it["ch"], x, y, it.get("size", 44), rot=math.sin(t * 3 + j) * 25, shadow=False, tint=it.get("tint"))
    elif k == "cd321":
        n = max(1, min(3, int(3 * (u - t) / max(0.01, u - a)) + 1))
        ph = (3 * (u - t) / max(0.01, u - a)) % 1
        g.text(it.get("x", 270), it["y"], str(n), it.get("size", 150), fill=hexc("#ffd23f"), scale=0.8 + 0.4 * ph)
    elif k == "custom":
        it["fn"](g, t, a)
    elif k == "earth":
        r = it.get("r", 120) * pop(t, a); x, y = it["x"], it["y"]
        if "shake_at" in it:
            for sa in it["shake_at"]:
                s0 = A(i, sa)
                if s0 <= t < s0 + 0.6: x += math.sin(t * 60) * 5 * (1 - (t - s0) / 0.6)
        if r > 1: earth(g, x, y, r, t)
    elif k == "person":
        x, y = it["x"], it["y"]
        if "to" in it:
            d = it.get("dur", 1.0); t0 = A(i, it["move_at"]) if "move_at" in it else a
            p = smooth(prog(t, t0, t0 + d)); x = x + (it["to"][0] - x) * p; y = y + (it["to"][1] - y) * p
        s = it.get("s", 1.0) * (pop(t, a) if it.get("pop", True) else 1.0)
        if s > 0.05: person(g, x, y, s, hx(it.get("shirt", "#3fa7ff")), t, mood=it.get("mood", "happy"), run=it.get("run", 0.0), facing=it.get("facing", 1))
    elif k == "counter":
        p = smooth(prog(t, a, A(i, it.get("end", "e-0.5"))))
        v = it["a"] + (it["b"] - it["a"]) * p
        ctxt = it.get("pre", "") + it.get("fmt", "{:,.0f}").format(v) + it.get("suf", "")
        csz = it.get("size", 56); cw = g.text_w(it.get("pre", "") + it.get("fmt", "{:,.0f}").format(it["b"]) + it.get("suf", ""), csz) * 1.1
        if cw > 500: csz *= 500 / cw
        g.text(it.get("x", 270), it["y"], ctxt, csz, fill=hx(it.get("color", "#ffd23f")), scale=pop(t, a))
    elif k == "timer":
        secs = it.get("secs", 60); rate = it.get("rate", 1.0)
        v = secs - (t - a) * rate if it.get("mode", "down") == "down" else (t - a) * rate
        v = max(0, v); hh = it.get("hours", False)
        txt = f"{int(v // 3600):02d}:{int(v % 3600 // 60):02d}:{int(v % 60):02d}" if hh else f"{int(v // 60):02d}:{int(v % 60):02d}"
        sc = pop(t, a); col = hx(it.get("color", "#ff3b3b")); w2 = 130 if hh else 100
        y = it["y"]; x = it.get("x", 270)
        g.rrect(x - w2, y - 38 * sc, x + w2, y + 38 * sc, 18, fill=(20, 0, 0, 200), outline=col, w=3)
        g.text(x, y, txt, 46, fill=col, scale=sc, shadow=False)
    elif k == "X":
        X(g, it["x"], it["y"], it.get("r", 110), t, a)
    elif k == "check":
        sc = pop(t, a); x, y, r = it["x"], it["y"], it.get("r", 60) * sc
        g.line([(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], WHITE, 22); g.line([(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.8)], hexc("#2fbf71"), 14)
    elif k == "ring":
        for j in range(3):
            ph = ((t - a) * 0.9 + j / 3) % 1
            g.ellipse(it["x"], it["y"], it.get("r", 60) + ph * 140, it.get("r", 60) + ph * 140, outline=hx(it.get("color", "#ffd23f"))[:3] + (int(220 * (1 - ph)),), w=4)
    elif k == "arrow":
        sc = pop(t, a); x0, y0, x1, y1 = it["pts"]
        arrow(g, x0, y0, x0 + (x1 - x0) * sc, y0 + (y1 - y0) * sc, hx(it.get("color", "#ff3b3b")), it.get("w", 8))
    elif k == "rect":
        g.rrect(it["x0"], it["y0"], it["x1"], it["y1"], it.get("r", 16), fill=hx(it.get("color", "#000000"))[:3] + (it.get("alpha", 255),), outline=hx(it["outline"]) if it.get("outline") else None, w=it.get("w", 3))
    elif k == "box":
        box3d(g, it["x0"], it["y0"], it["x1"], it["y1"], it.get("dx", 30), it.get("dy", 18), hx(it["color"]), top=hx(it["top"]) if it.get("top") else None)
    elif k == "meter":
        p = smooth(prog(t, a, A(i, it.get("end", "e-0.5")))); v = it["a"] + (it["b"] - it["a"]) * p
        x, y, w2 = it.get("x", 270), it["y"], it.get("w", 360); sc = pop(t, a)
        g.text(x, y - 30, it["label"], 20, fill=WHITE, scale=sc, shadow=False)
        g.rrect(x - w2 / 2, y - 14, x + w2 / 2, y + 14, 14, fill=(255, 255, 255, 50), outline=OUTL, w=2)
        if v > 0.01: g.rrect(x - w2 / 2, y - 14, x - w2 / 2 + w2 * v, y + 14, 14, fill=hx(it.get("color", "#ff3b3b")))
    elif k == "tint":
        al = it.get("alpha", 120) * smooth(prog(t, a, a + it.get("fade", 0.8)))
        if "out" in it: o_ = A(i, it["out"]); al *= 1 - smooth(prog(t, o_, o_ + it.get("out_dur", 2.0)))
        g.d.rectangle([0, 0, W * K, H * K], fill=hx(it["color"])[:3] + (int(al),))
    elif k == "dark":
        g.d.rectangle([0, 0, W * K, H * K], fill=(5, 4, 15, int(it.get("alpha", 170) * prog(t, a, a + 0.4))))
    elif k == "flash":
        if t < a + 0.15: g.d.rectangle([0, 0, W * K, H * K], fill=hx(it.get("color", "#ffffff"))[:3] + (int(200 * (1 - (t - a) / 0.15)),))
    elif k == "alert":
        red_alert(g, t, it.get("strength", 0.8))
    elif k == "list":
        for j, row in enumerate(it["rows"]):
            ta = A(i, row[1])
            if t < ta: continue
            sc = pop(t, ta); y = it["y0"] + j * it.get("gap", 80)
            g.rrect(70, y - 32 * sc, 470, y + 32 * sc, 16, fill=hx(row[2]), outline=OUTL, w=3)
            ic = row[3] if len(row) > 3 else f"{j + 1}"
            if ic and ord(ic[0]) > 255: draw_emoji(g, ic, 110, y, 44 * sc, shadow=False)
            else: g.text(105, y, ic, 28, fill=WHITE, scale=sc, shadow=False)
            g.text(290, y, row[0], it.get("size", 24), fill=WHITE, scale=sc, shadow=False)
            if len(row) > 4 and row[4] and t > A(i, row[4]): g.line([(90, y), (450, y)], RED, 6)
    elif k == "speech":
        sc = pop(t, a)
        if sc <= 0: return
        x, y, w2, h2 = it["x"], it["y"], it.get("w", 200) * sc, it.get("h", 70) * sc
        g.rrect(x - w2 / 2, y - h2 / 2, x + w2 / 2, y + h2 / 2, 22, fill=WHITE, outline=OUTL, w=3)
        tx, ty = it.get("tail", (x - 40, y + h2 / 2 + 30))
        g.poly([(x - 30, y + h2 / 2 - 3), (tx, ty), (x + 5, y + h2 / 2 - 3)], fill=WHITE)
        g.line([(x - 30, y + h2 / 2), (tx, ty), (x + 5, y + h2 / 2)], OUTL, 3)
        fs_ = it.get("size", 24); fs_ = min(fs_, fs_ * (it.get("w", 200) - 34) / max(1, g.text_w(it["text"], fs_)))
        g.text(x, y, it["text"], fs_, fill=hx(it.get("color", "#1d1a2b")), stroke=WHITE, sw=0.0, scale=sc, shadow=False)

def build_scene(i, sc):
    def f(g, t):
        fx_draw(g, t, sc.get("fx", []))
        for it in sc.get("items", []): draw_item(g, i, it, t)
    return f

S = [build_scene(i, sc) for i, sc in enumerate(SCENES)]
BG = [sc.get("bg", ("#05040f", "#1a0f2e")) for sc in SCENES]

# ---------- automatic SFX + shakes ----------
SHAKES = []; GLITCHES = []
ev(0.0, "whoosh"); ev(0.05, "chime")
for i, sc in enumerate(SCENES):
    if i > 0: ev(starts[i] - 0.1, "whoosh")
    for it in sc.get("items", []):
        k = it["k"]; a = A(i, it.get("at", "s"))
        if it.get("sfx") is False: continue
        if isinstance(it.get("sfx"), str): ev(a, it["sfx"], it.get("sfx_dur", 0.0)); continue
        if k == "title" and it.get("size", 50) >= 44: ev(a, "hit")
        elif k == "stamp": ev(a, "stamp"); SHAKES.append((a, 8, 0.3))
        elif k == "pill": ev(a, "pop")
        elif k == "X": ev(a, "stamp"); SHAKES.append((a, 10, 0.4))
        elif k == "check": ev(a, "ding")
        elif k == "flash": ev(a, "boom"); SHAKES.append((a, 12, 0.5))
        elif k == "counter": ev(a, "count", max(0.5, A(i, it.get("end", "e-0.5")) - a))
        elif k == "timer": ev(a, "ticking", max(0.5, (A(i, it["until"]) if it.get("until") else BOUNDS[i][1]) - a))
        elif k == "cd321": ev(a, "ticking", max(0.5, A(i, it["until"]) - a))
        elif k == "emoji":
            an = it.get("anim", ["pop"]); an = [an] if isinstance(an, str) else an
            if "fall" in an: ev(a, "fall", 0.55); ev(a + 0.55, "thud"); SHAKES.append((a + 0.55, 9, 0.35))
            elif "pop" in an and it.get("size", 90) >= 80: ev(a, "pop")
    for s_ in sc.get("sfx", []):
        kind, anc = s_[0], s_[1]; d = s_[2] if len(s_) > 2 else 0.0
        t0 = A(i, anc)
        if isinstance(d, str): d = A(i, d) - t0
        ev(t0, kind, d)
    for sh in sc.get("shake", []):
        SHAKES.append((A(i, sh[0]), sh[1], sh[2]))
    for gl in sc.get("glitch", []):
        GLITCHES.append((A(i, gl[0]), A(i, gl[1]))); ev(A(i, gl[0]), "static", A(i, gl[1]) - A(i, gl[0]))

def shake(t):
    ox = oy = 0.0
    for (t0, s, d) in SHAKES:
        if t0 <= t < t0 + d:
            k_ = (1 - (t - t0) / d) * s
            ox += math.sin(t * 91) * k_; oy += math.cos(t * 77) * k_
    return ox, oy

# ---------- HUD ----------
def _keys(lst):
    return [(A(s_, an), v) for (s_, an, v) in lst]
HUD_ROWS = [dict(r, K=_keys(r["keys"])) for r in HUD.get("rows", [])] if HUD else []
HUD_BAR = dict(HUD["bar"], K=_keys(HUD["bar"]["keys"])) if HUD and HUD.get("bar") else None
def keyval(K, t):
    if t <= K[0][0]: return K[0][1]
    for (ta, va), (tb, vb) in zip(K, K[1:]):
        if t <= tb:
            if isinstance(va, (int, float)) and isinstance(vb, (int, float)):
                return va + (vb - va) * smooth((t - ta) / max(1e-6, tb - ta))
            return va
    return K[-1][1]

def hud(g, t):
    if not HUD: return
    if not (starts[HUD["from"]] - 0.15 <= t < starts[HUD["to"]] - 0.15): return
    if HUD_ROWS:
        h2 = 22 + 30 * len(HUD_ROWS)
        g.rrect(286, 92, 528, 92 + h2, 14, fill=(10, 8, 25, 170), outline=(255, 255, 255, 90), w=2)
        for j, r in enumerate(HUD_ROWS):
            y = 107 + j * 30
            v = keyval(r["K"], t)
            txt = r.get("fmt", "{:,.0f}").format(v) if isinstance(v, (int, float)) else str(v)
            g.text(340, y, r["label"], 16, fill=hexc("#9fb4ff"), shadow=False, sw=0.0)
            g.text(458, y, txt, 20, fill=hx(r.get("color", "#ffffff")), shadow=False, sw=0.0)
    if HUD_BAR:
        v = keyval(HUD_BAR["K"], t)
        g.rrect(12, 92, 250, 150, 14, fill=(10, 8, 25, 170), outline=(255, 255, 255, 90), w=2)
        g.text(131, 107, HUD_BAR["label"], 17, fill=hexc("#9fb4ff"), shadow=False, sw=0.0)
        good_high = HUD_BAR.get("good_high", True)
        q = v / 100 if good_high else 1 - v / 100
        col = hexc("#3fd17a") if q > 0.6 else (hexc("#ffd23f") if q > 0.3 else RED)
        blink = q < 0.3 and int(t * 4) % 2 == 0
        g.rrect(26, 122, 236, 140, 9, fill=(255, 255, 255, 40))
        if v > 0.5: g.rrect(26, 122, 26 + 210 * v / 100, 140, 9, fill=col if not blink else WHITE)
        g.text(131, 131, f"{v:.0f}%", 15, fill=WHITE, shadow=False, sw=0.25)

# ---------------- captions ----------------
def disp_tokens(line):
    toks = line["text"].split(); out = []; ti = 0
    for w in line["words"]:
        n = len(w["w"].split()); out.append(" ".join(toks[ti:ti + n])); ti += n
    return out
CAPS = []
for i_, sc_ in enumerate(LINES):
    for line in sc_:
        toks = disp_tokens(line)
        words = [(tok, line["start"] + w["s"], line["start"] + w["e"]) for tok, w in zip(toks, line["words"]) if tok]
        chunk = []
        for k_, wd in enumerate(words):
            chunk.append(wd)
            txt = " ".join(c[0] for c in chunk); nxt = words[k_ + 1][0] if k_ + 1 < len(words) else ""
            if wd[0][-1] in ".?!,:" or len(txt) + len(nxt) + 1 > 16 or k_ == len(words) - 1:
                CAPS.append(chunk); chunk = []
CAP_T = []
for j, ch in enumerate(CAPS):
    t0 = ch[0][1]; nxt = CAPS[j + 1][0][1] if j + 1 < len(CAPS) else TOTAL
    CAP_T.append((t0 - 0.05, min(nxt - 0.05, ch[-1][2] + 0.6)))

def draw_caption(g, t):
    for j, ch in enumerate(CAPS):
        a, b = CAP_T[j]
        if j == 0: a = 0.0
        if not (a <= t < b): continue
        size = 36; sc = 0.85 + 0.15 * out_back(prog(t, a, a + 0.15))
        words = [c[0].upper() for c in ch]
        widths = [g.text_w(w, size) for w in words]; sp = g.text_w(" ", size) + size * 0.32
        tot = sum(widths) + sp * (len(words) - 1)
        if tot * sc > 500: sc *= 500 / (tot * sc)
        x = 270 - tot * sc / 2
        top = globals().get("CAPSTYLE") == "top"
        cy = 118 if top else 822
        if top:
            ph = size * 1.55
            g.rrect(270 - tot * sc / 2 - 22, cy - ph / 2, 270 + tot * sc / 2 + 22, cy + ph / 2, 16, fill=(20, 20, 35, 170))
        nexts = [c[1] for c in ch[1:]] + [b]
        for (w, ws, we), wd, nx, W2 in zip(ch, widths, nexts, words):
            active = ws - 0.04 <= t < nx - 0.04
            g.text(x + wd * sc / 2, cy, W2, size, fill=YEL if active else WHITE, stroke=OUTL, sw=0.10 if top else 0.16, scale=sc * (1.08 if active else 1.0), shadow=not top)
            x += (wd + sp) * sc

# ---------------- frame ----------------
_bg_cache = {}
def draw_timeline(g, si, t):
    """TIMELINE = dict(y=205, stages=[(scene, "LABEL"), ...]) -> chip row; current stage glows."""
    st = TIMELINE["stages"]; sc = [a for a, _ in st]
    if si < sc[0] or si > max(sc) + TIMELINE.get("hold", 1) or si >= len(BOUNDS) - 1: return
    y = TIMELINE.get("y", 205); n = len(st); gap = 6; cw = (500 - gap * (n - 1)) / n
    cur = max([k for k, (a, _) in enumerate(st) if a <= si], default=-1)
    for k, (a, lab) in enumerate(st):
        x0 = 20 + k * (cw + gap); x1 = x0 + cw
        if k < cur: fill, tc = hexc("#2fbf71"), WHITE
        elif k == cur:
            fill, tc = hexc("#ffd23f"), OUTL
        else: fill, tc = (255, 255, 255, 70), WHITE
        sc_ = 1.0
        if k == cur:
            dt = t - BOUNDS[a][0]; sc_ = 1.0 + 0.25 * math.exp(-max(dt, 0) * 5)
        h = 15 * sc_; cx = (x0 + x1) / 2; hw = cw / 2 * (1 + (sc_ - 1) * 0.4)
        g.rrect(cx - hw, y - h, cx + hw, y + h, 9, fill=fill, outline=OUTL, w=2)
        sz = min(17, 17 * (cw - 10) / max(1, g.text_w(lab, 17)))
        g.text(cx, y, lab, sz * sc_, fill=tc, sw=0.0 if k == cur else 0.1, shadow=False)

def frame_at(t):
    si = max(i for i, b in enumerate(BOUNDS) if b[0] <= t)
    if si not in _bg_cache:
        _bg_cache[si] = bg(Image.new("RGB", (W * K, H * K)), hexc(BG[si][0]), hexc(BG[si][1]))
    img = _bg_cache[si].copy()
    z = 1.0 + 0.04 * prog(t, BOUNDS[si][0], BOUNDS[si][1])
    ls_ = [l["start"] for l in LINES[si] if l["start"] <= t]
    if ls_: z += 0.045 * math.exp(-(t - ls_[-1]) * 7)
    g = G(img, zoom=z, off=shake(t))
    S[si](g, t)
    hud(G(img), t)
    if TIMELINE: draw_timeline(G(img), si, t)
    draw_caption(G(img), t)
    gp = G(img); pw = 540 * t / TOTAL
    gp.rrect(0, 0, 540, 7, 0, fill=(255, 255, 255, 60))
    if pw > 2: gp.rrect(0, 0, pw, 7, 0, fill=hexc("#ffd23f"))
    out = img.reduce(2)
    for (g0, g1) in GLITCHES:
        if g0 <= t < g1:
            a = np.asarray(out).copy(); rnd = np.random.default_rng(int(t * 1000))
            for _ in range(14):
                y0 = rnd.integers(0, OUTH - 60); h = rnd.integers(8, 60); s = rnd.integers(-80, 80)
                a[y0:y0 + h] = np.roll(a[y0:y0 + h], s, axis=1)
            noise = rnd.integers(0, 90, a.shape[:2])[:, :, None]
            a = np.clip(a.astype(int) * 0.75 + noise, 0, 255).astype(np.uint8)
            a[:, :, 0] = np.roll(a[:, :, 0], 6, axis=1)
            out = Image.fromarray(a)
    return out

def render_range(args):
    f0, f1, path = args
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OUTW}x{OUTH}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-preset", "fast", "-crf", "21", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in range(f0, f1): ff.stdin.write(frame_at(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return path

if __name__ == "__main__":
    json.dump(sorted(EVENTS), open("events.json", "w"))
    json.dump({"twist": starts[TWIST_SCENE], "root": MUSIC_ROOT, "bpm": MUSIC_BPM, "mood": MOOD}, open("meta.json", "w"))
    print(f"total {TOTAL:.2f}s, {len(CAPS)} caption chunks, {len(EVENTS)} sfx events")
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "frames":
        os.makedirs("check", exist_ok=True)
        for tt in map(float, sys.argv[2:]): frame_at(tt).save(f"check/f_{tt:06.2f}.png")
    elif mode == "sheet":
        os.makedirs("check", exist_ok=True)
        ts = []
        for a_, b_ in BOUNDS: ts += [a_ + (b_ - a_) * 0.4, a_ + (b_ - a_) * 0.85]
        ims = [frame_at(x).resize((200, 356)) for x in ts]
        sheet = Image.new("RGB", (200 * 9, 356 * 2))
        for j, im in enumerate(ims): sheet.paste(im, ((j // 2) * 200, (j % 2) * 356))
        sheet.save("check/sheet.png")
    elif mode == "video":
        n = int(TOTAL * FPS); parts = 12; step = math.ceil(n / parts)
        jobs = [(k * step, min(n, (k + 1) * step), f"part{k:02d}.mp4") for k in range(parts)]
        with Pool(4) as p: outs = p.map(render_range, jobs)
        open("parts.txt", "w").write("".join(f"file '{o}'\n" for o in outs))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "parts.txt", "-c", "copy", "video_silent.mp4"], check=True)
        for o in outs: os.remove(o)
