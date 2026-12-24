"""D90 revision 2 (U = 0 from the zero plane to y = delta, smooth length) beside revision 1 (d + delta): sizes, what is lost
in a finite channel, and the off-row prediction.  Models only; no data, no benchmark row solved.  Code: src/turbmom/b1d_rough.py."""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_rough as R  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402

Y, U, B0 = R.canonical()
FORMS = (("revision 2", "origin"), ("revision 1", "shift"))


def line(bs):
    return lambda k, B: max(math.log(k) / V.KAPPA + B - bs, 0.0) if k > 0 else 0.0


print("size of delta at the largest relative roughness of the row class (k_s+ from the row inputs; nothing solved)")
for name, rel, k in (("channel, k_s/h 0.105", 0.105, 105.0), ("pipe, k_s/R 1/15", 1 / 15, 2920.0)):
    print(f"  {name}: delta/k_s {R.shift(k) / k:.4f}  delta/h {rel * R.shift(k) / k:.4f}")

print("Delta U+ of a channel minus its input: band 0.2-0.3 h, centre line, bulk")
for Re, k in ((187, 57), (600, 57), (1000, 100), (3000, 300)):
    case = dict(flow="rough_channel", Re_tau=Re, ks=k / Re, row_flow="rough_wall")
    g = V._one_wall(6400, 1 / Re, 1.0)
    d, S, _ = V.region_shear(g, 1.0, lambda y: 1 - y, 1.0, 1 / Re)
    us = g.cumulative(S, 1.0)
    dh = R.shift(k) / Re
    y = np.linspace(0.0, dh, 4001)
    parts = np.interp(dh, d, us) - R.fully_rough(k, B0), -float(np.trapezoid(np.interp(dh, d, us) - np.interp(y, d, us), y))
    for label, form in FORMS:
        e = [R.roughness_function(case, 6400, q, form=form) - R.fully_rough(k, B0) for q in ("Uband_plus", "Uc_plus", "Ub_plus")]
        print(f"  Re_tau {Re:5d} k_s+ {k:4d} {label}: " + "  ".join(f"{v:+.3f}" for v in e)
              + (f"   = smooth channel at delta minus input {parts[0]:+.3f}; bulk also {parts[1]:+.3f} from the layer at rest"
                 if form == "origin" else ""))


def ratio(ks, form, law=R.fully_rough, e_rough=0.0, e_smooth=0.0):
    """tau_rough/tau_smooth, one rough and one smooth wall, Re_* 5000: half channels with equal centre velocities."""
    def centre(h, k, e):
        u = math.sqrt(h)
        case = dict(flow="rough_channel", Re_tau=5000 * h * u, ks=k / h, row_flow="rough_wall" if law is R.fully_rough else "screen")
        return u * (R.solve(case, 1600, law=law, form=form)[0]["Uc_plus"] + e)
    h = brentq(lambda x: centre(x, ks, e_rough) - centre(2.0 - x, 0.0, e_smooth), 0.5, 1.9, xtol=1e-12)
    return h / (2.0 - h)


print("prediction, tau_rough/tau_smooth at Re_* 5000")
for ks in (0.02, 0.04):
    for label, form in FORMS:
        base = ratio(ks, form)
        bs = max(abs(ratio(ks, form, line(b)) - base) for b in (8.3, 8.7))
        one = max(abs(ratio(ks, form, e_smooth=e) - base) for e in (-0.2, 0.2))
        half = math.hypot(bs, one)
        full = R.solve(dict(flow="two_walls", Re_star=5000, ks=(ks, 0.0), row_flow="rough_wall"), 6400, form=form)[0]["tau_ratio"]
        print(f"  k_s/h {ks} {label}: {base:.4f} (two-wall solver {full:.4f})  Bs +-0.2: {bs:.4f}  smooth side +-0.2 u_tau: {one:.4f}"
              f"  band {base - half:.3f} to {base + half:.3f};  smooth side +-0.5: "
              f"{max(abs(ratio(ks, form, e_smooth=e) - base) for e in (-0.5, 0.5)):.4f}")
