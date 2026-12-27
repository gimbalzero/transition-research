"""python check_turning.py DIR CASE : made-up answers with a known turning, for the true windows' own nudges and 1.5 times the noise of my own boxes (developed flow scatters more), put through turning.py as files.
Cases. Truths: size, ii, bounded, fresh. flipped: ii with +S and -S exchanged. late0, lateneg: start as the paper says up to lag 3, then back to zero or to minus the fresh-p size. drift: a fake growing as t. shuffled: nudges of other windows. exchanged (C2): core 2 bounded, the whole of Gp and Gm exchanged.
Pass: at least 5 of 6 intervals hold the truth; every word is one of WANT; the start line says 'met' everywhere (M), nowhere (N), or 'MISSED' everywhere (X).
(First version: a missed start gave "no word", so size, fresh and flipped, which break the exact start, could never show their word. The start now marks the word instead; late0 and lateneg were added. Second version: late0 rightly gave a tiny positive, so the word got its "small"; the made-up noise got the shape in age my boxes show. No answer of the box was open.)"""
import json, os, sys
import numpy as np
from turning import *
D, case = sys.argv[1], sys.argv[2]; riv = json.load(open("rivals.json")); wide = json.load(open("widen.json")) if os.path.exists("widen.json") else {n: 0.0 for n in NAMES}; NOISE = json.load(open("noise.json"))
WANT, START = {"size": (("small", "undecided"), "N"), "ii": (("positive",), "M"), "bounded": (("positive",), "M"), "fresh": (("negative",), "N"), "flipped": (("negative",), "X"), "late0": (("small", "undecided", "positive, small"), "M"), "lateneg": (("negative",), "M"), "drift": (("positive",), "X"), "shuffled": (("no word",), ""), "exchanged": (("no word",), "")}[case]
r = np.random.default_rng(sum(map(ord, case))); d = "%s/%s" % (D, case); os.makedirs(d, exist_ok=True); truth = {}
for s in "AC":
    z = np.load("../memory-sheared/set%s.npz" % s); name, spec = z["name"], z["spec"].astype(float); L, V = known_part(s, name, spec); n = len(name); G = np.zeros((2, n, 11, 4, 7))
    for j, b in enumerate(NAMES):
        c = riv[s][b]["curve"]; g = np.array(c["g"]) / c["g"][0]; z0 = -.0002 * (T / .48)**3; tr = {"size": z0, "ii": c["ii"], "bounded": c["ii bounded"], "fresh": c["fresh"], "flipped": -np.array(c["ii"]), "late0": np.where(T < .15, c["ii"], 0) , "lateneg": np.where(T < .15, c["ii"], 1.3 * np.array(c["fresh"])), "drift": .03 * T * g, "shuffled": z0, "exchanged": c["ii bounded"]}[case]; truth[s, b] = float(np.array(tr) @ W / (g @ W))
        B = V[:, :1, j] * g * (1 + .03 * r.normal(size=(n, 1)) * T / .48); v = V.mean(0)[:, j] / V[:, 0, j].mean(); shape = np.array(NOISE[b + " by lag"]); shape = shape / (shape @ W) * (g @ W); own = V[:, 0, j].mean() * 1.5 * NOISE[b] * r.normal(size=(n, 1)) * shape; x = V[:, 0, j].mean() * np.array(tr) + g / v * L[:, :, j] + own
        G[0, :, :, 3, j + 1], G[1, :, :, 3, j + 1] = S * x, -S * x; G[:, :, :, 0, j + 1] = B
    if case == "exchanged": G = G[::-1]
    if case == "shuffled": G = G[:, r.permutation(n)]
    np.savez(d + "/set%s.npz" % s, name=name, spec=z["spec"], Gp=G[0], Gm=G[1])
R = {s: read(s, *load(d + "/set%s.npz" % s), riv, wide) for s in "AC"}; hit = sum(R[s][b]["ci"][0] <= truth[s, b] <= R[s][b]["ci"][1] for s in "AC" for b in NAMES); ok = all(R[s][b]["word"] in WANT for s in "AC" for b in NAMES) and (hit >= 5 or case in ("shuffled", "exchanged"))
sw = [R[s][b]["start_word"][:3] for s in "AC" for b in NAMES]; ok &= {"M": all(x == "met" for x in sw), "N": all(x != "met" for x in sw), "X": all(x == "MIS" for x in sw), "": True}[START]
print("CASE %-9s truth in %d of 6 intervals; words %s; start %s; main line %s: %s" % (case, hit, [R[s][b]["word"] for s in "AC" for b in NAMES], sw, main_line(R), "pass" if ok else "FAIL"))
