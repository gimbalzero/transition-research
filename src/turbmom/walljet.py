"""Plane turbulent wall jet in still surroundings, marched with the principle unchanged
(the boundary-layer form: wall and turbulent edge are the two bounding surfaces).

    u u_x + v u_y = d/dy[(1 + nu_t) u_y]      (nu = 1; no pressure gradient)
    l = kappa y (1 - exp(-y+ sqrt(tau)/A)) * min(tau^p, 1 - y/(c delta_e)),  nu_t = l^2 |u_y|

tau = |total stress| / tau_w (the stress changes sign near the velocity maximum and exceeds
tau_w in the outer layer, where the edge cap then governs). delta_e = the outer height
where u = 0.01 U_m (the delta99 analogue). Constants frozen from src/turbmom/principle.py.
"""
from __future__ import annotations

import numpy as np

from .bl import _convection, _diffusion, _tridiag_solve
from .principle import CONST


def edge(y, u, frac):
    """Outer height where u falls to frac * U_m."""
    im = int(np.argmax(u)); um = u[im]
    j = im + int(np.argmax(u[im:] < frac * um))
    return float(np.interp(frac * um, [u[j], u[j - 1]], [y[j], y[j - 1]])), float(y[im]), float(um)


def nut_principle(y, u, nut_prev, const=None, s=0.5, conv=None, outer=None, alpha=None):
    """conv: u u_x + v u_y; if given, the stress comes from the momentum balance,
    tau(y) = tau_w + int_0^y conv dy (as in parallel flows, where tau is set by the forcing);
    otherwise from the eddy viscosity itself, (1 + nu_t) u_y (self-referential).

    outer (Result 36; None = the principle unchanged): rule for the free stress region above the
    zero-stress height y0 (first sign change of the balance stress; y_m before a balance exists)
    up to the edge Ye = c delta_e, width W = Ye - y0.  Below y0 nothing changes.
      'region'  kappa_f (y - y0)(Ye - y)/(Ye - y0)      (alpha = kappa_f, default kappa)
      'cap'     min(principle, kappa W / 4)                (alpha = kappa_f rescales it)
      'uniform' alpha W                                  (default alpha = kappa / 4)
      'stress'  kappa y (1 - y/Ye) (|tau| / max_outer |tau|)^p   (alpha = kappa_f)"""
    k = {**CONST, **(const or {})}
    S = np.gradient(u, y)
    tw = max(S[0], 1e-12); ut = np.sqrt(tw)
    if conv is None:
        tau = np.abs((1.0 + nut_prev) * S) / tw
    else:
        tb = tw + np.concatenate([[0.0], np.cumsum(0.5 * (conv[1:] + conv[:-1]) * np.diff(y))])
        tau = np.abs(tb) / tw
    de, _, _ = edge(y, u, 0.01)
    F = np.minimum(np.maximum(tau, 1e-12) ** k["p"], np.maximum(1.0 - y / (k["c"] * de), 0.0))
    yp = y * ut
    l = k["kappa"] * y * (1 - np.exp(-yp * np.maximum(tau, 1e-12) ** s / k["A"])) * F
    if outer is not None:
        Ye = k["c"] * de
        if conv is None:
            y0 = y[int(np.argmax(u))]
        else:
            j = int(np.argmax(tb <= 0.0))
            y0 = float(np.interp(0.0, [tb[j], tb[j - 1]], [y[j], y[j - 1]])) if j > 0 else y[int(np.argmax(u))]
        W = max(Ye - y0, 1e-12)
        out = (y >= y0) & (y < Ye)
        if outer == "region":
            lo = (k["kappa"] if alpha is None else alpha) * (y - y0) * (Ye - y) / W
        elif outer == "cap":
            lo = np.minimum(l, k["kappa"] * W / 4) * (1.0 if alpha is None else alpha / k["kappa"])
        elif outer == "uniform":
            lo = np.full_like(y, (k["kappa"] / 4 if alpha is None else alpha) * W)
        elif outer == "stress":
            t_out = np.where(out, tau, 0.0)
            lo = (k["kappa"] if alpha is None else alpha) * y * np.maximum(1 - y / Ye, 0) \
                * (t_out / max(t_out.max(), 1e-30)) ** k["p"]
        else:
            raise ValueError(outer)
        l = np.where(out, lo, np.where(y >= Ye, 0.0, l))
    return l**2 * np.abs(S)


def march(y, u0, x_end, dx_frac=0.04, picard=40, ptol=1e-8, const=None, nrec=60, balance=True,
          outer=None, alpha=None):
    n = len(y); u = u0.copy(); v = np.zeros(n)
    nut = nut_principle(y, u, np.zeros(n), const, outer=outer, alpha=alpha)
    for _ in range(30):
        nut = 0.5 * nut + 0.5 * nut_principle(y, u, nut, const, outer=outer, alpha=alpha)
    x = 0.0; hist = []
    xrec = np.geomspace(x_end / 200, x_end, nrec); ir = 0
    while x < x_end:
        yh, ym, um = edge(y, u, 0.5)
        dx = dx_frac * yh
        uo = u.copy()
        for _ in range(picard):
            up_ = u.copy()
            aw, ae = _diffusion(y, 1.0 + nut)
            cw, ce = _convection(v, y)
            ux = np.maximum(uo, 1e-6 * um) / dx
            di = ux + aw + ae + cw + ce
            lo = -(aw + cw); up = -(ae + ce)
            rhs = ux * uo
            di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
            di[-1], lo[-1], rhs[-1] = 1.0, 0.0, 0.0
            u = _tridiag_solve(lo, di, up, rhs)
            conv = (u * (u - uo) / dx + v * np.gradient(u, y)) if balance else None
            nut = 0.5 * nut + 0.5 * nut_principle(y, u, nut, const, conv=conv, outer=outer, alpha=alpha)
            if np.max(np.abs(u - up_)) < ptol * um:
                break
        dudx = (u - uo) / dx
        v = -np.concatenate([[0.0], np.cumsum(0.5 * (dudx[1:] + dudx[:-1]) * np.diff(y))])
        x += dx
        while ir < nrec and x >= xrec[ir]:
            yh, ym, um = edge(y, u, 0.5)
            tw = (u[1] - u[0]) / (y[1] - y[0])
            M = np.trapezoid(u**2, y)
            hist.append(dict(x=x, yh=yh, ym=ym, um=um, cf=2 * tw / um**2, Rem=um * yh, M=M))
            ir += 1
    return hist, dict(y=y, u=u, nut=nut)
