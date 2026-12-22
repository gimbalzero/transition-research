"""Slow pressure-strain in a plane channel at Re_tau about 180 against the criteria fixed beforehand in
reports/turbmom_ops/ideas/v2_requirements_papers.md, Part 3. A reading of data; no model is solved.
Pressure-strain parts: Gerolymos et al. 2013, figure 12 (data/channel_slow_rapid_gerolymos2013). Stresses, dissipation tensor and mean shear:
Hoyas & Jimenez 2008, Re_tau 186 (data/channel_dns). Wall units. Axes: 1 stream, 2 wall-normal, 3 span.
Same definitions as turbmom_v2_requirements_hom25.py:
    d b_ij/dt (slow + dissipation) = (e/k) (slow_ij/2e - d_ij + b_ij) = -lambda_ij (e/k) b_ij
"""
from pathlib import Path

import numpy as np

D = Path(__file__).resolve().parents[1] / "data"
C = np.genfromtxt(D / "channel_slow_rapid_gerolymos2013/pressure_strain.csv", delimiter=",", names=True)
load = lambda f: np.loadtxt(D / "channel_dns" / f"hoyas_jimenez_Re180.{f}", comments="%")
P, bal = load("prof"), {q: load("bal." + f) for q, f in {"11": "uu", "12": "uv", "22": "vv", "33": "ww"}.items()}
yp, h = P[:, 1], P[-1, 1] / P[-1, 0]
PAIRS = {"11": (0, 0), "12": (0, 1), "22": (1, 1), "33": (2, 2)}

G = {q: C["total_" + q] - sum(C[f"{n}_{q}"] for n in ("rapid", "rapid_wall", "slow", "slow_wall", "stokes")) for q in PAIRS}   # what the parts miss


def tensor(v):
    M = np.zeros((3, 3))
    for q, (i, j) in PAIRS.items():
        M[i, j] = M[j, i] = v[q]
    return M


axis = lambda M: 0.5 * np.degrees(np.arctan2(2 * M[0, 1], M[0, 0] - M[1, 1]))
sgn = -1.0                                                     # uv is negative in the half channel where dU/dy > 0
stress = {"11": P[:, 3]**2, "22": P[:, 4]**2, "33": P[:, 5]**2, "12": sgn * abs(P[:, 10])}


def station(y, parts, scale=1.0, shift=1.0):
    """One height y+; `shift` = y+ at which the Reynolds 179 curves are read, over y+; `scale` multiplies the pressure-strain."""
    at = lambda a: np.interp(y, yp, a)
    R = tensor({q: at(a) for q, a in stress.items()})
    E = tensor({q: -at(bal[q][:, 2]) for q in PAIRS})
    s = tensor({q: sum(np.interp(y * shift, C["yplus"], G[q] if n == "gap" else C[f"{n}_{q}"]) for n in parts) for q in PAIRS}) * scale
    k, e, S, I = np.trace(R) / 2, np.trace(E) / 2, at(P[:, 6]), np.eye(3)
    b, d, q = R / (2 * k) - I / 3, E / (2 * e) - I / 3, s / e
    lam = -(q / 2 - d + b) / np.where(abs(b) > 1e-9, b, np.nan)
    L = q - 2 * d
    return S * k / e, -R[0, 1] * S / e, b, d, q, lam, axis(-q) - axis(b), axis(-L) - axis(b), lam[0, 1] / lam[0, 0], lam[0, 1] / lam[1, 1], E


chosen = [y for y in yp if (lambda s: 3 <= s[0] <= 6 and 0.8 <= s[1] <= 1.2)(station(y, ["slow"]))]
print(f"stations with S k/e 3 to 6 and production within 20% of dissipation: {len(chosen)}, y+ {chosen[0]:.0f} to {chosen[-1]:.0f} (y/h {chosen[0] / h:.2f} to {chosen[-1] / h:.2f})")
f = lambda M: " ".join(f"{M[i]:+.3f}" for i in PAIRS.values())
print("y+   Sk/e  P/e | b: 11 12 22 33 | dissipation anisotropy | slow/e | lambda 11 12 22 33 | angle (a) slow, (b) lumped | lambda_12 over 11, 22")
for y in chosen:
    s = station(y, ["slow"])
    print(f"{y:4.0f} {s[0]:5.2f} {s[1]:5.2f} | {f(s[2])} | {f(s[3])} | {f(s[4])} | {f(s[5])} | {s[6]:+6.1f} {s[7]:+6.1f} | {s[8]:5.2f} {s[9]:5.2f}")


def medians(ys, *a, **kw):
    v = np.array([station(y, *a, **kw)[6:10] for y in ys])
    return np.median(v, 0), v.min(0), v.max(0)


print("\nMedians over the stations (lowest, highest)")
CASES = {"slow": (["slow"], {}), "slow + slow wall echo": (["slow", "slow_wall"], {}), "slow, pressure-strain x 1.09": (["slow"], {"scale": 1.09}),
         "slow + echo, x 1.09": (["slow", "slow_wall"], {"scale": 1.09}), "slow + all that the parts miss": (["slow", "gap"], {}), "slow, matched at y/h": (["slow"], {"shift": 179 / 186}), "slow, y+ shifted up 4%": (["slow"], {"shift": 186 / 179})}
for name, (parts, kw) in CASES.items():
    m, lo, hi = medians(chosen, parts, **kw)
    print(f"  {name:<30} " + "  ".join(f"{t} {m[i]:+.1f} ({lo[i]:+.1f}, {hi[i]:+.1f})" for i, t in enumerate(("angle a", "angle b", "l12/l11", "l12/l22"))))
half = [("inner half", chosen[:len(chosen) // 2]), ("outer half", chosen[len(chosen) // 2:])]
for name, ys in half:
    m, _, _ = medians(ys, ["slow"])
    print(f"  slow, {name:<24} angle a {m[0]:+.1f}  angle b {m[1]:+.1f}  l12/l11 {m[2]:.2f}  l12/l22 {m[3]:.2f}")

m, _, _ = medians(chosen, ["slow"])
me, _, _ = medians(chosen, ["slow", "slow_wall"])
say = lambda m: ("CONFIRMS" if m[0] <= -8 and m[1] <= -8 and m[2] >= 2 else "REMOVES" if abs(m[0]) < 4 and abs(m[1]) < 4 and 0.7 <= m[2] <= 1.5 else "UNDECIDED")
print("\nAgainst the criteria: without wall echo", say(m), "; with it", say(me))
print("size of the parts missing from the sum, 12 component: " + ", ".join(
    f"y+ {y:.0f}: {sum(np.interp(y, C['yplus'], C[n + '_12']) for n in ('rapid', 'rapid_wall', 'slow', 'slow_wall', 'stokes')) - np.interp(y, C['yplus'], C['total_12']):+.4f} of {np.interp(y, C['yplus'], C['total_12']):+.4f}" for y in chosen[::3]))

print("\nOutside the window fixed beforehand, for description only (no verdict): farther from the wall")
print("y+   y/h   Sk/e  P/e | angle a, b | lambda_12 over 11, 22")
for y in yp:
    if chosen[-1] < y <= 0.75 * h:
        s = station(y, ["slow"])
        print(f"{y:4.0f} {y / h:5.2f} {s[0]:5.2f} {s[1]:5.2f} | {s[6]:+6.1f} {s[7]:+6.1f} | {s[8]:5.2f} {s[9]:5.2f}")
