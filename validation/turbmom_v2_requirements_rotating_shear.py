"""R6 and R7 of reports/turbmom_ops/ideas/v2_requirements.md against a second simulation, with spanwise rotation: Brethouwer (2005),
data/rotating_homogeneous_shear_brethouwer2005. Same measures for HOM25. A reading of data; nothing is solved.
Axes here: 1 stream, 2 gradient, 3 span. R = 2 Omega/S. Slow terms in units of S k. The dissipation tensor is not given, so the
rates are those of the slow term alone: -slow_ij/(2 b_ij S k)."""
import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def angle(b, s):
    a = [0.5 * np.degrees(np.arctan2(2 * x[1], x[0] - x[2])) for x in (b, [-v for v in s])]
    return (a[1] - a[0] + 90) % 180 - 90


def show(name, St, b, s):
    """b and s hold the 11, 12, 22 components."""
    r = [-v / (2 * w) for v, w in zip(s, b)]
    size = np.sqrt(s[0]**2 + s[2]**2 + (s[0] + s[2])**2 + 2 * s[1]**2)
    amount = np.sqrt(b[0]**2 + b[2]**2 + (b[0] + b[2])**2 + 2 * b[1]**2)
    ratio = r[1] / (0.5 * (r[0] + r[2])) if min(abs(b[0]), abs(b[2])) > 0.05 else np.nan
    print(f"{name:<11} St {St:<2}  b11 {b[0]:+.3f} b12 {b[1]:+.3f} b22 {b[2]:+.3f} | slow/Sk {s[0]:+.3f} {s[1]:+.3f} {s[2]:+.3f} | rate of 11, 12, 22 "
          + " ".join(f"{x:+.3f}" for x in r) + f" | 12 over mean of 11, 22: {ratio:+.1f} | angle {angle(b, s):+.1f} | |slow|/|b| {size / amount:.3f}")
    return ratio, angle(b, s), size / amount


T = {(r["quantity"], float(r["R"]), int(r["St"])): float(r["value"]) for r in
     csv.DictReader((ROOT / "data/rotating_homogeneous_shear_brethouwer2005/shear.csv").open()) if r["series"] == "B"}
out = {}
for R in (0.0, -0.5, -1.0, -1.5, 0.5):
    for St in (4, 6, 8, 10, 12, 14):
        k = [(q, R, St) for q in ("b11", "b13", "b33", "slow11", "slow13", "slow33")]
        if all(x in T for x in k):
            v = [T[x] for x in k]
            out[R, St] = show(f"R {R:+.1f}", St, v[:3], v[3:])
blocks = (ROOT / "data/agard_ar345_homogeneous/HOM25/moonlee.dat").read_text().split("FIELD ID")[2:]
get = lambda B, n, cnt=6: np.array([float(x) for x in B[B.index("\n " + n + "\n") + len(n) + 3:].split()[:cnt]])
for B in blocks:
    St = int(round(get(B, "TOTAL SHEAR", 1)[0]))
    if St < 4:
        continue
    Rij, s = get(B, "Rij"), get(B, "SPSij")
    k = (Rij[0] + Rij[3] + Rij[5]) / 2
    out["HOM25", St] = show("HOM25", St, [Rij[0] / 2 / k - 1 / 3, Rij[1] / 2 / k, Rij[3] / 2 / k - 1 / 3], [s[i] / (10 * k) for i in (0, 1, 3)])
late = [out[0.0, St] for St in (8, 10, 12)]
print(f"plain shear, Brethouwer, St 8 to 12: ratio {min(x[0] for x in late):.1f} to {max(x[0] for x in late):.1f}, angle {max(x[1] for x in late):.1f} to {min(x[1] for x in late):.1f}")
print(f"size of the slow term per unit anisotropy at St 6, over its value at R 0: "
      + ", ".join(f"R {R:+.1f} {out[R, 6][2] / out[0.0, 6][2]:.2f}" for R in (-0.5, -1.0, -1.5, 0.5)))
