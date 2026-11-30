"""Compressible self-similar laminar boundary layer, flat plate or sharp cone (Mangler).

Similarity variable eta = U_e / sqrt(2 nu_e x) * int (rho/rho_e) dy. Equations:
    (C f'')' + f f'' = 0
    (C/Pr g')' + f g' + (gamma-1) M_e^2 C f''^2 = 0,   C = rho mu / (rho_e mu_e), g = T/T_e
The profile is returned against y / L, with L = sqrt(nu_e x / U_e) for a flat plate and
L = sqrt(nu_e x / (3 U_e)) for a cone (Mangler transform). In those units the cone profile
is identical to the flat-plate one; only L differs.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.integrate import cumulative_trapezoid, solve_bvp
from scipy.interpolate import CubicSpline

from .gas import PerfectGas


@dataclass
class Profile:
    y: np.ndarray        # y / L (dense grid)
    U: CubicSpline
    dU: CubicSpline
    T: CubicSpline       # T / T_e
    dT: CubicSpline
    y99: float           # y/L where U = 0.99
    Me: float
    Te: float
    gas: PerfectGas

    def mean(self, yq):
        """U, U', U'', T, T', T'' at yq (y/L); free stream beyond the dense grid."""
        yq = np.asarray(yq, float)
        inside = yq <= self.y[-1]
        yc = np.clip(yq, 0, self.y[-1])
        out = [self.U(yc), self.dU(yc), self.dU(yc, 1), self.T(yc), self.dT(yc), self.dT(yc, 1)]
        fill = [1.0, 0.0, 0.0, 1.0, 0.0, 0.0]
        return [np.where(inside, o, f) for o, f in zip(out, fill)]


def similarity_profile(Me: float, Te: float, Tw: float | None, gas: PerfectGas = PerfectGas(),
                       eta_max: float = 14.0, n: int = 4000, tol: float = 1e-9) -> Profile:
    """Tw = None gives an adiabatic wall."""
    g_ = gas.gamma
    mue = float(gas.mu(Te))
    Pr = gas.Pr

    def C(gv):
        gv = np.maximum(gv, 1e-3)
        return gas.mu(gv * Te) / mue / gv

    def rhs(eta, s):
        f, fp, S, gv, Q = s
        c = C(gv)
        fpp = S / c
        gp = Pr * Q / c
        return np.vstack([fp, fpp, -f * fpp, gp, -f * gp - (g_ - 1) * Me**2 * c * fpp**2])

    def bc(a, b):
        wall_T = a[3] - Tw / Te if Tw is not None else a[4]
        return np.array([a[0], a[1], wall_T, b[1] - 1.0, b[3] - 1.0])

    eta = np.linspace(0, eta_max, 400)
    fp0 = np.tanh(eta / 1.5)
    gr = 1 + np.sqrt(Pr) * 0.5 * (g_ - 1) * Me**2
    gw = Tw / Te if Tw is not None else gr
    g0 = gw * (1 - fp0) + fp0 + 0.5 * (g_ - 1) * Me**2 * np.sqrt(Pr) * fp0 * (1 - fp0)
    s0 = np.vstack([cumulative_trapezoid(fp0, eta, initial=0), fp0, np.gradient(fp0, eta) * C(g0),
                    g0, np.gradient(g0, eta) * C(g0) / Pr])
    sol = solve_bvp(rhs, bc, eta, s0, tol=tol, max_nodes=200000)
    if not sol.success:
        raise RuntimeError(f"similarity solve failed: {sol.message}")

    e = np.linspace(0, eta_max, n)
    f, fp, S, gv, Q = sol.sol(e)
    c = C(gv)
    fpp, gp = S / c, Pr * Q / c
    y = np.sqrt(2) * cumulative_trapezoid(gv, e, initial=0)
    dU = fpp / (np.sqrt(2) * gv)            # dU/d(y/L)
    dT = gp / (np.sqrt(2) * gv)
    y99 = float(np.interp(0.99, fp, y))
    return Profile(y, CubicSpline(y, fp), CubicSpline(y, dU), CubicSpline(y, gv), CubicSpline(y, dT),
                   y99, Me, Te, gas)
