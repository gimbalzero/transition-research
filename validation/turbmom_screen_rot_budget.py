"""Screen S-ROT, a control of check 3 (added after its first run, data only): do the signs used for the stress budget
close on the data itself?  Run:  python validation/turbmom_screen_rot_budget.py
d(2 b13)/dSt = (P13 + F13)/(S k) + rapid13 + slow13 - (2 b13) dln k/dSt, with eps13 neglected,
(P13 + F13)/(S k) = -2/3 - 2 b33 + 2 R (b11 - b33), dln k/dSt = -2 b13 - eps/(S k). Central differences (St spacing 2).
"""
import csv
import os

import numpy as np

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "rotating_homogeneous_shear_brethouwer2005")

if __name__ == "__main__":
    v, sk = {}, {}
    for r in csv.DictReader(open(os.path.join(D, "shear.csv"))):
        v.setdefault((float(r["R"]), r["series"], int(float(r["St"]))), {})[r["quantity"]] = float(r["value"])
    for x in v.values():
        x.setdefault("b33", -x["b11"] - x.get("b22", np.nan))
    for r in csv.DictReader(open(os.path.join(D, "energy.csv"))):
        sk[(float(r["R"]), r["series"], int(float(r["St"])))] = 0.5 * (float(r["Sk_over_eps_low"])
                                                                     + float(r["Sk_over_eps_high"]))
    print("residual of the 13 budget (left side minus right), mean of |residual| over interior St >= 4")
    print("  %5s %2s %10s %14s %18s %18s" % ("R", "n", "|residual|", "signed mean", "F13 sign flipped",
                                             "rapid13 sign flip"))
    for R in sorted({k[0] for k in v}):
        out = []
        for k in sorted(k for k in v if k[0] == R and k[2] >= 4):
            lo, hi = (R, k[1], k[2] - 2), (R, k[1], k[2] + 2)
            if lo not in v or hi not in v or k not in sk:
                continue
            x = v[k]
            lhs = 2 * (v[hi]["b13"] - v[lo]["b13"]) / 4
            pf = -2.0 / 3 - 2 * x["b33"]
            rot = 2 * R * (x["b11"] - x["b33"])
            dlnk = -2 * x["b13"] - 1 / sk[k]
            base = x["rapid13"] + x["slow13"] - 2 * x["b13"] * dlnk
            out.append((lhs - (pf + rot + base), lhs - (pf - rot + base), lhs - (pf + rot + base - 2 * x["rapid13"])))
        a = np.array(out)
        print("  %5.1f %2d %10.3f %+14.3f %18.3f %18.3f" % (R, len(a), np.abs(a[:, 0]).mean(), a[:, 0].mean(),
                                                          np.abs(a[:, 1]).mean(), np.abs(a[:, 2]).mean()))
