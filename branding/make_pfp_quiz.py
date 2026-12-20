import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = 2048; C = S / 2
OUT = (14, 10, 24); YEL = (255, 210, 63); WHITE = (255, 255, 255)
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
W = 26

def make(with_text=True):
    yy, xx = np.mgrid[0:S, 0:S]
    d = np.sqrt((xx - C) ** 2 + (yy - C * 0.85) ** 2) / (S * 0.75)
    t = np.clip(d, 0, 1)[..., None] ** 1.1
    bg = np.array([92, 46, 190]) * (1 - t) + np.array([8, 10, 40]) * t
    # nebula blobs
    for (nx, ny, r, col) in [(0.2, 0.25, 0.35, (255, 70, 170)), (0.85, 0.7, 0.4, (40, 200, 255)), (0.75, 0.15, 0.25, (120, 90, 255))]:
        g = np.exp(-(((xx - nx * S) ** 2 + (yy - ny * S) ** 2) / (2 * (r * S * 0.5) ** 2)))[..., None]
        bg = bg * (1 - 0.35 * g) + np.array(col) * 0.35 * g
    img = Image.fromarray(bg.clip(0, 255).astype(np.uint8)).convert("RGBA")
    # stars
    st = Image.new("RGBA", (S, S), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); rnd = random.Random(7)
    for _ in range(420):
        x, y, r = rnd.uniform(0, S), rnd.uniform(0, S), rnd.choice([2, 3, 3, 4, 5, 7])
        sd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, rnd.randint(120, 255)))
    img = Image.alpha_composite(img, st.filter(ImageFilter.GaussianBlur(1)))
    img = Image.alpha_composite(img, st)
    d_ = ImageDraw.Draw(img)
    def sparkle(x, y, r, col=WHITE):
        d_.polygon([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22), (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], fill=col)
    for (x, y, r) in [(420, 520, 60), (1650, 430, 75), (1700, 1150, 45), (330, 1150, 50), (1500, 250, 35)]:
        sparkle(x, y, r, YEL if r > 55 else WHITE)

    py = 790 if with_text else C - 60; PR = 430 if with_text else 520
    ring_rx, ring_ry, tilt = PR * 1.7, PR * 0.3, -10
    ry_c = py + PR * 0.72
    def ring_layer(front):
        L = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
        box = [C - ring_rx, ry_c - ring_ry, C + ring_rx, ry_c + ring_ry]
        ld.ellipse([box[0] - 14, box[1] - 14, box[2] + 14, box[3] + 14], outline=OUT, width=110)
        ld.ellipse(box, outline=(255, 140, 60), width=80)
        ld.ellipse([box[0] + 26, box[1] + 26, box[2] - 26, box[3] - 26], outline=(255, 200, 120), width=22)
        m = Image.new("L", (S, S), 0); md = ImageDraw.Draw(m)
        if front: md.rectangle([0, ry_c, S, S], fill=255)
        else: md.rectangle([0, 0, S, ry_c], fill=255)
        L.putalpha(Image.fromarray(np.minimum(np.array(L.getchannel("A")), np.array(m))))
        return L.rotate(tilt, center=(C, ry_c), resample=Image.BICUBIC)
    img = Image.alpha_composite(img, ring_layer(False))
    # planet with shading
    pl = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    yy2, xx2 = np.mgrid[0:S, 0:S]
    dd = np.sqrt((xx2 - (C - PR * 0.35)) ** 2 + (yy2 - (py - PR * 0.4)) ** 2) / (PR * 1.6)
    tt = np.clip(dd, 0, 1)[..., None]
    col = np.array([255, 120, 200]) * (1 - tt) + np.array([110, 40, 200]) * tt
    inside = ((xx2 - C) ** 2 + (yy2 - py) ** 2) <= PR ** 2
    arr = np.zeros((S, S, 4), np.uint8); arr[..., :3] = col.clip(0, 255); arr[..., 3] = inside * 255
    pl = Image.fromarray(arr)
    pd = ImageDraw.Draw(pl)
    for (bx, by, br) in [(-0.55, 0.15, 0.13), (0.55, 0.05, 0.1)]:
        pd.ellipse([C + bx * PR - br * PR, py + by * PR - br * PR, C + bx * PR + br * PR, py + by * PR + br * PR], fill=(120, 50, 190, 150))
    d_.ellipse([C - PR - W, py - PR - W, C + PR + W, py + PR + W], fill=OUT)
    img = Image.alpha_composite(img, pl)
    d_ = ImageDraw.Draw(img)
    d_.ellipse([C - PR - W / 2, py - PR - W / 2, C + PR + W / 2, py + PR + W / 2], outline=OUT, width=W)
    d_.ellipse([C - PR * 0.62, py - PR * 0.78, C - PR * 0.22, py - PR * 0.5], fill=(255, 255, 255, 110))
    # big question mark
    fq = ImageFont.truetype(FB, int(PR * 1.2))
    d_.text((C + 12, py - PR * 0.1 + 22), "?", font=fq, fill=OUT, anchor="mm", stroke_width=34, stroke_fill=OUT)
    d_.text((C, py - PR * 0.1), "?", font=fq, fill=WHITE, anchor="mm", stroke_width=30, stroke_fill=OUT)
    img = Image.alpha_composite(img, ring_layer(True))
    d_ = ImageDraw.Draw(img)
    if with_text:
        ty = 1565; bw, bh = 620, 195
        d_.rounded_rectangle([C - bw + 18, ty - bh + 22, C + bw + 18, ty + bh + 22], 80, fill=(0, 0, 0, 120))
        d_.rounded_rectangle([C - bw, ty - bh, C + bw, ty + bh], 80, fill=YEL, outline=OUT, width=W + 4)
        f2 = ImageFont.truetype(FB, 150)
        for txt in ("QUIZ", "UNIVERSE"):
            w = d_.textlength(txt, font=f2); assert w < 2 * bw - 100, (txt, w)
        d_.text((C, ty - 82), "QUIZ", font=f2, fill=OUT, anchor="mm")
        d_.text((C, ty + 85), "UNIVERSE", font=f2, fill=OUT, anchor="mm")
    return img.convert("RGB").resize((1024, 1024), Image.LANCZOS)

B = "/home/user/hypothetically-insane-videos/branding/"
make(True).save(B + "quiz-universe-pfp.png")
make(False).save(B + "quiz-universe-pfp-icon.png")
pv = Image.new("RGB", (2 * 1024 + 60 + 140, 1024), (255, 255, 255))
for k, f in enumerate(["quiz-universe-pfp.png", "quiz-universe-pfp-icon.png"]):
    im = Image.open(B + f); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 1023, 1023], fill=255)
    c = Image.new("RGB", im.size, (255, 255, 255)); c.paste(im, (0, 0), m); pv.paste(c, (k * 1054, 0))
    if k == 0: pv.paste(c.resize((120, 120), Image.LANCZOS), (2 * 1054 + 10, 450))
pv.save("/tmp/claude-0/s/981313442398/scratchpad/quiz_pfp_preview.png")
