"""Shear-layer targets for the backward-facing step and the NASA hump, from measured profiles only.

No turbulence model is run here. Inputs are the committed data directories:
  data/backstep_driver1985_profiles/  Driver & Seegmiller (1985) LDV + Pitot + C_f tables (alpha = 0 and 6 deg)
  data/hump_greenblatt2006/           Greenblatt et al. (2006) 2-D PIV extract and inflow profile
Definitions (all from the measured mean profile U(y) at one station):
  U_min       most negative U (maximum backflow), over U_ref; y at which it occurs
  U_max       largest U below y/H = 4 (step; excludes the opposite-wall layer) or in the profile (hump)
  dU          U_max - U_min
  delta_omega vorticity thickness dU / max(dU/dy), by three estimators that differ only in how the
              maximum slope is taken from discrete points:
                E1 second-order central difference on the non-uniform grid (primary)
                E2 largest slope between adjacent points (first order, sits at the midpoint)
                E3 least-squares fit U = a + b erf(sqrt(pi)(y - y0)/delta_omega) between the U_min point and
                   the first point above it with U >= U_min + 0.75 dU (max slope of the fit = 2b/delta_omega,
                   reported as delta_omega_fit * dU / (2b) so that all three share the same dU)
              For the PIV data (spacing 0.0008c, noisy derivative) E1/E2 use a 7-point quadratic
              Savitzky-Golay derivative instead of raw differences.
  -uv peak    maximum of -u'v' over the profile, over U_ref^2, and the same over dU^2
Growth rates: ordinary least-squares line of delta_omega vs x over the stated station range, with the
standard error of the slope; the spread of the three estimators is reported separately (estimation spread),
the measurement uncertainty separately (from the source where given).
Run: python validation/turbmom_step_profile_targets.py > validation/turbmom_step_profile_targets.log
"""
import csv
from math import erf, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import curve_fit
from scipy.signal import savgol_filter

ROOT = Path(__file__).resolve().parents[1]
BFS = ROOT / "data" / "backstep_driver1985_profiles"
HUMP = ROOT / "data" / "hump_greenblatt2006"
N_LDV = 10000  # "more than 10,000 particles ... at each measurement location" (ERCOFTAC C.30 description)


def read_csv(path):
    with open(path) as f:
        rows = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(rows))


def central_slope(y, u):
    """Second-order central first derivative on a non-uniform grid (interior points)."""
    h1, h2 = y[1:-1] - y[:-2], y[2:] - y[1:-1]
    d = (h1**2 * u[2:] - h2**2 * u[:-2] + (h2**2 - h1**2) * u[1:-1]) / (h1 * h2 * (h1 + h2))
    return y[1:-1], d


def erf_fit(y, u, umin_i, umin, du):
    j = umin_i
    while j < len(u) - 1 and u[j] < umin + 0.75 * du:
        j += 1
    ys, us = y[umin_i:j + 1], u[umin_i:j + 1]
    if len(ys) < 5:
        return np.nan, len(ys)
    f = lambda yy, a, b, y0, d: a + b * np.array([erf(sqrt(pi) * (t - y0) / d) for t in yy])
    i50 = np.argmin(abs(us - (umin + 0.5 * du)))
    try:
        p, _ = curve_fit(f, ys, us, p0=[umin + du / 2, du / 2, ys[i50], (ys[-1] - ys[0]) / 2], maxfev=20000)
    except RuntimeError:
        return np.nan, len(ys)
    a, b, y0, d = p
    return abs(d) * du / (2 * abs(b)), len(ys)


def station_metrics(y, u, uv, uu, vv, piv=False, ymax_edge=None):
    o = np.argsort(y)
    y, u, uv, uu, vv = y[o], u[o], uv[o], uu[o], vv[o]
    sel = y <= ymax_edge if ymax_edge else np.ones_like(y, bool)
    umax = u[sel].max()
    imin = int(np.argmin(u))
    umin = u[imin]
    du = umax - umin
    if piv:
        us = savgol_filter(u, 7, 2)
        dy = np.mean(np.diff(y))
        d = savgol_filter(u, 7, 2, deriv=1, delta=dy)
        s1 = d.max()
        s2 = (np.diff(us) / np.diff(y)).max()
    else:
        _, d = central_slope(y, u)
        s1 = d.max()
        s2 = (np.diff(u) / np.diff(y)).max()
    e3, nfit = erf_fit(y, u, imin, umin, du)
    ip = int(np.argmax(-uv))
    return dict(umin=umin, y_umin=y[imin], umax=umax, du=du, e1=du / s1, e2=du / s2, e3=e3, nfit=nfit,
                uvpk=-uv[ip], y_uvpk=y[ip], uupk=uu.max(), vvpk=vv.max(), uv_at=(uu[ip], vv[ip], uv[ip]),
                uu_umin=uu[imin], y0=y[0], u0=u[0])


def fit_line(x, d):
    x, d = np.asarray(x), np.asarray(d)
    ok = np.isfinite(d)
    x, d = x[ok], d[ok]
    A = np.vstack([x, np.ones_like(x)]).T
    c, res, *_ = np.linalg.lstsq(A, d, rcond=None)
    n = len(x)
    s2 = np.sum((d - A @ c) ** 2) / (n - 2) if n > 2 else np.nan
    se = sqrt(s2 / np.sum((x - x.mean()) ** 2)) if n > 2 else np.nan
    return c[0], se, c[1], n


def bl_integrals(y, uue):
    """delta_99, delta*, theta from U/Ue(y), with a linear segment from the wall (U = 0) to the first point."""
    y = np.concatenate([[0.0], y])
    f = np.concatenate([[0.0], uue])
    dstar = np.trapezoid(1 - f, y)
    theta = np.trapezoid(f * (1 - f), y)
    k = np.argmax(f >= 0.99)
    d99 = y[k - 1] + (0.99 - f[k - 1]) * (y[k] - y[k - 1]) / (f[k] - f[k - 1])
    return d99, dstar, theta


print("=" * 100)
print("A. Backward-facing step, inflow boundary layer at x/H = -4 (Driver & Seegmiller 1985), H = 12.7 mm")
print("=" * 100)
pit = read_csv(BFS / "pitot_table4.csv")
thu = {(r["table"], r["profile"]): r for r in read_csv(BFS / "pitot_theta_ue.csv")}
cf = read_csv(BFS / "cf_table3.csv")
for tab, alpha in (("a", 0), ("c", 6)):
    for prof in ("step_z0", "step_zm2", "step_zp2"):
        rr = [r for r in pit if r["table"] == tab and r["profile"] == prof]
        y = np.array([float(r["y_mm"]) for r in rr])
        f = np.array([float(r["U_Ue"]) for r in rr])
        y, idx = np.unique(y, return_index=True)  # the source repeats one point (J = 23, 24)
        f = f[idx]
        d99, ds, th = bl_integrals(y, f)
        src = float(thu[(tab, prof)]["theta_mm"])
        print(f"alpha {alpha} {prof:8s}: delta99 = {d99:5.2f} mm = {d99 / 12.7:.3f} H, delta* = {ds:5.3f} mm, "
              f"theta = {th:5.3f} mm (source {src:.2f} mm), H12 = {ds / th:.3f}, theta/H = {th / 12.7:.4f}")
for alpha in (0, 6):
    r = [c for c in cf if int(c["roof_angle_deg"]) == alpha][0]
    print(f"alpha {alpha}: C_f(x/H = {float(r['x_H']):.3f}) = {float(r['Cf']):.5f} +- {float(r['dCf_over_Cf']) * 100:.0f}% "
          "(laser oil-flow interferometry, Table 3)")
print("Re_theta from Re_H ~ 36,000 (TMR) and the source theta (centre line, alpha 0): "
      f"{36000 * 1.90 / 12.7:.0f}; ERCOFTAC/TMR state Re_theta ~ 5000, delta ~ 1.9 cm = 1.5 H")
# LDV vs Pitot at x/H = -4 (alpha 0): U/Ue at the LDV points y_wall = (y_H - 1) * 12.7 mm
ldv0 = read_csv(BFS / "profiles_alpha0.csv")
rr = [r for r in pit if r["table"] == "a" and r["profile"] == "step_z0"]
yp = np.unique(np.array([float(r["y_mm"]) for r in rr]), return_index=True)
fp = np.array([float(r["U_Ue"]) for r in rr])[yp[1]]
yp = yp[0]
pts = [r for r in ldv0 if float(r["x_H"]) == -4 and float(r["y_H"]) <= 2.8]
diffs = []
for r in pts:
    yw = (float(r["y_H"]) - 1) * 12.7
    diffs.append(float(r["U"]) / float(r["Ue_Uref"]) - np.interp(yw, yp, fp))
diffs = np.array(diffs)
print(f"LDV vs Pitot U/Ue at x/H = -4, {len(diffs)} points y_wall 1.3-22.9 mm: mean difference {diffs.mean():+.4f}, "
      f"max |difference| {abs(diffs).max():.4f}")

# ------------------------------------------------------------------------------------------------ B
def bfs_stations(alpha):
    rows = read_csv(BFS / f"profiles_alpha{alpha}.csv")
    out = []
    for x in sorted({float(r["x_H"]) for r in rows}):
        rr = [r for r in rows if float(r["x_H"]) == x]
        g = lambda k: np.array([float(r[k]) for r in rr])
        m = station_metrics(g("y_H"), g("U"), g("uv"), g("uu"), g("vv"), ymax_edge=4.0)
        m["x"], m["ue"] = x, float(rr[0]["Ue_Uref"])
        y01 = [float(r["U"]) for r in rr if abs(float(r["y_H"]) - 0.10) < 1e-9]
        m["u01"] = y01[0] if y01 else np.nan  # U at y/H = 0.10 (lowest LDV height), nan if not measured
        out.append(m)
    return out


tab1 = {int(float(r["roof_angle_deg"])): (float(r["xr_H"]), float(r["dxr_H"]))
        for r in read_csv(BFS / "reattachment_table1.csv")}
growth = {}
for alpha in (0, 6):
    st = bfs_stations(alpha)
    print()
    print("=" * 100)
    print(f"B. Backward-facing step, roof angle {alpha} deg: station metrics (U over U_ref, stresses over U_ref^2)")
    print("=" * 100)
    print("  x/H  Ue/Ur  U_min  y(Umin)  U(y=.1H)  -uv_pk*1e3 y(pk)  -uv_pk/dU^2*1e3  uu_pk*1e3  vv_pk*1e3   dU    "
          "dw_E1  dw_E2  dw_E3(n)")
    for m in st:
        if m["x"] <= 0:
            continue
        dw = (f"{m['e1']:.3f}  {m['e2']:.3f}  {m['e3']:.3f}({m['nfit']})" if m["x"] <= 10 else "   (recovery: not a shear layer)")
        print(f"{m['x']:5.1f}  {m['ue']:.3f} {m['umin']:6.3f}  {m['y_umin']:5.2f}   {m['u01']:6.3f}    "
              f"{m['uvpk'] * 1e3:6.2f}   {m['y_uvpk']:4.2f}      {m['uvpk'] / m['du'] ** 2 * 1e3:6.2f}       "
              f"{m['uupk'] * 1e3:6.2f}     {m['vvpk'] * 1e3:6.2f}   {m['du']:.3f}  {dw}")
    print("Statistical (sampling) standard error for N = 10,000 independent samples (the source's lower bound on N;"
          " computed here, the source gives no LDV uncertainty):")
    for m in st:
        if m["x"] in (1.0, 2.0, 4.0, 6.0, 10.0):
            uu, vv, uv = m["uv_at"]
            print(f"  x/H {m['x']:4.1f}: sigma(-uv_pk) = {sqrt((uu * vv + uv ** 2) / N_LDV) * 1e3:.3f}e-3 "
                  f"({sqrt((uu * vv + uv ** 2) / N_LDV) / abs(uv) * 100:.1f}%), sigma(U_min) = "
                  f"{sqrt(m['uu_umin'] / N_LDV):.4f}")
    # near-wall reattachment from U(y/H = 0.1) crossing zero
    xs = [m["x"] for m in st if m["x"] > 0 and np.isfinite(m["u01"])]
    u0 = [m["u01"] for m in st if m["x"] > 0 and np.isfinite(m["u01"])]
    for (xa, ua), (xb, ub) in zip(zip(xs, u0), zip(xs[1:], u0[1:])):
        if ua < 0 <= ub:
            print(f"U at y/H = 0.10 (lowest LDV height, 1.27 mm) changes sign between x/H {xa:g} and {xb:g}: "
                  f"interpolated x/H = {xa + (xb - xa) * (-ua) / (ub - ua):.2f} "
                  f"(oil-flow x_r/H = {tab1[alpha][0]} +- {tab1[alpha][1]}, Table 1)")
    print("Vorticity-thickness growth d(delta_omega)/dx, least squares over stations (slope +- standard error, n):")
    for lo, hi in ((1, 5), (1, 4), (1.5, 5), (2, 5)):
        sub = [m for m in st if lo <= m["x"] <= hi]
        line = []
        for e in ("e1", "e2", "e3"):
            s, se, c0, n = fit_line([m["x"] for m in sub], [m[e] for m in sub])
            line.append(f"{e.upper()} {s:.4f} +- {se:.4f}")
            growth[(alpha, lo, hi, e)] = (s, se)
        print(f"  {lo:g} <= x/H <= {hi:g} (n = {len(sub)}): " + ";  ".join(line))
    s = [growth[(alpha, 1, 5, e)][0] for e in ("e1", "e2", "e3")]
    se = max(growth[(alpha, 1, 5, e)][1] for e in ("e1", "e2", "e3"))
    print(f"  => target over 1 <= x/H <= 5: d(delta_omega)/dx = {s[0]:.3f} (E1), estimator spread "
          f"{min(s):.3f}-{max(s):.3f}, largest LSQ standard error {se:.3f}")
    env = [growth[k][0] for k in growth if k[0] == alpha]
    print(f"  => envelope over the 3 estimators x 4 station ranges: {min(env):.3f} - {max(env):.3f} "
          "(delta_omega(x) is concave: growth slows towards reattachment)")
    print(f"  => band (estimator spread widened by 2 standard errors): {min(s) - 2 * se:.3f} - {max(s) + 2 * se:.3f}")
    pk = [m for m in st if 1 <= m["x"] <= 10]
    i = int(np.argmax([m["uvpk"] for m in pk]))
    print(f"  => peak -uv/U_ref^2 over 1 <= x/H <= 10: max {pk[i]['uvpk'] * 1e3:.2f}e-3 at x/H = {pk[i]['x']:g}, "
          f"y/H = {pk[i]['y_uvpk']:.2f}")
    j = int(np.argmin([m["umin"] for m in st if m["x"] > 0]))
    mm = [m for m in st if m["x"] > 0][j]
    print(f"  => maximum backflow: U_min/U_ref = {mm['umin']:.3f} at x/H = {mm['x']:g}, y/H = {mm['y_umin']:.2f}")

# ------------------------------------------------------------------------------------------------ C
print()
print("=" * 100)
print("C. NASA hump, no flow control (Greenblatt et al. 2006), 2-D PIV centre plane; U over U_inf, y in tunnel y/c")
print("=" * 100)
piv = read_csv(HUMP / "profiles_piv.csv")
hst = []
print(" x/c   U_min  y(Umin)  -uv_pk*1e3  y(pk)   -uv_pk/dU^2*1e3  uu_pk*1e3  vv_pk*1e3   dU    dw_E1   dw_E2   dw_E3(n)  (c units)")
for s in sorted({float(r["station"]) for r in piv}):
    rr = [r for r in piv if float(r["station"]) == s]
    g = lambda k: np.array([float(r[k]) for r in rr])
    m = station_metrics(g("y_c"), g("U"), g("uv"), g("uu"), g("vv"), piv=True)
    m["x"] = float(np.mean(g("x_c")))
    m["s"] = s
    hst.append(m)
    print(f"{s:4.2f}  {m['umin']:6.3f}  {m['y_umin']:.4f}   {m['uvpk'] * 1e3:6.2f}   {m['y_uvpk']:.4f}       "
          f"{m['uvpk'] / m['du'] ** 2 * 1e3:6.2f}        {m['uupk'] * 1e3:6.2f}     {m['vvpk'] * 1e3:6.2f}   "
          f"{m['du']:.3f}  {m['e1']:.4f}  {m['e2']:.4f}  {m['e3']:.4f}({m['nfit']})")
print("Note: at x/c = 0.65 and 0.66 the PIV does not reach the wall (lowest U ~ 0.6): U_min, dU and E3 there describe")
print("the measured part only. Separation is at x/c = 0.665, reattachment at 1.11 (oil flow, data README).")
print("Vorticity-thickness growth d(delta_omega)/dx over the separated stations (slope +- standard error, n):")
for lo, hi in ((0.8, 1.1), (0.8, 1.0), (0.66, 1.1)):
    sub = [m for m in hst if lo <= m["s"] <= hi]
    line = []
    for e in ("e1", "e2", "e3"):
        sl, se, c0, n = fit_line([m["x"] for m in sub], [m[e] for m in sub])
        line.append(f"{e.upper()} {sl:.4f} +- {se:.4f}")
    print(f"  {lo:g} <= x/c <= {hi:g} (n = {len(sub)}): " + ";  ".join(line))
pk = max(hst, key=lambda m: m["uvpk"])
print(f"  => peak -uv/U_inf^2: {pk['uvpk'] * 1e3:.2f}e-3 at x/c = {pk['s']:g}, y/c = {pk['y_uvpk']:.4f}")
mm = min((m for m in hst if m["s"] >= 0.8), key=lambda m: m["umin"])
print(f"  => maximum backflow (x/c >= 0.8, PIV reaches the wall region): U_min/U_inf = {mm['umin']:.3f} at x/c = "
      f"{mm['s']:g}, y/c = {mm['y_umin']:.4f}")
inf = read_csv(HUMP / "inflow_u.csv")
y = np.array([float(r["y_mm"]) for r in inf])
u = np.array([float(r["U_ms"]) for r in inf])
ue = u[-5:].mean()
d99, ds, th = bl_integrals(y, u / ue)
print(f"Hump inflow x/c = -2.14: Ue = {ue:.2f} m/s (mean of the 5 outermost points), delta99 = {d99:.1f} mm = "
      f"{d99 / 420:.4f} c, delta* = {ds:.2f} mm, theta = {th:.2f} mm, H12 = {ds / th:.3f}")
print("  (linear segment from the wall to the first point at 0.27 mm, U/Ue = 0.49; TMR states delta ~ 35 mm)")
