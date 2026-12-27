"""after.py PROD TH TH72 : looks made AFTER the frozen reading was opened. They give no word. (1) did leaving out waves above 24 test anything; (2) chi against the coarser age step; (3) the direction reading's shortfall and what an equal loss in the tensor reading would do."""
import glob, json, sys
import numpy as np
P, H, H2 = sys.argv[1:4]; a, b, f = (np.load(x) for x in (H + "/A_1_1.0.npz", H2 + "/A_1_1.0.npz", H + "/A_2_1.0.npz"))
from sheory import Sheory
g = [x for x in glob.glob(P + "/A/w_*.npz") if ".tmp." not in x]; sp = np.mean([np.load(x)["spec"] for x in g], 0); k2 = np.arange(len(sp))
print("(1) theory K2 for N 96, 72: %d %d; spectrum stored to k %.1f; unsheared energy share above k = 24: %.1e, enstrophy share %.1e" % (Sheory(96, .0169).K2, Sheory(72, .0169).K2, np.sqrt(k2[-1]), sp[k2 > 576].sum() / sp.sum(), (k2 * sp)[k2 > 576].sum() / (k2 * sp).sum()))
for q in ("1cX", "size"):
    print("   ", q, "largest change at any lag: tensor %.2e of %.2e, unsheared curve %.2e" % (np.abs(a[q + "_odd"][4:7, :, 1] - b[q + "_odd"][4:7, :, 1]).max(), np.abs(a[q + "_odd"][4:7, :, 1]).max(), np.abs(a[q + "_base"][4:7] - b[q + "_base"][4:7]).max()))
from sanalyse import Clock, CLOCKS, weights
R = json.load(open("reading.json"))
for s in "AC":
    T = [[np.load("%s/%s_%d_%.1f.npz" % (H, s, u, c)) for c in CLOCKS] for u in (1, 2)]
    for j, n in ((4, "single 2.5-5"), (5, "single 5-8"), (6, "single 8-12.7")):
        r = R[s][n]; x = np.log(r["clock"]); w = weights(T[1][0]["t"], T[1][1]["size_base"][j]); C = [Clock(t, j, w) for t in T]; v = [[float(k.c(q, 1, x)) for q in ("1cX", "size")] for k in C]; chi = [(r["c"] - y) / (z - y) for z, y in v]
        d = r["direction"]; loss = [d[0] / d[3], d[0] / d[4]]
        print("%s %-14s (2) chi with coarse, fine step %.2f %.2f; steps halved again, if the error falls by 2 or 4: %.2f %.2f  (3) direction, fluid over 1c %.2f, over round %.2f; chi if the tensor lost as much: %.2f %.2f" % (s, n, *chi, 2 * chi[1] - chi[0], (4 * chi[1] - chi[0]) / 3, *loss, *((r["c"] / l - v[1][1]) / (v[1][0] - v[1][1]) for l in loss)))
