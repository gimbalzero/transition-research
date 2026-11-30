"""Inviscid supersonic flow over a sharp circular cone (Taylor-Maccoll)."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from .gas import PerfectGas


@dataclass
class ConeEdge:
    shock_angle_deg: float
    M: float
    p: float
    T: float
    rho: float
    U: float
    mu: float
    # State immediately behind the oblique shock (what Schuabb et al. 2025, Table 1,
    # tabulate as the "post-shock" free stream).
    M_shock: float = float("nan")
    p_shock: float = float("nan")
    T_shock: float = float("nan")

    @property
    def nu(self) -> float:
        return self.mu / self.rho


def _cone_angle_for_shock(beta, M1, g):
    """Integrate Taylor-Maccoll inward from the shock; return the cone angle (rad)."""
    M1n = M1 * np.sin(beta)
    if M1n <= 1.0:
        return np.nan
    M2n2 = (1 + 0.5 * (g - 1) * M1n**2) / (g * M1n**2 - 0.5 * (g - 1))
    delta = np.arctan(2 / np.tan(beta) * (M1n**2 - 1) / (M1**2 * (g + np.cos(2 * beta)) + 2))
    M2 = np.sqrt(M2n2) / np.sin(beta - delta)
    V = (2 / ((g - 1) * M2**2) + 1) ** -0.5          # V / V_max
    Vr, Vt = V * np.cos(beta - delta), -V * np.sin(beta - delta)
    k = 0.5 * (g - 1)

    def rhs(th, s):
        vr, vt = s
        a2 = k * (1 - vr**2 - vt**2)
        return [vt, (vt**2 * vr - a2 * (2 * vr + vt / np.tan(th))) / (a2 - vt**2)]

    ev = lambda th, s: s[1]
    ev.terminal = True
    sol = solve_ivp(rhs, [beta, 1e-4], [Vr, Vt], events=ev, rtol=1e-12, atol=1e-14)
    if not sol.t_events[0].size:
        return np.nan
    return sol.t_events[0][0], sol.y_events[0][0][0]


def cone_edge(M1: float, p1: float, T1: float, half_angle_deg: float, gas: PerfectGas = PerfectGas()) -> ConeEdge:
    g = gas.gamma
    thc = np.radians(half_angle_deg)
    mu_ang = np.arcsin(1 / M1)

    def resid(beta):
        out = _cone_angle_for_shock(beta, M1, g)
        return (out[0] if isinstance(out, tuple) else 0.0) - thc

    lo, hi = mu_ang * 1.0001, np.radians(30.0)
    beta = brentq(resid, lo, hi, xtol=1e-14)
    _, Vc = _cone_angle_for_shock(beta, M1, g)
    Mc = np.sqrt(2 / (g - 1) * Vc**2 / (1 - Vc**2))
    T0 = T1 * (1 + 0.5 * (g - 1) * M1**2)
    Tc = T0 / (1 + 0.5 * (g - 1) * Mc**2)
    # Total pressure behind the oblique shock, then isentropic to the surface.
    M1n = M1 * np.sin(beta)
    p01 = p1 * (1 + 0.5 * (g - 1) * M1**2) ** (g / (g - 1))
    r = ((g + 1) * M1n**2 / ((g - 1) * M1n**2 + 2)) ** (g / (g - 1)) * \
        ((g + 1) / (2 * g * M1n**2 - (g - 1))) ** (1 / (g - 1))
    pc = p01 * r * (1 + 0.5 * (g - 1) * Mc**2) ** (-g / (g - 1))
    rho = pc / (gas.R * Tc)
    U = Mc * float(gas.sound_speed(Tc))
    M2n2 = (1 + 0.5 * (g - 1) * M1n**2) / (g * M1n**2 - 0.5 * (g - 1))
    delta = np.arctan(2 / np.tan(beta) * (M1n**2 - 1) / (M1**2 * (g + np.cos(2 * beta)) + 2))
    M_sh = np.sqrt(M2n2) / np.sin(beta - delta)
    p_sh = p1 * (1 + 2 * g / (g + 1) * (M1n**2 - 1))
    T_sh = T1 * (p_sh / p1) * (2 + (g - 1) * M1n**2) / ((g + 1) * M1n**2)
    return ConeEdge(np.degrees(beta), Mc, pc, Tc, rho, U, float(gas.mu(Tc)), M_sh, p_sh, T_sh)
