"""What does version 1's missing near-wall shear at low Re_tau cost in friction?  (Asked by the coordinator.)  Exact split, no fit, no candidate, no line.
At equal Re_tau, U_b+ = int S+ (1 - y/h) dy+ is exact, so each band's share of the miss is int (S1 - S_sim)(1 - y/h) dy+ / U_b,sim.
   miss      version 1 minus simulation, channel at Re_tau 150 (Iwamoto et al. 2002, file kept local by its terms: ratios only)
   standing  the miss version 1 has at high Re_tau too: its ln(S1/S_sim) at Re_tau 5186 (Lee & Moser), at the same y+, weighted at 150
   low-Re    the difference: what the missing rise of the shear costs.  Bands above y+ 40 are printed without this split (outer flow there).
Friction at equal Re_b: d ln C_f = -2 a / (1 + b), a = d ln U_b+ at equal Re_tau, b = d ln U_b+/d ln Re_tau of version 1.
Count: version 1 as control on 2 flows = 2.      python reports/turbmom_ops/b1d/screens/low_re_shear_to_friction.py [folder of the two files]"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
WHERE = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/sources/kasagi"
from b1d_row_guard import RowGuard  # noqa: E402
from turbmom import b1d_v1 as V  # noqa: E402

guard = RowGuard("shear to friction")


def version1(Re, n=3200):
    with guard.solve("plane", Re_tau=Re) as s:
        g = V._one_wall(n, 1 / Re, 1.0)
        d, S, _ = V.region_shear(g, 1.0, lambda y: 1 - y, 1.0, 1 / Re)
        Ub = g.integral(S * (1 - d), 1.0)
        s.result(Re_tau=Re, Re_b=Ub * Re)
    return np.asarray(d) * Re, np.asarray(S) / Re, Ub


def part(y, f, lo, hi):
    x = np.linspace(lo, hi, 4001)
    return np.trapezoid(np.interp(x, y, f), x)


def kasagi(name):
    """y+, dU+/dy+, Re_tau, U_b+ (the reader of low_re_eddy_damping.py, which can't be imported without its solves)"""
    text = (WHERE / name).read_text(errors="replace")
    Rt, Rm = (float(re.search(rf"{k} = 2?\*?delta\*\w+/nu = ([\d.]+)", text).group(1)) for k in ("Re_tau", "Re_m"))
    lines, rows = text.splitlines(), []
    for x in lines[1 + next(k for k, q in enumerate(lines) if re.search(r"# j +y/delta +y\+ +-uv +d\(u_mean\)/dy", q)):]:
        try:
            rows.append([float(v) for v in x.split()])
        except ValueError:
            if rows:
                break
            continue
        if not rows[-1]:
            rows.pop()
            if rows:
                break
    t = np.array(rows)
    t = t[np.argsort(t[:, 2])]
    return t[:, 2], t[:, 4], Rt, Rm / 2 / Rt


y0, S0, Rt, Ub0 = kasagi("CH12__PG.WL7")
lm = np.loadtxt(ROOT / "data/wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
Rh = lm[-1, 1] / lm[-1, 0]
y1, S1, Ub1 = version1(Rt)
yh, Sh, _ = version1(Rh)
_, _, Up = version1(1.05 * Rt)
b = np.log(Up / Ub1) / np.log(1.05)
x = np.linspace(0, 40, 8001)
sim, one = np.interp(x, y0, S0), np.interp(x, y1, S1)
standing = np.interp(x, yh, Sh) / np.interp(x, lm[:, 1], lm[:, 3])
w = 1 - x / Rt
miss, stand = (one - sim) * w / Ub0 * 100, sim * (standing - 1) * w / Ub0 * 100
print(f"channel about {Rt:.0f}, share of U_b in % (friction at equal Re_b in %, factor {-2 / (1 + b):.3f})")
print("   y+ band      miss   standing   low-Re")
tot = np.zeros(3)
for lo, hi in ((0, 5), (5, 10), (10, 15), (15, 30), (30, 40)):
    k = (x >= lo) & (x <= hi)
    v = np.array([np.trapezoid(q[k], x[k]) for q in (miss, stand, miss - stand)])
    tot += v
    print(f"   {lo:2d} to {hi:2d}   {v[0]:+6.2f}   {v[1]:+6.2f}   {v[2]:+6.2f}")
print(f"   0 to 40    {tot[0]:+6.2f}   {tot[1]:+6.2f}   {tot[2]:+6.2f}")
print(f"   in friction{tot[0] * -2 / (1 + b):+6.2f}   {tot[1] * -2 / (1 + b):+6.2f}   {tot[2] * -2 / (1 + b):+6.2f}")
whole = 100 * (Ub1 / Ub0 - 1)
print(f"   whole channel, version 1: U_b {whole:+.2f}%, friction {whole * -2 / (1 + b):+.2f}%")
at = np.array([10, 15, 20, 30, 40.0])
r = lambda f, g: np.log(np.interp(at, *f) / np.interp(at, *g)).mean()  # noqa: E731
print(f"mean ln rise of S+ at y+ 10, 15, 20, 30, 40, against Re_tau {Rh:.0f}: simulations {r((y0, S0), (lm[:, 1], lm[:, 3])):+.3f}, version 1 {r((y1, S1), (yh, Sh)):+.3f}")
guard.close()
