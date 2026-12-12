"""Sketch-lane optimal transient energy growth (screen-grade), uniform viscosity 1/Re.

plane3d(): primitive (u, v, w, p) for a wave exp(i(a x + b z - w t)) on U(y), half domain with a symmetry.
round3d(): primitive operator of os_solver.round_jet. Gains from the eigenvector expansion (Schmid & Henningson):
G(t) = || F exp(-i Lambda t) F^-1 ||^2, F the Cholesky factor of the energy Gram matrix of the retained modes.
"""
import numpy as np
import scipy.linalg as sla
import os_solver as S


def _clencurt_weights(N):
    th = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    v = np.ones(N - 1)
    if N % 2 == 0:
        w[0] = w[N] = 1.0 / (N**2 - 1)
        for k in range(1, N // 2):
            v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k * k - 1)
        v -= np.cos(N * th[1:-1]) / (N**2 - 1)
    else:
        w[0] = w[N] = 1.0 / N**2
        for k in range(1, (N - 1) // 2 + 1):
            v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k * k - 1)
    w[1:-1] = 2 * v / N
    return w


def _grid_weights(N, H, yi):
    D0, xi = S.cheb(N)
    y, D = S.half_grid(N, H, yi)
    a = yi * H / (H - 2 * yi)
    b = 1 + 2 * a / H
    dy = a * (b + 1) / (b - xi) ** 2
    return y, D, _clencurt_weights(N) * dy


def plane3d(U, U1, U2, a, b, Re, sym="sinuous", N=100, H=None, yi=2.0):
    """Primitive (u, v, w, p) operator for exp(i(a x + b z - w t)) on U(y), half domain. Returns omega, energy Gram.
    sinuous: v even, u w p odd; varicose: v odd, u w p even. U2 unused (kept for the call signature)."""
    k2 = a * a + b * b
    if H is None:
        H = max(30.0, 10.0 / max(np.sqrt(k2), 0.05))
    y, D, wq = _grid_weights(N, H, yi)
    M = N + 1
    I = np.eye(M)
    Z = np.zeros((M, M))
    L = (D @ D - k2 * I) / Re
    dU = np.diag(1j * a * U(y)) - L
    A = np.block([[dU, np.diag(U1(y)), Z, 1j * a * I],
                  [Z, dU, Z, D],
                  [Z, Z, dU, 1j * b * I],
                  [1j * a * I, D, 1j * b * I, Z]]).astype(complex)
    Bm = np.zeros((4 * M, 4 * M), complex)
    for k in range(3):
        Bm[k * M:(k + 1) * M, k * M:(k + 1) * M] = 1j * I

    def setrow(k, i, vec):
        A[k * M + i] = 0
        A[k * M + i, k * M:(k + 1) * M] = vec
        Bm[k * M + i] = 0

    for k in range(3):
        setrow(k, 0, I[0])
    c = N
    odd = I[c]
    even = D[c]
    if sym == "sinuous":
        setrow(0, c, odd); setrow(1, c, even); setrow(2, c, odd); setrow(3, c, odd)
    else:
        setrow(0, c, even); setrow(1, c, odd); setrow(2, c, even); setrow(3, c, even)
    lam, V = sla.eig(A, Bm)
    ok = np.isfinite(lam)
    lam, V = lam[ok], V[:, ok]
    Wg = sum((np.conj(V[k * M:(k + 1) * M]).T * wq) @ V[k * M:(k + 1) * M] for k in range(3))
    return lam, Wg


def round3d(U, U1, a, n, Re, N=90, H=None, yi=2.0):
    if H is None:
        H = max(30.0, 10.0 / max(a, 0.05))
    r, D, wq = _grid_weights(N, H, yi)
    M = N + 1
    w, A, B = S.round_jet(U, U1, a, Re, n=n, N=N, H=H, yi=yi, matrices=True)
    lam, V = sla.eig(A, B)
    ok = np.isfinite(lam)
    lam, V = lam[ok], V[:, ok]
    wr = wq * r
    Wg = sum((np.conj(V[k * M:(k + 1) * M]).T * wr) @ V[k * M:(k + 1) * M] for k in range(3))
    return lam, Wg


def gain(omega, Wg, ts, keep=None, wimax=0.6, wmax=10.0):
    """Optimal energy gain at times ts from modes sorted by growth, keeping the best `keep`. Modes with growth above
    wimax (above the Hoiland bound max|U'|/2 of every profile used here) or |omega| > wmax are spurious and dropped."""
    o = np.argsort(-omega.imag)
    o = [i for i in o if abs(omega[i]) < wmax and omega[i].imag < wimax][: keep or len(o)]
    om, W = omega[o], Wg[np.ix_(o, o)]
    W = 0.5 * (W + W.conj().T)
    ev, U_ = np.linalg.eigh(W)
    good = ev > 1e-10 * ev.max()
    F = (U_[:, good] * np.sqrt(ev[good])).conj().T            # W = F^H F on the retained subspace
    Fp = np.linalg.pinv(F)
    return np.array([np.linalg.norm(F @ (np.exp(-1j * om * t)[:, None] * Fp), 2) ** 2 for t in ts])
