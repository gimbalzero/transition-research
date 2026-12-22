"""Option for version 2: wall damping by the eddy's own Reynolds number (reports/turbmom_ops/ideas/v2_low_re_damping.md).

Version 1 damps with the wall distance, D = 1 - exp(-d+ that^(1/2) / A), and shortens the eddy with the stress,
l0 = kappa d (r/r_w)^q min(that^p, 1).  The option uses that same l0 in the damping:

    D = 1 - exp(-(l0/kappa) sqrt(|tau|/rho) / (nu A)),    l = D l0

No new constant.  eddy=False returns turbmom.b1d_v1.length itself.  Nothing that is scored imports this module.
"""
from __future__ import annotations

import math

import numpy as np

from . import b1d_v1 as V


def length(d, dplus, that, ratio=1.0, eddy=False):
    if not eddy:
        return V.length(d, dplus, that, ratio)
    t = np.asarray(that, float)
    size = ratio**V.Q * np.minimum(t**V.P, 1.0)                     # l0 / (kappa d)
    return -np.expm1(-dplus * size * t**V.DAMP_EXP / V.A) * V.KAPPA * d * size


def linear_stress(Re_tau, n, pipe=False, eddy=False):
    """smooth channel or pipe at a given Re_tau, wall units: y+, U+, S+, bulk velocity U_b+."""
    nu = 1.0 / Re_tau
    g = V._one_wall(n, nu, 1.0)
    d = g.s
    that = 1.0 - d
    ratio = 1.0 - d if pipe else 1.0
    l = length(d, d * Re_tau, that, ratio, eddy)
    S = V.shear(that, nu, l * l)
    Ub = g.integral(S * that**(2 if pipe else 1), 1.0)
    return d * Re_tau, g.cumulative(S, 1.0), S * nu, Ub


def friction_at_bulk(half_Re_b, Re_guess, n, pipe=False, eddy=False):
    """Re_tau at which Re_tau U_b+ = half_Re_b (half gap or radius times bulk velocity over nu)."""
    return V.bracket_root(lambda x: x * linear_stress(x, n, pipe, eddy)[3] - half_Re_b, 0.7 * Re_guess, 1.4 * Re_guess)


def wall_stress_change(Re, Re_ref):
    return 100.0 * ((Re / Re_ref) ** 2 - 1.0) if math.isfinite(Re) else math.nan
