"""Result 88: the D7 k-L rule marched in a developing boundary layer (new module; no existing default changes).

Thin-layer momentum and continuity exactly as `bl.march` (nu = 1; backward Euler in x, conservative second order in
y, upwind wall-normal convection, Picard iterations per step, v lagged one station; U_e(x) optional).
Turbulence (reports/turbmom_derivations.md D4, D6, D7; reports/turbmom_results/R88.md):

  outer (y+ >= Y0):  u k_x + v k_y = d/dy[(1 + nu_t/sigma_k) k_y] + nu_t S^2 - C_D k^1.5 / (2 L)
                     nu_t = C sqrt(k) L,   1/L^2 = 1/(LW y)^2 + 1/W^2,   LW = kappa / (C sqrt(k+_log)),
                     k+_log = sqrt(2 / (C C_D)),
                     W = int (1 + nu_t) du/dy dy / max of that stress  (previous station: lagged)
                     a1 (option, R88 candidate B; None = off): nu_t = min(C sqrt(k) L, a1 k / |S|)
  inner (y+ < Y0):   nu_t = l^2 |S|,  l = kappa y (1 - exp(-y+/A))      (the principle's damping, D4)
  interface:         k = k+_log x total stress at the first node with y+ >= Y0 (Dirichlet, D4)
  free stream:       k = kinf U_e^2 (Dirichlet at the top)
"""
from __future__ import annotations

import numpy as np

from . import bl

D7 = dict(C=0.1374, CD=0.8371, sk=1.0, kappa=0.401, A=25.2, Y0=60.0, eps_ratio=2.0, n=2.0)


def consts(**kw):
    c = dict(D7, **kw)
    c["CK"] = np.sqrt(c["eps_ratio"] / (c["C"] * c["CD"]))
    c["LW"] = c["kappa"] / (c["C"] * np.sqrt(c["CK"]))
    return c


def length(y, W, c):
    n = c["n"]
    with np.errstate(over="ignore", divide="ignore"):
        return ((c["LW"] * np.maximum(y, 1e-300)) ** -n + W ** -n) ** (-1.0 / n)


def width(y, u, nut):
    """W = integral of the total stress (1 + nu_t) du/dy over the layer / its peak."""
    t = (1.0 + nut) * np.gradient(u, y)
    tm = float(np.max(t))
    return float(np.trapezoid(np.maximum(t, 0.0), y)) / max(tm, 1e-300)


def nut_of(y, u, k, W, c, a1=None):
    """nu_t on the current state (inner mixing length, outer C sqrt(k) L [bounded]) and the interface index."""
    S = np.gradient(u, y)
    tw = max((u[1] - u[0]) / (y[1] - y[0]), 1e-300)
    yp = y * np.sqrt(tw)
    j0 = int(np.argmax(yp >= c["Y0"]))
    l = c["kappa"] * y * (1.0 - np.exp(-yp / c["A"]))
    nut = l**2 * np.abs(S)
    L = length(y, W, c)
    no = c["C"] * np.sqrt(np.maximum(k, 0.0)) * L
    if a1 is not None:
        no = np.minimum(no, a1 * k / np.maximum(np.abs(S), 1e-300))
    nut[j0:] = no[j0:]
    nut[-1] = c["C"] * np.sqrt(max(k[-1], 0.0)) * L[-1]
    return nut, j0, L, S


def integrals(y, u, ue):
    g = u / ue
    th = float(np.trapezoid(g * (1 - g), y)); ds = float(np.trapezoid(1 - g, y))
    return th, ds


def march(u0, k0, y, x_end_theta=None, a1=None, dx_frac=0.02, picard=80, ptol=1e-9, kinf=1e-8, ue=None,
          x_end=None, record=None, const=None, relax=0.5):
    """March (u, k) from the inflow until Re_theta >= x_end_theta (ZPG) or x >= x_end (with ue: callable x -> U_e).
    Returns dict with per-step histories (Re_theta, cf, H, x, W, it) and recorded profiles at Re_theta in record."""
    c = consts(**(const or {}))
    n = len(y)
    uef = ue if ue is not None else (lambda xx: 1.0)
    u = np.asarray(u0, float).copy(); v = np.zeros(n)
    ue0 = uef(0.0)
    k = np.maximum(np.asarray(k0, float).copy(), kinf * ue0**2)
    # initial nu_t and W: the rule on the inflow state (fixed point in W)
    W = 0.6 * float(bl._delta99_interp(y, u))
    for _ in range(50):
        nut, j0, L, S = nut_of(y, u, k, W, c, a1)
        Wn = width(y, u, nut)
        if abs(Wn - W) < 1e-10 * W:
            break
        W = Wn
    out = dict(Re_theta=[], cf=[], H=[], x=[], W=[], it=[], d99=[], profiles={})
    rec = sorted(record or [])
    x = 0.0
    th, _ = integrals(y, u, ue0)
    while (th * ue0 < x_end_theta) if x_end is None else (x < x_end):
        dx = dx_frac * max(th, 50.0) * 10
        if x_end is not None:
            dx = min(dx, x_end - x + 1e-9)
        ue_o, ue_n = uef(x), uef(x + dx)
        dpdx = ue_n * (ue_n - ue_o) / dx
        uo = u.copy(); ko = k.copy()
        kin = kinf * ue_n**2
        for it in range(picard):
            uprev = u.copy()
            aw, ae = bl._diffusion(y, 1.0 + nut)
            cw, ce = bl._convection(v, y)
            ux = np.maximum(uo, 1e-8) / dx
            di = ux + aw + ae + cw + ce
            lo = -(aw + cw); up = -(ae + ce)
            rhs = ux * uo + dpdx
            di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
            di[-1], lo[-1], rhs[-1] = 1.0, 0.0, ue_n
            u = bl._tridiag_solve(lo, di, up, rhs)
            # k equation (outer region), Newton-linearised sink as in D4
            S = np.gradient(u, y)
            tw = max((u[1] - u[0]) / (y[1] - y[0]), 1e-300)
            j0 = int(np.argmax(y * np.sqrt(tw) >= c["Y0"]))
            L = length(y, W, c)
            aw, ae = bl._diffusion(y, 1.0 + nut / c["sk"])
            Le = c["eps_ratio"] * np.maximum(L, 1e-300)
            if c.get("eps_cap") is not None:     # D23: dissipation length = wall branch eps_ratio*LW*y, capped at eps_cap*W
                Le = ((c["eps_ratio"] * c["LW"] * np.maximum(y, 1e-300)) ** -c["n"] + (c["eps_cap"] * W) ** -c["n"]) ** (-1.0 / c["n"])
            sink = c["CD"] * np.sqrt(np.maximum(k, 0.0)) / Le
            di = ux + aw + ae + cw + ce + 1.5 * sink
            lo = -(aw + cw); up = -(ae + ce)
            rhs = ux * ko + nut * S**2 + 0.5 * sink * k
            tloc = (1.0 + nut) * S
            di[:j0 + 1], lo[:j0 + 1], up[:j0 + 1] = 1.0, 0.0, 0.0
            rhs[:j0 + 1] = c["CK"] * np.maximum(tloc[:j0 + 1], 0.0)
            di[-1], lo[-1], rhs[-1] = 1.0, 0.0, kin
            k = np.maximum(bl._tridiag_solve(lo, di, up, rhs), 1e-3 * kin)
            nn, j0, L, S = nut_of(y, u, k, W, c, a1)
            nut = (1 - relax) * nut + relax * nn
            if np.max(np.abs(u - uprev)) < ptol:
                break
        dudx = (u - uo) / dx
        v = -np.concatenate([[0.0], np.cumsum(0.5 * (dudx[1:] + dudx[:-1]) * np.diff(y))])
        x += dx
        W = width(y, u, nut)                           # lagged: used in the next step
        th, ds = integrals(y, u, ue_n)
        cf = 2.0 * (u[1] - u[0]) / (y[1] - y[0]) / ue_n**2
        out["Re_theta"].append(th * ue_n); out["cf"].append(cf); out["H"].append(ds / th); out["x"].append(x)
        out["W"].append(W); out["it"].append(it + 1); out["d99"].append(bl._delta99_interp(y, u))
        while rec and th * ue_n >= rec[0]:
            out["profiles"][rec.pop(0)] = dict(y=y.copy(), u=u.copy(), k=k.copy(), nut=nut.copy(), cf=cf, theta=th,
                                               W=W, j0=j0, ue=ue_n)
    for key in ("Re_theta", "cf", "H", "x", "W", "it", "d99"):
        out[key] = np.array(out[key])
    out["final"] = dict(y=y, u=u, k=k, nut=nut, W=W)
    return out
