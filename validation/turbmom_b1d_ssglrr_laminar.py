"""Laminar exact solutions for src/turbmom/b1d_ssglrr.py (turbulence off, 400 cells; pass line 1e-4).

Run:  python validation/turbmom_b1d_ssglrr_laminar.py
The momentum equations are linear: where a flow is driven to a bulk velocity, two solves fix the driving value.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402

N = 400


def laminar(case):
    """(solver, q) of the laminar solution."""
    sol = m.Solver(case, N)
    q = np.zeros((N, m.NV))
    q[:, m.S] = 1e-3
    zero = q.copy()
    if case.constraint is None:
        return sol, sol.momentum(q, nu_t=np.zeros(N))
    out = []
    for v in (0.0, 1.0):
        sol.set_drive(v)
        u = sol.momentum(zero, nu_t=np.zeros(N))
        out.append((sol.measure(u)[0], u))
    w = (case.constraint[2] - out[0][0]) / (out[1][0] - out[0][0])
    sol.set_drive(w)
    return sol, (1 - w) * out[0][1] + w * out[1][1]


def channel():
    c = m.channel(100.0)
    sol, q = laminar(c)
    return [("U_b+", sol.bulk(q), 1 / (3 * c.nu))]


def pipe():
    re_b = 2000.0
    c = m.pipe(re_b, 0.1)
    sol, q = laminar(c)
    return [("lambda", m.output(sol, q, "pipe")[0], 64 / re_b)]


def couette():
    c = m.couette(1000.0, 0.05)
    sol, q = laminar(c)
    return [("C_f", m.output(sol, q, "couette")[0], 2 * c.nu)]


def rotating_channel():
    c = m.rotating_channel(2000.0, 1.0, 0.05)
    sol, q = laminar(c)
    lo, hi = m.output(sol, q, "rotating_channel")
    exact = np.sqrt(3 * c.nu) / c.nu
    return [("Re_tau unstable side", lo, exact), ("Re_tau stable side", hi, exact)]


def rotating_pipe():
    re_b = 2000.0
    c = m.rotating_pipe(re_b, 0.7, 0.1)
    sol, q = laminar(c)
    return [("lambda", m.output(sol, q, "rotating_pipe")[0], 64 / re_b), ("largest swirl", np.abs(q[:, 0]).max(), 0.0)]


def curved_channel():
    c = m.curved_channel(1500.0, 5.0, 0.05)
    sol, q = laminar(c)
    r1, r2 = c.a, c.b

    def shape(r, C):
        """U = A r + B/r + C r ln r with U(r1) = U(r2) = 0 (C = -K / 2 nu)."""
        A, B = np.linalg.solve([[r1, 1 / r1], [r2, 1 / r2]], [-C * r1 * np.log(r1), -C * r2 * np.log(r2)])
        return A * r + B / r + C * r * np.log(r), A, B

    rq, wq = np.polynomial.legendre.leggauss(60)
    r = 0.5 * (r1 + r2) + 0.5 * (r2 - r1) * rq
    bulk = np.sum(0.5 * (r2 - r1) * wq * shape(r, 1.0)[0] * r) / (5.0 * (r2 - r1))
    C = 1.0 / bulk
    _, A, B = shape(r1, C)
    cf = [2 * c.nu * abs(C - 2 * B / x**2) for x in (r1, r2)]       # U' - U/r = C - 2 B / r^2
    lo, hi = m.output(sol, q, "curved_channel")
    return [("C_f convex", lo, cf[0]), ("C_f concave", hi, cf[1])]


def annulus():
    al, rb = 0.3, 2000.0
    ri = al / (1 - al)
    ro = ri + 1
    c = m.Case("cyl", ri, ro, "wall", "wall", nu=1.0 / rb, f=1.0, constraint=("area", 1, 1.0), stretch=2.5)
    sol, q = laminar(c)
    nu = c.nu
    ln = (ro**2 - ri**2) / np.log(ro / ri)
    # U = f/(4 nu) (ro^2 - r^2 + ln ln(r/ro)); area mean = f/(8 nu) (ro^2 + ri^2 - ln)
    f = 8 * nu / (ro**2 + ri**2 - ln)
    cf = [2 * nu * abs(f / (4 * nu) * (-2 * x + ln / x)) for x in (ri, ro)]
    lo, hi = sol.wall_stress(q)
    return [("C_f inner", 2 * abs(lo[1]), cf[0]), ("C_f outer", 2 * abs(hi[1]), cf[1])]


def injection():
    re_m, v = 4000.0, 0.002
    c = m.Case("plane", 0.0, 2.0, "wall", "wall", nu=2.0 / re_m, f=1.0, V=v, constraint=("area", 0, 1.0))
    sol, q = laminar(c)
    nu = c.nu
    e = np.expm1(2 * v / nu)
    # U = f/V (y - 2 (exp(V y/nu) - 1)/e); mean = f/V (1 - 2 (nu/(2 V) - 1/e))
    f = v / (1 - 2 * (nu / (2 * v) - 1 / e))
    du = [f / v * (1 - 2 * (v / nu) * np.exp(v * y / nu) / e) for y in (0.0, 2.0)]
    lo, hi = sol.wall_stress(q)
    return [("C_f blown", 2 * abs(lo[0]), 2 * nu * abs(du[0])), ("C_f suction", 2 * abs(hi[0]), 2 * nu * abs(du[1]))]


if __name__ == "__main__":
    bad = 0
    for fun in (channel, pipe, couette, rotating_channel, rotating_pipe, curved_channel, annulus, injection):
        for name, got, exact in fun():
            err = abs(got - exact) if exact == 0.0 else abs(got / exact - 1)
            bad += not err <= 1e-4
            print("%-17s %-22s computed %.8g exact %.8g error %.1e" % (fun.__name__, name, got, exact, err))
    print("failed:", bad)
