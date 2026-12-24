"""Is the shear number of every history used in T-ID S k/eps, and not S q2/eps (twice as large)? From the exact energy balance of uniform shear,
d ln k/d(S t) = -2 b12 - eps/(S k), summed from S t 2 on: loss the balance needs over loss used. 1: right; 0.5 or 2: wrong by the factor. No model."""
import csv
import os
import re

import numpy as np
from turbmom_v2_tid_common import DATA, shear_sources, table

SRC = {s["name"]: s for s in shear_sources() if "x" in s}


def ratio(name, k):
    s = SRC[name]
    on = s["t"] >= 2
    t, p, x, k = s["t"][on], -2 * s["b"][on, 2], s["x"][on], np.asarray(k)[on]
    return (np.trapezoid(p, t) - np.log(k[-1] / k[0])) / np.trapezoid(x, t)


if __name__ == "__main__":
    k = {"HOM24": table("agard_ar345_homogeneous/HOM24/velocity.dat", 8)[:, 1]}
    for r in "uwx":
        d = table(f"homogeneous_shear_rogers_moin1987/hom23{r}U.dat", 6)
        k[f"Rogers & Moin {r}"] = d[d[:, 0] <= 16, 1:4].sum(1) / 2
    txt = open(os.path.join(DATA, "agard_ar345_homogeneous/HOM25/moonlee.dat")).read().split("FIELD ID\n")[1:]
    R = np.array([[float(v) for v in re.split(r"\n ?Rij *:?\n", s)[1].split()[:6]] for s in txt if "TOTAL SHEAR" in s])
    k["HOM25"] = R[:, [0, 3, 5]].sum(1) / 2
    rows = csv.DictReader(l for l in open(os.path.join(DATA, "rotating_homogeneous_shear_brethouwer2005/shear.csv")) if l[0] != "#")
    K = {(r["series"], float(r["St"])): float(r["value"]) for r in rows if r["quantity"] == "K" and float(r["R"]) == 0}
    for a in "AB":
        n = f"Brethouwer +0.0 {a}"
        k[n] = [K[a, t] for t in SRC[n]["t"]]
    for n, v in k.items():
        x = SRC[n]["x"][SRC[n]["t"] >= 2]
        print(f"{n:20s} S k/eps from S t 2 on {1/x.max():5.1f} to {1/x.min():5.1f}   needed over used {ratio(n, v):.2f}" + ("   (eps comes from this balance: no independent check)" if n.endswith("A") else ""))
