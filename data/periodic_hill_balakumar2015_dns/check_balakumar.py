"""Loader check for data/periodic_hill_balakumar2015_dns (no model is tested).
Run: python -I data/periodic_hill_balakumar2015_dns/check_balakumar.py"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import read_balakumar as r

f = r.field(); x = f["x"][:, 0]; y = f["y"]
assert np.ptp(f["x"], axis=1).max() == 0
yw = y[:, 0]; dyw = y[:, 1] - y[:, 0]
print("field", f["x"].shape, "x %.5f..%.5f, dx %.5f (uniform)" % (x[0], x[-1], np.diff(x).mean()))
print("first-cell height %.2e..%.2e h; height at mid-channel row j=175: dy %.4f..%.4f" %
      (dyw.min(), dyw.max(), (y[:, 176] - y[:, 175]).min(), (y[:, 176] - y[:, 175]).max()))
wx, cf = r.wall("CF.dat")["Lower"]
neg = np.where(cf < 0)[0]
# the longest run of negative cf
runs, start = [], None
for i in range(cf.size + 1):
    if i < cf.size and cf[i] < 0:
        start = i if start is None else start
    elif start is not None:
        runs.append((start, i - 1)); start = None
s0, s1 = max(runs, key=lambda t: t[1] - t[0])
print("lower-wall Cf < 0 (longest run): x %.4f..%.4f (TMR page: separation ~0.233, reattachment ~5.50)" % (wx[s0], wx[s1]))
inb = (x >= wx[s0]) & (x <= wx[s1]); print("field columns inside the bubble: %d" % inb.sum())
rev = f["U"] < 0; hgt = np.where(rev, y - yw[:, None], 0).max(1)
print("max height of U < 0 above the wall: %.3f h at x = %.3f" % (hgt.max(), x[hgt.argmax()]))
print("density range %.4f..%.4f (M 0.2)" % (f["rho"].min(), f["rho"].max()))
P = r.profiles(); B = r.balance()
print("station  dx_field  |U_f-U_p|  |(-uv)_f-(-uv)_p|  k_f/k_p  eps_f/(-Dissip_K.E)  P_f/Prod_K.E  P_k(FD,profile stresses)/P_f  K.E Total/Dissip  Tau_12 Total/Prod")
for xs, p in P.items():
    i = int(np.argmin(abs(x - xs)))
    m = (p["y"] - p["y"][0] > 0.02) & (p["y"] < p["y"][-1] - 0.02)
    kb = B[("K.E", xs)]; ub = B[("Tau_12", xs)]
    kp = 0.5 * (p["uu"] + p["vv"] + p["ww"])
    def med(a, b):
        mm = m & (np.abs(b) > 1e-3 * np.abs(b[m]).max())
        return np.median(a[mm] / b[mm])
    # production from profile stresses and field gradients (x by central differences on the field, periodic)
    U, V = f["U"], f["V"]
    def dx_line(F):  # d/dx along grid line j, then chain rule with dy/dx|_j
        fx = (F[(i + 1) % 800] - F[i - 1]) / (2 * 0.01125)
        yx = (y[(i + 1) % 800] - y[i - 1]) / (2 * 0.01125)
        if i == 0 or i == 799:
            yx = np.gradient(y, x, axis=0)[i]  # periodic wrap of the hill geometry is not linear; avoid wrap
        return fx, yx
    yy = y[i]
    Uy = np.gradient(U[i], yy); Vy = np.gradient(V[i], yy)
    Ux_l, yx = dx_line(U); Vx_l, _ = dx_line(V)
    Ux = Ux_l - yx * Uy; Vx = Vx_l - yx * Vy
    Pfd = -(p["uu"] * Ux + p["uv"] * (Uy + Vx) + p["vv"] * Vy)
    print("%7.3f  %.4f  %.1e  %.1e  %.4f  %.4f  %.4f  %.3f  %.3f  %.3f" % (
        xs, abs(x[i] - xs), np.abs(f["U"][i] - p["U"]).max(), np.abs(f["minus_uv"][i] + p["uv"]).max(), med(f["k"][i], kp),
        med(f["eps"][i], -kb["Dissip"]), med(f["P_k"][i], kb["Prod"]), med(Pfd, f["P_k"][i]),
        np.sqrt((kb["Total"][m] ** 2).mean() / (kb["Dissip"][m] ** 2).mean()),
        np.sqrt((ub["Total"][m] ** 2).mean() / (ub["Prod"][m] ** 2).mean())))
mm = (y - yw[:, None] > 0.05) & (f["k"] > 1e-3)
ret = f["k"][mm] ** 2 * 2800 / f["eps"][mm]
print("Re_t = k^2/(nu eps), nu = 1/2800 (eps is in the units of P_k, U_b^3/h, since the k balance closes), y - y_wall > 0.05 h: median %.0f, 5-95%% %.0f..%.0f"
      % (np.median(ret), *np.percentile(ret, [5, 95])))
