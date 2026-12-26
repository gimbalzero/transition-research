"""after_step.py TH TH3 : made after the reading was opened; gives no word. Set A, clock 1: the theories' c at age steps 0.048, 0.024, 0.016, the order the error falls with, and chi with the measured c. Clock 1, not the matched clock."""
import json, sys
import numpy as np
from scipy.optimize import brentq
from sanalyse import weights
H, H3 = sys.argv[1:3]; T = [np.load(p) for p in (H + "/A_1_1.0.npz", H + "/A_2_1.0.npz", H3 + "/A_3_1.0.npz")]; R = json.load(open("reading.json"))["A"]
for j, n in ((4, "single 2.5-5"), (5, "single 5-8"), (6, "single 8-12.7")):
    w = weights(T[1]["t"], T[1]["size_base"][j]); v = {q: np.array([t[q + "_odd"][j, :, 1] @ w / (t[q + "_base"][j] @ w) for t in T]) for q in ("1cX", "size")}; f = R[n]["c"]; E = {}
    for q, c in v.items():
        k = (c[0] - c[1]) / (c[1] - c[2]); g = lambda p: (1 - 2.0**-p) / (2.0**-p - 3.0**-p) - k; p = brentq(g, 0.05, 8) if g(0.05) * g(8) < 0 else np.nan
        E[q] = [c[2] + (c[2] - c[1]) * 2 / (3 - 2), c[2] + (c[2] - c[1]) * 4 / (9 - 4)]
        print("%-14s %-4s c %+.5f %+.5f %+.5f  order seen %.2f  at step 0, first / second order %+.5f %+.5f" % (n, q, *c, p, *E[q]))
    print("   chi by step %.2f %.2f %.2f; at step 0, first / second order %.2f %.2f" % (*((f - v["size"]) / (v["1cX"] - v["size"])), *((f - E["size"][i]) / (E["1cX"][i] - E["size"][i]) for i in (0, 1))))
