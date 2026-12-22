import sim, sys
from multiprocessing import Pool
def score(args):
    cs, js = args
    c = sim.course(cs); fr, fins = sim.run(c, js, tmax=22)
    if None in fins: return None
    F = c["finish"]; win = min(range(4), key=lambda i: fins[i]); first = fins[win]
    leads = []; cur = None; last_at = []
    for k, f in enumerate(fr):
        t = k / 30
        if t >= first: break
        ys = [min(p[1], F) for p in f]
        order = sorted(range(4), key=lambda i: -ys[i])
        if ys[order[0]] > 350 and order[0] != cur: cur = order[0]; leads.append((round(t, 2), order[0]))
        if order[-1] == win and t > first * 0.35: last_at.append(t)
    # de-flicker: keep leads lasting >=0.8s
    L = [l for j, l in enumerate(leads) if (leads[j + 1][0] if j + 1 < len(leads) else first) - l[0] >= 0.8]
    st = sorted(fins); margin = st[1] - st[0]
    return dict(cs=cs, js=js, first=round(first, 2), win=win, nlead=len(L), leads=L, comeback=round(max(last_at), 2) if last_at else 0, margin=round(margin, 2), fins=[round(x, 2) for x in fins])
if __name__ == "__main__":
    jobs = [(c, j) for c in range(1, 31) for j in range(1, 5)]
    with Pool(4) as p: res = [r for r in p.map(score, jobs) if r]
    good = [r for r in res if 10 <= r["first"] <= 16 and r["nlead"] >= 3 and r["comeback"] > 0 and r["margin"] < 0.8]
    good.sort(key=lambda r: (-r["comeback"] / r["first"], r["margin"]))
    print(len(res), "finished,", len(good), "good")
    for r in good[:8]: print(r)
