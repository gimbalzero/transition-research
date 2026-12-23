"""SPEC section 8 check 1 for the SSG/LRR-omega sink flow and supersonic channel and pipe: laminar exact solutions,
400 cells, pass line 1e-4.

Run:  python validation/turbmom_b1d_ssglrr_laminar_layers.py
Off-row inputs. The stresses are held at zero and only the mean equations of b1d_ssglrr_layers are solved (Newton on
those columns and, for the supersonic flows, the force and pressure constant with their two constraints).
Exact: sink f = 3 tanh^2(eta/sqrt(2K) + atanh(sqrt(2/3))) - 2; compressible flow with constant viscosity, where u and
theta are polynomials and the bulk integrals are done by Gauss quadrature.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr_layers as L  # noqa: E402


def mean_only(problem, q, cols):
    """Newton (dense, forward differences) on the columns `cols` and the problem's global unknowns."""
    n = problem.n
    m = problem.g.size

    def res(v):
        qq = q.copy()
        qq[:, cols] = v[:n * len(cols)].reshape(n, len(cols))
        if m:
            problem.g = v[n * len(cols):].copy()
        r = problem.residual(qq)[:, cols].ravel()
        return np.r_[r, problem.constraints(qq)] if m else r

    v = np.r_[q[:, cols].ravel(), problem.g] if m else q[:, cols].ravel()
    for _ in range(30):
        r = res(v)
        J = np.empty((v.size, v.size))
        for j in range(v.size):
            h = 1e-7 * max(abs(v[j]), 1e-3)
            w = v.copy()
            w[j] += h
            J[:, j] = (res(w) - r) / h
        dv = np.linalg.solve(J, -r)
        v = v + dv
        if np.max(np.abs(dv) / (np.abs(v) + 1.0)) < 1e-11:
            break
    q = q.copy()
    q[:, cols] = v[:n * len(cols)].reshape(n, len(cols))
    if m:
        problem.g = v[n * len(cols):].copy()
    return q


def sink():
    K = 2e-3
    a = np.arctanh(np.sqrt(2.0 / 3.0))

    def f(eta):
        return 3 * np.tanh(eta / np.sqrt(2 * K) + a)**2 - 2

    end = 8 * np.sqrt(2 * K)
    p = L.Sink(K, 400, end, stretch=1.5, far=np.array([f(end), 0, 0, 0, 0, 1e-3]))
    q = np.zeros((400, 6))
    q[:, 0] = np.minimum(p.yc / np.sqrt(2 * K), 1.0)
    q[:, 5] = 1e-3
    q = mean_only(p, q, [0])
    fine = np.linspace(0.0, end, 200001)
    u = f(fine)
    theta = np.trapezoid(u * (1 - u), fine)
    exact = (theta / K, np.trapezoid(1 - u, fine) / theta)
    got = p.outputs(q)[:2]
    return [("Re_theta", got[0], exact[0]), ("H", got[1], exact[1])]


def compressible(pipe):
    Re_b, M, Pr = (3000.0, 2.0, 0.71) if pipe else (3000.0, 2.0, 0.72)
    mu = 2.0 / Re_b
    xq, wq = np.polynomial.legendre.leggauss(80)
    x, w = 0.5 * (xq + 1), 0.5 * wq * ((0.5 * (xq + 1)) * 2 if pipe else 1.0)
    c = (L.GAMMA - 1) * M**2 * Pr
    if pipe:                                  # u = F (1 - r^2)/(4 mu), theta = 1 + c F^2 (1 - r^4)/(64 mu^2)
        shape_u, shape_t = (1 - x**2) / (4 * mu), c * (1 - x**4) / (64 * mu**2)
        wall_du = lambda F: F / (2 * mu)  # noqa: E731
    else:                                     # y from the wall: u = F (y - y^2/2)/mu, theta - 1 = c F^2 (1-(1-y)^4)/(12 mu^2)
        shape_u, shape_t = (x - x**2 / 2) / mu, c * (1 - (1 - x)**4) / (12 * mu**2)
        wall_du = lambda F: F / mu  # noqa: E731
    F = mu * (8 if pipe else 3)
    for _ in range(60):                       # mass flux over mean density = 1 fixes F; then P
        def flux(F_):
            th = 1 + shape_t * F_**2
            return np.sum(w * F_ * shape_u / th) / np.sum(w / th)
        h = 1e-7 * F
        F -= (flux(F) - 1) / ((flux(F + h) - flux(F)) / h)
    P = 1 / np.sum(w / (1 + shape_t * F**2))
    p = L.Compressible(Re_b, M, Pr, 400, pipe=pipe, stretch=1.5, const_mu=True)
    q = np.zeros((400, 7))
    q[:, 5] = 1e-3
    q[:, 6] = 1.0
    q[:, 0] = 2 * (1 - p.yc**2) if pipe else 1.5 * p.yc * (2 - p.yc)      # a parabola of mean 1: only a start
    p.g = np.array([mu * (8 if pipe else 3), 1.0])
    q = mean_only(p, q, [0, 6])
    name = "pipe" if pipe else "channel"
    return [("C_f %s" % name, p.cf(q), 2 * mu * wall_du(F)), ("F %s" % name, p.g[0], F), ("P %s" % name, p.g[1], P)]


if __name__ == "__main__":
    np.seterr(all="ignore")
    bad = 0
    for case in (sink(), compressible(False), compressible(True)):
        for name, got, exact in case:
            err = abs(got / exact - 1)
            bad += not err <= 1e-4
            print("%-14s computed %.8g exact %.8g error %.1e" % (name, got, exact, err))
    print("failed:", bad)
