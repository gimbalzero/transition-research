"""after_direction.py : every way in both first-order readings at the matched clock, beside the fluid (from reading.json and theory/). Made after the audit; gives no word."""
import json
import numpy as np
from sanalyse import Clock, CLOCKS, weights
R = json.load(open("reading.json")); W = ("size", "fresh", "label", "1cX")
for s in "AC":
    T = [np.load("theory/%s_2_%.1f.npz" % (s, c)) for c in CLOCKS]
    for j, n in ((4, "single 2.5-5"), (5, "single 5-8"), (6, "single 8-12.7")):
        r = R[s][n]; C = Clock(T, j, weights(T[1]["t"], T[1]["size_base"][j])); x = np.log(r["clock"])
        for v, nm, f in ((1, "xy part", (r["c"], *r["c_ci"])), (0, "direction", r["direction"][:3])): print("%s %-14s %-9s fluid %+.4f [%+.4f, %+.4f]" % (s, n, nm, *f), *("%s %+.4f" % (q, C.c(q, v, x)) for q in W))
