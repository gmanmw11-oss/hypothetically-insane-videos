# ---------------- captions ----------------
def disp_tokens(line):
    toks = line["text"].split(); out = []; ti = 0
    for w in line["words"]:
        n = len(w["w"].split()); out.append(" ".join(toks[ti:ti + n])); ti += n
    return out
CAPS = []
for i, sc in enumerate(LINES):
    for line in sc:
        toks = disp_tokens(line)
        words = [(tok, line["start"] + w["s"], line["start"] + w["e"]) for tok, w in zip(toks, line["words"]) if tok]
        chunk = []
        for k, wd in enumerate(words):
            chunk.append(wd)
            txt = " ".join(c[0] for c in chunk); nxt = words[k + 1][0] if k + 1 < len(words) else ""
            if wd[0][-1] in ".?!,:" or len(txt) + len(nxt) + 1 > 16 or k == len(words) - 1:
                CAPS.append(chunk); chunk = []
CAP_T = []
for j, ch in enumerate(CAPS):
    t0 = ch[0][1]; nxt = CAPS[j + 1][0][1] if j + 1 < len(CAPS) else TOTAL
    CAP_T.append((t0 - 0.05, min(nxt - 0.05, ch[-1][2] + 0.6)))

def draw_caption(g, t):
    for j, ch in enumerate(CAPS):
        a, b = CAP_T[j]
        if not (a <= t < b): continue
        size = 36; sc = 0.85 + 0.15 * out_back(prog(t, a, a + 0.15))
        words = [c[0].upper() for c in ch]
        widths = [g.text_w(w, size) for w in words]; sp = g.text_w(" ", size) + size * 0.32
        tot = sum(widths) + sp * (len(words) - 1); x = 270 - tot * sc / 2
        nexts = [c[1] for c in ch[1:]] + [b]
        for (w, ws, we), wd, nx, W2 in zip(ch, widths, nexts, words):
            active = ws - 0.04 <= t < nx - 0.04
            g.text(x + wd * sc / 2, 822, W2, size, fill=YEL if active else WHITE, stroke=OUTL, sw=0.16, scale=sc * (1.08 if active else 1.0))
            x += (wd + sp) * sc

# ---------------- frame ----------------
_bg_cache = {}
def frame_at(t):
    si = max(i for i, b in enumerate(BOUNDS) if b[0] <= t)
    if si not in _bg_cache:
        _bg_cache[si] = bg(Image.new("RGB", (W * K, H * K)), hexc(BG[si][0]), hexc(BG[si][1]))
    img = _bg_cache[si].copy()
    z = 1.0 + 0.05 * prog(t, BOUNDS[si][0], BOUNDS[si][1])
    g = G(img, zoom=z, off=shake(t))
    S[si](g, t)
    hud(G(img), t)
    draw_caption(G(img), t)
    out = img.reduce(2)
    if GLITCH[0] <= t < GLITCH[1]:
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
                           "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for f in range(f0, f1): ff.stdin.write(frame_at(f / FPS).tobytes())
    ff.stdin.close(); ff.wait(); return path

if __name__ == "__main__":
    json.dump(sorted(EVENTS), open("events.json", "w"))
    print(f"total {TOTAL:.2f}s, {len(CAPS)} caption chunks, {len(EVENTS)} sfx events")
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "frames":
        os.makedirs("check", exist_ok=True)
        for tt in map(float, sys.argv[2:]): frame_at(tt).save(f"check/f_{tt:06.2f}.png")
    elif mode == "video":
        n = int(TOTAL * FPS); parts = 12; step = math.ceil(n / parts)
        jobs = [(k * step, min(n, (k + 1) * step), f"part{k:02d}.mp4") for k in range(parts)]
        with Pool(4) as p: outs = p.map(render_range, jobs)
        open("parts.txt", "w").write("".join(f"file '{o}'\n" for o in outs))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "parts.txt", "-c", "copy", "video_silent.mp4"], check=True)
        for o in outs: os.remove(o)
