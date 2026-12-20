import numpy as np, json
d = np.load("audio/stems.npz"); SR = 6000
L = json.load(open("audio/lines.json")); t = float(__import__("os").environ.get("HI_LEAD","0.3")); st = []
for sc in L:
    st.append(t)
    for l in sc: t += l["dur"] + l["pause"]
st.append(t)
v, m, s = d["v"], d["m"], d["s"]
mask = np.convolve(np.abs(v), np.ones(600) / 600, mode="same") > 0.02
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
for i in range(len(st) - 1):
    a, b = int(st[i] * SR), int(st[i + 1] * SR); mk = mask[a:b]
    print(i, "voice %.1f  music %.1f  sfx %.1f" % (db(v[a:b][mk]), db(m[a:b][mk]), db(s[a:b][mk])), " | gaps: music %.1f sfx %.1f" % (db(m[a:b][~mk]) if (~mk).any() else -99, db(s[a:b][~mk]) if (~mk).any() else -99))
