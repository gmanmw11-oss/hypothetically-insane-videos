import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = 2048; C = S / 2
OUT = (14, 10, 24); RED = (230, 57, 70); YEL = (255, 210, 63); GRN = (47, 191, 113); WHITE = (255, 255, 255)
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"

def make(with_text=True, friendly=False):
    # background: radial glow + static grain
    yy, xx = np.mgrid[0:S, 0:S]; d = np.sqrt((xx - C) ** 2 + (yy - C * 0.92) ** 2) / (S * 0.7)
    c0, c1 = (np.array([120, 215, 255]), np.array([40, 110, 220])) if friendly else (np.array([58, 30, 110]), np.array([8, 6, 18]))
    t = np.clip(d, 0, 1)[..., None] ** 1.2
    bg = (c0 * (1 - t) + c1 * t)
    bg += np.random.default_rng(3).normal(0, 2 if friendly else 6, (S, S, 1))
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8), "RGB")
    d_ = ImageDraw.Draw(img, "RGBA")
    W = 26
    if friendly:
        rr = random.Random(7)
        for k in range(26):
            a = rr.uniform(0, 2 * math.pi); r = rr.uniform(560, 900); x, y = C + r * math.cos(a), C + r * math.sin(a)
            sz = rr.uniform(14, 34); col = rr.choice([WHITE, YEL, (255, 255, 255)])
            d_.polygon([(x, y - sz * 2), (x + sz * 0.5, y - sz * 0.5), (x + sz * 2, y), (x + sz * 0.5, y + sz * 0.5), (x, y + sz * 2), (x - sz * 0.5, y + sz * 0.5), (x - sz * 2, y), (x - sz * 0.5, y - sz * 0.5)], fill=col + (200,))
    cy = C * (0.93 if with_text else 1.04)
    # signal waves from antenna tip
    tip = (C + 200, cy - 560)
    for k, r in enumerate((70, 125, 180)):
        a = 255 - k * 60
        d_.arc([tip[0] - r, tip[1] - r, tip[0] + r, tip[1] + r], 200, 340, fill=YEL + (a,), width=24)
    # antennas
    for (x2, y2) in ((C - 200, cy - 540), tip):
        d_.line([(C, cy - 330), (x2, y2)], fill=OUT, width=40)
        d_.line([(C, cy - 330), (x2, y2)], fill=(200, 200, 210), width=18)
        d_.ellipse([x2 - 34, y2 - 34, x2 + 34, y2 + 34], fill=RED, outline=OUT, width=14)
    d_.ellipse([C - 70, cy - 380, C + 70, cy - 300], fill=(90, 90, 100), outline=OUT, width=14)
    # TV body
    bx0, by0, bx1, by1 = C - 520, cy - 330, C + 520, cy + 380
    d_.rounded_rectangle([bx0 + 24, by0 + 34, bx1 + 24, by1 + 34], 110, fill=(0, 0, 0, 120))
    d_.rounded_rectangle([bx0, by0, bx1, by1], 110, fill=RED, outline=OUT, width=W + 8)
    d_.rounded_rectangle([bx0 + 40, by0 + 30, bx1 - 40, by0 + 110], 60, fill=(255, 120, 130, 90))
    # legs
    for x in (bx0 + 170, bx1 - 170):
        d_.polygon([(x - 50, by1), (x + 50, by1), (x + (30 if x > C else -30) + 30, by1 + 110), (x + (30 if x > C else -30) - 30, by1 + 110)], fill=(140, 30, 40), outline=OUT)
    # screen
    sx0, sy0, sx1, sy1 = bx0 + 90, by0 + 110, bx1 - 260, by1 - 100
    d_.rounded_rectangle([sx0, sy0, sx1, sy1], 80, fill=(190, 240, 255) if friendly else (10, 12, 22), outline=OUT, width=W)
    ex, ey = (sx0 + sx1) / 2, (sy0 + sy1) / 2 - 10
    if friendly:
        d_.rounded_rectangle([sx0 + 40, sy0 + 34, sx1 - 140, sy0 + 80], 23, fill=(255, 255, 255, 150))
        for side in (-1, 1):
            x = ex + side * 120
            d_.ellipse([x - 62, ey - 92, x + 62, ey + 40], fill=OUT)
            d_.ellipse([x - 30, ey - 76, x + 2, ey - 44], fill=WHITE); d_.ellipse([x + 10, ey - 20, x + 26, ey - 4], fill=WHITE)
            d_.ellipse([x + side * 60 - 52, ey + 50, x + side * 60 + 52, ey + 90], fill=(255, 140, 160, 170))
        d_.chord([ex - 120, ey - 20, ex + 120, ey + 170], 0, 180, fill=(120, 30, 40), outline=OUT, width=16)
        d_.chord([ex - 60, ey + 100, ex + 60, ey + 166], 180, 360, fill=(255, 120, 140))
    else:
        # screen glow + scanlines
        glow = Image.new("RGBA", (S, S), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        for side in (-1, 1):
            gd.ellipse([ex + side * 130 - 120, ey - 90, ex + side * 130 + 120, ey + 90], fill=YEL + (150,))
        glow = glow.filter(ImageFilter.GaussianBlur(45)); img = Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"); d_ = ImageDraw.Draw(img, "RGBA")
        for y in range(int(sy0) + 30, int(sy1) - 20, 24):
            d_.line([(sx0 + 30, y), (sx1 - 30, y)], fill=(255, 255, 255, 18), width=4)
        # eyes
        for side in (-1, 1):
            x = ex + side * 130
            d_.ellipse([x - 88, ey - 52, x + 88, ey + 52], fill=(255, 226, 90), outline=OUT, width=12)
            d_.ellipse([x - 16, ey - 46, x + 16, ey + 46], fill=(30, 5, 5))
            d_.ellipse([x - 52, ey - 32, x - 30, ey - 12], fill=(255, 255, 255, 200))

    # knobs + speaker
    kx = bx1 - 140
    for ky, col in ((by0 + 210, YEL), (by0 + 380, GRN)):
        d_.ellipse([kx - 62, ky - 62, kx + 62, ky + 62], fill=col, outline=OUT, width=W - 6)
        d_.line([(kx, ky), (kx + 32, ky - 38)], fill=OUT, width=18)
    for k in range(4):
        y = by0 + 500 + k * 36; d_.rounded_rectangle([kx - 70, y, kx + 70, y + 14], 7, fill=(140, 30, 40))
    if with_text:
        # banner
        ty = by1 + 190
        d_.rounded_rectangle([C - 690 + 18, ty - 150 + 22, C + 690 + 18, ty + 150 + 22], 70, fill=(0, 0, 0, 120))
        d_.rounded_rectangle([C - 690, ty - 150, C + 690, ty + 150], 70, fill=YEL, outline=OUT, width=W + 4)
        f1 = ImageFont.truetype(FB, 88); f2 = ImageFont.truetype(FB, 150)
        d_.text((C, ty - 78), "THE", font=f1, fill=OUT, anchor="mm")
        d_.text((C, ty + 40), "STORY STATION", font=f2, fill=OUT, anchor="mm")
        # shrink check
        w = d_.textlength("STORY STATION", font=f2); assert w < 1260, w
    return img.convert("RGB").resize((1024, 1024), Image.LANCZOS)

make(True, True).save("/home/user/hypothetically-insane-videos/branding/story-station-pfp-friendly.png")
make(False, True).save("/home/user/hypothetically-insane-videos/branding/story-station-pfp-friendly-icon.png")
im = Image.open("/home/user/hypothetically-insane-videos/branding/story-station-pfp-friendly.png")
m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, 1023, 1023], fill=255)
pv = Image.new("RGB", (1024 + 40 + 120, 1024), (255, 255, 255)); c = Image.new("RGB", im.size, (255, 255, 255)); c.paste(im, (0, 0), m)
pv.paste(c, (0, 0)); pv.paste(c.resize((120, 120), Image.LANCZOS), (1064, 450))
pv.save("/tmp/claude-0/s/981313442398/scratchpad/pfp_preview2.png")
