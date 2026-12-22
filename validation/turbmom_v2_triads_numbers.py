"""Numbers quoted in reports/turbmom_ops/ideas/v2_triads.md. Arithmetic on stated inputs, committed logs and published data already read.
No closure is evaluated and no equation is solved. R = 2 Omega/S; axes 1 stream, 2 gradient, 3 span."""
import csv
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]

print("1. Linear operator on one eddy, stream-invariant modes (k1 = 0): squared growth rate over S^2 against -R(1+R) (k3/k)^2")
worst = 0.0
for R in (0.0, -0.5, -1.0, -1.5, 0.5):
    for th in np.linspace(0.1, 1.5, 7):
        k = np.array([0.0, np.cos(th), np.sin(th)])
        G = np.zeros((3, 3))
        G[0, 1] = 1.0                                                   # dU1/dx2 = S = 1
        Om = np.array([0.0, 0.0, -R / 2])                               # sign: R = -1 gives zero absolute vorticity (-S + 2 Om3 = 0 for R = -1)
        C = 2 * np.array([[0, -Om[2], Om[1]], [Om[2], 0, -Om[0]], [-Om[1], Om[0], 0]])
        A = -(G + C) + np.outer(k, k) @ (2 * G + C)                     # projected; |k| = 1
        ev = np.linalg.eigvals(A)
        s2 = max((ev**2).real, key=abs)
        worst = max(worst, abs(s2 + R * (1 + R) * k[2]**2))
print(f"   largest difference {worst:.1e}")
for R in (0.0, -0.5, -1.0, -1.5, 0.5):
    x = -R * (1 + R)
    print(f"   R {R:+.1f}: " + ("neither grows nor turns" if x == 0 else f"grows at up to {np.sqrt(x):.2f} S" if x > 0 else f"turns at up to {np.sqrt(-x):.2f} S"))

print("\n2. How long a triad remembers, at the start of Brethouwer's runs: E ~ k^2 exp(-2kl), S l^2/nu = 108 (S k/eps = 18), Re_lambda = 32")
Sstar, Re = 108.0, 32.0
nu = 1 / Sstar                                                          # l = S = 1
u = Re * nu / np.sqrt(10 / 6)                                           # Taylor scale^2 = 10 nu K/eps = (10/6) l^2
K = 1.5 * u**2
x = np.linspace(0, 40, 400001)
E = x**2 * np.exp(-2 * x)
E *= K / np.trapezoid(E, x)
Z = np.r_[0, np.cumsum(0.5 * (x[1:]**2 * E[1:] + x[:-1]**2 * E[:-1]) * np.diff(x))]
eps = 2 * nu * Z[-1]
print(f"   check S k/eps = {K / eps:.2f}")
for lam in (0.36, 0.4918):
    for kk in (1.0, 2.0):
        i = int(np.argmin(abs(x - kk)))
        mu = 3 * (nu * kk**2 + lam * np.sqrt(Z[i]))
        print(f"   constant {lam:.4f}, three eddies at k l = {kk:.0f}: damping of the triad {mu:.2f} S (viscous part {3 * nu * kk**2:.2f}); memory {1 / mu:.1f}/S;"
              f" build-up 1 - exp(-mu t) at St 2, 4, 6: " + ", ".join(f"{1 - np.exp(-mu * t):.2f}" for t in (2, 4, 6)))

print("\n3. Growth rate d(ln k)/d(St) in plain shear")
for name in ("N32", "N48_kp6"):
    rows = {r["St"]: r for r in json.loads((ROOT / f"reports/turbmom_ops/first_principles/fp29_run_{name}.json").read_text())["rows"]}
    g = np.log(rows[14.0]["q2"] / rows[10.0]["q2"]) / 4
    b = np.mean([rows[t]["b12"] for t in (10.0, 12.0, 14.0)])
    print(f"   fp29, all directions kept, {name:<8}: {g:.3f} over St 10 to 14; b12 {b:+.3f}")
print("   published, directions cut to second order (Briard et al. 2016): 0.33; b12 -0.215. To fourth order (2018): 0.28; -0.18. Data average quoted there: 0.114 +- 0.037; -0.139 +- 0.027")

print("\n4. The slow term of Brethouwer (2005) against the eddies' own turnover rate. Means of the two runs; sizes are tensor norms")
D = ROOT / "data/rotating_homogeneous_shear_brethouwer2005"
T = {(r["quantity"], float(r["R"]), r["series"], int(r["St"])): float(r["value"]) for r in csv.DictReader((D / "shear.csv").open())}


def tens(n, R, s, St):
    a, c = T[n + "11", R, s, St], T[n + "13", R, s, St]
    g = T.get((n + "33", R, s, St))
    g = -a - T[n + "22", R, s, St] if g is None else g
    return np.array([[a, c, 0], [c, g, 0], [0, 0, -a - g]])


norm = lambda M: np.sqrt((M * M).sum())
for St in (4, 6):
    ref = None
    print(f"   St {St}:   R    k/k0 | slow/(S k) 11 12 22 33, half the run difference | size/(S k): value, over R 0 | per |b|, over R 0 | per |b| and k^(1/2), over R 0 | per |b| and k, over R 0")
    for R in (0.0, -0.5, -1.0, -1.5, 0.5):
        s = [tens("slow", R, q, St) for q in "AB"]
        m, half = sum(s) / 2, abs(s[0] - s[1]).max() / 2
        b, k = sum(tens("b", R, q, St) for q in "AB") / 2, np.mean([T["K", R, q, St] for q in "AB"])
        v = np.array([norm(m), norm(m) / norm(b), norm(m) / norm(b) / np.sqrt(k), norm(m) / norm(b) / k])
        ref = v if ref is None else ref
        print(f"          {R:+.1f} {k:6.2f} | " + " ".join(f"{m[i]:+.3f}" for i in ((0, 0), (0, 1), (1, 1), (2, 2))) + f"  {half:.3f} | {v[0]:.3f} " + " | ".join(f"{a:.2f}" for a in v / ref))

print("\n5. One leg's rotation inside the memory: int_0^t exp(-mu s) cos(w s) ds over its value at w = 0; rough size only, one eddy, one frequency")
for R, w in ((-1.5, np.sqrt(0.75)), (0.5, np.sqrt(0.75))):
    for mu in (0.3, 0.6):
        s = np.linspace(0, 6, 60001)
        print(f"   R {R:+.1f}, mu {mu} S, St 6: {np.trapezoid(np.exp(-mu * s) * np.cos(w * s), s) / np.trapezoid(np.exp(-mu * s), s):+.2f}")
