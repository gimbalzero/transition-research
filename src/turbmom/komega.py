"""Wilcox k-omega (1988 constants; optional 2006 cross-diffusion) for fully developed
parallel flows in wall units, same conventions as sa.py (half domain, zero flux at y = delta,
pipe metric r^m).

    0 = nu_t S^2 - b* k w + (1/r^m) d/dy[r^m (1 + s* nu_t) dk/dy]
    0 = a (w/k) nu_t S^2 - b w^2 + (1/r^m) d/dy[r^m (1 + s nu_t) dw/dy] + CD
    nu_t = k / w,   (1 + nu_t) S = tau

Wall: k = 0, w = 6/(b y1^2) at the first node off the wall (Wilcox's smooth-wall value).
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import solve_banded

from . import numerics as _num
from .data import bulk_velocity
from .rans1d import grid

W88 = dict(a=5 / 9, b=3 / 40, bs=0.09, s=0.5, ss=0.5, sd=0.0)
W06 = dict(a=13 / 25, b=0.0708, bs=0.09, s=0.5, ss=0.6, sd=0.125)


def _solve_tri(lo, di, up, rhs):
    n = len(di)
    ab = np.zeros((3, n)); ab[0, 1:] = up[:-1]; ab[1] = di; ab[2, :-1] = lo[1:]
    return solve_banded((1, 1), ab, rhs)


def solve(geometry, Re_tau, yp=None, model="1988", iters=40000, cfl=0.5, tol=1e-10, tau=None, init=None):
    """init (R106 warm start; None = the mixing-length start): dict(yp, k, w) interpolated onto this grid."""
    c = W88 if model == "1988" else W06
    yp = grid(Re_tau, n=400, yp_first=0.05) if yp is None else np.asarray(yp, float)
    n = len(yp); eta = yp / Re_tau
    if tau is None:
        tau = np.ones_like(eta) if geometry == "couette" else 1.0 - eta
    rw = np.maximum((Re_tau - yp) if geometry == "pipe" else np.ones(n), 1e-12)
    yf = 0.5 * (yp[1:] + yp[:-1]); rf = (Re_tau - yf) if geometry == "pipe" else np.ones(n - 1)
    dyf = np.diff(yp)
    vol = np.empty(n); vol[1:-1] = 0.5 * (yp[2:] - yp[:-2]); vol[-1] = 0.5 * dyf[-1]; vol[0] = 1.0
    sn = c.get("sn", 1.0)   # sketch option (absent = 1.0 = unchanged): molecular-viscosity coefficient in the omega diffusion
    w_wall = 6.0 * sn / (c["b"] * yp[1] ** 2)
    # start from a mixing-length state
    l = 0.41 * yp * (1 - np.exp(-yp / 26)) * np.sqrt(np.maximum(tau, 0.02))
    S0 = np.maximum(tau, 1e-3) / (1 + l**2)
    k = np.maximum(l**2 * S0**2 / np.sqrt(c["bs"]), 1e-8); k[0] = 0.0
    w = np.maximum(np.sqrt(k) / (c["bs"] ** 0.25 * np.maximum(l, 1e-3)), 1e-6)
    w[:2] = w_wall
    init = _num.take_init("komega.solve") if init is None else init
    if init is not None:
        k = _num.interp(yp, init["yp"], init["k"]); w = _num.interp(yp, init["yp"], init["w"])
        k[0] = 0.0; w[:2] = w_wall
    iters = _num.cap("komega.solve", iters)
    lr = _num.loop("komega.solve", iters, tol, n_y=len(yp), y1=float(yp[1] - yp[0]), warm=init is not None)
    hit = True
    for it in range(iters):
        nut = k / w
        S = tau / (1 + nut)
        P = nut * S**2
        kold, wold = k.copy(), w.copy()
        dt = cfl / (c["bs"] * w + np.abs(S) + 1e-12)
        # k equation
        kf = rf * (1 + c["ss"] * 0.5 * (nut[1:] + nut[:-1])) / dyf
        aw = np.zeros(n); ae = np.zeros(n)
        aw[1:] = kf / (rw[1:] * vol[1:]); ae[1:-1] = kf[1:] / (rw[1:-1] * vol[1:-1])
        di = 1 / dt + aw + ae + c["bs"] * w
        rhs = k / dt + P
        lo, up = -aw, -ae
        di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
        k = np.maximum(_solve_tri(lo, di, up, rhs), 1e-14); k[0] = 0.0
        # omega equation
        nut = k / w
        kf = rf * (sn + c["s"] * 0.5 * (nut[1:] + nut[:-1])) / dyf
        aw[1:] = kf / (rw[1:] * vol[1:]); ae[1:-1] = kf[1:] / (rw[1:-1] * vol[1:-1])
        cd = c["sd"] / w * np.maximum(np.gradient(k, yp) * np.gradient(w, yp), 0.0)
        di = 1 / dt + aw + ae + c["b"] * w
        rhs = w / dt + c["a"] * S**2 + cd
        lo, up = -aw, -ae
        di[:2], up[:2], rhs[:2] = 1.0, 0.0, w_wall
        lo[1] = 0.0
        w = np.maximum(_solve_tri(lo, di, up, rhs), 1e-10)
        ch = max(np.max(np.abs(k - kold) / (np.abs(k) + 1e-6)), np.max(np.abs(w - wold) / w))
        if lr is not None:
            Sq = tau / (1 + np.concatenate([[0.0], (k / w)[1:]]))
            lr.value(np.sum(0.5 * (Sq[1:] + Sq[:-1]) * np.diff(yp)))
        if ch < tol:
            hit = False
            break
    if lr is not None:
        lr.end(it + 1, hit); lr.done()
    _num.save("komega.solve", yp=yp, k=k, w=w)
    nut = k / w; nut[0] = 0.0
    S = tau / (1 + nut)
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(yp))])
    g = "channel" if geometry == "open_channel" else geometry
    return dict(yp=yp, eta=eta, U=U, S=S, nut=nut, k=k, w=w, uv=-nut * S, tau=tau,
                Ub=bulk_velocity(g, yp, U, Re_tau), Uc=U[-1], iters=it + 1)
