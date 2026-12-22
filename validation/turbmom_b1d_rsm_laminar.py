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

def driven():
    """The driving value solved for (flow rate or wall stress), turbulence off: linear in the driving value."""
    M1 = curved_mean = None
    x, w = np.polynomial.legendre.leggauss(60)
    r = 1.5 + 0.5 * x
    M1 = float(np.sum(0.5 * w * curved(r)))                        # gap mean of the curved solution at K = 1
    cases = [
        ("rotating channel, flow rate", m.Case("plane", 0, 2, "wall", "wall", nu=NU, omega=0.4, f=1,
                                               constraint=("area", 0, 1.0), drive="f"), 3 * NU),
        ("curved channel, flow rate", m.Case("cyl", 1, 2, "wall", "wall", nu=NU, K=1,
                                             constraint=("gap", 0, 1.0), drive="K"), 1.0 / M1),
        ("rotating pipe, flow rate", m.Case("cyl", 0, 1, "axis", "wall", nu=NU, omega=2.0, f=1,
                                            constraint=("area", 1, 1.0), drive="f"), 8 * NU),
        ("Couette, lower-wall stress", m.Case("plane", 0, 2, "wall", "wall", nu=NU, Uhi=(1.0, 0),
                                              constraint=("wall_lo", 0, 1.0), drive="Uhi"), 2.0 / NU),
        ("Couette, moving-wall stress", m.Case("plane", 0, 2, "wall", "wall", nu=NU, Uhi=(1.0, 0),
                                               constraint=("wall_hi", 0, 1.0), drive="Uhi"), 2.0 / NU),
    ]
    print("\n%-30s %11s %11s %11s  %s" % ("driving value, error", "n = 100", "n = 200", "n = 400", "status at 400"))
    ok_all = True
    for name, case, exact in cases:
        errs = []
        for n in (100, 200, 400):
            vals = []
            for d in (1.0, 2.0):
                s = m.Solver(case, n)
                s.set_drive(d)
                vals.append(s.measure(s.momentum(np.zeros((n, m.NV))))[0])
            d = 1.0 + (case.constraint[2] - vals[0]) / (vals[1] - vals[0])
            errs.append(abs(d / exact - 1))
        ok = errs[-1] <= 1e-4
        ok_all &= ok
        print("%-30s %11.2e %11.2e %11.2e  %s" % (name, *errs, "ok" if ok else "FAIL"))
    print("all within 0.01%:", ok_all)


def frames():
    """Frame invariance of the discrete equations, on arbitrary states (no flow is solved)."""
    rng = np.random.default_rng(1)

    def state(n):
        q = np.zeros((n, m.NV))
        q[:, 0:2] = rng.uniform(-1, 1, (n, 2))
        A = rng.uniform(-0.3, 0.3, (n, 3, 3))
        R = A @ np.swapaxes(A, 1, 2) + 0.2 * np.eye(3)
        q[:, 2:8] = m.pack(R)
        q[:, 8] = rng.uniform(1, 2, n)
        q[:, 9] = rng.uniform(0.1, 0.9, n)
        return q

    print("\nframe invariance: largest difference of the residuals, each unknown over its own largest residual")

    def rel(a, b):
        scale = np.abs(a).max(axis=0)
        use = scale > 0
        return float(np.max(np.abs(a - b).max(axis=0)[use] / scale[use]))
    n, om = 80, 0.7
    for lo, a in (("axis", 0.0), ("wall", 1.0)):               # rotating pipe; curved channel in a rotating frame
        rot = m.Case("cyl", a, a + 1, lo, "wall", nu=1e-2, f=1, K=0.5, omega=om)
        ine = m.Case("cyl", a, a + 1, lo, "wall", nu=1e-2, f=1, K=0.5, omega=0.0,
                     Ulo=(om * a, 0.0), Uhi=(om * (a + 1), 0.0))
        s1, s2 = m.Solver(rot, n), m.Solver(ine, n)
        q = state(n)
        q2 = q.copy()
        q2[:, 0] += om * s2.yc
        r1, r2 = s1.residual(q), s2.residual(q2)
        print("  %-48s %.2e" % ("rotating frame against inertial, from the " + lo,
                                rel(r1, r2)))
    # plane channel: rotation reversed and the channel mirrored in y
    sign = np.ones(m.NV)
    sign[[2 + 3, 2 + 5]] = -1
    q = state(n)
    s1 = m.Solver(m.Case("plane", 0, 2, "wall", "wall", nu=1e-2, f=1, omega=om), n)
    s2 = m.Solver(m.Case("plane", 0, 2, "wall", "wall", nu=1e-2, f=1, omega=-om), n)
    r1, r2 = s1.residual(q), s2.residual(q[::-1] * sign)
    print("  %-48s %.2e" % ("plane channel, Omega reversed and mirrored",
                            rel(r1, r2[::-1] * sign)))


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
    driven()
    frames()
