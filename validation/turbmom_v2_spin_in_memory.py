"""Exploration, screen-grade, paper only: can rotation enter the memory of version 2?  Page with the checks, pushed before the results:
reports/turbmom_ops/ideas/v2_spin_in_memory.md"""
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import expm

sys.path.insert(0, str(Path(__file__).resolve().parent))
from turbmom_v2_lra_box import Lagrangian  # noqa: E402


def exponential():
    r, w = np.polynomial.legendre.leggauss(200)
    r, w = 20 * (r + 1), 20 * w                                          # lags 0 to 40, mu = 1
    f = np.sqrt(2) * np.exp(-r)
    return max(abs(0.5 * abs(w @ (f * np.exp(1j * o * r))) ** 2 * (1 + o * o) - 1) for o in (0, 0.5, 1, 3))


def small_system():
    """dimension 9; B(u,u) = sum T_ijk u_j u_k with u.B(u,u) = 0;  E_r = rotation exp(M r) with M antisymmetric"""
    rng, n = np.random.default_rng(2), 9
    T = rng.normal(size=(n, n, n))
    T = T + T.transpose(0, 2, 1)
    T = T - (T + T.transpose(1, 0, 2) + T.transpose(2, 1, 0)) / 3        # cyclic sum zero
    B = lambda a: np.einsum("ijk,j,k", T, a, a)
    M = rng.normal(size=(n, n)); M = M - M.T
    r = np.linspace(0, 6, 121)
    f = np.exp(-r) * np.cos(2 * r)
    u = rng.normal(size=n)
    F = sum(c * expm(M * s).T @ B(expm(M * s) @ u) for c, s in zip(f, r))
    return abs(u @ F) / (np.linalg.norm(u) * np.linalg.norm(F))


def seventh(o):
    s = np.linspace(0, 40, 4001)
    a = [np.exp(-c * s / 2 - 1j * q * o * s) for c, q in ((0.3, 1.0), (0.5, -0.4), (0.2, 0.7))]
    return np.trapezoid(np.abs(a[0] * a[1].conj() * a[2].conj()) ** 2, s)


def pressure_memory():
    b = Lagrangian(0.005, 60, 12, 10, 300)
    b.visc = 0.0
    Phi = b.memory(1.72 * b.k ** (-5 / 3))
    k0 = 0.3
    at = CubicSpline(np.log(b.k), np.log(np.maximum(Phi[:, 1:], 1e-300)))
    out = []
    for p, q in ((1, 1), (0.5, 1), (0.1, 1)):
        P = np.concatenate([[0], sum(np.exp(at(np.log(k0 * x))) for x in (1, p, q))])
        t = np.linspace(0, b.t[np.searchsorted(P, 30)], 20001)
        S = np.exp(-CubicSpline(b.t, P)(t))
        th0 = np.trapezoid(S, t)
        o = np.linspace(0, 12 / th0, 241)
        th = np.array([np.trapezoid(S * np.cos(x * t), t) for x in o]) / th0
        out.append((p, q, th.min(), np.interp(1 / th0, o, th)))
    return out


if __name__ == "__main__":
    a = exponential()
    print("(1) exponential loss: theta (mu^2 + w^2)/mu - 1 at most %.1e:" % a, "holds" if a < 1e-6 else "FAILS")
    a = small_system()
    print("(2) energy change of the new exchange over its size %.0e:" % a, "holds" if a < 1e-12 else "FAILS")
    a = max(abs(seventh(o) / seventh(0) - 1) for o in (0.5, 2, 10))
    print("(3) seventh form: triad time with rotation over without, minus 1: %.0e:" % a, "holds, rotation has no effect" if a < 1e-12 else "FAILS")
    res = pressure_memory()
    for p, q, low, half in res:
        print("    triad 1:%g:%g  lowest cosine transform %.1e of its value at 0;  theta(w = 1/theta0)/theta0 = %.3f (exponential loss: 0.500)" % (p, q, low, half))
    print("(4) cosine transform not negative:", "holds" if min(r[2] for r in res) > -1e-3 else "FAILS")
