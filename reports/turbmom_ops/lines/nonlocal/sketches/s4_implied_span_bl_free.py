"""Sketch S4 of line `nonlocal` (SCREEN-GRADE). Implied window half-width in the BL and free shear; candidate scales."""
import sys, pathlib, importlib.util
import numpy as np
from scipy.special import erf

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import load_all  # noqa: E402
spec = importlib.util.spec_from_file_location("s3", HERE / "s3_implied_span.py")
src = open(HERE / "s3_implied_span.py").read().split('print("PART A')[0]
ns = {"__file__": str(HERE / "s3_implied_span.py")}
exec(compile(src, "s3", "exec"), ns)
Win, KAP, channel_case = ns["Win"], ns["KAP"], ns["channel_case"]
c = KAP ** 2


def implied(W, y, target, smax):
    s = np.geomspace(1e-4, smax, 4000)
    v = W.nut(y, s, c)
    j = np.nonzero(v >= target)[0]
    return np.nan if len(j) == 0 else s[j[0]]


def scales(yv, U, y0):
    dU = np.gradient(U, yv); d2 = np.gradient(dU, yv)
    dw = (U.max() - U.min()) / np.abs(dU).max()
    vk = np.abs(dU / np.where(np.abs(d2) > 1e-14, d2, 1e-14))
    return dw, np.interp(y0, yv, vk)


def report(name, yv, U, tau, nut_t, W, zeros, smax):
    dw, _ = scales(yv, U, yv[0])
    m = tau > 0.3 * tau.max()
    rows = []
    for y0, nt in zip(yv[m][:: max(1, m.sum() // 12)], nut_t[m][:: max(1, m.sum() // 12)]):
        s = implied(W, y0, nt, smax)
        dz = np.min(np.abs(np.asarray(zeros) - y0))
        rows.append((y0, s, s / dw, s / dz, s / scales(yv, U, y0)[1]))
    r = np.array(rows)
    def spread(col):
        v = r[:, col][np.isfinite(r[:, col])]
        return "%.3f-%.3f (max/min %.2f)" % (v.min(), v.max(), v.max() / v.min())
    print("%-18s s/d_omega %s | s/d_zero %s | s/l_vK %s" % (name, spread(2), spread(3), spread(4)))
    return r


print("c = kappa^2; stress-carrying part (tau > 0.3 peak)")
ch = {p.name: p for p in load_all(include_bl=True)}
W, yp, nut, h = channel_case(ch["channel2000"])
tau = 1 - yp / h
U = ch["channel2000"].U
report("channel 2000", yp[yp > 30], U[yp > 30], tau[yp > 30], nut[yp > 30], W, [0.0, h], 2 * h)
for nm in ("bl1270", "bl493"):
    p = ch[nm]
    yv, Uv = p.yp, p.U
    dU = np.gradient(Uv, yv)
    tt = p.meta["tau"] if np.ndim(p.meta["tau"]) else np.full_like(yv, p.meta["tau"])
    ntt = (tt - dU) / np.maximum(dU, 1e-12)
    Wb = Win(yv, Uv, walls=(True, False), pad=5 * yv[-1])
    keep = (yv > 30) & (dU > 1e-6)
    report("BL " + nm, yv[keep], Uv[keep], tt[keep], ntt[keep], Wb, [0.0], 4 * yv[-1])

xi = np.linspace(0, 6, 60001)
fg = np.exp(-np.log(2) * xi ** 2); dfg = np.gradient(fg, xi)
Fp = np.r_[0, np.cumsum(0.5 * (fg[1:] + fg[:-1]) * np.diff(xi))]
Gr = np.r_[0, np.cumsum(0.5 * ((xi * fg)[1:] + (xi * fg)[:-1]) * np.diff(xi))]
full = np.r_[-xi[::-1], xi[1:]]; ff = np.r_[fg[::-1], fg[1:]]
Wg = Win(full, ff, walls=(False, False), pad=50.0)
sel = slice(200, 30000)
for nm, S, tau in (("plane jet", 0.105, 0.5 * 0.105 * fg * Fp), ("round jet", 0.094, 0.094 * Gr * fg / np.maximum(xi, 1e-9)),
                   ("plane wake", 0.0825, 0.0825 * xi * fg)):
    nt = tau / np.maximum(np.abs(dfg), 1e-30)
    report(nm, xi[sel], fg[sel], tau[sel], nt[sel], Wg, [0.0], 40.0)
ym = np.linspace(-6, 6, 60001); um = 0.5 * erf(np.sqrt(np.pi) * ym)
Wm = Win(ym, um, walls=(False, False), pad=50.0)
num = 0.085 / 1.0226 / (2 * np.pi)
dm = np.gradient(um, ym); taum = num * dm
report("mixing layer", ym[20000:40000], um[20000:40000], taum[20000:40000], np.full(20000, num), Wm, [-1e9], 40.0)
