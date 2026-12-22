"""Where the shift form loses part of its own Delta U+ in a channel (judge/D90r1, point on S-ROUGH-B).  Models only, no data,
no benchmark row.  Fully rough law; measure: smooth minus rough, mean over 0.2 to 0.3 h, centre line and bulk.

 identity  constant stress: U0(y + delta) - U0(y), averaged over the same heights: the log law's origin sits at y = -delta
 stress    the rest: the shifted layer sees a stress that falls with y
 origin    variant, not adopted: length unchanged, U = 0 from the zero plane up to y = delta (log-law origin at y = 0)"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from turbmom import b1d_rough as R  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402

Y, U, B0 = R.canonical()


def profiles(Re, k, n):
    g = V._one_wall(n, 1 / Re, 1.0)
    d, S, _ = R.region(g, 1.0, lambda y: 1 - y, 1.0, 1 / Re)
    smooth = g.cumulative(S, 1.0)
    d, S, _ = R.region(g, 1.0, lambda y: 1 - y, 1.0, 1 / Re, k / Re)
    return d, smooth, g.cumulative(S, 1.0)


def measures(d, f):
    y = np.linspace(0.2, 0.3, 2001)
    return np.array([np.mean(np.interp(y, d, f)), f[-1], np.trapezoid(f, d)])


print("Delta U+ minus its input;   band = 0.2-0.3 h")
print("Re_tau  k_s+  delta+  input |  shift: band centre  bulk | of band: identity  stress | origin: band centre  bulk")
for Re, k in ((187, 57), (300, 57), (600, 57), (1000, 100), (3000, 100), (3000, 300)):
    dp, dU = R.shift(k), R.fully_rough(k, B0)
    out = []
    for n in (3200, 6400):
        d, us, ur = profiles(Re, k, n)
        shifted = measures(d, us - ur) - dU
        moved = np.where(d * Re > dp, us - np.interp(dp / Re, d, us), 0.0)
        out.append(np.r_[shifted, measures(d, us - moved) - dU])
    v = out[1]
    y = np.linspace(0.2, 0.3, 2001) * Re
    ident = float(np.mean(np.interp(y, Y, U) - np.interp(y + dp, Y, U)))
    print(f"{Re:6d} {k:5d} {dp:7.2f} {dU:6.2f} |       {v[0]:+6.3f} {v[1]:+6.3f} {v[2]:+6.3f} |          {ident:+6.3f}  {v[0] - ident:+6.3f} |"
          f"        {v[3]:+6.3f} {v[4]:+6.3f} {v[5]:+6.3f}   grid {np.max(np.abs(out[0] - v)):.0e}")
