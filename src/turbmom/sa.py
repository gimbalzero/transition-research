"""Spalart-Allmaras (1992/1994, standard constants, no trip terms) for fully developed
parallel flows in wall units: the non-local baseline (eddy viscosity carried by a transport
equation, so turbulence made at one height is diffused to another).

    0 = cb1 S~ nu~ - cw1 fw (nu~/d)^2 + (1/sigma) [ (1/r^m) d/dy( r^m (1 + nu~) dnu~/dy ) + cb2 (dnu~/dy)^2 ]
    (1 + nu_t) dU/dy = tau,   nu_t = nu~ fv1

m = 1 for the pipe (r = Re_tau - y+), 0 for planar flows. d is the wall distance:
y (channel and pipe halves, open channel), and min(y, 2 delta - y) = y on the half domain
too, so all geometries use d = y on [0, delta] with zero flux at y = delta (symmetry
plane, pipe axis or free-slip surface). Couette is antisymmetric in U but symmetric in
nu~, so the same applies. Solved by implicit pseudo-time stepping.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import solve_banded

from . import numerics as _num
from .data import bulk_velocity
from .rans1d import grid

CB1, SIG, CB2, KAP = 0.1355, 2.0 / 3.0, 0.622, 0.41
CW1 = CB1 / KAP**2 + (1 + CB2) / SIG
CW2, CW3, CV1 = 0.3, 2.0, 7.1


def _fv1(chi):
    return chi**3 / (chi**3 + CV1**3)


def solve(geometry, Re_tau, yp=None, iters=30000, dt=None, tol=1e-12, tau=None, init=None):
    """init (R106 warm start; None = the mixing-length-like start): dict(yp, nu) interpolated onto this grid."""
    yp = grid(Re_tau, n=400) if yp is None else np.asarray(yp, float)
    n = len(yp)
    eta = yp / Re_tau
    if tau is None:
        tau = np.ones_like(eta) if geometry == "couette" else 1.0 - eta
    rw = (Re_tau - yp) if geometry == "pipe" else np.ones(n)          # metric r^m
    rw = np.maximum(rw, 1e-12)
    d = np.maximum(yp, 1e-12)
    yf = 0.5 * (yp[1:] + yp[:-1]); rf = (Re_tau - yf) if geometry == "pipe" else np.ones(n - 1)
    dyf = np.diff(yp)
    vol = np.empty(n); vol[1:-1] = 0.5 * (yp[2:] - yp[:-2]); vol[-1] = 0.5 * dyf[-1]; vol[0] = 1.0
    nu = KAP * yp * np.maximum(tau, 0) + 1e-3                         # start: mixing-length-like
    nu[0] = 0.0
    init = _num.take_init("sa.solve") if init is None else init
    if init is not None:
        nu = _num.interp(yp, init["yp"], init["nu"]); nu[0] = 0.0
    iters = _num.cap("sa.solve", iters)
    lr = _num.loop("sa.solve", iters, tol, n_y=len(yp), y1=float(yp[1] - yp[0]), warm=init is not None)
    hit = True
    for it in range(iters):
        chi = nu; fv1 = _fv1(chi); nut = nu * fv1
        S = tau / (1.0 + nut)
        Sabs = np.abs(S)
        fv2 = 1 - chi / (1 + chi * fv1)
        St = np.maximum(Sabs + nu / (KAP**2 * d**2) * fv2, 0.3 * Sabs)
        r = np.minimum(nu / (np.maximum(St, 1e-12) * KAP**2 * d**2), 10.0)
        g = r + CW2 * (r**6 - r)
        fw = g * ((1 + CW3**6) / (g**6 + CW3**6)) ** (1 / 6)
        P = CB1 * St * nu
        Dcoef = CW1 * fw * nu / d**2                                  # destruction = Dcoef * nu (implicit)
        dnu = np.gradient(nu, yp)
        C = CB2 / SIG * dnu**2
        # diffusion operator (1/(r vol)) [ rf (1+nu_f) (nu_{i+1}-nu_i)/dy ]_faces
        kf = rf * (1.0 + 0.5 * (nu[1:] + nu[:-1])) / SIG / dyf
        cfl = dt if dt is not None else 0.2          # larger steps oscillate
        dtl = cfl / (St + 1e-8)                                        # local pseudo-time step
        aw = np.zeros(n); ae = np.zeros(n)
        aw[1:] = kf / (rw[1:] * vol[1:])
        ae[1:-1] = kf[1:] / (rw[1:-1] * vol[1:-1])
        ab = np.zeros((3, n))
        ab[1] = 1.0 / dtl + aw + ae + Dcoef
        ab[2, :-1] = -aw[1:]
        ab[0, 1:] = -ae[:-1]
        rhs = nu / dtl + P + C
        ab[1, 0] = 1.0; rhs[0] = 0.0; ab[0, 1] = 0.0
        new = np.maximum(solve_banded((1, 1), ab, rhs), 0.0)
        if lr is not None:
            Sq = tau / (1.0 + new * _fv1(new))
            lr.value(np.sum(0.5 * (Sq[1:] + Sq[:-1]) * np.diff(yp)))
        if np.max(np.abs(new - nu) / (1.0 + nu)) < tol:
            nu = new
            hit = False
            break
        nu = new
    if lr is not None:
        lr.end(it + 1, hit); lr.done()
    _num.save("sa.solve", yp=yp, nu=nu)
    nut = nu * _fv1(nu)
    S = tau / (1.0 + nut)
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(yp))])
    g = "channel" if geometry == "open_channel" else geometry
    return dict(yp=yp, eta=eta, U=U, S=S, nut=nut, uv=-nut * S, tau=tau,
                Ub=bulk_velocity(g, yp, U, Re_tau), Uc=U[-1], iters=it + 1)
