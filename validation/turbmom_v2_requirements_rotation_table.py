"""Every state of Brethouwer (2005) for which the stresses and the slow and rapid pressure-strain are given, and what can and cannot be told apart:
dependence of the slow term on rotation R = 2 Omega/S, on S k/eps, and on the stress anisotropy b. A reading of data; nothing is solved.
Axes: 1 stream, 2 gradient, 3 span. Pressure-strain in units of S k. S k/eps as in data/rotating_homogeneous_shear_brethouwer2005/energy.csv:
one value where the paper gives eps, else a range.
C = -(slow : b)/(b : b), the part of the slow term along b, per unit of b; angle = axis of -slow minus axis of b, plane of shear.
If the slow term were a function of b alone (times S k or eps), C could depend on the two invariants |b| and det b only, and the angle would be zero."""
import csv
import itertools
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[1] / "data/rotating_homogeneous_shear_brethouwer2005"
T = {(r["quantity"], float(r["R"]), r["series"], int(r["St"])): float(r["value"]) for r in csv.DictReader((D / "shear.csv").open())}
E = {(float(r["R"]), r["series"], int(r["St"])): (float(r["k_over_k0"]), float(r["Sk_over_eps_low"]), float(r["Sk_over_eps_high"]), r["source"])
     for r in csv.DictReader((D / "energy.csv").open())}


def tensor(name, *key):
    """The paper's 3 is the gradient direction, its 2 the span; in the file 22 of b may stand for 33 where that marker is hidden."""
    x, g, s = T[name + "11", *key], T.get((name + "33", *key)), T[name + "13", *key]
    if g is None:
        g = -x - T[name + "22", *key]
    return np.array([[x, s, 0], [s, g, 0], [0, 0, -x - g]])


axis = lambda M: 0.5 * np.degrees(np.arctan2(2 * M[0, 1], M[0, 0] - M[1, 1]))
f = lambda M: " ".join(f"{M[i]:+.3f}" for i in ((0, 0), (0, 1), (1, 1), (2, 2)))
states = []
print("R    run St  k/k0  S k/eps      | b 11 12 22 33             | slow/Sk 11 12 22 33       | rapid/Sk 11 12 22 33      | |b|   det b   | C/Sk  C/eps        | angle")
for R, s, St in sorted(E, key=lambda x: ([0, -.5, -1, -1.5, .5].index(x[0]), x[1], x[2])):
    b, sl, ra = (tensor(n, R, s, St) for n in ("b", "slow", "rapid"))
    k, lo, hi, src = E[R, s, St]
    C, size = -(sl * b).sum() / (b * b).sum(), np.sqrt((b * b).sum())
    turn = (axis(-sl) - axis(b) + 90) % 180 - 90
    sk = f"{lo:4.1f}      " if src == "figure 13" else f"{lo:4.1f}-{hi:<4.1f} "
    ce = f"{C * lo:+.2f}      " if src == "figure 13" else f"{C * lo:+.2f},{C * hi:+.2f}"
    print(f"{R:+.1f} {s}  {St:<2} {k:6.2f}  {sk}{'' if src == 'figure 13' else '*'}{' ' if src == 'figure 13' else ''}  | {f(b)} | {f(sl)} | {f(ra)} | {size:.3f} {np.linalg.det(b):+.4f} | {C:+.3f} {ce} | {turn:+6.1f}")
    states.append(dict(R=R, s=s, St=St, lo=lo, hi=hi, b=b, size=size, det=np.linalg.det(b), C=C, turn=turn, mag=np.sqrt((sl * sl).sum()), src=src))
print("* no dissipation published for this run: range from the energy balance. The text says never below 13 (R 0, -1/2, -1, to St 8) and never below 8.9 (R -3/2, 1/2).")

print("\n1. Fixed R, changing S k/eps (runs with published dissipation only)")
for R in (0.0, -1.0):
    v = [x for x in states if x["R"] == R and x["src"] == "figure 13" and x["St"] >= 4]
    print(f"  R {R:+.1f}: " + "; ".join(f"St {x['St']} S k/eps {x['lo']:.1f} C/Sk {x['C']:+.3f} |b| {x['size']:.2f}" for x in v))

print("\n2. Pairs with nearly the same b (both invariants, St 4 or more, different R): |b| within 0.03, cube root of det b within 0.03")
n = 0
for a, c in itertools.combinations([x for x in states if x["St"] >= 4], 2):
    if a["R"] != c["R"] and abs(a["size"] - c["size"]) < 0.03 and abs(np.cbrt(a["det"]) - np.cbrt(c["det"])) < 0.03:
        n += 1
        print(f"  R {a['R']:+.1f} {a['s']} St {a['St']:<2} and R {c['R']:+.1f} {c['s']} St {c['St']:<2}: |b| {a['size']:.3f} {c['size']:.3f}, det b {a['det']:+.4f} {c['det']:+.4f} | C/Sk {a['C']:+.3f} {c['C']:+.3f}"
              f" | |slow|/Sk {a['mag']:.3f} {c['mag']:.3f} | angle {a['turn']:+.0f} {c['turn']:+.0f} | S k/eps {a['lo']:.0f}-{a['hi']:.0f} and {c['lo']:.0f}-{c['hi']:.0f}")
print(f"  {n} pairs")

print("\n3. Same total shear, runs with published dissipation: R 0 against R -1")
for St in (4, 6, 8, 10, 12):
    a, c = (next(x for x in states if x["R"] == R and x["s"] == "B" and x["St"] == St) for R in (0.0, -1.0))
    print(f"  St {St:<2}: S k/eps {a['lo']:.1f} and {c['lo']:.1f}; |b| {a['size']:.2f} and {c['size']:.2f}; |slow|/eps {a['mag'] * a['lo']:.2f} and {c['mag'] * c['lo']:.2f}; C/eps {a['C'] * a['lo']:+.2f} and {c['C'] * c['lo']:+.2f}")

print("\n4. The two series of the same case: how far they differ (|slow|/Sk, C/Sk)")
for R in (0.0, -0.5, -1.0, -1.5, 0.5):
    p = [(a, c) for a in states for c in states if a["R"] == c["R"] == R and a["s"] == "A" and c["s"] == "B" and a["St"] == c["St"] >= 4]
    print(f"  R {R:+.1f}: " + "; ".join(f"St {a['St']} {a['mag']:.3f} {c['mag']:.3f}, {a['C']:+.3f} {c['C']:+.3f}" for a, c in p))
