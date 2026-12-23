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
   AMENDED AFTER THE FIRST RUN (outcome seen: undecided): the first run interpolated between Re_tau 543 and 1995 and had to extrapolate to 2512.  The
   committed profiles at 1000 and 5186 of the same authors are now used too.  The line is unchanged.
C. ADDED AFTER THE FIRST RUN, no line: how far simulations of the PLAIN channel differ at the annulus rows' bulk Reynolds number, U_b h/nu = 2495,
   each brought there with C_f ~ Re_b^-0.27 (-0.25 and -0.30 beside it).  Sources only; version 1 serves once, to turn the published-grade number of
   low_re_refit_check.txt for Iwamoto et al. (Re_tau 150, +2.95%) back into their C_f, since that file may not be committed.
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


def profile(tag):
    name = f"data/channel_dns_lm2015/LM_Channel_{tag}_mean_prof.txt"
    if tag in ("1000", "5200"):
        name = f"data/wall_budget_dns/channel_lee_moser/LM_Channel_{tag}_mean_prof.dat"
    return [list(map(float, x.split())) for x in (ROOT / name).read_text().splitlines()
            if x.strip() and not x.startswith("%")]


def centre(tag):
    y, yp, U = profile(tag)[-1][:3]
    return yp / y, U


print("A. friction error of version 1, % (Wang et al., Re_f 2450)")
table = (ROOT / "reports/turbmom_ops/b1d/screens/low_re_refit_check.txt").read_text().splitlines()
err = {x[:36].strip(): float(x[36:].split()[0]) for x in table if x.startswith(("annulus", "channel Re_f"))}
ref = err["channel Re_f 2450"]
for k, v in err.items():
    print(f"   {k:28s} {v:+6.2f}   minus the channel's: {v - ref:+6.2f}" + ("   (other Re_f)" if "3062" in k else ""))

print("B. one frictionless wall against the plane channel")
pts = sorted(centre(t) for t in ("0550", "1000", "2000", "5200"))
print("   channel data, centre:", ", ".join(f"Re_tau {r:.1f} U+ {u:.3f}" for r, u in pts))
for Re, Rt, th in ((1e4, 685.0, 37.0), (2e4, 1256.0, 37.7)):
    dU = 2 * Re * math.cos(math.radians(th)) / Rt
    lim = [2 * Re * math.cos(math.radians(th + a)) / (Rt + b) for a in (-0.05, 0.05) for b in (-0.5, 0.5)]
    H = 2 * Rt
    data = float(np.interp(math.log(H), [math.log(r) for r, _ in pts], [u for _, u in pts]))
    v1, conv = solved(H)
    first, second = v1 - data, data - dU
    print(f"   Re {Re:.0f}: depth Re_tau {H:.0f} | gap data {dU:.3f} ({min(lim):.3f} to {max(lim):.3f}) | channel data {data:.3f}"
          f" | version 1 {v1:.3f} (grid {conv:+.4f}%)")
    print(f"      channel's own fault {first:+.3f} ({100 * first / data:+.2f}%)   second wall {second:+.3f} ({100 * second / data:+.2f}%)")

print("C. plain channel, C_f brought to Re_b 2495 (exponent -0.27; -0.25, -0.30)")
rt = 150 * math.sqrt(1.0295)                       # version 1's Re_tau at their bulk Reynolds number
with guard.solve("plane", Re_tau=rt) as s:
    ub = version1(rt, 3200)[0]
    s.result(Re_tau=rt, Re_b=ub * rt)
p = np.array(profile("0180"))
p = np.vstack([p, [1.0, p[-1, 1] / p[-1, 0], p[-1, 2]] + [0] * (p.shape[1] - 3)])
Rlm = p[-1, 1]
src = {"Iwamoto et al. 2002, Re_tau 150": (ub * rt, 2 * (150 / (ub * rt)) ** 2),
       "Wang et al. 2026, Re_tau 157": (2450.0, 2 * (157 / 2450) ** 2),
       "Zhao et al. 2026, Re_tau 188": (3000.0, 2 * (188 / 3000) ** 2),
       "Lee & Moser 2015, Re_tau 182": (np.trapezoid(p[:, 2], p[:, 1]), 2 / np.trapezoid(p[:, 2], p[:, 0]) ** 2)}
for k, (Rb, cf) in src.items():
    a = [1000 * cf * (2495 / Rb) ** -e for e in (0.27, 0.25, 0.30)]
    print(f"   {k:34s} Re_b {Rb:6.0f}  1000 C_f {1000 * cf:.3f} -> {a[0]:.3f} ({a[1]:.3f}, {a[2]:.3f})")
guard.close()
