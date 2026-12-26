"""Does the grid reach far enough, and is the box long enough?  From the spectra of tools/chdns_stats.py, two tables the plan asks for
(reports/turbmom_ops/push/truth-library/plan.md, section 4).

    python tools/chdns_reach.py A=runs/chdns/out/A [B=...]

fall   for each stress and height: the strongest wave over the last wave, along x (summed over z) and along z (summed over x); the plan asks for 100
half   the two-point average at half the box over its value at no distance, in %, along x and z; far from zero means that the box holds a motion back
The mean over the plane (wave 0, 0) is not in the spectra, so a value a little below zero is normal in a small box."""
import sys

import numpy as np

names = ("uu", "vv", "ww")
rows = []
for word in sys.argv[1:]:
    run, stem = word.split("=", 1)
    d = np.load(stem + "_spectra.npz")
    yp = d["y"] * float(d["Re_tau"])
    pick = [int(np.abs(yp - h).argmin()) for h in (5, 15, 30, 60, 100, 150)]
    worst = np.inf
    print(f"{run}: heights y+ " + " ".join(f"{yp[i]:.0f}" for i in pick))
    for q in names:
        for axis, along in ((1, "x"), (0, "z")):
            fall, half = [], []
            for i in pick:
                e = d[q][i].sum(axis=0 if along == "x" else 1)          # [kz, kx] -> along kx or kz
                fall.append(e.max() / e[-1])
                half.append(100 * (e * (-1.0) ** np.arange(e.size)).sum() / e.sum())
            worst = min(worst, min(fall))
            print(f"  {q} along {along}  fall " + " ".join(f"{f:9.2g}" for f in fall) + "   half box % " + " ".join(f"{h:+6.1f}" for h in half))
    print(f"  smallest fall {worst:.3g} (100): {'PASS' if worst >= 100 else 'FAIL'}")
