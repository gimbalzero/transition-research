"""Rotation / streamline-curvature rule of Result 38, as a reusable solver, with the Result 46 options
for the effective rotation number on stabilised sides (see reports/Turbulent momentum transport plan.md).

Result 38 rule (default, x_mode="local"):
  Omega_s = -Omega (spanwise system rotation) or +U/r (streamline curvature, Bradshaw's analogy);
  destabilised region: l -> l/(1 + beta Ri) plus the marginal cap (absolute vorticity keeps its sign,
  nu_t >= 0); stabilised region: l -> l G(X), G = (1 + a X)^(-m), X = 2 |Omega_s| d / u_tau,w with
  a = 1.213, m = 1.166 (fitted on 14 rotating-channel rows, Result 38).

Result 46 options for X on the stabilised side (off by default; fixed before the strong-curvature solves):
  x_mode="region": X = 2 |<Omega_s>_w| d / u_tau,w, where <Omega_s>_w is the y-average of Omega_s over
                   the stress region owned by wall w (wall to zero-stress surface). Identical to "local"
                   when Omega_s is uniform (system rotation).
  x_mode="cap":    X = min(X_local, X_CAP) for streamline curvature only (X_CAP = 12, where Result 29
                   found Bradshaw's analogy breaks); system rotation is never capped.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import fsolve

from turbmom.principle import CONST

K, A, P = CONST["kappa"], CONST["A"], CONST["p"]
BETA = 2.299                     # Result 17b
A_STAB, M_STAB = 1.213, 1.166    # Result 38, rotating channel Re_b 5000/20000
X_CAP = 12.0                     # Result 29 breakdown of the stabilised-side collapse
X_MODES = ("local", "region", "cap")


def f_ri(Ri):
    """Bradshaw factor, identical to Results 17b/28/38 (clipped to [0.2, 3])."""
    s = 1 + BETA * Ri
    return np.where(s <= 1 / 3, 3.0, np.clip(1 / np.maximum(s, 1e-3), 0.2, 3.0))


def _region_mean(v, y, mask):
    """Trapezoidal y-average of v over the contiguous index set mask."""
    if mask.sum() < 2:
        return v[mask].mean() if mask.any() else 0.0
    yy, vv = y[mask], v[mask]
    return np.trapezoid(vv, yy) / (yy[-1] - yy[0])


def stabilised_X(Oms, d, tw, y, near0, kind, x_mode="local"):
    """Effective rotation number X on the stabilised side (array over the grid)."""
    if x_mode not in X_MODES:
        raise ValueError(f"x_mode must be one of {X_MODES}")
    ut = np.sqrt(np.maximum(tw, 1e-30))
    if x_mode == "region":
        Om_eff = np.where(near0, _region_mean(Oms, y, near0), _region_mean(Oms, y, ~near0))
    else:
        Om_eff = Oms
    X = 2 * np.abs(Om_eff) * d / ut
    if x_mode == "cap" and kind == "curv":
        X = np.minimum(X, X_CAP)
    return X


def solve(geom, Re_b, rule="R38", consts=(A_STAB, M_STAB), x_mode="local", n=1500, outer=400,
          return_profile=False):
    """geom = ('rot', Ro) on y in [0, 2] (h = 1, Re_b = U_b h/nu), unstable wall at y = 0;
              ('curv', Rc) on y in [0, 1] (gap = 1, Re_b = U_b gap/nu), convex wall at y = 0.
    rule: 'R38' (stabilised factor + Ri/cap), 'B0' (Ri both sides + cap), 'none'.
    Returns (tau_w at y = 0, tau_w at far wall, converged[, profile dict])."""
    kind, par = geom
    nu = 1.0 / Re_b
    a_, m_ = consts
    if kind == "rot":
        Om = 0.5 * par; H = 2.0
        y = 1 - np.cos(np.linspace(0, np.pi, n)); r = None
    else:
        Om = 0.0; Rc = par; H = 1.0
        y = 0.5 * (1 - np.cos(np.linspace(0, np.pi, n))); r = Rc - 0.5 + y
    idx = np.arange(n)

    def stress(x):
        if kind == "rot":
            return x[0] - (x[0] + x[1]) * y / 2
        return x[0] * r + x[1] / r**2

    def profile(x, F, Oms, cap_on):
        tau = stress(x)
        tw0, tw1 = abs(tau[0]), abs(tau[-1])
        j0 = np.argmin(np.abs(tau)); near0 = idx <= j0
        d = np.where(near0, y, H - y); tw = np.where(near0, tw0, tw1)
        t = np.maximum(np.abs(tau) / np.maximum(tw, 1e-30), 1e-12)
        l = K * d * (1 - np.exp(-d * np.sqrt(tw * t) / (nu * A))) * t**P * F
        g = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
        if cap_on is not None:
            s = np.sign(tau)
            c = np.minimum(np.maximum(-2 * s * Oms, 0.0), np.abs(tau) / nu)
            g = np.where(cap_on, s * np.maximum(s * g, c), g)
        if kind == "rot":
            U = np.concatenate([[0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(y))])
        else:
            ur = np.concatenate([[0], np.cumsum(0.5 * (g[1:] / r[1:] + g[:-1] / r[:-1]) * np.diff(r))])
            U = r * ur
        return U, tau, g, near0, d, tw

    if kind == "rot":
        tw_g = (0.09 * (2 * Re_b) ** 0.88 / Re_b) ** 2
        x = np.array([tw_g, tw_g])
    else:
        ri, ro = Rc - 0.5, Rc + 0.5
        tw_g = 0.5 * 0.073 * (Re_b / 2) ** -0.25
        x = np.linalg.solve(np.array([[ri, 1 / ri**2], [ro, 1 / ro**2]]), [tw_g, -tw_g])
    F = np.ones(n)
    Oms = np.full(n, -Om) if kind == "rot" else np.zeros(n)
    cap_on = None
    active = rule != "none" and not (kind == "rot" and Om == 0)
    conv = True
    xs = []
    Xlast = np.zeros(n); stab = np.zeros(n, bool)
    for it in range(outer):
        res = lambda z: [profile(z, F, Oms, cap_on)[0][-1] * 10,
                         np.trapezoid(profile(z, F, Oms, cap_on)[0], y) / H - 1]
        x = fsolve(res, x, xtol=1e-12)
        U, tau, g, near0, d, tw = profile(x, F, Oms, cap_on)
        xs.append((abs(tau[0]), abs(tau[-1])))
        if not active:
            break
        Oms_n = np.full(n, -Om) if kind == "rot" else U / r
        B = 2 * Oms_n / np.where(np.abs(g) > 1e-30, g, 1e-30)
        Ri = B * (1 + B)
        mid0 = Oms_n[np.argmin(np.abs(y - 0.5 * y[near0].max()))]
        mid1 = Oms_n[np.argmin(np.abs(y - 0.5 * (y[~near0].min() + H)))] if (~near0).any() else 0.0
        stab = np.where(near0, np.sign(tau[0]) * mid0 > 0, np.sign(tau[-1]) * mid1 > 0)
        Fr = f_ri(Ri)
        if rule == "R38":
            Xlast = stabilised_X(Oms_n, d, tw, y, near0, kind, x_mode)
            Fn = np.where(stab, (1 + a_ * Xlast) ** (-m_), Fr)
        else:
            Fn = Fr
        cap_n = ~stab
        ch = np.max(np.abs(Fn - F))
        if kind == "curv":
            ch = max(ch, np.max(np.abs(Oms_n - Oms)) / max(np.max(np.abs(Oms_n)), 1e-12))
        if ch < 1e-6 and it > 3:
            break
        F = 0.7 * F + 0.3 * Fn
        Oms = Oms_n if kind == "rot" or it == 0 else 0.7 * Oms + 0.3 * Oms_n
        cap_on = cap_n
    else:
        last = np.array(xs[-20:])
        conv = bool(np.all(last.max(0) / last.min(0) - 1 < 5e-3))
    U, tau, g, near0, d, tw = profile(x, F, Oms, cap_on)
    out = (abs(tau[0]), abs(tau[-1]), conv)
    if return_profile:
        out = out + (dict(y=y, U=U, tau=tau, F=F, X=Xlast, stab=stab, near0=near0),)
    return out
