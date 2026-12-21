"""Wrong Century renderer. Run inside an episode folder (script.py, spec.py, audio/timeline.json).
usage: python3 wc_render.py [statics|sheet|video|cover|events]"""
import json, math, os, subprocess, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wc_kit import *  # noqa

FPS = 30
exec(open("spec.py").read())  # SCENES, SFX, MUSIC, EPISODE
TL = json.load(open("audio/timeline.json"))
BEATS = TL["beats"]
TOTAL = TL["total"]
LOOP_TAIL = 0.35
GOLD = (255, 201, 74)

# ------------------------------------------------------------------ timing


def beat_at(t):
    b = 0
    for i, x in enumerate(BEATS):
        if t >= x["start"] - 0.08:
            b = i
    return b


def beat_span(i):
    s = 0.0 if i == 0 else BEATS[i]["start"] - 0.08
    e = BEATS[i + 1]["start"] - 0.08 if i + 1 < len(BEATS) else TOTAL - LOOP_TAIL
    return s, e


def word_time(i, word, nth=1):
    n = 0
    for w in BEATS[i]["words"]:
        if w["w"].lower().strip(".,?!:;'\"") == word.lower():
            n += 1
            if n == nth:
                return BEATS[i]["start"] + w["s"]
    raise KeyError((i, word))


def anchor(i, a):
    if a == "s":
        return BEATS[i]["start"]
    if a == "e":
        return BEATS[i]["start"] + BEATS[i]["dur"]
    if a.startswith("w:"):
        return word_time(i, a[2:])
    raise ValueError(a)


# ------------------------------------------------------------------ captions

def chunks():
    out = []
    for i, b in enumerate(BEATS):
        sc = SCENES[i]
        if sc.get("captions", True) is False:
            continue
        cur = []
        for w in b["words"]:
            cur.append(w)
            txt = " ".join(x["w"] for x in cur)
            if len(cur) >= 3 or len(txt) >= 15 or w["w"][-1:] in ".,?!:":
                out.append((i, cur)); cur = []
        if cur:
            out.append((i, cur))
    res = []
    for k, (i, ws) in enumerate(out):
        s = BEATS[i]["start"] + ws[0]["s"]
        if k + 1 < len(out) and out[k + 1][0] == i:
            e = BEATS[i]["start"] + out[k + 1][1][0]["s"]
        else:
            e = BEATS[i]["start"] + ws[-1]["e"] + 0.25
        res.append(dict(beat=i, s=s, e=e, words=[(BEATS[i]["start"] + w["s"], w["w"]) for w in ws]))
    return res


CHUNKS = chunks()


def draw_captions(img, t, b):
    d = ImageDraw.Draw(img)
    f = font(F_BLACK, 80)
    y = SCENES[b].get("captions_y", 1400)
    for c in CHUNKS:
        if c["s"] - 0.03 <= t < c["e"] and c["beat"] == b:
            words = [w.upper().strip(".,:;") if w[-1:] not in "?!" else w.upper() for _, w in c["words"]]
            sp = f.getlength(" ")
            widths = [f.getlength(w) for w in words]
            total = sum(widths) + sp * (len(words) - 1)
            scale = min(1.0, 940 / total)
            ff = font(F_BLACK, 80 * scale) if scale < 1 else f
            widths = [ff.getlength(w) for w in words]; sp = ff.getlength(" ")
            total = sum(widths) + sp * (len(words) - 1)
            pop = out_back((t - c["s"]) / 0.12)
            x = W / 2 - total / 2
            for (ws, _), w, wd in zip(c["words"], words, widths):
                col = GOLD if ws - 0.02 <= t else (255, 255, 255)
                text(d, x + wd / 2, y - (1 - pop) * 18, w, ff, fill=col, stroke=9)
                x += wd + sp
            return


# ------------------------------------------------------------------ dynamic layer helpers


class Ctx:
    def __init__(self, z, pan):
        self.z, self.pan = z, pan

    def tr(self, x, y):
        return (W / 2 + (x - W / 2 - self.pan[0]) * self.z, H / 2 + (y - H / 2 - self.pan[1]) * self.z)


class Layer:
    def __init__(self, img):
        self.img = img
        self.draw = ImageDraw.Draw(img, "RGBA")

    def _particles(self, n, seed):
        return np.random.default_rng(seed).uniform(0, 1, (n, 4))

    def motes(self, t, n, col):
        for (a, b, c, e) in self._particles(n, 21):
            x = (a * W + math.sin(t * 0.5 + e * 9) * 30) % W
            y = (b * H - t * (10 + 25 * c)) % H
            r = 2 + 3 * c
            al = int(60 + 90 * (0.5 + 0.5 * math.sin(t * 2 + e * 7)))
            self.draw.ellipse([x - r, y - r, x + r, y + r], fill=col + (al,))

    def fall(self, t, n, col, size=(4, 10), speed=(600, 1200)):
        for (a, b, c, e) in self._particles(n, 33):
            sp = speed[0] + (speed[1] - speed[0]) * c
            x = (a * (W + 200) - 100 + t * 60 * (e - 0.3)) % (W + 200) - 100
            y = (b * (H + 200) + t * sp) % (H + 200) - 100
            r = size[0] + (size[1] - size[0]) * e
            self.draw.ellipse([x - r, y - r * 0.8, x + r, y + r * 0.8], fill=col + (200,))

    def steam(self, t, xr, n=7, big=False):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for (a, b, c, e) in self._particles(n, 44):
            ph = (t * (0.08 + 0.06 * c) + b) % 1.0
            x = xr[0] + a * (xr[1] - xr[0]) + math.sin(ph * 6 + e * 5) * 40
            y = 1250 - ph * 900
            r = (60 + 140 * ph) * (1.6 if big else 1)
            al = int(70 * math.sin(ph * math.pi))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 245, 225, al))
        self.img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(28)))

    def darken(self, k):
        if k > 0:
            self.img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * min(1, k)))))

    def glow_flicker(self, t, p, col):
        k = 0.5 + 0.3 * math.sin(t * 11) + 0.2 * math.sin(t * 17.3)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse([p[0] - 500, p[1] - 220, p[0] + 500, p[1] + 220], fill=col + (int(60 * k),))
        self.img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(60)))

    def embers(self, t, n):
        for (a, b, c, e) in self._particles(n, 55):
            ph = (t * (0.1 + 0.15 * c) + b) % 1.0
            x = a * W + math.sin(ph * 8 + e * 6) * 30
            y = H + 40 - ph * (H + 80)
            r = 2 + 3 * e
            self.draw.ellipse([x - r, y - r, x + r, y + r], fill=(255, 140 + int(80 * c), 60, int(220 * math.sin(ph * math.pi))))

    def candle(self, t, p):
        k = 0.75 + 0.15 * math.sin(t * 13) + 0.1 * math.sin(t * 29)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        d.ellipse([p[0] - 260, p[1] - 260, p[0] + 260, p[1] + 260], fill=(255, 160, 60, int(50 * k)))
        self.img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(50)))


# ------------------------------------------------------------------ overlays

def _parchment(w, h):
    rng = np.random.default_rng(9)
    n = Image.fromarray((rng.normal(0, 1, (h // 6 + 1, w // 6 + 1)) * 18 + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    base = np.array([232, 217, 181], np.float32) * (np.asarray(n, np.float32)[..., None] / 128.0) ** 0.5
    card = Image.fromarray(base.clip(0, 255).astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 22, fill=255)
    card.putalpha(m)
    ImageDraw.Draw(card).rounded_rectangle([14, 14, w - 15, h - 15], 16, outline=(120, 80, 40, 255), width=4)
    return card


CARD = _parchment(780, 560)
CHIP = _parchment(560, 120)


def stamp_img(s, size, color=(163, 25, 27), angle=-7):
    f = font(F_BLACK, size)
    w = int(f.getlength(s)) + 80; h = int(size * 1.4)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((w / 2, h / 2), s, font=f, anchor="mm", fill=color + (255,))
    rng = np.random.default_rng(3)
    a = np.asarray(im).copy()
    holes = rng.uniform(0, 1, a.shape[:2]) < 0.06
    a[..., 3] = np.where(holes, a[..., 3] // 3, a[..., 3])
    return Image.fromarray(a).rotate(angle, resample=Image.BICUBIC, expand=True)


ODDS_STAMP = stamp_img(EPISODE["odds"], 230)


def paste_center(img, ov, cx, cy, scale=1.0, alpha=1.0):
    if scale != 1.0:
        ov = ov.resize((max(1, int(ov.width * scale)), max(1, int(ov.height * scale))), Image.BICUBIC)
    if alpha < 1.0:
        ov = ov.copy(); ov.putalpha(ov.getchannel("A").point(lambda v: int(v * alpha)))
    img.alpha_composite(ov, (int(cx - ov.width / 2), int(cy - ov.height / 2)))


def overlays(img, t, b, loop=False):
    d = ImageDraw.Draw(img)
    sc = SCENES[b]
    # hook text (matches the cover) on from frame 0, and on the loop frame
    if sc.get("hook_text") or loop:
        text(d, W / 2, 330, EPISODE["cover_text"], font(F_BLACK, 170), stroke=14)
    # title card on its own beat, fades out over the first 0.3 s of the next beat
    tb = next(i for i, x in enumerate(SCENES) if x.get("title_card"))
    if not loop and (b == tb or (b == tb + 1 and t < BEATS[tb + 1]["start"] + 0.3)):
        a = 1.0 if b == tb else max(0, 1 - (t - BEATS[tb + 1]["start"] + 0.08) / 0.38)
        u = out_back((t - BEATS[tb]["start"] + 0.08) / 0.2)
        text(d, W / 2, 300, EPISODE["title"][0], font(F_BLACK, int(92 * (0.7 + 0.3 * u))), stroke=10, alpha=int(255 * a))
        text(d, W / 2, 410, EPISODE["title"][1], font(F_SERIF, 66, "Black"), fill=GOLD, stroke=8, alpha=int(255 * a))
    # series badge from beat 2
    if b >= 2 and not loop and not sc.get("labels") and t >= BEATS[2]["start"] + 0.3:
        text(d, W / 2, 230, "WRONG CENTURY  ·  LIFE " + EPISODE["number"], font(F_SERIF, 34, "Bold"), fill=(235, 220, 190), stroke=5, alpha=215)
    # odds tease chip
    if sc.get("odds_tease"):
        ts = word_time(b, "odds")
        if t >= ts:
            u = out_back((t - ts) / 0.25)
            paste_center(img, CHIP, W / 2, 1640 + (1 - u) * 60, alpha=min(1, (t - ts) / 0.15))
            text(d, W / 2, 1640 + (1 - u) * 60, "YOUR ODDS:  ? / 10", font(F_SERIF, 50, "Black"), fill=(60, 30, 15), stroke=0, shadow=False, alpha=int(255 * min(1, (t - ts) / 0.15)))
    # word-triggered stamp (e.g. TAXED)
    if sc.get("stamp"):
        s, w = sc["stamp"]
        ts = word_time(b, w)
        if t >= ts:
            k = (t - ts) / 0.18
            scl = 1.8 - 0.8 * min(1, k)
            paste_center(img, stamp_img(s, 150, angle=-9), W / 2, 1230, scale=scl, alpha=min(1, k * 1.5))
    # split-screen labels
    for (s, y, a) in sc.get("labels", []):
        ts = anchor(b, a)
        if t >= ts:
            u = out_back((t - ts) / 0.2)
            text(d, W / 2, y, s, font(F_BLACK, int(118 * (0.6 + 0.4 * u))), fill=GOLD if s in ("RUN", "TODAY") else (255, 255, 255), stroke=11)
    # odds card
    if b == EPISODE["odds_beat"] and not loop:
        s0 = BEATS[b]["start"]
        u = out_back((t - s0 + 0.08) / 0.3)
        cy = 900 + (1 - u) * 300
        paste_center(img, CARD, W / 2, cy, alpha=min(1, (t - s0 + 0.08) / 0.2))
        text(d, W / 2, cy - 190, "YOUR ODDS", font(F_SERIF, 74, "Black"), fill=(70, 35, 15), stroke=0, shadow=False)
        ts = word_time(b, "six")
        if t >= ts:
            k = (t - ts) / 0.16
            paste_center(img, ODDS_STAMP, W / 2, cy + 50, scale=2.0 - min(1, k), alpha=min(1, k * 1.4))
        to = word_time(b, "only")
        if t >= to:
            text(d, W / 2, 1300, EPISODE["odds_note"], font(F_BLACK, 66), fill=(255, 255, 255), stroke=9, alpha=int(255 * min(1, (t - to) / 0.15)))
    # next-life title
    if sc.get("next_title") and not loop:
        s0 = BEATS[b]["start"]
        a = min(1, (t - s0 + 0.08) / 0.25)
        text(d, W / 2, 470, "NEXT LIFE", font(F_SERIF, 112, "Black"), fill=GOLD, stroke=9, alpha=int(255 * a))


# ------------------------------------------------------------------ frames

STATIC_DIR = "statics"
_static_cache = {}


def static_for(i):
    key = SCENES[i]["paint"].__name__
    if key not in _static_cache:
        _static_cache[key] = Image.open(f"{STATIC_DIR}/{key}.png").convert("RGB")
    return _static_cache[key]


def build_statics():
    os.makedirs(STATIC_DIR, exist_ok=True)
    done = set()
    jobs = []
    for i, sc in enumerate(SCENES):
        k = sc["paint"].__name__
        if k not in done:
            done.add(k)
            if not os.path.exists(f"{STATIC_DIR}/{k}.png"):
                jobs.append(i)
    with Pool(4) as p:
        p.map(_paint_one, jobs)


def _paint_one(i):
    sc = SCENES[i]
    cv = Canvas(seed=i + 1)
    sc["paint"](cv)
    cv.finish().save(f"{STATIC_DIR}/{sc['paint'].__name__}.png")
    print("painted", sc["paint"].__name__, flush=True)


rng_g = np.random.default_rng(77)
GRAIN = [rng_g.normal(0, 6.5, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]


def render_frame(f):
    t = f / FPS
    loop = t >= TOTAL - LOOP_TAIL
    b = 0 if loop else beat_at(t)
    sc = SCENES[b]
    s, e = beat_span(b)
    u = 0.0 if loop else min(1, max(0, (t - s) / max(0.01, e - s)))
    z0, z1 = sc.get("z", (1, 1))
    z = z0 + (z1 - z0) * (u if not loop else 0)
    (px0, py0), (px1, py1) = sc.get("pan", ((0, 0), (0, 0)))
    pan = (px0 + (px1 - px0) * u, py0 + (py1 - py0) * u)
    if sc.get("shake"):
        pan = (pan[0] + math.sin(t * 37) * sc["shake"], pan[1] + math.cos(t * 41) * sc["shake"])
    img = frame_from(static_for(b), z, pan).convert("RGBA")
    c = Ctx(z, pan)
    c.word = lambda w: word_time(b, w)
    if sc.get("dyn"):
        sc["dyn"](Layer(img), t, u, c)
    if not loop and sc.get("captions", True):
        draw_captions(img, t, b)
    overlays(img, t, b, loop)
    a = np.asarray(img.convert("RGB"), np.float32)
    g = GRAIN[f % len(GRAIN)]
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    a += g[..., None]
    return np.clip(a, 0, 255).astype(np.uint8)


def render_segment(args):
    k, f0, f1 = args
    out = f"seg_{k:02d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(render_frame(f).tobytes())
    p.stdin.close(); p.wait()
    return out


def render_video():
    n = int(math.ceil(TOTAL * FPS))
    parts = 8
    step = math.ceil(n / parts)
    jobs = [(k, k * step, min(n, (k + 1) * step)) for k in range(parts)]
    with Pool(4) as p:
        segs = p.map(render_segment, jobs)
    open("segs.txt", "w").write("".join(f"file '{s}'\n" for s in segs))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "segs.txt", "-c", "copy", "video_silent.mp4"])
    for s in segs:
        os.remove(s)
    print("frames", n)


def sheet(times=None):
    if times is None:
        times = [0.0, 0.5] + [x["start"] + min(1.2, x["dur"] * 0.7) for x in BEATS] + [TOTAL - 0.1]
    thumbs = [Image.fromarray(render_frame(int(t * FPS))).resize((270, 480)) for t in times]
    cols = 6
    rows = math.ceil(len(thumbs) / cols)
    sh = Image.new("RGB", (cols * 270, rows * 500), (20, 20, 20))
    d = ImageDraw.Draw(sh)
    for k, (t, im) in enumerate(zip(times, thumbs)):
        x, y = (k % cols) * 270, (k // cols) * 500
        sh.paste(im, (x, y)); d.text((x + 6, y + 482), f"{t:.1f}s", fill=(255, 255, 0))
    sh.save("sheet.jpg", quality=88)


def cover():
    img = frame_from(static_for(1), 1.08, (0, 30)).convert("RGBA")
    c = Ctx(1.08, (0, 30))
    d_vat(Layer(img), 1.3, 0, c)
    d = ImageDraw.Draw(img)
    text(d, W / 2, 330, EPISODE["cover_text"], font(F_BLACK, 200), stroke=16)
    text(d, W / 2, 500, EPISODE["title"][1], font(F_SERIF, 70, "Black"), fill=GOLD, stroke=8)
    img.convert("RGB").save("cover.jpg", quality=92)


def events():
    ev = []
    for i, cues in SFX.items():
        for (kind, a, dur) in cues:
            ev.append(dict(kind=kind, t=round(anchor(i, a), 3), dur=dur))
    music = [dict(kind=k, t0=round(beat_span(a)[0], 3), t1=round(beat_span(b - 1)[1] if b - 1 < len(BEATS) - 1 else TOTAL, 3)) for (k, a, b) in MUSIC]
    json.dump(dict(events=ev, music=music, total=TOTAL, silence=[BEATS[8]["start"] - 0.05, BEATS[9]["start"]]), open("events.json", "w"), indent=1)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "video"
    if mode == "statics":
        build_statics()
    elif mode == "sheet":
        sheet([float(x) for x in sys.argv[2:]] or None)
    elif mode == "video":
        render_video()
    elif mode == "cover":
        cover()
    elif mode == "events":
        events()
