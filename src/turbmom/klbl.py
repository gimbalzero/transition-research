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

Option wall="klwidth" (Result 94; default wall="patch" is the treatment above, unchanged): treatment (W) of
`klwidth` form 'd7' (damp 'local', blend exponent 2): no mixing-length patch, the energy equation is integrated to the
wall with k = 0 there, and everywhere
                     nu_t = C sqrt(k) L,   L = D [(LW y)^-n + W^-n]^(-1/n),   D = 1 - exp(-y*/A),
                     y* = y sqrt(|tau|) (nu = 1),  tau = (1 + nu_t) du/dy (total stress, previous Picard iterate),
                     eps = C_D k^1.5 / L_eps,  L_eps = eps_ratio L, or with eps_cap = c:
                     L_eps = D [(eps_ratio LW y)^-n + (c W)^-n]^(-1/n)   (klwidth's elength, the same D).
Option const phi_inf / xi_h (Result 97, candidate K2; wall="klwidth" with eps_cap only; default absent = off): the
transport length becomes (3/2) Phi Lambda_u D with Lambda_u = (eps_ratio LW y)^-n + (eps_cap W)^-n)^(-1/n) (the
undamped dissipation length) and Phi = phi_inf / (1 + xi_h Lambda/y), Lambda = Lambda_u (share_damped False, default)
or D Lambda_u (share_damped True). The dissipation length is unchanged (D Lambda_u).
No new constant. `developed` is the fully developed channel limit of the same wall layer (same nu_t, length,
damping, k-equation assembly and wall condition), used to check the option against klwidth.solve("channel").
"""
from __future__ import annotations

import numpy as np

from . import bl
from . import numerics as _num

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


def damping(y, S, nut, c):
    """Treatment (W): D = 1 - exp(-y*/A), y* = y sqrt(|(1 + nu_t) du/dy|) (nu = 1; klwidth damp 'local')."""
    return 1.0 - np.exp(-y * np.sqrt(np.abs((1.0 + nut) * S)) / c["A"])


def nut_of(y, u, k, W, c, a1=None, wall="patch", nut_prev=None):
    """nu_t on the current state (inner mixing length, outer C sqrt(k) L [bounded]) and the interface index.
    wall="klwidth": nu_t = C sqrt(k) D L everywhere (D from nut_prev); returns the damped length and index 0."""
    S = np.gradient(u, y)
    if wall == "klwidth":
        D = damping(y, S, nut_prev, c)
        if c.get("phi_inf") is not None:                   # Result 97: L_nu = (3/2) Phi Lambda (share option)
            if c.get("eps_cap") is None:
                raise ValueError("the share option needs eps_cap")
            n = c["n"]
            with np.errstate(over="ignore", divide="ignore"):
                Lu = ((c["eps_ratio"] * c["LW"] * np.maximum(y, 1e-300)) ** -n + (c["eps_cap"] * W) ** -n) ** (-1.0 / n)
            Lp = D * Lu if c.get("share_damped", False) else Lu
            phi = c["phi_inf"] / (1.0 + c["xi_h"] * Lp / np.maximum(y, 1e-300))
            L = D * 1.5 * phi * Lu
        else:
            L = D * length(y, W, c)
        nut = c["C"] * np.sqrt(np.maximum(k, 0.0)) * L
        if a1 is not None:
            nut = np.minimum(nut, a1 * k / np.maximum(np.abs(S), 1e-300))
        return nut, 0, L, S
    if wall != "patch":
        raise ValueError("wall must be 'patch' or 'klwidth'")
    if c.get("phi_inf") is not None:
        raise ValueError("the share option needs wall='klwidth'")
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


def _k_update(y, u, k, nut, W, c, wall, ux, ko, cw, ce, kin, top="dirichlet"):
    """One linearised solve of the k equation (Newton-linearised sink as in D4). wall="patch": k = k+ tau imposed
    up to the interface y+ = Y0; wall="klwidth": k = 0 at the wall node only, damped lengths. top: 'dirichlet'
    (k = kin, boundary layer) or 'symmetry' (dk/dy = 0, the channel centre of `developed`)."""
    # k equation (outer region), Newton-linearised sink as in D4
    S = np.gradient(u, y)
    tw = max((u[1] - u[0]) / (y[1] - y[0]), 1e-300)
    j0 = int(np.argmax(y * np.sqrt(tw) >= c["Y0"]))
    L = length(y, W, c)
    aw, ae = bl._diffusion(y, 1.0 + nut / c["sk"])
    Le = c["eps_ratio"] * np.maximum(L, 1e-300)
    if c.get("eps_cap") is not None:     # D23: dissipation length = wall branch eps_ratio*LW*y, capped at eps_cap*W
        Le = ((c["eps_ratio"] * c["LW"] * np.maximum(y, 1e-300)) ** -c["n"] + (c["eps_cap"] * W) ** -c["n"]) ** (-1.0 / c["n"])
    if wall == "klwidth":                # treatment (W): the damping D multiplies both lengths (klwidth form d7)
        D = damping(y, S, nut, c)
        Le = np.maximum(D * (c["eps_ratio"] * L if c.get("eps_cap") is None else Le), 1e-300)
    sink = c["CD"] * np.sqrt(np.maximum(k, 0.0)) / Le
    di = ux + aw + ae + cw + ce + 1.5 * sink
    lo = -(aw + cw); up = -(ae + ce)
    rhs = ux * ko + nut * S**2 + 0.5 * sink * k
    if wall == "klwidth":
        di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
    else:
        tloc = (1.0 + nut) * S
        di[:j0 + 1], lo[:j0 + 1], up[:j0 + 1] = 1.0, 0.0, 0.0
        rhs[:j0 + 1] = c["CK"] * np.maximum(tloc[:j0 + 1], 0.0)
    if top == "symmetry":
        di[-1], lo[-1], rhs[-1] = 1.0, -1.0, 0.0
    else:
        di[-1], lo[-1], rhs[-1] = 1.0, 0.0, kin
    return np.maximum(bl._tridiag_solve(lo, di, up, rhs), 1e-3 * kin)


def march(u0, k0, y, x_end_theta=None, a1=None, dx_frac=0.02, picard=80, ptol=1e-9, kinf=1e-8, ue=None,
          x_end=None, record=None, const=None, relax=0.5, wall="patch"):
    """March (u, k) from the inflow until Re_theta >= x_end_theta (ZPG) or x >= x_end (with ue: callable x -> U_e).
    Returns dict with per-step histories (Re_theta, cf, H, x, W, it) and recorded profiles at Re_theta in record.
    wall: 'patch' (default, Result 88) or 'klwidth' (treatment W, Result 94; see the module docstring)."""
    c = consts(**(const or {}))
    n = len(y)
    uef = ue if ue is not None else (lambda xx: 1.0)
    u = np.asarray(u0, float).copy(); v = np.zeros(n)
    ue0 = uef(0.0)
    k = np.maximum(np.asarray(k0, float).copy(), kinf * ue0**2)
    # initial nu_t and W: the rule on the inflow state (fixed point in W)
    W = 0.6 * float(bl._delta99_interp(y, u))
    nut = np.zeros(n)
    ls = _num.loop("klbl.startup", 50, 1e-10, n_y=n)            # R106 record (fixed cap, not varied)
    for i_s in range(50):
        if wall == "klwidth":                          # fixed point in nu_t (D depends on the total stress)
            for _ in range(30):
                nut, j0, L, S = nut_of(y, u, k, W, c, a1, wall, nut)
        else:
            nut, j0, L, S = nut_of(y, u, k, W, c, a1)
        Wn = width(y, u, nut)
        if abs(Wn - W) < 1e-10 * W:
            shit = False
            break
        W = Wn
    else:
        shit = True
    if ls is not None:
        ls.end(i_s + 1, shit); ls.done()
    # R106 options (defaults unchanged): Picard cap multiplier and a per-step loop record (proxy: u[1])
    picard = _num.cap("klbl.march", picard)
    lr = _num.loop("klbl.march", picard, ptol, per_step=True, n_y=n, y1=float(y[1] - y[0]), dx_frac=dx_frac)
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
            k = _k_update(y, u, k, nut, W, c, wall, ux, ko, cw, ce, kin)
            nn, j0, L, S = nut_of(y, u, k, W, c, a1, wall, nut)
            nut = (1 - relax) * nut + relax * nn
            if lr is not None:
                lr.value(u[1])
            if np.max(np.abs(u - uprev)) < ptol:
                phit = False
                break
        else:
            phit = True
        if lr is not None:
            lr.end(it + 1, phit)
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
    if lr is not None:
        lr.done(steps=len(out["x"]))
    return out


def developed(h, n=400, const=None, fac=1.0, wall="klwidth", picard=4000, tol=1e-10, relax=0.5, y1=0.05):
    """Fully developed channel limit of the boundary-layer wall layer (Result 94 check): wall units (nu = 1,
    u_tau = 1), stress tau = 1 - y/h exact, wall at y = 0, symmetry at y = h. nu_t from `nut_of`, k from `_k_update`
    (same length, damping, assembly and wall condition as `march`), W = fac x `width` of the solution (h/2 for the
    linear stress). Returns dict(y, u, k, nut, W, Ub_plus, it, err)."""
    c = consts(**(const or {}))
    y = np.concatenate([[0.0], np.geomspace(y1, h, n - 1)])
    t = 1.0 - y / h
    k = c["CK"] * np.maximum(t, 0.05); k[0] = 0.0
    nut = np.zeros(n); W = 0.5 * fac * h
    z = np.zeros(n)
    for it in range(picard):
        uy = t / (1.0 + nut)
        u = np.concatenate([[0.0], np.cumsum(0.5 * (uy[1:] + uy[:-1]) * np.diff(y))])
        k = _k_update(y, u, k, nut, W, c, wall, 0.0, z, z, z, 0.0, top="symmetry")
        nn, _, _, _ = nut_of(y, u, k, W, c, None, wall, nut)
        err = float(np.max(np.abs(nn - nut)) / max(np.max(nn), 1e-300))
        nut = (1 - relax) * nut + relax * nn
        W = fac * width(y, u, nut)
        if err < tol:
            break
    uy = t / (1.0 + nut)
    u = np.concatenate([[0.0], np.cumsum(0.5 * (uy[1:] + uy[:-1]) * np.diff(y))])
    return dict(y=y, u=u, k=k, nut=nut, W=W, Ub_plus=float(np.trapezoid(u, y) / h), it=it, err=err)
