"""D37 assumption test A (criterion fixed in reports/turbmom_derivations.md, commit fa3b18d, before this script).

Couette, Hoyas & Oberlack 2024 (Re_tau 1974), tabulated budgets: eps = 1/2 (eps_uu + eps_vv + eps_ww).
D35 reduction unchanged (F = 2, C = 0.1374, C_D = 0.8371): r = Lambda_a/(2.86 y) at y/h 0.4, 0.5, 0.6, both
halves of the budget (full gap) taken separately with the
mean profile (lower half only in the source file) and averaged.  PASS (A9): r >= 0.95 at all three; R_2h ruled out if r > 0.90 at all.
Thinning (every second row) must change r by < 2%, else unevaluable.
"""
from pathlib import Path

import numpy as np

from turbmom_d35_active_length_cap import A, C, CD

ROOT = Path(__file__).resolve().parents[1]
B = ROOT / "data" / "couette_budget_hoyas2024"
F = 2.0
ST = np.array([0.4, 0.5, 0.6])
CL = 0.963


def load(p):
    """Same parsing as validation/turbmom_hunt1_couette_ho2000.py (copied: importing that script runs it)."""
    rows = []
    for line in open(p, encoding="utf-8", errors="replace"):
        if line.lstrip().startswith("%") or not line.strip():
            continue
        try:
            rows.append([float(x) for x in line.split()])
        except ValueError:
            pass
    n = max(len(r) for r in rows)
    return np.array([r for r in rows if len(r) == n])


def reduce(stride, convert=True):
    bud = {c: load(B / f"Cou2000.16pi6pi.{c}.txt")[::stride] for c in ("uu", "vv", "ww")}
    yb, ypb = bud["uu"][:, 0], bud["uu"][:, 1]
    eps = -0.5 * sum(bud[c][:, 2] for c in bud)  # stored as a loss (negative)
    m = load(ROOT / "data" / "couette_dns" / "Cou2000.16pi.avg.txt")[::stride]
    ym, ypm, U, ur, vr, wr, uv, dU = m.T[:8]
    ret = float(np.interp(1.0, yb, ypb))
    ret_m = float(np.interp(1.0, ym, ypm))
    # The two files use different u_tau (y+ at the centre: budget %.1f, mean %.1f).  With the same nu and h,
    # eps in mean-file units = eps_budget * (u_tau,b/u_tau,m)^4 = eps_budget * (ret/ret_m)^4.
    fac = (ret / ret_m)**4 if convert else 1.0
    eps = eps * fac
    out = {}
    if ym.max() < 1 - 1e-9:
        raise ValueError("mean file must reach the centre")
    nut = np.interp(ST, ym, -uv / dU)  # the mean file covers the lower half only (0 <= y/h <= 1)
    yplus = ST * ret_m                 # distance to the wall in mean-file wall units
    for half, fy_b in (("lower", yb), ("upper", 2 - yb)):  # budget covers the full gap: each half separately
        ob = np.argsort(fy_b)
        e = np.interp(ST, fy_b[ob], eps[ob])
        ka = np.sqrt(F * nut * e / (C * CD))
        out[half] = CD * ka**1.5 / e / (A * yplus)
        out[half + "_yp"] = yplus
    return (ret, ret_m, fac), out


(ret, ret_m, fac), r1 = reduce(1)
_, r2 = reduce(2)
_, r3 = reduce(1, convert=False)
print("Hoyas & Oberlack Couette; D35 reduction F = %g, C = %.4f, C_D = %.4f" % (F, C, CD))
print("wall units differ: centre y+ budget file %.1f, mean file %.1f; eps converted by (ratio)^4 = %.4f "
      "(primary); unconverted variant shown below" % (ret, ret_m, fac))
print("y+ at y/h 0.4, 0.5, 0.6 (mean-file wall units): lower %s, upper %s" % (
    " ".join("%.1f" % v for v in r1["lower_yp"]), " ".join("%.1f" % v for v in r1["upper_yp"])))
print("eps from tabulated budgets (sign check: eps > 0 at all stations: %s)" % all(
    np.all(np.isfinite(r1[h]) & (r1[h] > 0)) for h in ("lower", "upper")))
print(" y/h   r_lower  r_upper  r_mean | thinned r_mean  change")
rm = 0.5 * (r1["lower"] + r1["upper"])
rt = 0.5 * (r2["lower"] + r2["upper"])
for i, y in enumerate(ST):
    print(" %.1f   %6.3f   %6.3f   %6.3f |   %6.3f        %+.4f" % (
        y, r1["lower"][i], r1["upper"][i], rm[i], rt[i], rt[i] / rm[i] - 1))
for i, y in enumerate(ST):
    v = 1 / rm[i]**2 - 1
    lc = (1 / np.sqrt(v)) * A * y if v > 0 else np.inf
    print(" y/h %.1f: implied L_c,a = %s" % (y, ("%.2f h" % lc) if np.isfinite(lc) else "none (r >= 1)"))
r2h = [1 / np.sqrt(1 / (A * y)**2 + 1 / (CL * 2)**2) / (A * y) for y in ST]
print("rival R_2h (L_c = %.2f h): r = %s" % (2 * CL, " ".join("%.3f" % v for v in r2h)))
ru = 0.5 * (r3["lower"] + r3["upper"])
print("unit-convention sensitivity (eps unconverted): r_mean = %s (change %+.4f)" % (
    " ".join("%.3f" % v for v in ru), np.max(ru / rm - 1)))
evaluable = np.max(np.abs(rt / rm - 1)) < 0.02
print()
print("thinning: max change %.4f -> %s" % (np.max(np.abs(rt / rm - 1)), "evaluable" if evaluable else "UNEVALUABLE"))
print("A9 with the unconverted variant: %s" % ("PASS" if np.all(ru >= 0.95) else "FAIL"))
print("A9 (r >= 0.95 at all three stations, mean of both halves): %s" % ("PASS" if np.all(rm >= 0.95) else "FAIL"))
print("A9 per half: lower %s, upper %s" % tuple("PASS" if np.all(r1[h] >= 0.95) else "FAIL" for h in ("lower", "upper")))
print("R_2h ruled out (r > 0.90 at all three): %s" % ("YES" if np.all(rm > 0.90) else "NO"))
