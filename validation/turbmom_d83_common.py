"""D83 helper: componentwise energy forms of D78's log-layer operators (L_ev0, L_ev1), for the robust (componentwise-
lossless) marginality certificate. reports/turbmom_derivations.md, D83 sections 3 and 5.

Not a law and not a solver of the mean flow. Grid, wall condition and operators are D78's (turbmom_d78_common.py):
pure log layer on y in [0, H], U' = 1/(kappa y), nu_T = kappa y (units u_tau), natural wall condition (v = 0 at y = 0,
all components 0 at y = H), divergence imposed at every node. Disturbances ~ exp(i(alpha x + beta z) + lam t).

Componentwise forms (component i = x, y, z):
  Diss_i(q) = Re sum_j < d_j u_i , tau_ij(q) >_W        (sum over i = D78's dissipation)
  Prod_x(q) = -Re < u , U' v >_W,  Prod_y = Prod_z = 0   (sum = D78's production)
Weighted ratio for a diagonal multiplier lam: max over divergence-free q of sum lam_i Prod_i / sum lam_i Diss_i.
Feasibility (pressure, D83 E83.5): Lam q must be divergence-free at every node for every divergence-free q.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import scipy.linalg as sla

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_d78_common as C78  # noqa: E402


def setup(alpha, beta, kappa=1.0, N=120, H=400.0, yi=2.0, op="ev0"):
    """Componentwise forms on D78's half-line grid. Returns dict with the null-space basis Z, the reduced
    Hermitian Diss_i (i = 0, 1, 2), reduced Prod_x, the divergence blocks and the grid."""
    y, D, W = C78.half_line(N, H, yi)
    M = N + 1
    I = np.eye(M)
    Zm = np.zeros((M, M))
    ia, ib = 1j * alpha, 1j * beta
    # Uv: U'(y) v at the nodes, U' = 1/(kappa y); at y = 0 (v = 0) U' v -> v'(0)/kappa (as D78)
    Uv = np.diag(np.where(y > 0, 1.0 / np.where(y > 0, y, 1.0), 0.0))
    Uv[M - 1] = D[M - 1]
    Uv = Uv / kappa
    nu = kappa * y
    nuE = kappa * y if op == "ev1" else np.zeros(M)
    blk = [lambda Mx, k=k: np.hstack([Mx if j == k else Zm for j in range(3)]) for k in range(3)]
    dj = (ia * I, D, ib * I)
    Gr = [[blk[i](dj[j]) for j in range(3)] for i in range(3)]          # Gr[i][j] q = d_j u_i
    Wd = np.diag(W)
    Diss = []
    for i in range(3):
        Di = np.zeros((3 * M, 3 * M), complex)
        for j in range(3):
            tau = np.diag(nu) @ (Gr[i][j] + Gr[j][i])
            if {i, j} == {0, 1}:
                tau = tau + np.diag(nuE) @ (Gr[0][1] + Gr[1][0])
            Di += Gr[i][j].conj().T @ Wd @ tau
        Diss.append(Di)
    P = np.zeros((3 * M, 3 * M), complex)
    Pu = -Wd @ Uv
    P[0:M, M:2 * M] = 0.5 * Pu
    P[M:2 * M, 0:M] = 0.5 * Pu.conj().T
    Div = np.hstack([ia * I, D, ib * I])
    pinned = [(k, 0) for k in range(3)] + [(1, M - 1)]
    Cn = [Div]
    for k, j in pinned:
        row = np.zeros((1, 3 * M), complex)
        row[0, k * M + j] = 1
        Cn.append(row)
    Z = sla.null_space(np.vstack(Cn))
    herm = lambda A: 0.5 * (A + A.conj().T)  # noqa: E731
    red = lambda A: herm(Z.conj().T @ A @ Z)  # noqa: E731
    return dict(Z=Z, M=M, y=y, D=D, W=W, Div=Div, P=red(P), Diss=[red(A) for A in Diss],
                Diss_full=[herm(A) for A in Diss], P_full=herm(P))


def ratio(S, lam):
    """max over divergence-free fields of sum lam_i Prod_i / sum lam_i Diss_i (Prod only in x)."""
    Pl = lam[0] * S["P"]
    Dl = sum(l * Di for l, Di in zip(lam, S["Diss"]))
    return sla.eigh(Pl, Dl, eigvals_only=True)[-1]


def feasibility_matrix(S):
    """Real matrix T (rows: real and imaginary parts of div(E_i q) at every node for every basis q; 3 columns), so
    that a diagonal multiplier lam keeps every divergence-free field divergence-free iff T lam = 0."""
    M, Z, Div = S["M"], S["Z"], S["Div"]
    cols = []
    for i in range(3):
        c = (Div[:, i * M:(i + 1) * M] @ Z[i * M:(i + 1) * M, :]).ravel()
        cols.append(np.concatenate([c.real, c.imag]))
    return np.array(cols).T


def null_multipliers(T, rtol=1e-8):
    """Singular values of T (normalised by the largest) and the null vectors (rows) below rtol."""
    _, sv, Vt = np.linalg.svd(T, full_matrices=False)
    sv = np.concatenate([sv, np.zeros(3 - len(sv))])
    svn = sv / sv.max()
    return svn, Vt[svn < rtol]
