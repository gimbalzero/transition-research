"""Sketch S3 of line `nonlocal` (SCREEN-GRADE: nothing here is evidence). Declared in ../STATE.md before running.

Window operator: nu_t = c (w/2) sigma_U(y; s), window [y-s, y+s] cut at walls (w its length), sigma_U the standard
deviation of U over the window. Part A: the span s_imp that reproduces the DNS nu_t with c = kappa^2 (pure log layer,
wall-attached window). Part B: the fastest-turnover span s*(gamma) and its nu_t against the DNS and the free-shear
needs.
"""
import sys, pathlib
import numpy as np
from scipy.special import erf

ROOT = pathlib.Path(__file__).resolve().parents[5]
sys.path.insert(0, str(ROOT / "src"))
from turbmom.data import load_all  # noqa: E402

KAP = 0.40


class Win:
    """sigma_U over windows on a profile U(y) given on [lo, hi]; beyond a free end U is held constant (outer stream);
    at a wall end the window is cut."""

    def __init__(self, y, U, walls=(True, True), pad=0.0):
        y = np.asarray(y, float); U = np.asarray(U, float)
        if pad > 0:   # free ends: extend with constant U
            if not walls[0]:
                y = np.r_[y[0] - pad, y]; U = np.r_[U[0], U]
            if not walls[1]:
                y = np.r_[y, y[-1] + pad]; U = np.r_[U, U[-1]]
        # fine grid: geometric near both ends plus uniform
        L = y[-1] - y[0]
        g = np.geomspace(1e-6 * L, 0.5 * L, 6000)
        yf = np.unique(np.r_[y[0] + g, y[-1] - g, np.linspace(y[0], y[-1], 20001), y])
        Uf = np.interp(yf, y, U)
        self.y, self.lo, self.hi = yf, yf[0], yf[-1]
        self.I1 = np.r_[0, np.cumsum(0.5 * (Uf[1:] + Uf[:-1]) * np.diff(yf))]
        # exact integral of U^2 for piecewise-linear U
        a, b = Uf[:-1], Uf[1:]
        self.I2 = np.r_[0, np.cumsum((a * a + a * b + b * b) / 3 * np.diff(yf))]

    def sig(self, y, s):
        a = np.maximum(y - s, self.lo); b = np.minimum(y + s, self.hi)
        w = b - a
        m1 = (np.interp(b, self.y, self.I1) - np.interp(a, self.y, self.I1)) / w
        m2 = (np.interp(b, self.y, self.I2) - np.interp(a, self.y, self.I2)) / w
        return np.sqrt(np.maximum(m2 - m1 * m1, 0)), w

    def nut(self, y, s, c):
        sg, w = self.sig(y, s)
        return c * 0.5 * w * sg

    def sstar(self, y, gamma, smax, smin):
        s = np.geomspace(smin, smax, 1500)
        sg, w = self.sig(y, s)
        Om = sg / (0.5 * w)
        ok = np.nonzero(Om >= (1 - gamma) * Om.max())[0]
        return s[ok[-1]]


def channel_case(p):
    h = p.Re_tau
    yp, U = p.yp, p.U
    tau = 1 - yp / h
    dU = np.gradient(U, yp)
    nut = (tau - dU) / dU                      # DNS nu_t+ from total stress (exact for a channel)
    yy = np.r_[yp, 2 * h - yp[::-1][1:]]; UU = np.r_[U, U[::-1][1:]]
    return Win(yy, UU, walls=(True, True)), yp, nut, h


def implied_span(W, y, target, c, smax):
    s = np.geomspace(1e-4 * y, smax, 3000)
    v = W.nut(y, s, c)
    j = np.nonzero(v >= target)[0]
    return np.nan if len(j) == 0 else s[j[0]]


print("PART A: implied span s_imp/y (c = kappa^2 = %.3f), channels" % KAP ** 2)
etas = np.array([0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
print("%-12s" % "eta", " ".join("%6.2f" % e for e in etas))
cases = {p.name: p for p in load_all() if p.geometry == "channel"}
for nm in ("channel550", "channel2000", "channel4179"):
    W, yp, nut, h = channel_case(cases[nm])
    out = []
    for e in etas:
        y = e * h
        out.append(implied_span(W, y, np.interp(y, yp, nut), KAP ** 2, 2 * h) / y)
    print("%-12s" % nm, " ".join("%6.2f" % v for v in out))
    # also the y+ = 30-100 band
    print("%-12s" % "  y+30/60/100", " ".join("%6.2f" % (implied_span(W, yy, np.interp(yy, yp, nut), KAP ** 2, 2 * h) / yy)
                                            for yy in (30, 60, 100)))

print("\nPART B: fastest-turnover span s*; nu_t(model)/nu_t(DNS) at eta, c = kappa^2 (1 - gamma)")
for gamma in (0.02, 0.05, 0.1, 0.2):
    c = KAP ** 2 * (1 - gamma)
    for nm in ("channel2000", "channel4179"):
        W, yp, nut, h = channel_case(cases[nm])
        r, ss = [], []
        for e in etas:
            y = e * h
            s = W.sstar(y, gamma, 2 * h, 1e-3 * y)
            r.append(W.nut(y, s, c) / np.interp(y, yp, nut)); ss.append(s / y)
        print("g=%.2f %-12s ratio " % (gamma, nm) + " ".join("%5.2f" % v for v in r))
        print("g=%.2f %-12s s*/y  " % (gamma, nm) + " ".join("%5.2f" % v for v in ss))
    # log-layer check
    W, yp, nut, h = channel_case(cases["channel4179"])
    print("   log layer y+ 50/100/200 ratio:", " ".join("%5.2f" % (W.nut(yy, W.sstar(yy, gamma, 2 * h, 1e-3 * yy), c) / np.interp(yy, yp, nut)) for yy in (50, 100, 200)))

# ---------------- free shear on similarity shapes ----------------
print("\nFREE SHEAR: required nu_t/(Us delta_omega), stress-weighted, from the benchmark bands (exact momentum identities)")
xi = np.linspace(0, 6, 60001)
fg = np.exp(-np.log(2) * xi ** 2); dfg = np.gradient(fg, xi)
Fp = np.r_[0, np.cumsum(0.5 * (fg[1:] + fg[:-1]) * np.diff(xi))]
Gr = np.r_[0, np.cumsum(0.5 * ((xi * fg)[1:] + (xi * fg)[:-1]) * np.diff(xi))]
dw = 1 / np.abs(dfg).max()                     # delta_omega / b


def wavg(tau, nut):
    m = tau > 1e-6 * tau.max()
    return np.sum(tau[m] * nut[m]) / np.sum(tau[m])


need = {}
for nm, (lo, hi), shape in (("plane jet", (0.100, 0.110), "pj"), ("round jet", (0.086, 0.102), "rj"),
                            ("plane wake", (0.060, 0.105), "w")):
    vals = []
    for S in (lo, hi):
        tau = {"pj": 0.5 * S * fg * Fp, "rj": S * Gr * fg / np.maximum(xi, 1e-9), "w": S * xi * fg}[shape]
        nut_b = tau / np.maximum(np.abs(dfg), 1e-30)        # nu_t/(Us b)
        vals.append(wavg(tau, nut_b) / dw)
    need[nm] = vals
    print("  %-11s %.4f - %.4f" % (nm, *vals))
need["mixing layer"] = [0.06 / 1.0226 / (2 * np.pi), 0.11 / 1.0226 / (2 * np.pi)]
print("  %-11s %.4f - %.4f" % ("mixing layer", *need["mixing layer"]))

print("\nmodel nu_t/(Us delta_omega), stress-weighted, c = kappa^2 (1 - gamma); free ends held at the stream value")
for gamma in (0.02, 0.05, 0.1, 0.2):
    c = KAP ** 2 * (1 - gamma)
    res = {}
    # jets and wake: Gaussian on [-6, 6] b (plane); round jet uses the same radial line, mirrored through the axis
    full = np.r_[-xi[::-1], xi[1:]]; ff = np.r_[fg[::-1], fg[1:]]
    W = Win(full, ff, walls=(False, False), pad=50.0)
    pts = np.linspace(0.02, 3.0, 150)
    tauP = np.interp(pts, xi, 0.5 * fg * Fp); tauW = np.interp(pts, xi, xi * fg)
    tauR = np.interp(pts, xi, Gr * fg / np.maximum(xi, 1e-9))
    nm_ = np.array([W.nut(y, W.sstar(y, gamma, 40.0, 1e-3), c) for y in pts]) / dw
    res["plane jet"] = wavg(tauP, nm_); res["round jet"] = wavg(tauR, nm_); res["plane wake"] = wavg(tauW, nm_)
    # mixing layer: erf, delta_omega = 1 (U from -1/2 to 1/2)
    ym = np.linspace(-6, 6, 60001); um = 0.5 * erf(np.sqrt(np.pi) * ym)
    Wm = Win(ym, um, walls=(False, False), pad=50.0)
    pm = np.linspace(-2, 2, 161); tm = np.exp(-np.pi * pm ** 2)
    res["mixing layer"] = wavg(tm, np.array([Wm.nut(y, Wm.sstar(y, gamma, 40.0, 1e-3), c) for y in pm]))
    line = []
    for k, v in res.items():
        lo, hi = need[k]
        line.append("%s %.4f (%s)" % (k, v, "ok" if lo <= v <= hi else ("low" if v < lo else "high")))
    print("g=%.2f " % gamma + " | ".join(line), "| wake/jet nu ratio %.2f" % (res["plane wake"] / res["plane jet"]))
