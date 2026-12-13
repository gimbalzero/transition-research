"""Loader check for data/convdiv_channel_laval_dns (no model is tested). Run: python -I data/convdiv_channel_laval_dns/check_convdiv.py"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from read_convdiv import load, stations, NU

d = load(); x, y = d["x"], d["y"]
print("shape", x.shape, "x range %.4f..%.4f" % (x.min(), x.max()))
assert np.ptp(x, axis=1).max() == 0.0
xs = x[:, 0]; dx = np.diff(xs)
print("subset column spacing dx: min %.4f max %.4f (h = channel half-height at inlet)" % (dx.min(), dx.max()))
yw = y[:, 0]; dyw = y[:, 1] - y[:, 0]; ytop = y[:, -1]
print("first-cell height: min %.2e max %.2e; top of subset (mid grid line) y - y_wall: %.3f..%.3f"
      % (dyw.min(), dyw.max(), (ytop - yw).min(), (ytop - yw).max()))
# separation from the wall gradient
tw = d["dUdy"][:, 0]; neg = np.where(tw < 0)[0]
print("lower wall dU/dy < 0 on %d subset columns, x = %.3f..%.3f" % (neg.size, xs[neg].min(), xs[neg].max()))
s = stations(); n2 = np.where(s["Cf0"] < 0)[0]
print("source wall table: Cf0 < 0 at x = %.3f..%.3f (%d of %d points)" % (s["x"][n2].min(), s["x"][n2].max(), n2.size, s["x"].size))
inb = (xs >= xs[neg].min()) & (xs <= xs[neg].max())
dxb = np.diff(xs[inb])
print("columns inside the wall-reversed region: %d, spacing %.4f..%.4f" % (inb.sum(), dxb.min(), dxb.max()))
# continuity from the DNS gradients (interior)
div = d["dUdx"] + d["dVdy"]; sc = np.sqrt(d["dUdy"] ** 2).mean()
print("continuity |dU/dx + dV/dy| rms / mean|dU/dy|: %.2e" % (np.sqrt((div[:, 1:] ** 2).mean()) / sc))
# the subset can be differentiated: finite differences on the subset against the DNS gradients
def ddy(f):
    return np.gradient(f, axis=1) / np.gradient(y, axis=1)
def ddx(f):  # along grid line i (y varies with x), then chain rule
    fx = np.gradient(f, xs, axis=0); yx = np.gradient(y, xs, axis=0)
    return fx - yx * ddy(f)
for nm, fd, ex in (("dU/dy", ddy(d["U"]), d["dUdy"]), ("dU/dx", ddx(d["U"]), d["dUdx"]),
                   ("dV/dx", ddx(d["V"]), d["dVdx"]), ("dV/dy", ddy(d["V"]), d["dVdy"])):
    sl = (slice(2, -2), slice(2, -2))
    e = fd[sl] - ex[sl]
    print("FD on subset vs DNS %s: rms err / rms value %.3f" % (nm, np.sqrt((e ** 2).mean() / (ex[sl] ** 2).mean())))
# budget closure (as stored: 0 = P + T + PS + PD + DV - EPS - C)
for c in ("k", "uv"):
    r = d[f"{c}_P"] + d[f"{c}_T"] + d[f"{c}_PS"] + d[f"{c}_PD"] + d[f"{c}_DV"] - d[f"{c}_EPS"] - d[f"{c}_C"]
    sl = (slice(None), slice(2, None))
    scale = np.sqrt((d[f"{c}_EPS"][sl] ** 2).mean()) if c == "k" else np.sqrt((d[f"{c}_P"][sl] ** 2).mean())
    print("%s budget residual rms / rms(%s): %.3f" % (c, "EPS" if c == "k" else "P", np.sqrt((r[sl] ** 2).mean()) / scale))
print("k_PS (trace of pressure strain) rms / rms(k_P): %.2e" % (np.sqrt((d["k_PS"] ** 2).mean() / (d["k_P"] ** 2).mean())))
k = 0.5 * (d["uu"] + d["vv"] + d["ww"]); eps = d["k_EPS"]
print("k_EPS vs half-trace of eps_ij: max diff %.2e" % np.abs(eps - 0.5 * (d["uu_EPS"] + d["vv_EPS"] + d["ww_EPS"])).max())
mask = (y - yw[:, None] > 0.05) & (k > 1e-4)
ret = k[mask] ** 2 / (NU * eps[mask])
print("Re_t = k^2/(nu eps) for y - y_wall > 0.05: median %.0f, 5-95%% %.0f..%.0f" % (np.median(ret), *np.percentile(ret, [5, 95])))
print("min eps %.3e (must be >= 0)" % eps.min())
