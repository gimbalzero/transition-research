"""Reference closures with their published constants (nothing tuned here).

Each returns nu_t+ given (yp, eta, S, ctx); see rans1d.solve.
"""
from __future__ import annotations

import numpy as np

KAPPA = 0.41


def van_driest(kappa=KAPPA, A=26.0):
    """Prandtl mixing length kappa*y with van Driest damping, no outer limit."""
    def f(yp, eta, S, ctx):
        l = kappa * yp * (1.0 - np.exp(-yp / A))
        return l**2 * np.abs(S)
    f.label = f"van Driest (kappa={kappa}, A+={A:g})"
    return f


def nikuradse_van_driest(kappa=KAPPA, A=26.0):
    """Nikuradse's pipe mixing-length profile (l/R = 0.14 - 0.08(1-eta)^2 - 0.06(1-eta)^4)
    with van Driest damping; the classical engineering model for pipes and channels."""
    def f(yp, eta, S, ctx):
        lo = ctx["Re_tau"] * (0.14 - 0.08 * (1 - eta) ** 2 - 0.06 * (1 - eta) ** 4)
        l = lo * (1.0 - np.exp(-yp / A))
        return l**2 * np.abs(S)
    f.label = "Nikuradse + van Driest"
    return f


def cess(kappa=0.426, A=25.4):
    """Cess (1958) / Reynolds & Tiederman (1967) eddy viscosity for channels, constants of
    del Alamo & Jimenez (2006)."""
    def f(yp, eta, S, ctx):
        Re = ctx["Re_tau"]
        g = (2 * eta - eta**2) * (3 - 4 * eta + 2 * eta**2)
        return 0.5 * np.sqrt(1 + (kappa * Re / 3) ** 2 * g**2 * (1 - np.exp(-yp / A)) ** 2) - 0.5
    f.label = "Cess / Reynolds-Tiederman"
    return f


REFERENCE = dict(van_driest=van_driest, nikuradse=nikuradse_van_driest, cess=cess)
