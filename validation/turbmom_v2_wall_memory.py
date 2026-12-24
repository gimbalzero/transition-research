"""Exploration, screen-grade, paper only, no data: a fading rate for three-wave memory that also exists next to a wall.
Page: reports/turbmom_ops/ideas/v2_equation.md.  The gap it is meant to fill: first_principles/DERIV_CHANNEL_CLOSURE.md, assumption C2.
Without walls the closure's rate is H = c e^(1/3) K^(2/3), that is H^3 = c^3 e K^2 (c = 0.559 from the theory, see turbmom_v2_breakup_spin.py).
Candidate:  H^3 = -c^3 div( e(y) grad ),  the positive cube root of the operator; e(y) = local dissipation.
Test bed: the constant-stress layer, u* = 1: U = ln(y)/K0, e = 1/(K0 y).  K0 (the slope constant) is NOT known, a range is shown, none is preferred.  One wave, |k| = 1, angle phi between
k and the flow; heights exp(-5) to exp(5) by Chebyshev points in ln y; velocity (u, v, w) solenoidal, v = 0 at both ends; no viscosity.  Exact linear part, pressure included by the
projection.  Demands written before the run:
 (1) uniform e: eigenvalues of H are c (e K^2)^(1/3) (check of the code);   (2) H is positive;
 (3) no growing memory: every eigenvalue of (exact linear part - H) has a negative real part, for every angle and every K0 from 0.2 to 2, on two grids.   (An earlier version of this
     text compared with LRA-T 9.10; that was another operator in another test.)  The size of the rates depends on the height of the box and means nothing by itself.  Shown without a demand: the slowest fading rate, and the largest passing growth of a wave's energy."""
import os
from multiprocessing import Pool

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np  # noqa: E402
import scipy.linalg as sl  # noqa: E402

c = 0.4918 * np.sqrt(0.75 * 1.722)


def cheb(n):
    x = np.cos(np.pi * np.arange(n + 1) / n)
    a = np.r_[2, np.ones(n - 1), 2] * (-1) ** np.arange(n + 1)
    X = np.tile(x, (n + 1, 1)).T
    D = np.outer(a, 1 / a) / (X - X.T + np.eye(n + 1))
    D -= np.diag(D.sum(1))
    w = np.zeros(n + 1)
    th = np.pi * np.arange(n + 1) / n
    v = np.ones(n - 1)
    for k in range(1, n // 2):
        v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k * k - 1)
    v -= np.cos(n * th[1:-1]) / (n * n - 1)
    w[0] = w[-1] = 1 / (n * n - 1)
    w[1:-1] = 2 * v / n
    return x, D, w


def cube_root(D, w, e, k2, inner):
    """weak form of c (-div e grad)^(1/3); inner: points kept (v = 0 at the ends) or all"""
    A = D.T @ np.diag(w * e) @ D + np.diag(w * e * k2)
    A = A[np.ix_(inner, inner)]
    W = np.diag(w[inner])
    m, X = sl.eigh((A + A.T) / 2, W)
    return W @ X @ np.diag(c * np.cbrt(m)) @ X.T @ W, m


def layer(phi, K0, n, L=5.0):
    x, D, w = cheb(n)
    y = np.exp(L * x)
    D = np.diag(1 / (L * y)) @ D
    w = w * L * y
    e, U, dU = 1 / (K0 * y), np.log(y) / K0, 1 / (K0 * y)
    kx, kz = np.cos(phi), np.sin(phi)
    al, inn = np.arange(n + 1), np.arange(1, n)
    HN, m1 = cube_root(D, w, e, 1.0, al)
    HD, m2 = cube_root(D, w, e, 1.0, inn)
    I = np.eye(n + 1)
    Z = np.zeros((n + 1, n + 1))
    # state (v at inner points, wall-normal vorticity at all): velocities
    Bu = np.hstack([1j * kx * D[:, inn], -1j * kz * I])
    Bw = np.hstack([1j * kz * D[:, inn], 1j * kx * I])
    Bv = np.hstack([I[:, inn], Z])
    W = np.diag(w)
    Bi = Bv[inn]
    M = sum(B.conj().T @ W @ B for B in (Bu, Bv, Bw))
    G = sum(B.conj().T @ np.diag(-1j * kx * U * w) @ B for B in (Bu, Bv, Bw)) - Bu.conj().T @ np.diag(dU * w) @ Bv
    H = Bu.conj().T @ HN @ Bu + Bw.conj().T @ HN @ Bw + Bi.conj().T @ HD @ Bi
    C = sl.cholesky((M + M.conj().T) / 2)
    Ci = sl.solve_triangular(C, np.eye(len(C)))
    return Ci.conj().T @ (G - H) @ Ci, min(m1.min(), m2.min())


def job(a):
    phi, K0, n = a
    A, low = layer(np.radians(phi), K0, n)
    top = sl.eigvals(A).real.max()
    P, g = sl.expm(A * 0.25), 1.0
    X = np.eye(len(A))
    for _ in range(60):
        X = X @ P
        g = max(g, np.linalg.norm(X, 2) ** 2)
    return top, g, low


PHI, KS = (0, 30, 60, 80, 90), (0.2, 0.4, 0.8, 2.0)
if __name__ == "__main__":
    x, D, w = cheb(48)
    _, m = cube_root(D, w, np.full(49, 2.0), 1.0, np.arange(1, 48))
    want = 2.0 * (1 + (np.arange(1, 9) * np.pi / 2) ** 2)
    print("(1) uniform dissipation, first 8 eigenvalues of H^3/c^3 right to 1e-8:", bool(np.abs(m[:8] / want - 1).max() < 1e-8))
    jobs = [(p, K, n) for n in (48, 72) for K in KS for p in PHI]
    with Pool(4) as pool:
        r = np.array(pool.map(job, jobs, chunksize=1)).reshape(2, len(KS), len(PHI), 3)
    print("(2) H positive in every case:", bool((r[..., 2] > 0).all()))
    print("largest real part (negative = memory fades), units u*|k|;  angle", " ".join("%8d" % p for p in PHI))
    for i, K in enumerate(KS):
        for j, n in enumerate((48, 72)):
            print("   K0 %.1f grid %d " % (K, n), " " * 38, " ".join("%8.3f" % v for v in r[j, i, :, 0]))
    print("(3) no growing memory:", "holds" if (r[..., 0] < 0).all() else "FAILS")
    print("largest passing growth of energy, fine grid:")
    for i, K in enumerate(KS):
        print("   K0 %.1f " % K, " ".join("%9.1f" % v for v in r[1, i, :, 1]))
