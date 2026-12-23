"""Options for version 2: wall damping at low Reynolds number (reports/turbmom_ops/ideas/v2_low_re_damping.md).

"driver" (section 8 of the page): below the height y_e where d (|tau|/rho)^(1/2)/nu first reaches A, the stress and the radius
that set the eddy are those at y_e; above it the local ones, as in version 1.  If the group never reaches A, y_e is where
it is largest.  No new constant.

"eddy" (section 3 of the page, failed its screen):

Version 1 damps with the wall distance, D = 1 - exp(-d+ that^(1/2) / A), and shortens the eddy with the stress,
l0 = kappa d (r/r_w)^q min(that^p, 1).  The option uses that same l0 in the damping:

    D = 1 - exp(-(l0/kappa) sqrt(|tau|/rho) / (nu A)),    l = D l0

eddy=False returns turbmom.b1d_v1.length itself.  Nothing that is scored imports this module.
"""
from __future__ import annotations

import contextlib
import math

import numpy as np

from . import b1d_v1 as V

_V1_LENGTH = V.length
EDGE = 1.0                                  # the damping exponent at which an eddy lives on its own (chosen, section 8)


def driver_height(d, dplus, that):
    """y_e in the units of d.  d rises from the wall."""
    x = dplus * np.sqrt(that)
    want = EDGE * V.A
    top = int(np.argmax(x))
    if x[top] <= want:
        return float(d[top])
    i = int(np.argmax(x > want))
    return float(d[i - 1] + (want - x[i - 1]) / (x[i] - x[i - 1]) * (d[i] - d[i - 1]))


def length(d, dplus, that, ratio=1.0, eddy=False):
    """eddy: False (version 1), True or "eddy", or "driver"."""
    if not eddy:
        return _V1_LENGTH(d, dplus, that, ratio)
    if eddy == "driver":
        at = np.maximum(d, driver_height(d, dplus, that))
        ratio = ratio if np.isscalar(ratio) else np.interp(at, d, ratio)
        return _V1_LENGTH(d, dplus, np.interp(at, d, that), ratio)
    t = np.asarray(that, float)
    size = ratio**V.Q * np.minimum(t**V.P, 1.0)                     # l0 / (kappa d)
    return -np.expm1(-dplus * size * t**V.DAMP_EXP / V.A) * V.KAPPA * d * size


@contextlib.contextmanager
def rule(form, A=None, edge=1.0):
    """run version 1's own wall solvers with this length and this A, for screens only.  Everything is put back at the end."""
    global EDGE
    kept = V.length, V.A, EDGE
    V.length = lambda d, dplus, that, ratio=1.0, damp_that=None: length(d, dplus, that, ratio, form)
    V.A, EDGE = kept[1] if A is None else A, edge
    try:
        yield
    finally:
        V.length, V.A, EDGE = kept


def linear_stress(Re_tau, n, pipe=False, eddy=False):
    """smooth channel or pipe at a given Re_tau, wall units: y+, U+, S+, bulk velocity U_b+."""
    nu = 1.0 / Re_tau
    g = V._one_wall(n, nu, 1.0)
    d = g.s
    that = 1.0 - d
    ratio = 1.0 - d if pipe else 1.0
    l = length(d, d / nu, that, ratio, eddy)         # the same order of operations as V.region_shear: equal to the last bit
    S = V.shear(that, nu, l * l)
    Ub = g.integral(S * that**(2 if pipe else 1), 1.0)
    return d * Re_tau, g.cumulative(S, 1.0), S * nu, Ub


def friction_at_bulk(half_Re_b, Re_guess, n, pipe=False, eddy=False):
    """Re_tau at which Re_tau U_b+ = half_Re_b (half gap or radius times bulk velocity over nu)."""
    return V.bracket_root(lambda x: x * linear_stress(x, n, pipe, eddy)[3] - half_Re_b, 0.7 * Re_guess, 1.4 * Re_guess)


def wall_stress_change(Re, Re_ref):
    return 100.0 * ((Re / Re_ref) ** 2 - 1.0) if math.isfinite(Re) else math.nan
