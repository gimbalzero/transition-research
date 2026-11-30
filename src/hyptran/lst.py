"""Compressible local linear stability theory (parallel flow), spatial problem.

The linear operator is derived symbolically from the full compressible Navier-Stokes
equations (ideal gas; Stokes hypothesis; constant Pr)
linearised about a parallel mean flow U(y), T(y), rho = 1/T. Unknowns are pressure, velocity
and temperature (pressure rather than density keeps the operator well conditioned as
M -> 0). Perturbations are
q(y) exp(i(alpha x + beta z - omega t)). Nondimensionalisation: lengths by L, velocity by
U_e, density/temperature/viscosity by edge values, pressure by rho_e U_e^2.

Discretisation: Chebyshev collocation with the Malik (1990) algebraic map. The spatial
eigenproblem is quadratic in alpha and is solved through a companion linearisation.
"""
from __future__ import annotations

import functools
from dataclasses import dataclass

import numpy as np
import scipy.linalg as sla
import sympy as sp

VARS = ["p", "u", "v", "w", "th"]
MEAN = ["U", "U1", "U2", "T", "T1", "T2", "M0", "M01", "MT", "MT1"]
PARAMS = ["beta", "omega", "Re", "Ma", "Pr", "gamma"]


@functools.lru_cache(maxsize=1)
def operator_coefficients():
    """Return coef[eq][var][k][p]: numpy functions of (mean..., params...) multiplying
    alpha**p * d^k q_var/dy^k in equation eq (0 continuity, 1-3 momentum, 4 energy)."""
    x, y, z, t = sp.symbols("x y z t", real=True)
    al, be, om = sp.symbols("alpha beta omega")
    Re, Ma, Pr, ga = sp.symbols("Re Ma Pr gamma", positive=True)
    eps = sp.Symbol("eps")
    U, T, M0, MT = (sp.Function(n)(y) for n in ("U", "T", "M0", "MT"))
    h = {n: sp.Function(n + "h")(y) for n in VARS}
    E = sp.exp(sp.I * (al * x + be * z - om * t))
    p = 1 / (ga * Ma**2) + eps * h["p"] * E
    vel = [U + eps * h["u"] * E, eps * h["v"] * E, eps * h["w"] * E]
    Tt = T + eps * h["th"] * E
    mu = M0 + eps * MT * h["th"] * E
    rho = ga * Ma**2 * p / Tt
    X = [x, y, z]
    div = sum(sp.diff(vel[i], X[i]) for i in range(3))
    D = lambda q: sp.diff(q, t) + sum(vel[i] * sp.diff(q, X[i]) for i in range(3))
    tau = [[mu * (sp.diff(vel[i], X[j]) + sp.diff(vel[j], X[i]))
            - (sp.Rational(2, 3) * mu * div if i == j else 0) for j in range(3)] for i in range(3)]
    eqs = [sp.diff(rho, t) + sum(sp.diff(rho * vel[i], X[i]) for i in range(3))]
    for i in range(3):
        eqs.append(rho * D(vel[i]) + sp.diff(p, X[i]) - sum(sp.diff(tau[i][j], X[j]) for j in range(3)) / Re)
    Phi = sum(tau[i][j] * sp.diff(vel[i], X[j]) for i in range(3) for j in range(3))
    eqs.append(rho * D(Tt) - (ga - 1) * Ma**2 * D(p)
               - sum(sp.diff(mu * sp.diff(Tt, X[i]), X[i]) for i in range(3)) / (Re * Pr)
               - (ga - 1) * Ma**2 * Phi / Re)

    # Symbols replacing functions and their derivatives.
    msym = {n: sp.Symbol(n) for n in MEAN}
    qsym = {(n, k): sp.Symbol(f"{n}_{k}") for n in VARS for k in range(3)}
    repl = {}
    for n in VARS:
        repl[sp.diff(h[n], y, 2)] = qsym[(n, 2)]
        repl[sp.diff(h[n], y)] = qsym[(n, 1)]
    mean_repl = {sp.diff(U, y, 2): msym["U2"], sp.diff(U, y): msym["U1"],
                 sp.diff(T, y, 2): msym["T2"], sp.diff(T, y): msym["T1"],
                 sp.diff(M0, y, 2): sp.Symbol("M02"), sp.diff(M0, y): msym["M01"],
                 sp.diff(MT, y): msym["MT1"]}
    psyms = [be, om, Re, Ma, Pr, ga]
    args = [msym[n] for n in MEAN] + psyms
    coef = []
    for eq in eqs:
        lin = sp.expand(sp.diff(eq, eps).subs(eps, 0) * sp.exp(-sp.I * (al * x + be * z - om * t)))
        lin = sp.powsimp(lin, combine="exp")
        lin = lin.subs(repl).subs(mean_repl)
        lin = lin.subs({h[n]: qsym[(n, 0)] for n in VARS})
        lin = lin.subs({U: msym["U"], T: msym["T"], M0: msym["M0"], MT: msym["MT"]})
        lin = sp.expand(lin)
        assert not lin.has(sp.Symbol("M02")), "unexpected second derivative of mean viscosity"
        assert not lin.has(x) and not lin.has(z) and not lin.has(t)
        row = []
        for n in VARS:
            per_k = []
            for k in range(3):
                c = lin.coeff(qsym[(n, k)])
                poly = sp.Poly(c, al) if c != 0 else None
                per_p = []
                for pw in range(3):
                    cp = poly.coeff_monomial(al**pw) if poly is not None else 0
                    per_p.append(sp.lambdify(args, cp, "numpy") if cp != 0 else None)
                per_k.append(per_p)
            row.append(per_k)
        coef.append(row)
    return coef


def cheb(N):
    """Chebyshev collocation points (descending, 1 to -1) and first-derivative matrix."""
    xi = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.hstack([2, np.ones(N - 1), 2]) * (-1) ** np.arange(N + 1)
    X = np.tile(xi, (N + 1, 1)).T
    dX = X - X.T
    Dm = np.outer(c, 1 / c) / (dX + np.eye(N + 1))
    Dm -= np.diag(Dm.sum(axis=1))
    return xi, Dm


@dataclass
class Grid:
    y: np.ndarray
    D1: np.ndarray
    D2: np.ndarray


def malik_grid(N: int, ymax: float, yi: float) -> Grid:
    """Half the points below yi; y=0 at index N (wall), y=ymax at index 0."""
    xi, Dx = cheb(N)
    a = yi * ymax / (ymax - 2 * yi)
    b = 1 + 2 * a / ymax
    y = a * (1 + xi) / (b - xi)
    dydxi = a * (1 + b) / (b - xi) ** 2
    D1 = Dx / dydxi[:, None]
    return Grid(y, D1, D1 @ D1)


@dataclass
class LocalProblem:
    """Discretised operator A0 + alpha A1 + alpha^2 A2 at fixed omega, beta."""
    A: list
    grid: Grid
    n: int

    def companion(self):
        A0, A1, A2 = self.A
        m = A0.shape[0]
        Z, I = np.zeros((m, m), complex), np.eye(m)
        return np.block([[Z, I], [-A0, -A1]]), np.block([[I, Z], [Z, A2]])

    def spectrum(self):
        Am, Bm = self.companion()
        w, V = sla.eig(Am, Bm)
        ok = np.isfinite(w)
        return w[ok], V[: self.A[0].shape[0], ok]

    def nearest(self, sigma: complex, iters: int = 30, tol: float = 1e-12):
        """Eigenvalue nearest sigma by shift-invert iteration on the companion pencil."""
        Am, Bm = self.companion()
        lu = sla.lu_factor(Am - sigma * Bm)
        v = np.random.default_rng(0).standard_normal(Am.shape[0]) + 0j
        lam_old = None
        for _ in range(iters):
            wv = sla.lu_solve(lu, Bm @ v)
            v = wv / np.linalg.norm(wv)
            # Rayleigh-type estimate of nu = 1/(alpha - sigma)
            nu = np.vdot(v, sla.lu_solve(lu, Bm @ v))
            lam = sigma + 1 / nu
            if lam_old is not None and abs(lam - lam_old) < tol * max(1, abs(lam)):
                break
            lam_old = lam
        return lam, v[: self.A[0].shape[0]]


def build(profile, R: float, omega: float, beta: float = 0.0, N: int = 120,
          ymax_factor: float = 4.0, yi_factor: float = 1.0, scale: float = 1.0) -> LocalProblem:
    """Assemble the spatial LST operator for a similarity profile.

    The stability length scale is scale * L (L is the profile's Blasius-type length), so
    scale = delta*/L gives displacement-thickness units. R and omega use that scale.
    """
    gas = profile.gas
    y99 = profile.y99 / scale
    grid = malik_grid(N, ymax_factor * y99, yi_factor * y99)
    U, U1, U2, T, T1, T2 = profile.mean(grid.y * scale)
    U1, T1 = U1 * scale, T1 * scale
    U2, T2 = U2 * scale**2, T2 * scale**2
    Te = profile.Te
    mue = float(gas.mu(Te))
    M0 = gas.mu(T * Te) / mue
    MT = gas.dmu_dT(T * Te) * Te / mue
    MTT = gas.d2mu_dT2(T * Te) * Te**2 / mue
    M01 = MT * T1
    MT1 = MTT * T1
    mean = dict(U=U, U1=U1, U2=U2, T=T, T1=T1, T2=T2, M0=M0, M01=M01, MT=MT, MT1=MT1)
    args = [mean[n] for n in MEAN] + [beta, omega, R, profile.Me, gas.Pr, gas.gamma]
    coef = operator_coefficients()
    n = N + 1
    Ds = [np.eye(n), grid.D1, grid.D2]
    A = [np.zeros((5 * n, 5 * n), complex) for _ in range(3)]
    for e in range(5):
        for q in range(5):
            for k in range(3):
                for pw in range(3):
                    fn = coef[e][q][k][pw]
                    if fn is None:
                        continue
                    c = np.broadcast_to(np.asarray(fn(*args), complex), (n,))
                    A[pw][e * n:(e + 1) * n, q * n:(q + 1) * n] += c[:, None] * Ds[k]
    # Dirichlet conditions on u, v, w, T at the wall (index N) and the far field (index 0),
    # imposed in the rows of the x-, y-, z-momentum and energy equations.
    for e, q in ((1, 1), (2, 2), (3, 3), (4, 4)):
        for j in (0, N):
            row = e * n + j
            for M in A:
                M[row, :] = 0
            A[0][row, q * n + j] = 1.0
    return LocalProblem(A, grid, n)


def temporal_spectrum(profile, R: float, alpha: float, beta: float = 0.0, **kw):
    """Temporal problem: real alpha, complex omega. The operator is linear in omega, so it
    is recovered exactly from two assemblies (omega = 0 and omega = 1)."""
    P0 = build(profile, R, 0.0, beta, **kw)
    P1 = build(profile, R, 1.0, beta, **kw)
    M = lambda Pq: Pq.A[0] + alpha * Pq.A[1] + alpha**2 * Pq.A[2]
    M0 = M(P0)
    M1 = M(P1) - M0
    w = sla.eigvals(M0, -M1)
    return w[np.isfinite(w)]
