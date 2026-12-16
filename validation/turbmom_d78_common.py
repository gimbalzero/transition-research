"""D78 helper: linear operators of a parallel mean flow with an eddy viscosity, for marginality checks.

Not a law and not a solver of the mean flow: these routines evaluate the eigenvalues of stated operators about stated
mean profiles (checks of the algebra in D78, reports/turbmom_derivations.md). Units: channel half-height h and
friction velocity u_tau; Y in [-1, 1], walls at Y = +-1, centre Y = 0; disturbances ~ exp(i(alpha x + beta z) + lam t).

Operators (D78 section 0):
  'mol' : molecular viscosity only on the disturbance
  'ev0' : disturbance stress 2 nu_T s_ij, nu_T = nu + nu_t frozen
  'ev1' : ev0 plus the linearised response of nu_t = l^2 |S| at fixed l: extra stress nu_t (du/dy + dv/dx) in xy, yx
"""
from __future__ import annotations

import numpy as np
import scipy.linalg as sla


def cheb(N):
    x = np.cos(np.pi * np.arange(N + 1) / N)
    c = np.hstack([2.0, np.ones(N - 1), 2.0]) * (-1.0) ** np.arange(N + 1)
    X = np.tile(x, (N + 1, 1)).T
    D = np.outer(c, 1.0 / c) / (X - X.T + np.eye(N + 1))
    D -= np.diag(D.sum(axis=1))
    return D, x


def cc_weights(N):
    """Clenshaw-Curtis quadrature weights on the Chebyshev-Gauss-Lobatto nodes cos(pi j/N)."""
    theta = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    v = np.ones(N - 1)
    if N % 2 == 0:
        w[0] = w[N] = 1.0 / (N**2 - 1)
        for k in range(1, N // 2):
            v -= 2 * np.cos(2 * k * theta[1:-1]) / (4 * k**2 - 1)
        v -= np.cos(N * theta[1:-1]) / (N**2 - 1)
    else:
        w[0] = w[N] = 1.0 / N**2
        for k in range(1, (N - 1) // 2 + 1):
            v -= 2 * np.cos(2 * k * theta[1:-1]) / (4 * k**2 - 1)
    w[1:-1] = 2 * v / N
    return w


# ------------------------------------------------------------------------------------------------------------------
# mean profiles: eddy-viscosity families (D78 section 0); nuT_plus = (nu + nu_t)/nu as a function of Y
# ------------------------------------------------------------------------------------------------------------------
def nuT_family(Y, kappa, A, Re_tau, family="W1"):
    """Total viscosity over nu. W1: Cess (1958); W2p: W1 with the Reichardt outer factor (1 + 2Y^2)/3 replaced by 1."""
    yp = (1 - np.abs(Y)) * Re_tau
    damp = 1 - np.exp(-yp / A)
    if family == "W1":
        g = (1 - Y**2) * (1 + 2 * Y**2) / 3.0
    elif family == "W2p":
        g = (1 - Y**2)
    else:
        raise ValueError(family)
    return 0.5 * np.sqrt(1 + (kappa * Re_tau * g * damp) ** 2) + 0.5


def mean_profile(kappa, A, Re_tau, family="W1", nfine=40001):
    """Return callables U(Y), dU/dY(Y), nuT+(Y), dnuT+/dY(Y) from the exact channel balance nuT+ U' = -Re_tau Y."""
    s = np.linspace(-1, 1, nfine)
    Yf = np.sin(0.5 * np.pi * s)                     # clustered at the walls
    nT = nuT_family(Yf, kappa, A, Re_tau, family)
    dU = -Re_tau * Yf / nT
    U = np.concatenate([[0.0], np.cumsum(0.5 * (dU[1:] + dU[:-1]) * np.diff(Yf))])
    U -= 0.5 * (U[0] + U[-1]) + (U[-1] - U[0]) * Yf * 0.5   # enforce U(+-1) = 0 (symmetric; tiny correction)

    def nTf(Y):
        return nuT_family(np.asarray(Y, float), kappa, A, Re_tau, family)

    def dnTf(Y, eps=1e-6):
        Y = np.asarray(Y, float)
        Yp = np.clip(Y + eps, -1, 1)
        Ym = np.clip(Y - eps, -1, 1)
        return (nTf(Yp) - nTf(Ym)) / (Yp - Ym)

    return (lambda Y: np.interp(Y, Yf, U), lambda Y: -Re_tau * np.asarray(Y) / nTf(Y), nTf, dnTf)


def laminar_profile(Re_tau):
    """Laminar Poiseuille at the same Re_tau: nuT+ = 1, U+ = Re_tau (1 - Y^2)/2."""
    return (lambda Y: 0.5 * Re_tau * (1 - Y**2), lambda Y: -Re_tau * Y, lambda Y: np.ones_like(Y),
            lambda Y: np.zeros_like(Y))


# ------------------------------------------------------------------------------------------------------------------
# modal operator (primitive variables u, v, w, p; generalised eigenproblem A q = lam B q)
# ------------------------------------------------------------------------------------------------------------------
def channel_modes(prof, alpha, beta, Re_tau, N=120, op="ev0", grid=None):
    U, dU, nT, dnT = prof
    D, Y = cheb(N) if grid is None else grid
    M = N + 1
    I = np.eye(M)
    Z = np.zeros((M, M))
    D2 = D @ D
    k2 = alpha**2 + beta**2
    if op == "mol":
        nu = np.ones(M) / Re_tau
        nu1 = np.zeros(M)
    else:
        nu = nT(Y) / Re_tau
        nu1 = dnT(Y) / Re_tau
    nuE = (nT(Y) - 1.0) / Re_tau if op == "ev1" else np.zeros(M)   # eddy part, for the ev1 term
    Ud = np.diag(-1j * alpha * U(Y))
    lap = np.diag(nu) @ (D2 - k2 * I)
    N1 = np.diag(nu1)
    # x-momentum: lam u = -i a U u - U' v - i a p + nu lap u + nu'(Du + i a v) [+ D(nuE (Du + i a v))]
    Axu = Ud + lap + N1 @ D
    Axv = -np.diag(dU(Y)) + 1j * alpha * N1
    Ayv = Ud + lap + 2 * N1 @ D
    Azw = Ud + lap + N1 @ D
    Azv = 1j * beta * N1
    if op == "ev1":
        E = np.diag(nuE)
        DE = D @ E
        Axu = Axu + DE @ D
        Axv = Axv + 1j * alpha * DE
        Ayu = 1j * alpha * E @ D
        Ayv = Ayv + 1j * alpha * 1j * alpha * E
    else:
        Ayu = Z
    A = np.block([
        [Axu, Axv, Z, -1j * alpha * I],
        [Ayu, Ayv, Z, -D],
        [Z, Azv, Azw, -1j * beta * I],
        [1j * alpha * I, D, 1j * beta * I, Z],
    ]).astype(complex)
    B = np.zeros((4 * M, 4 * M), complex)
    for k in range(3):
        B[k * M:(k + 1) * M, k * M:(k + 1) * M] = I
    for k in range(3):
        for j in (0, M - 1):
            r = k * M + j
            A[r] = 0
            A[r, r] = 1
            B[r] = 0
    w = sla.eig(A, B, right=False)
    w = w[np.isfinite(w)]
    return w[np.abs(w) < 1e3 * max(1.0, np.max(np.abs(U(Y))) * max(alpha, 1.0))]


def growth(prof, alpha, beta, Re_tau, **kw):
    w = channel_modes(prof, alpha, beta, Re_tau, **kw)
    return w.real.max()


# ------------------------------------------------------------------------------------------------------------------
# energy operator: max over divergence-free, no-slip fields of production / dissipation (Hermitian)
# ------------------------------------------------------------------------------------------------------------------
def energy_ratio(prof, alpha, beta, Re_tau, N=120, op="ev0", grid=None, nev=1):
    """Largest mu with P q = mu Dss q, P = -int U' Re(u* v), Dss = int (stress : strain) (operator's own dissipation).
    Energy-neutral when the largest mu equals 1. Returns the largest mu (or the top nev)."""
    U, dU, nT, dnT = prof
    D, Y = cheb(N) if grid is None else grid
    M = N + 1
    W = cc_weights(N)
    I = np.eye(M)
    nu = (np.ones(M) if op == "mol" else nT(Y)) / Re_tau
    nuE = (nT(Y) - 1.0) / Re_tau if op == "ev1" else np.zeros(M)
    ia, ib = 1j * alpha, 1j * beta
    # strain components as matrices acting on q = (u, v, w)
    Zm = np.zeros((M, M))
    Sxx = np.hstack([ia * I, Zm, Zm])
    Syy = np.hstack([Zm, D, Zm])
    Szz = np.hstack([Zm, Zm, ib * I])
    Sxy = 0.5 * np.hstack([D, ia * I, Zm])
    Sxz = 0.5 * np.hstack([ib * I, Zm, ia * I])
    Syz = 0.5 * np.hstack([Zm, ib * I, D])
    Wn = np.diag(W * nu)
    Diss = 2 * (Sxx.conj().T @ Wn @ Sxx + Syy.conj().T @ Wn @ Syy + Szz.conj().T @ Wn @ Szz
                + 2 * (Sxy.conj().T @ Wn @ Sxy + Sxz.conj().T @ Wn @ Sxz + Syz.conj().T @ Wn @ Syz))
    if op == "ev1":   # extra stress 2 nu_t s_xy in xy and yx: dissipation + 2 * 2 nu_t |s_xy|^2
        Diss = Diss + 4 * Sxy.conj().T @ np.diag(W * nuE) @ Sxy
    Pu = -np.diag(W * dU(Y))
    P = np.zeros((3 * M, 3 * M), complex)
    P[0:M, M:2 * M] = 0.5 * Pu
    P[M:2 * M, 0:M] = 0.5 * Pu
    # constraints: divergence at every node, no-slip at both walls
    C = [np.hstack([ia * I, D, ib * I])]
    for k in range(3):
        for j in (0, M - 1):
            row = np.zeros((1, 3 * M), complex)
            row[0, k * M + j] = 1
            C.append(row)
    C = np.vstack(C)
    Zs = sla.null_space(C)
    Pr = Zs.conj().T @ P @ Zs
    Dr = Zs.conj().T @ Diss @ Zs
    Pr = 0.5 * (Pr + Pr.conj().T)
    Dr = 0.5 * (Dr + Dr.conj().T)
    mu = sla.eigh(Pr, Dr, eigvals_only=True)
    return mu[-nev:][::-1] if nev > 1 else mu[-1]


# ------------------------------------------------------------------------------------------------------------------
# general energy operator on a mapped grid (log layer on a half-line; free layers on the whole line)
# ------------------------------------------------------------------------------------------------------------------
def half_line(N, H, yi):
    """Malik (1990) algebraic map of the Chebyshev nodes to [0, H], half the nodes below yi; y[0] = H, y[-1] = 0.
    Returns y, D (d/dy) and quadrature weights."""
    D, xi = cheb(N)
    a = yi * H / (H - 2 * yi)
    b = 1 + 2 * a / H
    y = a * (1 + xi) / (b - xi)
    dy = a * (b + 1) / (b - xi) ** 2
    return y, D / dy[:, None], cc_weights(N) * dy


def full_line(N, L):
    """Map y = L xi / sqrt(1 - xi^2) is singular at the ends; use y = L tan(pi xi / 2 * 0.98) truncated instead."""
    D, xi = cheb(N)
    c = 0.5 * np.pi * 0.98
    y = L * np.tan(c * xi)
    dy = L * c / np.cos(c * xi) ** 2
    return y, D / dy[:, None], cc_weights(N) * dy


def energy_general(y, D, W, Uv, nu, nuE, alpha, beta, pinned, nev=1):
    """Largest P/D over divergence-free fields. Uv: matrix giving U'(y) v at the nodes (handles 1/y at a wall).
    nu: total disturbance viscosity at nodes; nuE: eddy part used by the ev1 term (zeros for ev0).
    pinned: list of (component index 0/1/2, node index) set to zero."""
    M = len(y)
    I = np.eye(M)
    Zm = np.zeros((M, M))
    ia, ib = 1j * alpha, 1j * beta
    Sxx = np.hstack([ia * I, Zm, Zm])
    Syy = np.hstack([Zm, D, Zm])
    Szz = np.hstack([Zm, Zm, ib * I])
    Sxy = 0.5 * np.hstack([D, ia * I, Zm])
    Sxz = 0.5 * np.hstack([ib * I, Zm, ia * I])
    Syz = 0.5 * np.hstack([Zm, ib * I, D])
    Wn = np.diag(W * nu)
    Diss = 2 * (Sxx.conj().T @ Wn @ Sxx + Syy.conj().T @ Wn @ Syy + Szz.conj().T @ Wn @ Szz
                + 2 * (Sxy.conj().T @ Wn @ Sxy + Sxz.conj().T @ Wn @ Sxz + Syz.conj().T @ Wn @ Syz))
    Diss = Diss + 4 * Sxy.conj().T @ np.diag(W * nuE) @ Sxy
    P = np.zeros((3 * M, 3 * M), complex)
    Pu = -np.diag(W) @ Uv            # u_i^* (U' v)_i weighted
    P[0:M, M:2 * M] = 0.5 * Pu
    P[M:2 * M, 0:M] = 0.5 * Pu.conj().T
    C = [np.hstack([ia * I, D, ib * I])]
    for k, j in pinned:
        row = np.zeros((1, 3 * M), complex)
        row[0, k * M + j] = 1
        C.append(row)
    C = np.vstack(C)
    Zs = sla.null_space(C)
    Pr = Zs.conj().T @ P @ Zs
    Dr = Zs.conj().T @ Diss @ Zs
    Pr = 0.5 * (Pr + Pr.conj().T)
    Dr = 0.5 * (Dr + Dr.conj().T)
    mu = sla.eigh(Pr, Dr, eigvals_only=True)
    return mu[-nev:][::-1] if nev > 1 else mu[-1]


def loglayer_energy(alpha, beta, N=100, H=400.0, yi=2.0, op="ev0", wall="natural"):
    """Pure log layer, kappa = 1 (P/D scales exactly as 1/kappa^2): U' = 1/y, nu_T = y on y in [0, H].
    Returns Phi(alpha, beta) = kappa^2 * max P/D. wall='natural': only v = 0 at y = 0 (u, w reach zero at vanishing
    cost, D78 E-j); wall='noslip': u = v = w = 0 at y = 0. All components vanish at y = H."""
    y, D, W = half_line(N, H, yi)
    M = N + 1
    Uv = np.diag(np.where(y > 0, 1.0 / np.where(y > 0, y, 1.0), 0.0))
    Uv[M - 1] = D[M - 1]              # at y = 0 (v = 0): U' v = v/y -> v'(0)
    nu = y.copy()
    nuE = y.copy() if op == "ev1" else np.zeros(M)
    pinned = [(k, 0) for k in range(3)] + [(1, M - 1)]
    if wall == "noslip":
        pinned += [(0, M - 1), (2, M - 1)]
    return energy_general(y, D, W, Uv, nu, nuE, alpha, beta, pinned)
