"""Numbers of ideas/rough_wall_v2.md for the fully rough part: size of the shift, and one rough and one smooth wall.
Models only; no benchmark row, no data.  Code: src/turbmom/b1d_rough.py."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_rough as R  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402

_, _, B0 = R.canonical()


def line(bs):
    return lambda k, B: math.log(k) / V.KAPPA + B - bs if k > 0 else 0.0


print(f"limit exp(-kappa Bs) = {math.exp(-V.KAPPA * R.BS):.5f}")
for k in (90.0, 300.0, 1000.0, 1e4, 1e5):
    d = R.shift(k)
    l0 = float(V.length(d, d, 1.0))
    print(f"k_s+ {k:8.0f}: delta/k_s {d / k:.5f}  l(0)/k_s {l0 / k:.5f}")
print("sand law minus fully rough line at k_s+ 80, 100: "
      + ", ".join(f"{R.sand(k, B0) - line(8.5)(k, B0):+.4f}" for k in (80.0, 100.0)))
print("one rough, one smooth wall, Re_* 5000: tau_rough/tau_smooth-wall, Bs 8.5 (8.7, 8.3); two grids")
for ks in (0.02, 0.04):
    run = lambda bs, n: R.solve(dict(flow="two_walls", Re_star=5000, ks=(ks, 0.0), row_flow="screen"), n, law=line(bs), form="shift")[0]["tau_ratio"]
    print(f"k_s/h {ks}: {run(8.5, 3200):.4f} ({run(8.7, 3200):.4f}, {run(8.3, 3200):.4f})  grid {run(8.5, 1600) - run(8.5, 3200):+.1e}")

print("the same ratio if the rule's centre-line velocity is off by e (in u_tau) on both sides, or on the smooth side only")
from scipy.optimize import brentq  # noqa: E402


def ratio(ks, e_rough=0.0, e_smooth=0.0, Re=5000.0):
    """each side of the zero-stress plane is a half channel: h_i, u_i = sqrt(h_i), centre velocities equal."""
    def centre(h, k, e):
        u = math.sqrt(h)
        case = dict(flow="rough_channel", Re_tau=h * u * Re, ks=k / h, row_flow="rough_wall")
        return u * (R.solve(case, 1600, form="shift")[0]["Uc_plus"] + e)
    h = brentq(lambda x: centre(x, ks, e_rough) - centre(2.0 - x, 0.0, e_smooth), 0.5, 1.9, xtol=1e-12)
    return h / (2.0 - h)


for ks in (0.02, 0.04):
    base = ratio(ks)
    print(f"k_s/h {ks}: {base:.4f}  both +0.5: {ratio(ks, 0.5, 0.5):.4f}  both -0.5: {ratio(ks, -0.5, -0.5):.4f}  "
          f"smooth side +0.5: {ratio(ks, 0.0, 0.5):.4f}  smooth side -0.5: {ratio(ks, 0.0, -0.5):.4f}")
