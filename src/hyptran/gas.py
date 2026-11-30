"""Calorically perfect gas with a temperature-dependent viscosity law.

Defaults follow Schuabb et al., J. Fluid Mech. 1017 A33 (2025), Sec. 2.1:
nitrogen, R = 296.7 J/(kg K), gamma = 1.4, Pr = 0.71, Keyes viscosity law.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

# Keyes (1951) constants for N2: mu = a0*sqrt(T) / (1 + (a/T) * 10**(-a1/T)).
# At 300 K this gives 1.79e-5 Pa s, matching tabulated N2 viscosity.
KEYES_N2 = (1.418e-6, 116.4, 5.0)
# Sutherland constants for N2 (White, Viscous Fluid Flow): mu_ref, T_ref, S.
SUTHERLAND_N2 = (1.663e-5, 273.0, 107.0)
# Sutherland constants for air (White): mu_ref, T_ref, S.
SUTHERLAND_AIR = (1.716e-5, 273.15, 110.4)


@dataclass(frozen=True)
class PerfectGas:
    R: float = 296.7
    gamma: float = 1.4
    Pr: float = 0.71
    law: str = "keyes"

    @property
    def cp(self) -> float:
        return self.gamma * self.R / (self.gamma - 1.0)

    def mu(self, T):
        T = np.asarray(T, dtype=complex if np.iscomplexobj(T) else float)
        if self.law == "keyes":
            a0, a, a1 = KEYES_N2
            return a0 * np.sqrt(T) / (1.0 + (a / T) * 10.0 ** (-a1 / T))
        if self.law in ("sutherland", "sutherland_air"):
            m0, T0, S = SUTHERLAND_N2 if self.law == "sutherland" else SUTHERLAND_AIR
            return m0 * (T / T0) ** 1.5 * (T0 + S) / (T + S)
        raise ValueError(f"unknown viscosity law {self.law!r}")

    def dmu_dT(self, T):
        """First derivative by complex step (exact to round-off for analytic laws)."""
        T = np.asarray(T, dtype=float)
        h = 1e-20 * np.maximum(1.0, np.abs(T))
        return np.imag(self.mu(T + 1j * h)) / h

    def d2mu_dT2(self, T):
        T = np.asarray(T, dtype=float)
        h = 1e-4 * np.maximum(1.0, np.abs(T))
        return (self.dmu_dT(T + h) - self.dmu_dT(T - h)) / (2 * h)

    def sound_speed(self, T):
        return np.sqrt(self.gamma * self.R * np.asarray(T))
