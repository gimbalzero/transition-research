"""Check of the reading of Neves, Moin & Moser's thin cylinders (data/thin_cylinder_neves1992) by a second route: the source's own velocity figure.
Felix, 2026-12-23.  Refutation only: no constant or form may be set here.  Reads the two committed readings, Lee & Moser's channels and version 1's code."""
import csv
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom.b1d_v1 import A, P, Q, length, shear  # noqa: E402

D = ROOT / "data/thin_cylinder_neves1992"
second, first = {}, {}
for r in csv.DictReader(open(D / "second_reading.csv")):
    second.setdefault((r["figure"], r["case"]), {})[float(r["yplus"])] = float(r["value"])
for r in csv.DictReader(open(D / "neves_fig3_6.csv")):
    first[r["case"], float(r["yplus"])] = float(r["minus_uv_plus"])
CASES = {"a43": (43., 5.), "a21": (239 / 11, 11.)}           # radius in wall units (214/5 = 42.8 and 239/11 = 21.7), delta/a
CASES["a43"] = (214 / 5, 5.)
low = np.loadtxt(ROOT / "data/channel_dns_lm2015/LM_Channel_0180_mean_prof.txt", comments="%")
flat = np.loadtxt(ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
yl, Ul, Sl = low[:, 1], low[:, 2], low[:, 3]
uvl = 1 - yl / 182.088 - Sl
yf, Sf = flat[:, 1], flat[:, 3]


def stress(case, y):
    a, d = CASES[case]
    r, b = a + y, a * (1 + d)
    return a / r * (b**2 - r**2) / (b**2 - a**2)


print("1. FIGURE 3.6, turbulent stress: first reading, second reading; the figure's plane channel against Lee & Moser at 182")
print("  y+   a43 1st  2nd     a21 1st  2nd     channel 1st  2nd    Lee-Moser   2nd less L-M   2nd over L-M")
for y in (10., 15., 20., 25., 30., 40.):
    k = np.interp(y, yl, uvl)
    v = second["3.6", "channel"][y]
    print(f"  {y:3.0f}   " + "   ".join(f"{first[c, y]:.3f}  {second['3.6', c][y]:.3f}" for c in ("a43", "a21", "channel")) + f"      {k:.3f}       {v - k:+.3f}          {v / k:.3f}")

print("\n2. FIGURE 3.1, mean velocity: its plane channel against Lee & Moser at 182")
ref = {y: np.interp(y, yl, Ul) for y in second["3.1", "channel"]}
off = [second["3.1", "channel"][y] - ref[y] for y in ref]
print(f"  U+ read less known, y+ 11 to 150: {min(off):+.2f} to {max(off):+.2f};", "shear at y+ 15 to 40, read over known:",
      " ".join(f"{second['3.1 shear', 'channel'][y] / np.interp(y, yl, Sl):.2f}" for y in (15., 20., 25., 30., 40.)))
RANGES = ((15., 30.), (15., 40.), (30., 60.), (60., 150.))
for lo, hi in RANGES:
    print(f"  velocity gained y+ {lo:.0f} to {hi:.0f}: figure {second['3.1', 'channel'][hi] - second['3.1', 'channel'][lo]:.2f}, Lee & Moser {ref[hi] - ref[lo]:.2f}")


# the gain of velocity on the cylinders: figure 3.1; the stress of figure 3.6 subtracted from the exact stress; rules on the exact stress
def gain(S, lo, hi, n=4000):
    y = np.linspace(lo, hi, n + 1)
    f = S(y)
    return float(np.sum((f[1:] + f[:-1]) / 2) * (hi - lo) / n)


def from_stress(case, how):
    ys = np.array(sorted(second["3.6", case]))
    v = np.array([second["3.6", case][q] for q in ys])
    c = np.array([second["3.6", "channel"][q] for q in ys])
    k = np.interp(ys, yl, uvl)
    v = {"read": v, "times": v * k / c, "plus": v + k - c}[how]
    return lambda y: stress(case, y) - np.interp(y, ys, v)


lf = np.sqrt(np.maximum(1 - yf / 5185.9 - Sf, 0)) / Sf        # the flat wall's mixing length, y+ below 150 used
RULES = {
    "eddies of the flat wall": lambda c, y: np.interp(y, yf, lf),
    "version 1": lambda c, y: length(y, y, stress(c, y), 1 + y / CASES[c][0]),
    "  its damping only": lambda c, y: length(y, y, 1.0, 1.0, damp_that=stress(c, y)),
    "  its stress, radius only": lambda c, y: length(y, y, stress(c, y), 1 + y / CASES[c][0], damp_that=1.0),
}
guard = RowGuard("Neves check")
print()
S1 = {}
for c, (a, d) in CASES.items():
    with guard.solve("cylinder", a_plus=a, delta_over_a=d) as s:        # a quadrature on the known stress, four lengths
        for name, f in RULES.items():
            S1[c, name] = lambda y, c=c, f=f: shear(stress(c, y), 1.0, f(c, y) ** 2)
        s.result(Re_tau=a * d)
guard.close()

print("\n3. VELOCITY GAINED on the cylinders, wall units.  'plus' and 'times': figure 3.6 with its channel's misfit added or multiplied in")
print("  " + " " * 26 + "".join(f"{c} {lo:.0f}-{hi:.0f}".rjust(12) for c in CASES for lo, hi in RANGES))
seen = {(c, r): second["3.1", c][r[1]] - second["3.1", c][r[0]] for c in CASES for r in RANGES}
print("  " + "figure 3.1".ljust(26) + "".join(f"{seen[c, r]:12.2f}" for c in CASES for r in RANGES))
for how in ("read", "times", "plus"):
    print("  " + f"figure 3.6, {how}".ljust(26) + "".join(f"{gain(from_stress(c, how), *r):12.2f}" if r[1] < 80 else "           -" for c in CASES for r in RANGES))
for name in RULES:
    print("  " + name.ljust(26) + "".join(f"{gain(S1[c, name], *r):12.2f}" for c in CASES for r in RANGES))

print("\n4. ONE COMMON FACTOR on a length that reproduces figure 3.1's gain, in ln (reading +-0.05 in the gain)")
def factor(c, f, r, target):
    lo, hi = -2., 2.
    for _ in range(60):
        m = (lo + hi) / 2
        g = gain(lambda y: shear(stress(c, y), 1.0, (np.exp(m) * f(c, y)) ** 2), *r, n=400)
        lo, hi = (m, hi) if g > target else (lo, m)
    return m
for c in CASES:
    for r in RANGES[:3]:
        for name in ("eddies of the flat wall", "version 1"):
            q = [factor(c, RULES[name], r, seen[c, r] + e) for e in (0.05, 0, -0.05)]
            print(f"  {c} y+ {r[0]:.0f}-{r[1]:.0f}  {name:24s} needs {q[1]:+.2f} ({q[0]:+.2f} to {q[2]:+.2f})")
# the same for the plane channel of the figure and for Lee & Moser at 182, the low-Reynolds-number effect without curvature
print("  plane channel, flat wall's eddies on its own stress, y+ 15-30, needs:", end=" ")
for label, target in (("figure", second["3.1", "channel"][30.] - second["3.1", "channel"][15.]), ("Lee & Moser", ref[30.] - ref[15.])):
    lo, hi = -2., 2.
    for _ in range(60):
        m = (lo + hi) / 2
        g = gain(lambda y: shear(1 - y / 182.088, 1.0, (np.exp(m) * np.interp(y, yf, lf)) ** 2), 15., 30., 400)
        lo, hi = (m, hi) if g > target else (lo, m)
    print(f"{label} {m:+.2f}", end="  ")
print("\n\n5. LENGTH POINT BY POINT, ln over the flat wall's at equal y+: shear from the slope of figure 3.1 and exact stress")
print("  case   y+    figure 3.1    3.6 read  times   plus   | version 1")
for c in CASES:
    for y in (15., 20., 25., 30., 40.):
        l0 = np.interp(y, yf, lf)
        g = lambda S: np.log(np.sqrt(max(stress(c, y) - S, 1e-9)) / S / l0)  # noqa: E731
        print(f"  {c}   {y:3.0f}   {g(second['3.1 shear', c][y]):+.2f}          " + "  ".join(f"{g(float(from_stress(c, h)(y))):+.2f}" for h in ("read", "times", "plus"))
              + f"   | {np.log(float(RULES['version 1'](c, y)) / l0):+.2f} ({np.log(float(RULES['version 1'](c, y)) / float(length(y, y, 1.0))):+.2f} against its own flat length)")

print("\n6. Edge velocity: table 3.1 (Re_delta/Re_tau) against figure 3.1 near the edge: a43", f"{3368 / 214:.2f}, a21 {3418 / 239:.2f}; figure at y+ 150",
      " ".join(f"{second['3.1', c][150.]:.2f}" for c in CASES), f"| constants of version 1 used: A {A:.4g}, p {P:.4g}, q {Q:.4g}")

print("\n7. LONG, STEADY STREAKS (page, part 2).  Cross-plane mapped to a flat strip: z = a ln(r/a), h = r/a; force h tau, shear h S, length = sqrt(h) times the mapped one.")
print("   Extra assumption: the rolls in the strip are the flat wall's.  Loss of force taken as the channel's at 182 gives it, in proportion.  No constant.")
lnl = lambda y: np.log(np.interp(y, yf, lf))  # noqa: E731
chan = lambda y: float(np.log(np.sqrt(np.interp(y, yl, uvl)) / np.interp(y, yl, Sl)) - lnl(y))  # noqa: E731
print("   case   y+   r/a   force kept   length, ln over flat: statement  figure 3.1   version 1")
for c, (a, d) in CASES.items():
    for y in (15., 20., 25., 30., 40.):
        h, kept = 1 + y / a, float(stress(c, y)) * (1 + y / a)
        z = a * np.log(h)
        said = 0.5 * np.log(h) + lnl(z) - lnl(y) + chan(z) * (1 - kept) / (z / 182.088)
        S = second["3.1 shear", c][y]
        print(f"   {c}   {y:3.0f}   {h:.2f}   {kept:.3f}        {said:+.2f}      {np.log(np.sqrt(stress(c, y) - S) / S) - lnl(y):+.2f}      {np.log(float(RULES['version 1'](c, y)) / float(length(y, y, 1.0))):+.2f}")
print("   pipe over channel, shortening of the length at equal Re_tau, first order in y/R: 2 - (n - 1)/(2 k); n = slope of ln l in ln y, k = channel's shortening over y/h")
for y in (15., 20., 30., 40.):
    n = (lnl(y * 1.1) - lnl(y / 1.1)) / (2 * np.log(1.1))
    k = -chan(y) / (y / 182.088)
    print(f"   y+ {y:3.0f}: channel at 182 {chan(y):+.2f}, n {n:.2f}, k {k:.2f}, ratio {2 - (n - 1) / (2 * k):.2f}")
# the mapping itself, checked on made-up smooth fields by differences: h^2 (J(psi,u) - lap u) in the cylinder's cross-plane = the same in the strip
a0, e = 1.3, 1e-3
psi, uu = (lambda z, t: np.sin(1.1 * z + .3) * np.cos(2 * t)), (lambda z, t: z**2 + .4 * np.cos(z) * np.sin(2 * t + .5))
rr, tt = 2.1, .7
def ops(f, x, t, s):
    return (f(x + e, t) - f(x - e, t)) / (2 * e), (f(x, t + e / s) - f(x, t - e / s)) / (2 * e / s), (f(x + e, t) - 2 * f(x, t) + f(x - e, t)) / e**2, (f(x, t + e / s) - 2 * f(x, t) + f(x, t - e / s)) / (e / s) ** 2
cyl = [ops(lambda r, t, g=g: g(a0 * np.log(r / a0), t), rr, tt, rr) for g in (psi, uu)]
strip = [ops(g, a0 * np.log(rr / a0), tt, a0) for g in (psi, uu)]
c1 = (cyl[0][1] * cyl[1][0] - cyl[0][0] * cyl[1][1]) / rr - (cyl[1][2] + cyl[1][0] / rr + cyl[1][3] / rr**2)
c2 = (strip[0][1] * strip[1][0] - strip[0][0] * strip[1][1]) / a0 - (strip[1][2] + strip[1][3] / a0**2)
print(f"   mapping on made-up fields: h^2 x cylinder {c1 * (rr / a0) ** 2:.5f}, strip {c2:.5f}")
