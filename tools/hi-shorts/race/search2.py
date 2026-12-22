import sim2, sys
from multiprocessing import Pool
def f(a): return sim2.stats(*a)
if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    jobs = [(c, j) for c in range(a, b) for j in range(1, 4)]
    with Pool(4) as p: res = [r for r in p.map(f, jobs) if r]
    print(len(jobs), "runs,", len(res), "finished")
    good = sorted(res, key=lambda r: (-(r["swaps"] >= 4) - (r["margin"] < 0.6) - (r["comeback"] > 0) - (16 <= r["first"] <= 24), r["margin"]))
    for r in good[:8]: print(r)
