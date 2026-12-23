"""Do the misses at two unlike walls already sit in a plain channel?  Reading, no candidate: version 1 unchanged, nothing fitted.  Screen-grade.

WRITTEN BEFORE THE RUN.  NOT BLIND: Results 25, 40 and 43 and the S-DAMP-4 table had been read, and the data side of part B was estimated by hand.

A. Annulus.  Not a solve: version 1's friction error in the annulus (Wang, Zhang & Zhao 2026, radius ratios 0.5 and 0.1, Re_f 2450; not rows) beside its
   error in the plane channel of the SAME authors and Re_f, from low_re_refit_check.txt.  "Same fault" for a wall if the two agree within 3 points.
B. One wall without friction.  In version 1 this flow IS the half channel of depth 2h: same equation, same length, same answer (exact).  So
       dU+(version 1) - dU+(gap data) = [Uc+(version 1) - Uc+(channel data)] + [Uc+(channel data) - dU+(gap data)]
   The first bracket is a fault of the plain channel (a calibration flow), the second is what the second wall changes in the real flow.
   Gap data: Cheng et al. 2023 at Re 1e4 and 2e4 (wall-resolved LES; rows are at 4000 and 6000).  Channel data: Lee & Moser centre velocity,
   interpolated in ln Re_tau.
   LINE: the channel's fault is the larger part if the first bracket exceeds the size of the second at BOTH Reynolds numbers; the second wall is the larger
   part if the reverse holds at both; otherwise undecided.  Rounding of the table (last digit) is carried into the second bracket.
Every solve goes through tools/b1d_row_guard.py.   python reports/turbmom_ops/b1d/screens/two_wall_premise.py
"""
import math
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402

guard = RowGuard("two-wall premise")


def version1(Re, n):
    """bulk and centre velocity of version 1's half channel"""
    g = V._one_wall(n, 1 / Re, 1.0)
    d, S, _ = V.region_shear(g, 1.0, lambda y: 1 - y, 1.0, 1 / Re)
    return g.integral(S * (1 - d), 1.0), g.integral(S, 1.0)


def solved(Re):
    with guard.solve("plane", Re_tau=Re) as s:
        (b1, c1), (b2, c2) = version1(Re, 1600), version1(Re, 3200)
        s.result(Re_tau=Re, Re_b=b2 * Re)
    assert abs(c2 / c1 - 1) < 1e-3, "centre velocity not converged"
    return c2, 100 * (c2 / c1 - 1)


def centre(tag):
    rows = [list(map(float, x.split())) for x in (ROOT / f"data/channel_dns_lm2015/LM_Channel_{tag}_mean_prof.txt").read_text().splitlines()
            if x.strip() and not x.startswith("%")]
    y, yp, U = rows[-1][:3]
    return yp / y, U


print("A. friction error of version 1, % (Wang et al., Re_f 2450)")
table = (ROOT / "reports/turbmom_ops/b1d/screens/low_re_refit_check.txt").read_text().splitlines()
err = {x[:36].strip(): float(x[36:].split()[0]) for x in table if x.startswith(("annulus", "channel Re_f"))}
ref = err["channel Re_f 2450"]
for k, v in err.items():
    print(f"   {k:28s} {v:+6.2f}   minus the channel's: {v - ref:+6.2f}" + ("   (other Re_f)" if "3062" in k else ""))

print("B. one frictionless wall against the plane channel")
pts = sorted(centre(t) for t in ("0550", "2000"))
print("   channel data, centre:", ", ".join(f"Re_tau {r:.1f} U+ {u:.3f}" for r, u in pts))
slope = (pts[1][1] - pts[0][1]) / math.log(pts[1][0] / pts[0][0])
print(f"   slope in ln Re_tau {slope:.3f} (1/slope {1 / slope:.3f})")
for Re, Rt, th in ((1e4, 685.0, 37.0), (2e4, 1256.0, 37.7)):
    dU = 2 * Re * math.cos(math.radians(th)) / Rt
    lim = [2 * Re * math.cos(math.radians(th + a)) / (Rt + b) for a in (-0.05, 0.05) for b in (-0.5, 0.5)]
    H = 2 * Rt
    data = pts[0][1] + slope * math.log(H / pts[0][0])
    v1, conv = solved(H)
    first, second = v1 - data, data - dU
    print(f"   Re {Re:.0f}: depth Re_tau {H:.0f} | gap data {dU:.3f} ({min(lim):.3f} to {max(lim):.3f}) | channel data {data:.3f}"
          f"{' EXTRAPOLATED' if H > pts[1][0] else ''} | version 1 {v1:.3f} (grid {conv:+.4f}%)")
    print(f"      channel's own fault {first:+.3f} ({100 * first / data:+.2f}%)   second wall {second:+.3f} ({100 * second / data:+.2f}%)")
guard.close()
