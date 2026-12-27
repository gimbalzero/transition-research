"""python rates.py CASE NREP : how often each main word comes out, and how often a single interval misses the truth, over NREP noise draws of check_turning's case (windows, groups, widening and 1.5 times my boxes' noise as there; 600 resamples)."""
import json, sys
from collections import Counter
import numpy as np
import turning
from turning import *
turning.NB = 600; case, nrep = sys.argv[1], int(sys.argv[2]); riv, wide, NO = (json.load(open(f + ".json")) for f in ("rivals", "widen", "noise")); r = np.random.default_rng(sum(map(ord, case)) + 7); M, W1, miss = Counter(), Counter(), 0; Z = {s: np.load("../memory-sheared/set%s.npz" % s) for s in "AC"}; Z = {s: (z["name"], z["spec"].astype(float)) for s, z in Z.items()}
for q in range(nrep):
    R = {}
    for s, (name, spec) in Z.items():
        L, V = known_part(s, name, spec); n = len(name); odd, base, tr = np.zeros((n, 11, 3)), np.zeros((n, 11, 3)), {}
        for j, b in enumerate(NAMES):
            c = riv[s][b]["curve"]; g = np.array(c["g"]) / c["g"][0]; x = {"size": -.0002 * (T / .48)**3, "late0": np.where(T < .15, c["ii"], 0), "ii": c["ii"], "bounded": c["ii bounded"]}[case]; x = np.array(x); tr[b] = x @ W / (g @ W); v = V.mean(0)[:, j] / V[:, 0, j].mean(); h = np.array(NO[b + " by lag"]); h = h / (h @ W) * (g @ W)
            base[:, :, j] = V[:, :1, j] * g * (1 + .03 * r.normal(size=(n, 1)) * T / .48); odd[:, :, j] = V[:, 0, j].mean() * (x + 1.5 * NO[b] * r.normal(size=(n, 1)) * h) + g / v * L[:, :, j]
        R[s] = read(s, name, odd, base, spec, riv, wide, say=lambda *a: None); miss += sum(not R[s][b]["ci"][0] <= tr[b] <= R[s][b]["ci"][1] for b in NAMES); W1.update(R[s][b]["word"] for b in NAMES)
    M[main_line(R).split(" |")[0]] += 1
print("%-8s %d draws: main word %s; single words %s; intervals missing the truth %.1f%%" % (case, nrep, dict(M), dict(W1), 100 * miss / nrep / 6))
