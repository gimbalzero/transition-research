"""Module 6: the fixed point of the wall-grid LRA in log-layer similarity variables (rival (a) of SOLVER_PLAN_LRA_T:
plain LRA, S1 only, exact mean-shear advection in L).  Units u_tau/kappa, so U = ln y, U' = 1/y, |k| = 1, y = xi.

One-time equation at k = e_theta (stationary):
    L R + R L^+ + sum_t (Gam_t R G_t^+ + G_t R Gam_t^+) + N + N^+ = 0,
with N, Gam_t the alpha-sums of triad_ops (both orders). Solved directly in the solenoidal (v, eta) basis S:
R = S rho S^+ (S^+ the left inverse), as one dense linear system for rho.

Response at k = e_theta (Eulerian, TCL):
    dG/dtau = (L + P S1(tau)) G,  G(0) = P,
    S1(tau) = 2 sum_q w_q sum_{b,i} Pi^(k+q)_{ab,ij} * C_bi(q; tau),
    C[b y; i y''](q; tau) = int_0^tau dtau' W(tau') e^{+i q_x U(y) tau'} Q_eul(q; tau')[i y''; b y],
W adding U'(y) tau' times the b = 2 row to the b = 1 row (X_1 = int (u_1 + U' (t - r) u_2) dr).
Integrated with the Magnus midpoint rule on substeps of the tau table intervals."""
import numpy as np
from scipy.linalg import expm
from .ops import Ops
from .transfer import triad_ops, dmats
from .assemble import projector
from .response import s1_all_lags
from .quad import alpha_quadrature


def sol_basis(ops):
    """S (3n x (2n - 1)): columns solenoidal(e_j, 0) for j >= 1 (v(0) = 0) and solenoidal(0, e_j)."""
    n = ops.n; I = np.eye(n); cols = []
    for j in range(1, n):
        cols.append(ops.solenoidal(I[j], 0 * I[j]))
    for j in range(n):
        cols.append(ops.solenoidal(0 * I[j], I[j]))
    S = np.array(cols).T
    Sl = np.linalg.pinv(S)
    return S, Sl


def transfer_ops_theta(cache, theta, quad, wt):
    k = (np.cos(theta), np.sin(theta))
    n = cache.F.g.n
    K = cache.mode(k)
    P, W = quad
    N = np.zeros((3 * n, 3 * n), complex); Gam = np.zeros((len(wt), 3 * n, 3 * n), complex)
    for p, w in zip(P, W):
        q = (k[0] - p[0], k[1] - p[1])
        for x in ((p[0], p[1]), q):
            y = (k[0] - x[0], k[1] - x[1])
            A, B = cache.mode(x), cache.mode(y)
            nz, gm = triad_ops(n, K["D"], K["P"], K["G"], A["D"], A["Q"], B["D"], B["P"], B["G"], B["Q"], wt)
            N += w * nz; Gam += w * gm
    return N, Gam, K


def solve_R(ops, S, Sl, N, Gam, Gk, Rold=None, dt=None):
    """Dense solve of the one-time equation for rho; returns R = S rho S^+ (Hermitian part).
    With Rold and dt: one backward-Euler step of dR/dt = [same operator] R + N + N^+ instead of the steady solve
    (the resolvent keeps R positive where the steady operator is only marginally stable)."""
    m = S.shape[1]
    I = np.eye(m)
    hat = lambda A: Sl @ A @ S
    Lh = hat(ops.L)
    # vec(A X B) = (B^T kron A) vec(X), column-major vec
    M = np.kron(I, Lh) + np.kron(Lh.conj(), I)
    for t in range(len(Gam)):
        Gh, Gg = hat(Gam[t]), hat(Gk[t])
        M += np.kron(Gg.conj(), Gh) + np.kron(Gh.conj(), Gg)
    rhs = -(Sl @ (N + N.conj().T) @ Sl.conj().T)
    if dt is not None:
        M -= np.eye(m * m) / dt
        rhs = rhs - (Sl @ Rold @ Sl.conj().T) / dt
    rho = np.linalg.solve(M, rhs.reshape(-1, order="F")).reshape(m, m, order="F")
    rho = 0.5 * (rho + rho.conj().T)
    return S @ rho @ S.conj().T


def s1_quadrature(nr, npsi, rho_min, rho_cap):
    """Full-plane polar quadrature for the background sum over q: Gauss-Legendre in ln rho, trapezoid in angle."""
    x, w = np.polynomial.legendre.leggauss(nr)
    s = 0.5 * (np.log(rho_cap) - np.log(rho_min)) * x + 0.5 * (np.log(rho_cap) + np.log(rho_min))
    ws = 0.5 * (np.log(rho_cap) - np.log(rho_min)) * w
    ps = 2 * np.pi * (np.arange(npsi) + 0.5) / npsi
    Q, Wq = [], []
    for si, wi in zip(s, ws):
        r = np.exp(si)
        for ph in ps:
            Q.append((r * np.cos(ph), r * np.sin(ph))); Wq.append(wi * r * r * 2 * np.pi / npsi)
    return Q, np.array(Wq)


def response(ops, cache_f, taus_f, qq, sub_idx, weight="lag", P=None):
    """Integrate dG/dtau = (L + P S1) G on the fine lag grid taus_f (cache_f built on it); returns G_eul at the
    fine nodes with indices sub_idx (the table nodes).
    weight: "lag" (frozen 8.9: X_1 += U'(y) tau' u_2, label frame), "eul" (X_1 += -U'(y)(tau - tau') u_2, the particle now
    at y measured from the mean path through y), or "none" (plain YIK: no shear term in X)."""
    g = ops.g; n = g.n; xi = g.xi
    U = np.tile(ops.lnxi, 3)
    Up = ops.inv
    Q, Wq = qq
    nt = len(taus_f)
    S1 = np.zeros((nt, 3 * n, 3 * n), complex)
    k = (ops.c, ops.s)
    for q, w in zip(Q, Wq):
        md = cache_f.mode(q)
        Qe = md["Q"]                                                   # (nt, 3n, 3n) [i y''; b y]
        integ = np.exp(1j * q[0] * taus_f[:, None] * U[None, :])[:, :, None] * Qe.transpose(0, 2, 1)
        cum = lambda x: np.concatenate([np.zeros((1,) + x.shape[1:], complex),
                                        np.cumsum(0.5 * np.diff(taus_f)[:, None, None] * (x[1:] + x[:-1]), 0)])
        if weight == "lag":          # row block b = 1 (x) gets U'(y) tau' times row block b = 2 (y)
            integ[:, 0:n, :] += (taus_f[:, None, None] * Up[None, :, None]) * integ[:, n:2 * n, :]
        C = cum(integ)
        if weight == "eul":
            B2 = cum(integ[:, n:2 * n, :]); B2t = cum(taus_f[:, None, None] * integ[:, n:2 * n, :])
            C[:, 0:n, :] += -Up[None, :, None] * (taus_f[:, None, None] * B2 - B2t)
        S1 += s1_all_lags(g.D, k, q, w, C)
    P = ops.P if P is None else P             # P: the dealiased projector (Config.smooth), else the collocation one
    G = [P.copy()]
    for l in range(nt - 1):
        h = taus_f[l + 1] - taus_f[l]
        A = ops.L + P @ (0.5 * (S1[l] + S1[l + 1]))
        G.append(expm(A * h) @ G[-1])
    G = np.array(G)
    return G[sub_idx]


def sol_basis_smooth(ops, M, weighted=False):
    """Dealiased solenoidal basis: v = (1 + x)(1 - x) T_j(x), j < M - 2 (v = 0 at the wall and at infinity), and
    eta = (1 - x) T_j(x), j < M - 1, on the mapped Chebyshev variable x. Grid-scale (sawtooth) directions are excluded
    by construction; M ~ n/2 keeps the products in the vertex resolved by the quadrature."""
    g = ops.g
    if hasattr(g, "smooth_profiles"):        # UniformLog bump space (as assemble.smooth_projector)
        Vp, Ep = g.smooth_profiles(M); z = 0 * g.xi
        cols = [ops.solenoidal(v, z) for v in Vp] + [ops.solenoidal(z, e) for e in Ep]
    else:
        xf = g.x                     # kept Chebyshev coordinate (HalfLine: (xi - L)/(xi + L); LogLine: in ln xi)
        T = lambda j: np.cos(j * np.arccos(np.clip(xf, -1, 1)))
        cols = [ops.solenoidal((1 + xf) * (1 - xf) * T(j), 0 * xf) for j in range(M - 2)]
        cols += [ops.solenoidal(0 * xf, (1 - xf) * T(j)) for j in range(M - 1)]
    S = np.array(cols).T.astype(complex)
    if weighted:      # W-orthogonal left inverse (energy inner product), as smooth_projector(weighted=True)
        W = np.tile(g.w, 3)
        return S, np.linalg.solve(S.conj().T @ (W[:, None] * S), S.conj().T * W[None, :])
    return S, np.linalg.pinv(S)
