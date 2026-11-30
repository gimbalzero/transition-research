"""Helpers linking similarity profiles to dimensional cone/plate stations."""
from __future__ import annotations

import numpy as np


def displacement_thickness(profile) -> float:
    """delta* / L = int (1 - rho U / (rho_e U_e)) d(y/L), with rho/rho_e = 1/T."""
    y = profile.y
    return float(np.trapezoid(1 - profile.U(y) / profile.T(y), y))


def blasius_length(nu_e: float, U_e: float, x: float, cone: bool) -> float:
    """L = sqrt(nu_e x / U_e), divided by sqrt(3) on a sharp cone (Mangler)."""
    L = np.sqrt(nu_e * x / U_e)
    return L / np.sqrt(3.0) if cone else L
