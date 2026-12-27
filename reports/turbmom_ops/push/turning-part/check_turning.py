"""python check_turning.py DIR CASE : made-up answers with a known turning, for the true windows' own nudges and noise as in my own boxes, put through turning.py as files.
Cases: size, ii, bounded, fresh (truths); flipped (ii with +S and -S exchanged: must say negative); drift (a fake growing as t: the start must be MISSED); shuffled (nudges of other windows: must be refused).
Pass, written before the first run: of the 6 intervals at least 5 hold the truth (truth at the last digit of the widening), and the words named in WANT."""
import json, os, sys
import numpy as np
from turning import *
D, case = sys.argv[1], sys.argv[2]; riv = json.load(open("rivals.json")); wide = json.load(open("widen.json")) if os.path.exists("widen.json") else {n: 0.0 for n in NAMES}; NOISE = json.load(open("noise.json"))
WANT = {"size": ("small", "undecided"), "ii": ("positive",), "bounded": ("positive",), "fresh": ("negative",), "flipped": ("negative",), "drift": ("no word",), "shuffled": ("no word",)}[case]
r = np.random.default_rng(sum(map(ord, case))); d = "%s/%s" % (D, case); os.makedirs(d, exist_ok=True); truth = {}
for s in "AC":
    z = np.load("../memory-sheared/set%s.npz" % s); name, spec = z["name"], z["spec"].astype(float); L, V = known_part(s, name, spec); n = len(name); G = np.zeros((2, n, 11, 4, 7))
    for j, b in enumerate(NAMES):
        c = riv[s][b]["curve"]; g = np.array(c["g"]) / c["g"][0]; z0 = -.0002 * (T / .48)**3; tr = {"size": z0, "ii": c["ii"], "bounded": c["ii bounded"], "fresh": c["fresh"], "flipped": -np.array(c["ii"]), "drift": .03 * T * g, "shuffled": z0}[case]; truth[s, b] = float(np.array(tr) @ W / (g @ W))
        B = V[:, :1, j] * g * (1 + .03 * r.normal(size=(n, 1)) * T / .48); v = V.mean(0)[:, j] / V[:, 0, j].mean(); shape = T**2 * g; shape = shape / (shape @ W) * (g @ W); own = V[:, 0, j].mean() * NOISE[b] * r.normal(size=(n, 1)) * shape; x = V[:, 0, j].mean() * np.array(tr) + g / v * L[:, :, j] + own
        G[0, :, :, 3, j + 1], G[1, :, :, 3, j + 1] = S * x, -S * x; G[:, :, :, 0, j + 1] = B
    if case == "shuffled": G = G[:, r.permutation(n)]
    np.savez(d + "/set%s.npz" % s, name=name, spec=z["spec"], Gp=G[0], Gm=G[1])
R = {s: read(s, *load(d + "/set%s.npz" % s), riv, wide) for s in "AC"}; hit = sum(R[s][b]["ci"][0] <= truth[s, b] <= R[s][b]["ci"][1] for s in "AC" for b in NAMES); ok = all(R[s][b]["word"] in WANT for s in "AC" for b in NAMES) and (hit >= 5 or case in ("drift", "shuffled"))
print("CASE %-9s truth in %d of 6 intervals; words %s; main line %s: %s" % (case, hit, [R[s][b]["word"] for s in "AC" for b in NAMES], main_line(R), "pass" if ok else "FAIL"))
