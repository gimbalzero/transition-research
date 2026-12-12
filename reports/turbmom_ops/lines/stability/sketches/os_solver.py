"""Sketch-lane linear stability tools for line `stability`. Screen-grade: nothing here is evidence.

Temporal, parallel, incompressible.
- plane(): primitive variables (u, v, p) for a 2-D wave on U(y) with a scalar viscosity nu(y) acting on the
  disturbance, on a half domain with symmetry (sinuous or varicose) or on a full domain (mixing layer).
- round(): primitive variables (u_r, u_theta, u_x, p) for a wave exp(i(a x + n theta - w t)) on U(r), uniform nu.
Lengths map to a truncated domain by the Malik (1990) algebraic map.
"""
from __future__ import annotations

import numpy as np
import scipy.linalg as sla
from scipy.optimize import brentq, minimize_scalar


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.hstack([2.0, np.ones(N - 1), 2.0]) * (-1.0) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    D = np.outer(c, 1.0 / c) / (X - X.T + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    return D, x


def half_grid(N, H, yi):
    """Malik map of xi in [-1,1] to y in [0,H], half the points below yi. Returns y (y[0]=H, y[-1]=0) and D."""
    D, xi = cheb(N)
    a = yi * H / (H - 2 * yi)
    b = 1 + 2 * a / H
    y = a * (1 + xi) / (b - xi)
    dy = a * (b + 1) / (b - xi) ** 2
    return y, D / dy[:, None]


def full_grid(N, H, yi):
    """Two-sided algebraic map to [-H,H] clustering near 0."""
    D, xi = cheb(N)
    # y = L xi / sqrt(1 + s - xi^2), finite at xi = +-1
    s = (yi / H) ** 2 * 3 / (1 - (yi / H) ** 2 * 3 + 1e-30) if yi else 1.0
    L = H * np.sqrt(s)
    y = L * xi / np.sqrt(1 + s - xi**2)
    dy = L * (1 + s) / (1 + s - xi**2) ** 1.5
    return y, D / dy[:, None]


def plane(U, U1, alpha, Re, sym="sinuous", N=120, H=None, yi=2.0, nu=None, nu1=None):
    """Eigenvalues omega of a 2-D wave on U(y) with scalar viscosity nu(y)/Re acting on the disturbance through
    the stress nu (grad u + grad u^T). Primitive variables (u, v, p).
    sym: 'sinuous' (v even), 'varicose' (v odd) on a half domain; 'full' for a two-sided domain."""
    if H is None:
        H = max(40.0, 12.0 / alpha)
    y, D = full_grid(N, H, yi) if sym == "full" else half_grid(N, H, yi)
    M = N + 1
    D2 = D @ D
    I = np.eye(M)
    Z = np.zeros((M, M))
    n0 = (np.ones_like(y) if nu is None else nu(y)) / Re
    n1 = (np.zeros_like(y) if nu1 is None else nu1(y)) / Re
    dU = np.diag(1j * alpha * U(y))
    lap = n0[:, None] * (D2 - alpha**2 * I)
    A = np.block([
        [dU - lap - n1[:, None] * D, np.diag(U1(y)) - 1j * alpha * np.diag(n1), 1j * alpha * I],
        [Z, dU - lap - 2 * n1[:, None] * D, D],
        [1j * alpha * I, D, Z],
    ]).astype(complex)
    B = np.zeros((3 * M, 3 * M), complex)
    B[:M, :M] = 1j * I
    B[M:2 * M, M:2 * M] = 1j * I

    def setrow(k, i, vec):
        A[k * M + i] = 0
        A[k * M + i, k * M:(k + 1) * M] = vec
        B[k * M + i] = 0

    setrow(0, 0, I[0])
    setrow(1, 0, I[0])
    c = M - 1
    if sym == "full":
        setrow(0, c, I[c])
        setrow(1, c, I[c])
    elif sym == "sinuous":
        setrow(0, c, I[c])
        setrow(1, c, D[c])
        setrow(2, c, I[c])
    else:
        setrow(0, c, D[c])
        setrow(1, c, I[c])
        setrow(2, c, D[c])
    w = sla.eig(A, B, right=False)
    return w[np.isfinite(w) & (np.abs(w) < 50)]


def round_jet(U, U1, alpha, Re, n=1, N=120, H=None, yi=2.0, matrices=False):
    """Eigenvalues omega for the round jet, uniform viscosity 1/Re. Unknown order: F=u_r, G=u_theta, Hx=u_x, P."""
    if H is None:
        H = max(40.0, 12.0 / alpha)
    r, D = half_grid(N, H, yi)
    M = N + 1
    D2 = D @ D
    I = np.eye(M)
    Z = np.zeros((M, M))
    ri = np.zeros(M)
    ri[:-1] = 1.0 / r[:-1]          # r[-1] = 0 is replaced by centreline conditions
    R1 = np.diag(ri)
    R2 = np.diag(ri**2)
    Ur, U1r = U(r), U1(r)
    lap = (D2 + R1 @ D - alpha**2 * I) / Re
    dU = np.diag(1j * alpha * Ur)
    # A q = omega B q, with rows: r-mom, theta-mom, x-mom, continuity
    A = np.block([
        [dU - (lap - (n**2 + 1) * R2 / Re), 2j * n * R2 / Re, Z, D],
        [-2j * n * R2 / Re, dU - (lap - (n**2 + 1) * R2 / Re), Z, 1j * n * R1],
        [np.diag(U1r), Z, dU - (lap - n**2 * R2 / Re), 1j * alpha * I],
        [D + R1, 1j * n * R1, 1j * alpha * I, Z],
    ]).astype(complex)
    B = np.zeros((4 * M, 4 * M), complex)
    for k in range(3):
        B[k * M:(k + 1) * M, k * M:(k + 1) * M] = 1j * I

    def setrow(i, row):
        A[i] = row
        B[i] = 0

    def e(k, vec):
        row = np.zeros(4 * M, complex)
        row[k * M:(k + 1) * M] = vec
        return row

    # far field: F = G = Hx = 0
    for k in range(3):
        setrow(k * M, e(k, I[0]))
    c = M - 1                        # centreline node index within a block
    if n == 0:
        setrow(0 * M + c, e(0, I[c]))
        setrow(1 * M + c, e(1, I[c]))
        setrow(2 * M + c, e(2, D[c]))
        setrow(3 * M + c, e(3, D[c]))
    elif abs(n) == 1:
        s = np.sign(n)
        setrow(0 * M + c, e(0, I[c]) + 1j * s * e(1, I[c]))       # F + i n G = 0
        setrow(1 * M + c, 2 * e(0, D[c]) + 1j * s * e(1, D[c]))   # 2F' + i n G' = 0
        setrow(2 * M + c, e(2, I[c]))
        setrow(3 * M + c, e(3, I[c]))
    else:
        for k in range(4):
            setrow(k * M + c, e(k, I[c]))
    if matrices:
        return None, A, B
    w = sla.eig(A, B, right=False)
    return w[np.isfinite(w) & (np.abs(w) < 50)]


def growth_plane(U, U1, alpha, Re, **kw):
    return plane(U, U1, alpha, Re, **kw).imag.max()


def growth_round(U, U1, alpha, Re, **kw):
    return round_jet(U, U1, alpha, Re, **kw).imag.max()


def critical(growth, Re_lo, Re_hi, a_lo, a_hi, xtol=1e-3):
    """Smallest Re at which max over alpha of growth(alpha, Re) is zero. Returns (Re_c, alpha_c)."""
    def best(Re):
        r = minimize_scalar(lambda a: -growth(a, Re), bounds=(a_lo, a_hi), method="bounded",
                            options=dict(xatol=1e-3))
        return -r.fun, r.x
    f = lambda Re: best(Re)[0]
    Rec = brentq(f, Re_lo, Re_hi, xtol=xtol)
    return Rec, best(Rec)[1]
