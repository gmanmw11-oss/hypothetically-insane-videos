import json, re
L = json.load(open("audio/lines.json"))
s = open("script.py").read(); ns = {}; exec(s, ns)
EV = ns["EV"]; durs = [l["dur"] for l in L[1]]
P = []
for k in range(len(EV)):
    if k + 1 < len(EV): P.append(round(max(0.05, EV[k + 1] - EV[k] - durs[k]), 2))
    else: P.append(1.0)
late = [round(EV[k] + durs[k] - EV[k + 1], 2) for k in range(len(EV) - 1) if EV[k] + durs[k] > EV[k + 1]]
s = re.sub(r"PAUSES = \[.*?\]", "PAUSES = " + json.dumps(P), s)
open("script.py", "w").write(s); print("pauses", P, "overlaps", late)
