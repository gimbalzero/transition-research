"""Imported stress: a minimal non-local ingredient for the principle (Result 35 of
reports/Turbulent momentum transport plan.md).

The local principle sets the eddy length from the forcing-set stress tau of the wall that owns the
region (wall to zero-stress surface). It under-mixes a small stress region next to a region that
exports strong turbulence (wall-jet inner layer, Results 33-34). The hypothesis tested here is
that the missing input is turbulence intensity imported across the zero-stress surface.

Rule (one new constant, C):

  1. A stress-like intensity sigma is carried by turbulent transport over the WHOLE flow, with the
     forcing-set stress magnitude |tau| as its local source and a diffusion length proportional to
     the geometric eddy size (the principle's length with the stress factor removed):

         sigma - (1/m) d/dy( m C l_g^2 dsigma/dy ) = |tau|,      m = 1 (planar) or r (axisymmetric)
         l_g = kappa d (1 - exp(-d+/A)) (r/r_wall)^q [ x (1 - y/(c delta_e)) for an edge ]

     Without transport (C = 0) sigma = |tau|.
  2. The same equation is solved in each wall's own region alone, closed by zero flux at its
     zero-stress surface: sigma_self, the intensity the region would hold if its neighbour were
     its own mirror image.
  3. The imported intensity is the excess, sigma - sigma_self (signed: a region that exports more
     than it receives loses intensity). The principle is used unchanged with

         tau_eff = max( |tau| + (sigma - sigma_self), 0 ) / tau_w,own

     in place of tau (stress factor and damping).

Consequences, by construction: every flow whose regions are bounded by a wall, a symmetry plane,
a free-slip surface, a frictionless wall or a mirror-image neighbour has sigma = sigma_self exactly,
so channel, pipe, open channel, Couette, Couette-Poiseuille with a frictionless wall and the
single-region boundary layers are the local principle to machine precision. Only asymmetric
neighbours (wall jet, annulus, ...) are affected.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import solve_banded

from .principle import CONST

Q = 0.352


def helmholtz(y, src, ell, C, m=None):
    """Solve s - (1/m) d/dy(m C ell^2 ds/dy) = src on nodes y (finite volume, zero flux at both
    ends). ell is given at the nodes; face values are averages."""
    y = np.asarray(y, float); n = len(y)
    if C == 0 or n < 3:
        return np.asarray(src, float).copy()
    m = np.ones(n) if m is None else np.asarray(m, float)
    dy = np.diff(y)
    yf = 0.5 * (y[1:] + y[:-1])
    mf = 0.5 * (m[1:] + m[:-1])
    Df = C * (0.5 * (ell[1:] + ell[:-1])) ** 2
    k = mf * Df / dy                                   # face conductance
    vol = np.empty(n)
    vol[1:-1] = 0.5 * (m[1:-1] + 0.0) * (y[2:] - y[:-2])
    vol[0] = 0.5 * dy[0] * max(m[0], 0.5 * mf[0])
    vol[-1] = 0.5 * dy[-1] * max(m[-1], 0.5 * mf[-1])
    vol = np.maximum(vol, 1e-300)
    ab = np.zeros((3, n))
    ab[1] = vol.copy()
    ab[1, :-1] += k
    ab[1, 1:] += k
    ab[0, 1:] = -k                                    # super-diagonal
    ab[2, :-1] = -k                                   # sub-diagonal
    return solve_banded((1, 1), ab, vol * np.asarray(src, float))


def excess(y, src, ell, C, regions, m=None):
    """sigma - sigma_self on every node. regions: list of (i0, i1) inclusive node ranges that
    together cover the nodes (neighbouring regions may share their boundary node; the first
    region listed wins it)."""
    s_full = helmholtz(y, src, ell, C, m)
    ex = np.full(len(y), np.nan)
    for i0, i1 in regions:
        sl = slice(i0, i1 + 1)
        s_self = helmholtz(y[sl], src[sl], ell[sl], C, None if m is None else np.asarray(m)[sl])
        e = s_full[sl] - s_self
        cur = ex[sl]
        ex[sl] = np.where(np.isnan(cur), e, cur)
    return np.nan_to_num(ex), s_full


def geometric_length(d, dplus, w=1.0, cap=1.0, const=None, q=Q):
    """The principle's eddy length with the stress factor removed (the diffusion length)."""
    k = {**CONST, **(const or {})}
    return k["kappa"] * d * (1 - np.exp(-dplus / k["A"])) * np.asarray(w) ** q * cap


def length(d, dplus, t_eff, w=1.0, const=None, q=Q):
    """The principle (src/turbmom/principle.py) with tau -> tau_eff."""
    k = {**CONST, **(const or {})}
    t = np.maximum(t_eff, 1e-12)
    return k["kappa"] * d * (1 - np.exp(-dplus * np.sqrt(t) / k["A"])) * t ** k["p"] * np.asarray(w) ** q


def two_wall(y, tau, nu, C, r=None, q=Q, upper="wall", const=None, mode="import", split=None):
    """Fully developed flow between a wall at y = 0 and, at y = L = y[-1], a second wall
    (upper="wall") or a symmetry plane / axis / free-slip surface (upper="none").

    tau: dimensional total stress (nu + nu_t) dU/dy at the nodes (set by the forcing).
    r: radius at the nodes for axisymmetric flows (pipe, annulus), None for planar.
    Regions: each wall owns the nodes up to the zero-stress surface; with no sign change, the
    nodes are split at mid-gap (Couette); a wall with zero stress owns nothing (Result 32).
    mode="import" is the rule; mode="smooth" is the comparison variant tau_eff = sigma / tau_w
    (no mirror subtraction). split: index of the zero-stress node, if known (else detected).
    Returns U (from the lower wall), the excess, tau_eff and the split index."""
    y = np.asarray(y, float); tau = np.asarray(tau, float); n = len(y)
    m = None if r is None else np.asarray(r, float)
    tw_lo = abs(tau[0])
    if upper == "wall" and split is not None:
        tw_hi = abs(tau[-1]); j0 = int(split)
    elif upper == "wall":
        tw_hi = abs(tau[-1])
        sc = np.where(np.sign(tau[:-1]) * np.sign(tau[1:]) < 0)[0]
        if tw_hi <= 1e-9 * tw_lo:
            j0 = n - 1
        elif len(sc):
            j0 = int(sc[0] + (abs(tau[sc[0] + 1]) < abs(tau[sc[0]])))
        else:
            j0 = int(np.argmin(np.abs(y - 0.5 * y[-1])))
    else:
        tw_hi = np.nan; j0 = n - 1
    lower = np.arange(n) <= j0
    d = np.where(lower, y, y[-1] - y)
    tw = np.where(lower, tw_lo, tw_hi if upper == "wall" else tw_lo)
    ut = np.sqrt(tw)
    dplus = d * ut / nu
    if r is None:
        w = np.ones(n)
    else:
        w = np.where(lower, r / r[0], r / r[-1]) if upper == "wall" else r / r[0]
    lg = geometric_length(d, dplus, w, const=const, q=q)
    regions = [(0, j0)] + ([(j0, n - 1)] if j0 < n - 1 else [])
    ex, sig = excess(y, np.abs(tau), lg, C, regions, m)
    t_eff = (np.maximum(np.abs(tau) + ex, 0.0) if mode == "import" else sig) / tw
    l = length(d, dplus, t_eff, w, const=const, q=q)
    S = 2 * tau / (nu + np.sqrt(nu**2 + 4 * l**2 * np.abs(tau)))
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    return dict(U=U, S=S, l=l, ex=ex, sigma=sig, t_eff=t_eff, t=np.abs(tau) / tw, j0=j0,
                nut=l**2 * np.abs(S) / nu)
