"""Laminar exact solutions for src/turbmom/b1d_rsm.py (all stresses zero). Pass line: 0.01% of the largest velocity,
on 400 cells. (On 200 cells the two transpiration cases, with V h / nu = 5, are at 0.02-0.03%: second order.)

Run:  python validation/turbmom_b1d_rsm_laminar.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm as m  # noqa: E402


def curved(r, K=1.0, nu=0.1, a=1.0, b=2.0):
    """U/r = -K/(2 nu) ln r + A/r^2 + B, zero on both walls."""
    A, B = np.linalg.solve([[a**-2, 1.0], [b**-2, 1.0]], [K / (2 * nu) * np.log(a), K / (2 * nu) * np.log(b)])
    return r * (-K / (2 * nu) * np.log(r) + A / r**2 + B)


def transp(y, V=0.1, nu=0.02, f=1.0, Uw=2.0, om=0.0):
    g = f + 2 * om * V
    return g * y / V + (Uw - g / V) * np.expm1(V * y / nu) / np.expm1(V / nu)


NU = 0.1
CASES = [
    ("plane channel", m.Case("plane", 0, 1, "wall", "sym", nu=NU, f=1), lambda y: {0: y * (2 - y) / (2 * NU)}),
    ("plane Couette", m.Case("plane", 0, 1, "wall", "wall", nu=NU, Uhi=(2.0, 0)), lambda y: {0: 2 * y}),
    ("Couette-Poiseuille", m.Case("plane", 0, 1, "wall", "wall", nu=NU, f=1, Uhi=(2.0, 0)),
     lambda y: {0: 2 * y + y * (1 - y) / (2 * NU)}),
    ("transpiration", m.Case("plane", 0, 1, "wall", "wall", nu=0.02, f=1, V=0.1, Uhi=(2.0, 0)),
     lambda y: {0: transp(y)}),
    ("transpiration + rotation", m.Case("plane", 0, 1, "wall", "wall", nu=0.02, f=1, V=0.1, omega=2.0, Uhi=(2.0, 0)),
     lambda y: {0: transp(y, om=2.0)}),
    ("pipe", m.Case("cyl", 0, 1, "axis", "wall", nu=NU, f=2), lambda r: {1: 2 * (1 - r**2) / (4 * NU)}),
    ("annulus, axial", m.Case("cyl", 0.5, 1, "wall", "wall", nu=NU, f=1),
     lambda r: {1: (0.25 - r**2 + (1 - 0.25) * np.log(r / 0.5) / np.log(2.0)) / (4 * NU)}),
    ("curved channel", m.Case("cyl", 1, 2, "wall", "wall", nu=NU, K=1.0), lambda r: {0: curved(r)}),
    ("rotating pipe, inertial frame", m.Case("cyl", 0, 1, "axis", "wall", nu=NU, f=2, Uhi=(3.0, 0)),
     lambda r: {0: 3 * r, 1: 2 * (1 - r**2) / (4 * NU)}),
    ("rotating pipe, wall frame", m.Case("cyl", 0, 1, "axis", "wall", nu=NU, f=2, omega=3.0),
     lambda r: {0: 0 * r, 1: 2 * (1 - r**2) / (4 * NU)}),
]

if __name__ == "__main__":
    print("%-30s %11s %11s %11s  %s" % ("case", "n = 100", "n = 200", "n = 400", "status at 400"))
    allok = True
    for name, case, exact in CASES:
        errs = []
        for n in (100, 200, 400):
            s = m.Solver(case, n)
            q = np.zeros((n, m.NV))
            q = s.momentum(q)
            ex = exact(s.yc)
            scale = max(np.abs(v).max() for v in ex.values())
            errs.append(max(np.abs(q[:, i] - v).max() for i, v in ex.items()) / scale)
        ok = errs[-1] <= 1e-4
        allok &= ok
        print("%-30s %11.2e %11.2e %11.2e  %s" % (name, *errs, "ok" if ok else "FAIL"))
    print("all within 0.01%:", allok)
