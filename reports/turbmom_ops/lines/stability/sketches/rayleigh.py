"""Sketch-lane inviscid (Rayleigh) shooting for jets, spatial or temporal. Screen-grade.

Pressure form:  plane  p'' - 2U'/(U-c) p' - a^2 p = 0
                round  p'' + (1/r - 2U'/(U-c)) p' - (a^2 + n^2/r^2) p = 0,     c = w/a.
Plane: integrated from the far field (decaying solution) to the centre plane. Round: an inward and an outward
solution are matched at r = 1. The mismatch is the dispersion function.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import kve


def mismatch(a, w, U, U1, kind, Y=14.0, eps=1e-3, rtol=1e-9):
    """kind: 'sinuous', 'varicose' (plane) or integer n (round)."""
    c = w / a
    rnd = not isinstance(kind, str)
    if rnd:
        n = kind
        # K_n(a r) log-derivative: K_n' = -K_{n-1} - (n/z) K_n
        z = a * Y
        g0 = a * (-kve(n - 1, z) / kve(n, z) - n / z)
        def rhs(r, q):
            return [q[1], -(1 / r - 2 * U1(r) / (U(r) - c)) * q[1] + (a * a + n * n / r**2) * q[0]]
    else:
        g0 = -a
        def rhs(y, q):
            return [q[1], 2 * U1(y) / (U(y) - c) * q[1] + a * a * q[0]]
    if rnd:                               # match an inward and an outward (regular at the axis) solution at rm
        rm = 1.0
        si = solve_ivp(rhs, (Y, rm), np.array([1.0 + 0j, g0]), rtol=rtol, atol=1e-12, method="DOP853")
        q0 = np.array([eps**n + 0j, n * eps ** (n - 1) + 0j]) if n else np.array([1.0 + 0j, 0j])
        so = solve_ivp(rhs, (eps, rm), q0, rtol=rtol, atol=1e-14, method="DOP853")
        (p1, d1), (p2, d2) = si.y[:, -1], so.y[:, -1]
        return (p1 * d2 - p2 * d1) / ((abs(p1) + abs(d1)) * (abs(p2) + abs(d2)))
    sol = solve_ivp(rhs, (Y, 0.0), np.array([1.0 + 0j, g0]), rtol=rtol, atol=1e-12, method="DOP853")
    p, dp = sol.y[0, -1], sol.y[1, -1]
    nrm = abs(p) + abs(dp)
    return (p if kind == "sinuous" else dp) / nrm


def secant(f, x0, x1, tol=1e-9, itmax=60):
    f0, f1 = f(x0), f(x1)
    for _ in range(itmax):
        if f1 == f0:
            break
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        x0, f0, x1, f1 = x1, f1, x2, f(x2)
        if abs(x1 - x0) < tol * max(1.0, abs(x1)):
            return x1
    raise RuntimeError("secant failed")


def spatial(w, guess, U, U1, kind, **kw):
    f = lambda a: mismatch(a, w, U, U1, kind, **kw)
    return secant(f, guess, guess * (1 + 1e-3) + 1e-4j)


def temporal(a, guess, U, U1, kind, **kw):
    f = lambda w: mismatch(a, w, U, U1, kind, **kw)
    return secant(f, guess, guess * (1 + 1e-3) + 1e-4j)
