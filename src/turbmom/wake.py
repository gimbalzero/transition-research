"""Result 47: the plane wake marched from its trailing edge (new module; nothing else changes).

Full thin-layer equations (not the small-deficit form), units nu = 1, U_e = 1, zero pressure gradient,
on the half plane y >= 0 with a symmetry line at y = 0:

    u u_x + v u_y = d/dy[(1 + nu_t) u_y],   u_x + v_y = 0,   u_y(0) = v(0) = 0,  u(inf) = 1.

Equilibrium eddy viscosity after the trailing edge: Result 18's free-shear reading,
l = kappa H(edges) with the edges at +-c x the height where the deficit 1 - u has fallen to 1% of its
centreline value, nu_eq = l^2 |u_y|.  Optional history (Result 41, exactly the wall-jet form of
walljet._history_update):

    ('sigma', lam):  u s_x + v s_y = (s_eq - s)/T,  s_eq = nu_eq |u_y|,  T = lam l / sqrt(s + |u_y|),
                     nu_t = l sqrt(s)
    ('sigma_sf', lam):  as 'sigma', but l = kappa H(edges) (s / s_max)^p  (Result 47 rule B3: the
                     stress factor evaluated with the carried, centreline-inclusive intensity)

The march starts from a given profile (u0, s0); s0 is the carried intensity (the boundary layer's
own turbulent stress nu_t |u_y| when started from a principle boundary layer).
"""
from __future__ import annotations

import numpy as np

from .bl import _tridiag_solve
from .freeshear import KAPPA, C_EDGE, P_STRESS


def _coeffs(y, k):
    """d/dy(k du/dy) with a symmetry (Neumann) condition at y[0] (ghost node mirrored)."""
    dyf = np.diff(y); kf = 0.5 * (k[1:] + k[:-1]) / dyf
    vol = np.zeros_like(y); vol[1:-1] = 0.5 * (y[2:] - y[:-2]); vol[0] = 0.5 * (y[1] - y[0])
    aw = np.zeros_like(y); ae = np.zeros_like(y)
    aw[1:-1] = kf[:-1] / vol[1:-1]; ae[1:-1] = kf[1:] / vol[1:-1]
    ae[0] = kf[0] / vol[0]
    return aw, ae


def _upwind(v, y):
    cw = np.zeros_like(y); ce = np.zeros_like(y)
    dm = np.zeros_like(y); dp = np.zeros_like(y)
    dm[1:-1] = y[1:-1] - y[:-2]; dp[1:-1] = y[2:] - y[1:-1]
    pos = v > 0
    cw[1:-1] = np.where(pos[1:-1], v[1:-1] / dm[1:-1], 0.0)
    ce[1:-1] = np.where(~pos[1:-1], -v[1:-1] / dp[1:-1], 0.0)
    return cw, ce


def scales(y, u):
    """U0 (centreline deficit), y_1/2, y_1% of the deficit 1 - u."""
    d = 1.0 - u; U0 = max(d[0], 1e-14); g = d / U0
    j = int(np.argmax(g < 0.5)); yh = float(np.interp(0.5, [g[j], g[j - 1]], [y[j], y[j - 1]]))
    j = int(np.argmax(g < 0.01)); y1 = float(np.interp(0.01, [g[j], g[j - 1]], [y[j], y[j - 1]])) if j > 0 else y[-1]
    return U0, yh, y1


def length(y, u, c=C_EDGE, kappa=KAPPA):
    """Result 18: kappa H(edges), edges at +-c y_1% (the eddies cross the centre line)."""
    _, _, y1 = scales(y, u)
    ye = c * y1
    d1, d2 = np.maximum(ye - y, 0.0), ye + y
    return kappa * d1 * d2 / np.maximum(d1 + d2, 1e-30)


def march(y, u0, s0, x_end, history=None, dx_frac=0.01, x_first=1.0, picard=60, ptol=1e-9,
          record=None, c=C_EDGE, kappa=KAPPA, p=P_STRESS, nut_rule=None):
    """March from the trailing edge (x = 0) to x_end.  history: None (Result 18, local) or
    ('sigma' | 'sigma_sf', lam).  dx = dx_frac (x + x_first).  record: x values at which to store
    scales and peaks.  nut_rule: optional callable (y, u, l) -> nu_t for a local rule (B2)."""
    n = len(y); u = u0.copy(); v = np.zeros(n); s = s0.copy()
    rec = sorted(record or []); out = []
    x = 0.0
    nut = None
    while x < x_end:
        dx = min(dx_frac * (x + x_first), x_end - x + 1e-12)
        uo = u.copy(); so = s.copy()
        if nut is None:
            nut = np.zeros(n)
        for it in range(picard):
            up_ = u.copy()
            aw, ae = _coeffs(y, 1.0 + nut)
            cw, ce = _upwind(v, y)
            ux = np.maximum(uo, 1e-4) / dx
            di = ux + aw + ae + cw + ce
            lo = -(aw + cw); upc = -(ae + ce)
            rhs = ux * uo
            di[-1], lo[-1], rhs[-1] = 1.0, 0.0, 1.0
            u = _tridiag_solve(lo, di, upc, rhs)
            u = np.minimum(u, 1.0)
            S = np.abs(np.gradient(u, y)); S[0] = 0.0
            l = length(y, u, c, kappa)
            if history is None:
                neq = l**2 * S if nut_rule is None else nut_rule(y, u, l)
                snew = neq * S
            else:
                kind, lam = history
                if kind == "sigma_sf":
                    sm = max(so.max(), 1e-300)
                    l = l * np.clip(so / sm, 0.0, 1.0) ** p
                seq = l**2 * S**2
                uT = np.sqrt(so + S)
                T = lam * np.maximum(l, 1e-30) / np.maximum(uT, 1e-30)
                dq = np.zeros(n); dm = np.diff(so)
                dq[1:-1] = np.where(v[1:-1] > 0, dm[:-1] / np.diff(y)[:-1], dm[1:] / np.diff(y)[1:])
                snew = np.maximum((uo / dx * so + seq / T - v * dq) / (uo / dx + 1.0 / T), 0.0)
                snew[-1] = 0.0
                neq = l * np.sqrt(snew)
            nut = 0.5 * nut + 0.5 * neq if it else neq
            if np.max(np.abs(u - up_)) < ptol:
                break
        s = snew
        dudx = (u - uo) / dx
        v = -np.concatenate([[0.0], np.cumsum(0.5 * (dudx[1:] + dudx[:-1]) * np.diff(y))])
        x += dx
        while rec and x >= rec[0]:
            xr = rec.pop(0)
            U0, yh, y1 = scales(y, u)
            tau = (1.0 + nut) * np.abs(np.gradient(u, y))
            th = 2.0 * np.trapezoid(u * (1.0 - u), y)
            out.append(dict(x=x, U0=U0, yh=yh, y1=y1, theta=th, tau_max=float(tau.max()),
                            sig_max=float(s.max()), sig0=float(s[0]), nut0=float(nut[0]),
                            nut_mid=float(np.interp(yh, y, nut))))
    return out, dict(y=y, u=u, s=s, nut=nut)
