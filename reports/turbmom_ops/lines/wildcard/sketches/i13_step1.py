"""I13 audition 1, step 1 (SKETCH LANE, screen-grade): energy-limited parcel excursion length on committed wall DNS.
l+-: distances along the wall-normal line (through fluid, continuing through the centre) at which the total
variation of U reaches c sqrt(k); a wall ends the line. Variants G (geometric mean) and M (minimum). L_nu = C l.
Fit (c, C) on the channel Re_tau 2000, y/h 0.1-0.6; check channel y/h 0.6-0.9, pipe y/R 0.1-0.9, Couette core y/h 0.3-0.7."""
import numpy as np

R = "../../../../../data/"


def load(name):
    rows = [l.split() for l in open(R + name) if l.strip() and not l.lstrip().startswith("%")]
    return np.array([[float(v) for v in r] for r in rows])


def channel():
    a = load("channel_dns/hoyas_jimenez_Re2000.prof")
    y, U, up, vp, wp, uv = a[:, 0], a[:, 2], a[:, 3], a[:, 4], a[:, 5], a[:, 10]
    return y, U, 0.5 * (up**2 + vp**2 + wp**2), -uv, "mirror"


def pipe():
    a = load("pipe_dns/Pipe_profiles_Retau2000.dat")
    Ret = 2000.0 if a[:, 0].max() < 2100 else a[:, 0].max()
    y = a[:, 0] / a[:, 0].max(); U = a[:, 1]
    k = 0.5 * (a[:, 3] + a[:, 4] + a[:, 5]); uv = a[:, 6]
    return y, U, k, np.abs(uv), "mirror"


def couette():
    a = load("couette_dns/Cou2000.16pi.avg.txt")
    y, U, up, vp, wp, uv = a[:, 0], a[:, 2], a[:, 3], a[:, 4], a[:, 5], a[:, 6]
    return y, U, 0.5 * (up**2 + vp**2 + wp**2), -uv, "anti"


def full_line(y, U, mode, n=40001):
    """the line from one wall (0) to the other (2), U on it."""
    Y = np.linspace(0, 2, n)
    Uh = np.interp(np.minimum(Y, 2 - Y), y, U)
    if mode == "anti":
        Uc = np.interp(1.0, y, U)
        Uh = np.where(Y <= 1, Uh, 2 * Uc - Uh)
    V = np.concatenate([[0], np.cumsum(np.abs(np.diff(Uh)))])
    return Y, V


def lengths(Y, V, y0, thr):
    v0 = np.interp(y0, Y, V)
    up = np.interp(v0 + thr, V, Y) if v0 + thr <= V[-1] else 2.0
    dn = np.interp(v0 - thr, V, Y) if v0 - thr >= 0 else 0.0
    return up - y0, y0 - dn


def Lnu_data(y, U, k, tau):
    dU = np.gradient(U, y)
    return tau / np.maximum(dU, 1e-12) / np.sqrt(k)


def model(y, U, k, mode, c, pts):
    Y, V = full_line(y, U, mode)
    lp, lm = np.array([lengths(Y, V, p, c * np.sqrt(np.interp(p, y, k))) for p in pts]).T
    return np.sqrt(lp * lm), np.minimum(lp, lm)


flows = {"channel": channel(), "pipe": pipe(), "couette": couette()}
for nm, (y, U, k, tau, mode) in flows.items():
    print(f"{nm}: points {len(y)}, U_c+ {np.interp(1.0, y, U):.2f}, sqrt(k)+ at y 0.5 {np.sqrt(np.interp(0.5, y, k)):.3f}")
fit_pts = np.linspace(0.1, 0.6, 26)
checks = {"channel y/h 0.6-0.9": ("channel", np.linspace(0.6, 0.9, 16), 0.10),
          "pipe y/R 0.1-0.9": ("pipe", np.linspace(0.1, 0.9, 41), 0.10),
          "Couette core y/h 0.3-0.7": ("couette", np.linspace(0.3, 0.7, 21), 0.15)}
yc, Uc, kc, tc, mc = flows["channel"]
Ld = np.interp(fit_pts, yc, Lnu_data(yc, Uc, kc, tc))
for vi, vname in enumerate(("G (geometric mean)", "M (minimum)")):
    best = None
    for c in np.geomspace(0.05, 20, 400):
        l = model(yc, Uc, kc, mc, c, fit_pts)[vi]
        if np.any(l <= 0):
            continue
        lc = np.mean(np.log(Ld) - np.log(l)); res = np.sqrt(np.mean((np.log(Ld) - np.log(l) - lc) ** 2))
        if best is None or res < best[0]:
            best = (res, c, np.exp(lc))
    res, c, C = best
    print(f"\nvariant {vname}: fit c = {c:.3f}, C = {C:.4f}, rms log residual on the fit range {res:.3f}")
    fails = 0
    for lab, (fl, pts, tol) in checks.items():
        y, U, k, tau, mode = flows[fl]
        L = C * model(y, U, k, mode, c, pts)[vi]; D = np.interp(pts, y, Lnu_data(y, U, k, tau))
        e = L / D - 1; worst = np.max(np.abs(e))
        fails += worst > tol
        print(f"  {lab:26s} max |L_pred/L_data - 1| {worst:.3f} (tol {tol:.2f}) {'FAIL' if worst > tol else 'pass'};"
              f"  at ends {e[0]:+.3f} / {e[-1]:+.3f}")
    print(f"  variant {vname}: {'survives step 1' if fails == 0 else 'fails step 1'}")
