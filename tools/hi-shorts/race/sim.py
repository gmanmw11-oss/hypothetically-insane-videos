"""Deterministic 2D marble-race sim. Usage: python3 sim.py <course_seed> <jitter_seed> [out.json]
World units = engine logical px (540 wide). Writes course + 30fps trajectories + events."""
import json, math, random, sys
W = 540; R = 24; G = 1500.0; DT = 1 / 480; FPS = 30
NAMES = ["OCTOPUS", "PENGUIN", "ELEPHANT", "CROW"]

def course(seed):
    rnd = random.Random(seed)
    segs, pegs = [], []
    segs += [(8, -400, 8, 99999), (532, -400, 532, 99999)]           # side walls
    y = 260
    # peg field 1
    for row in range(7):
        off = 0 if row % 2 == 0 else 42
        for x in range(80 + off, 470, 84):
            pegs.append((x + rnd.uniform(-3, 3), y + row * 70, 10))
    y += 7 * 70 + 60
    # zig-zag ramps
    for k in range(3):
        if k % 2 == 0: segs.append((8, y, 420, y + 190 + rnd.uniform(-20, 20)))
        else: segs.append((532, y, 120, y + 190 + rnd.uniform(-20, 20)))
        y += 250
    y += 40
    # bumper field (big round bumpers)
    for row in range(4):
        n = 3 if row % 2 == 0 else 2
        for j in range(n):
            x = (j + 0.5) * 540 / n + rnd.uniform(-25, 25)
            pegs.append((x, y + row * 130, rnd.uniform(26, 38)))
    y += 4 * 130 + 30
    # funnel
    segs += [(8, y, 205, y + 140), (532, y, 335, y + 140)]
    y += 220
    # peg field 2 (dense)
    for row in range(5):
        off = 0 if row % 2 == 0 else 38
        for x in range(70 + off, 475, 76):
            pegs.append((x + rnd.uniform(-3, 3), y + row * 62, 9))
    y += 5 * 62 + 60
    # final ramps
    for k in range(2):
        if k % 2 == 0: segs.append((532, y, 120, y + 150))
        else: segs.append((8, y, 420, y + 150))
        y += 210
    finish = y + 40
    segs.append((8, finish + 160, 532, finish + 160))                 # tray floor
    return dict(segs=segs, pegs=pegs, finish=finish, start_y=110)

def run(c, jseed, gate_open=0.0, tmax=40.0):
    rnd = random.Random(jseed)
    xs = [95, 215, 335, 455]
    b = [dict(x=xs[i] + rnd.uniform(-4, 4), y=c["start_y"], vx=rnd.uniform(-15, 15), vy=0.0, a=0.0, fin=None) for i in range(4)]
    frames = []; t = 0.0; step = 0; per = int(round(1 / (FPS * DT)))
    segs = c["segs"]; pegs = c["pegs"]
    while t < tmax:
        for p in b:
            p["vy"] += G * DT
            p["x"] += p["vx"] * DT; p["y"] += p["vy"] * DT
            # gate floor before start
            if t < gate_open and p["y"] > c["start_y"]: p["y"] = c["start_y"]; p["vy"] = 0
            for (x0, y0, x1, y1) in segs:
                dx, dy = x1 - x0, y1 - y0; L2 = dx * dx + dy * dy
                u = max(0, min(1, ((p["x"] - x0) * dx + (p["y"] - y0) * dy) / L2))
                cx, cy = x0 + u * dx, y0 + u * dy
                ex, ey = p["x"] - cx, p["y"] - cy; d = math.hypot(ex, ey)
                if 0 < d < R:
                    nx, ny = ex / d, ey / d; p["x"] += nx * (R - d); p["y"] += ny * (R - d)
                    vn = p["vx"] * nx + p["vy"] * ny
                    if vn < 0:
                        tx, ty = -ny, nx; vt = p["vx"] * tx + p["vy"] * ty
                        vn *= -0.35; vt *= 0.995
                        p["vx"] = vn * nx + vt * tx; p["vy"] = vn * ny + vt * ty
            for (px, py, pr) in pegs:
                ex, ey = p["x"] - px, p["y"] - py; d = math.hypot(ex, ey)
                if 0 < d < R + pr:
                    nx, ny = ex / d, ey / d; p["x"] = px + nx * (R + pr); p["y"] = py + ny * (R + pr)
                    vn = p["vx"] * nx + p["vy"] * ny
                    if vn < 0:
                        e = 0.75 if pr > 20 else 0.45
                        p["vx"] -= (1 + e) * vn * nx; p["vy"] -= (1 + e) * vn * ny
            sp = math.hypot(p["vx"], p["vy"])
            if sp < 25 and t > gate_open + 0.3:
                p["st"] = p.get("st", 0) + DT
                if p["st"] > 0.25: p["vx"] += (320 if p["x"] < 270 else -320); p["vy"] -= 300; p["st"] = 0
            else: p["st"] = 0
            if sp > 900: p["vx"] *= 900 / sp; p["vy"] *= 900 / sp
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

def analyse(frames, fins, finish):
    order_hist = []
    for f in frames:
        ys = [p[1] for p in f]
        order_hist.append(sorted(range(4), key=lambda i: -ys[i]))
    leads = []; cur = None
    for k, o in enumerate(order_hist):
        if o[0] != cur and frames[k][o[0]][1] > 300:
            cur = o[0]; leads.append((round(k / FPS, 2), o[0]))
    return order_hist, leads

if __name__ == "__main__":
    cs, js = int(sys.argv[1]), int(sys.argv[2])
    c = course(cs); fr, fins = run(c, js)
    oh, leads = analyse(fr, fins, c["finish"])
    if None in fins: print("DNF", fins); sys.exit(1)
    win = min(range(4), key=lambda i: fins[i])
    print("finish", [round(f, 2) for f in fins], "winner", NAMES[win], "leads", [(t, NAMES[i]) for t, i in leads])
    if len(sys.argv) > 3:
        json.dump(dict(course=c, frames=fr, fins=fins, leads=leads, order=oh), open(sys.argv[3], "w"))
