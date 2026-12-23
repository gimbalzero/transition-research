"""Rough walls: what each published transition law gives in two simulated flows, by this option (src/turbmom/b1d_rough.py).

Predictions only: set-up numbers (Re_tau, k_s+) as reported to us, no Delta U+, friction or profile value of either source.
Neither flow is a benchmark row.  Screen-grade.  Lines: reports/turbmom_ops/b1d/screen_rough_plan.md.
"""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_rough as R  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402

K = V.KAPPA
Y, U, B0 = R.canonical()


def offset(j):
    """ln(1 + chi k exp(-j/k))/kappa: j = 0 Colebrook; 11 and 22 are the two readings of Afzal's exponent for sand."""
    return lambda k, B: math.log1p(math.exp(-K * (R.BS - B)) * k * math.exp(-j / k)) / K if k > 0 else 0.0


def rotta(k, B):
    """the shift of Rotta as Cebeci & Chang give it, Dy+ = 0.9 (sqrt k - k exp(-k/6)), zero where it is negative."""
    return float(np.interp(max(0.9 * (math.sqrt(k) - k * math.exp(-k / 6.0)), 0.0), Y, U))


LAWS = {"sand": R.sand, "Rotta": rotta, "Afzal 11": offset(11.0), "Afzal 22": offset(22.0), "Colebrook": offset(0.0)}
CUBES = {"C06": (183.9, 9.6), "C09": (180.8, 14.1), "C12": (180.0, 18.7), "C15": (178.7, 23.1), "C18": (179.0, 27.8),
         "C24": (174.5, 36.0), "C36": (186.7, 57.2)}
RANDOM = {"R400": (400.0, 6.4), "R600": (600.0, 9.6)}
N = 1600


def cube(name, law, factor=1.0):
    Re, k = CUBES[name]
    return R.roughness_function(dict(flow="rough_channel", Re_tau=Re, ks=factor * k / Re, row_flow="screen"), N, law=law, form="shift")


def one_rough_wall(name, law, factor=1.0, n=N, ks_unit="average", heights=(50.0, 0.3), plane=0.0):
    """(Delta U+ by the rough wall's u_tau, bulk deficit by the average u_tau, tau_rough/tau_smooth-wall).
    Delta U+: smooth channel at Re_tau (average) minus the rough side at equal y+, mean over
    heights = (y+, fraction of Re_tau).  plane: error of the rough wall's zero plane in wall units."""
    Re, k = RANDOM[name]
    ks = factor * k / Re
    for _ in range(1 if ks_unit == "average" else 12):
        t1 = 2.0 * (r := R.solve(dict(flow="two_walls", Re_star=Re, ks=(ks, 0.0), row_flow="screen"), n, law=law, form="shift")[0])["tau_ratio"] / (1 + r["tau_ratio"])
        if ks_unit != "average":
            ks = factor * k / (Re * math.sqrt(t1))
    ut, nu = math.sqrt(t1), 1.0 / Re
    g = V.Grid(n, 0.1)
    d, S, _ = R.region(g, t1, lambda d: t1 - d, t1, nu, ks, law=law)
    rough = g.cumulative(S, t1) / ut
    ds, Ss, _ = V.region_shear(g, 1.0, lambda d: 1 - d, 1.0, nu)
    smooth = g.cumulative(Ss, 1.0)
    yp = np.linspace(heights[0], heights[1] * Re, 400)
    dU = float(np.mean(np.interp(yp, ds / nu, smooth) - np.interp(yp + plane, d * ut / nu, rough)))
    return dU, g.integral(Ss * (1 - ds), 1.0) - r["Ub"], r["tau_ratio"]


if __name__ == "__main__":
    print("Set-up numbers only; no result of either source was read. Screen-grade.")
    print("\nCubes, both walls rough: Delta U+ (mean over 0.2-0.3 h) by law")
    print("case    k_s+ " + "".join(f"{n:>11s}" for n in LAWS))
    for c in CUBES:
        print(f"{c}  {CUBES[c][1]:7.1f} " + "".join(f"{cube(c, f):11.3f}" for f in LAWS.values()))
    print("\nRandom surface, one rough wall: Delta U+ (rough wall's u_tau) / bulk deficit (average u_tau) / tau ratio")
    for c in RANDOM:
        for n, f in LAWS.items():
            print(f"{c} k_s+ {RANDOM[c][1]:4.1f} {n:10s}" + "".join(f"{v:9.3f}" for v in one_rough_wall(c, f)))
    print("\nWhat else moves the sand prediction (change in Delta U+, change in bulk deficit)")
    for c in RANDOM:
        base = one_rough_wall(c, R.sand)
        print(f"{c} two grids: {one_rough_wall(c, R.sand, n=2 * N)[0] - base[0]:+.5f}")
        for label, kw in (("k_s +15%", dict(factor=1.15)), ("k_s -15%", dict(factor=0.85)),
                          ("k_s+ in the rough wall's u_tau", dict(ks_unit="rough"))):
            v = one_rough_wall(c, R.sand, **kw)
            print(f"{c} {label:32s}{v[0] - base[0]:+.3f} {v[1] - base[1]:+.3f}")
        for dB in (-0.3, 0.3):                          # the smooth intercept in the law's onset
            v = one_rough_wall(c, lambda k, B, dB=dB: R.sand(k, B + dB))
            print(f"{c} {'smooth intercept in the law %+.1f' % dB:32s}{v[0] - base[0]:+.3f} {v[1] - base[1]:+.3f}")
    print("\nBlind prediction P90r: Delta U+ on the random surface, sand law")
    for c in RANDOM:
        base = one_rough_wall(c, R.sand)[0]
        half = lambda *runs: max(abs(r[0] - base) for r in runs)
        parts = {
            "k_s +-15%": half(*(one_rough_wall(c, R.sand, factor=f) for f in (0.85, 1.15))),
            "smooth intercept +-0.3": half(*(one_rough_wall(c, lambda k, B, dB=dB: R.sand(k, B + dB)) for dB in (-0.3, 0.3))),
            "zero plane +-2 wall units": half(*(one_rough_wall(c, R.sand, plane=p) for p in (-2.0, 2.0))),
            "height read (y+ 30-60, 0.2-0.5 h)": half(one_rough_wall(c, R.sand, heights=(30.0, 60.0 / RANDOM[c][0])),
                                                      one_rough_wall(c, R.sand, heights=(0.2 * RANDOM[c][0], 0.5))),
            "k_s+ by the rough wall's u_tau": half(one_rough_wall(c, R.sand, ks_unit="rough"))}
        total = math.sqrt(sum(v * v for v in parts.values()))
        print(f"{c}: {base:.2f} +- {total:.2f}, band {base - total:.2f} to {base + total:.2f}  ("
              + ", ".join(f"{k} {v:.2f}" for k, v in parts.items()) + ")")
