"""Harder/faster/longer marble race with spinning paddles. Usage: python3 sim2.py <course_seed> <jitter_seed> [out.json]"""
import json, math, random, sys
R = 24; G = 2600.0; DT = 1 / 600; FPS = 30; VMAX = 1300
NAMES = ["OCTOPUS", "PENGUIN", "ELEPHANT", "CROW"]

def course(seed):
    rnd = random.Random(seed)
    segs, pegs, spins = [], [], []
    segs += [(8, -400, 8, 99999), (532, -400, 532, 99999)]
    y = 230
    def pegfield(y, rows, dx, r, jit=3):
        for row in range(rows):
            off = 0 if row % 2 == 0 else dx / 2
            x = 70 + off
            while x < 475:
                pegs.append((x + rnd.uniform(-jit, jit), y + row * 64, r)); x += dx
        return y + rows * 64 + 40
    def zigzag(y, n, drop):
        for k in range(n):
            if (k + rnd.randint(0, 1)) % 2 == 0: segs.append((8, y, 415, y + drop + rnd.uniform(-20, 20)))
            else: segs.append((532, y, 125, y + drop + rnd.uniform(-20, 20)))
            y += drop + 60
        return y + 20
    def spinners(y, rows):
        for row in range(rows):
            xs = [150, 390] if row % 2 == 0 else [270]
            for x in xs:
                spins.append((x + rnd.uniform(-15, 15), y, rnd.uniform(70, 95), rnd.choice([-1, 1]) * rnd.uniform(2.2, 3.6), rnd.uniform(0, 6.28)))
            y += 190
        return y + 40
    def bumpers(y, rows):
        for row in range(rows):
            n = 3 if row % 2 == 0 else 2
            for j in range(n):
                pegs.append(((j + 0.5) * 540 / n + rnd.uniform(-25, 25), y + row * 125, rnd.uniform(28, 38)))
        return y + rows * 125 + 30
    def funnel(y, gap):
        segs.extend([(8, y, 270 - gap / 2, y + 140), (532, y, 270 + gap / 2, y + 140)]); return y + 210
    def gates(y):   # narrow staggered openings
        for k in range(3):
            gx = rnd.choice([110, 270, 430])
            segs.append((8, y - 70, gx - 42, y)); segs.append((gx + 42, y, 532, y - 70)); y += 170
        return y + 20
    y = pegfield(y, 6, 84, 10)
    order = [lambda y: zigzag(y, 3, 200), lambda y: spinners(y, 3), lambda y: bumpers(y, 4), lambda y: funnel(y, 120),
             lambda y: pegfield(y, 5, 76, 9), lambda y: spinners(y, 3), lambda y: gates(y), lambda y: zigzag(y, 2, 170),
             lambda y: bumpers(y, 3), lambda y: funnel(y, 125), lambda y: pegfield(y, 5, 80, 10), lambda y: spinners(y, 2)]
    for f in order: y = f(y)
    finish = y + 80
    segs.append((8, finish + 170, 532, finish + 170))
    return dict(segs=segs, pegs=pegs, spins=spins, finish=finish, start_y=110)

def collide_seg(p, x0, y0, x1, y1, e=0.35, sv=None):
    dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy
    if L2 == 0: return
    u = max(0, min(1, ((p["x"] - x0) * dx + (p["y"] - y0) * dy) / L2))
    cx, cy = x0 + u * dx, y0 + u * dy
    ex, ey = p["x"] - cx, p["y"] - cy; d = math.hypot(ex, ey)
    if 0 < d < R:
        nx, ny = ex / d, ey / d; p["x"] += nx * (R - d); p["y"] += ny * (R - d)
        svx, svy = sv(cx, cy) if sv else (0.0, 0.0)
        rx, ry = p["vx"] - svx, p["vy"] - svy
        vn = rx * nx + ry * ny
        if vn < 0:
            tx, ty = -ny, nx; vt = rx * tx + ry * ty
            vn *= -e; vt *= 0.995
            p["vx"] = svx + vn * nx + vt * tx; p["vy"] = svy + vn * ny + vt * ty

def run(c, jseed, tmax=45.0):
    rnd = random.Random(jseed)
    xs = [95, 215, 335, 455]
    b = [dict(x=xs[i] + rnd.uniform(-4, 4), y=c["start_y"], vx=rnd.uniform(-20, 20), vy=0.0, a=0.0, fin=None, st=0.0) for i in range(4)]
    frames = []; t = 0.0; step = 0; per = int(round(1 / (FPS * DT)))
    for_seg = [s for s in c["segs"]]; pegs = c["pegs"]; spins = c["spins"]
    while t < tmax:
        sp_now = []
        for (sx, sy, L, w, th0) in spins:
            th = th0 + w * t; ca, sa = math.cos(th), math.sin(th)
            sp_now.append((sx - L * ca, sy - L * sa, sx + L * ca, sy + L * sa, sx, sy, w))
        for p in b:
            p["vy"] += G * DT; p["x"] += p["vx"] * DT; p["y"] += p["vy"] * DT
            near = lambda yy0, yy1: min(yy0, yy1) - 40 < p["y"] < max(yy0, yy1) + 40
            for (x0, y0, x1, y1) in for_seg:
                if near(y0, y1): collide_seg(p, x0, y0, x1, y1)
            for (x0, y0, x1, y1, sx, sy, w) in sp_now:
                if abs(p["y"] - sy) < 140:
                    collide_seg(p, x0, y0, x1, y1, e=0.5, sv=lambda cx, cy, sx=sx, sy=sy, w=w: (-w * (cy - sy), w * (cx - sx)))
            for (px, py, pr) in pegs:
                if abs(p["y"] - py) > 70: continue
                ex, ey = p["x"] - px, p["y"] - py; d = math.hypot(ex, ey)
                if 0 < d < R + pr:
                    nx, ny = ex / d, ey / d; p["x"] = px + nx * (R + pr); p["y"] = py + ny * (R + pr)
                    vn = p["vx"] * nx + p["vy"] * ny
                    if vn < 0:
                        e = 0.8 if pr > 20 else 0.45
                        p["vx"] -= (1 + e) * vn * nx; p["vy"] -= (1 + e) * vn * ny
            sp = math.hypot(p["vx"], p["vy"])
            if sp > VMAX: p["vx"] *= VMAX / sp; p["vy"] *= VMAX / sp
            if sp < 30 and p["fin"] is None:
                p["st"] += DT
                if p["st"] > 0.25: p["vx"] += (350 if p["x"] < 270 else -350); p["vy"] -= 350; p["st"] = 0
            else: p["st"] = 0
            p["a"] += p["vx"] / R * DT * 57.3
            if p["fin"] is None and p["y"] > c["finish"]: p["fin"] = t
        for i in range(4):
            for j in range(i + 1, 4):
                P, Q = b[i], b[j]; ex, ey = Q["x"] - P["x"], Q["y"] - P["y"]; d = math.hypot(ex, ey)
                if 0 < d < 2 * R:
                    nx, ny = ex / d, ey / d; o = (2 * R - d) / 2
                    P["x"] -= nx * o; P["y"] -= ny * o; Q["x"] += nx * o; Q["y"] += ny * o
                    rv = (Q["vx"] - P["vx"]) * nx + (Q["vy"] - P["vy"]) * ny
                    if rv < 0:
                        P["vx"] += rv * nx * 0.9; P["vy"] += rv * ny * 0.9; Q["vx"] -= rv * nx * 0.9; Q["vy"] -= rv * ny * 0.9
        if step % per == 0: frames.append([[round(p["x"], 1), round(p["y"], 1), round(p["a"], 1)] for p in b])
        step += 1; t += DT
        if all(p["fin"] is not None for p in b) and t > max(p["fin"] for p in b) + 1.0: break
    return frames, [p["fin"] for p in b]

def stats(cs, js):
    c = course(cs); fr, fins = run(c, js)
    if None in fins: return None
    F = c["finish"]; win = min(range(4), key=lambda i: fins[i]); first = fins[win]
    leads = []; cur = None; low = 0
    for k, f in enumerate(fr):
        t = k / FPS
        if t >= first: break
        ys = [min(p[1], F) for p in f]; order = sorted(range(4), key=lambda i: -ys[i])
        if ys[order[0]] > 350 and order[0] != cur: cur = order[0]; leads.append((round(t, 2), order[0]))
        if order[-1] == win and t > first * 0.3: low = t
    L = [l for j, l in enumerate(leads) if (leads[j + 1][0] if j + 1 < len(leads) else first) - l[0] >= 0.8]
    LL = [l for j, l in enumerate(L) if j == 0 or L[j - 1][1] != l[1]]
    st = sorted(fins)
    return dict(cs=cs, js=js, first=round(first, 2), win=win, swaps=len(LL), leads=LL, comeback=round(low, 2), margin=round(st[1] - st[0], 2), fins=[round(x, 2) for x in fins], length=F)

if __name__ == "__main__":
    cs, js = int(sys.argv[1]), int(sys.argv[2])
    s = stats(cs, js); print(s)
    if s and len(sys.argv) > 3:
        c = course(cs); fr, fins = run(c, js)
        json.dump(dict(course=c, frames=fr, fins=fins, leads=s["leads"]), open(sys.argv[3], "w"))
