"""The cap of form 1c with the averages in factors, R = A A^H, for motions of any size (reports/turbmom_ops/push/fast-sum/no_border).  Research code; numerics only.

What is left before the cap is B B^H.  The survivors' factor is A K, |K| <= 1, the point nearest to B; M = A Z^-1 A^H with
    Z = A^H A + D,   K = Z^-1 A^H B,   D >= 0,   P = 1 - K K^H >= 0,   D P = 0.
Solved in the frame of R's own motions, A = diag(a), by an interior point way: D P -> 0.  All matrices are kept in units of c, c_i^2 the size
of Z in motion i, so that a motion of energy 1e-12 is held as well as one of energy 1.  R is never inverted."""
import numpy as np
import scipy.linalg as sl

H = lambda a: a.conj().T
half = lambda X: (X + H(X)) / 2


def certificate(a, B, D):
    """the three conditions in every motion's own size: lowest eigenvalue of 1 - K K^H; rows of D (1 - K K^H) over rows of Z; the gap tr D (1 - K K^H) over the weakest a^2.  Also K"""
    Z = np.diag(a ** 2) + D
    c = np.sqrt(np.diag(Z).real)
    if not np.isfinite(Z).all():                                                # a step of `finish` that ran away: never certified
        return -np.inf, np.inf, np.inf, np.zeros((len(a), B.shape[1]), complex)
    K = np.linalg.solve(Z / c[:, None] / c, a[:, None] * B / c[:, None]) / c[:, None]
    P = np.eye(len(a)) - K @ H(K)
    X = D @ P
    return np.linalg.eigvalsh(half(P))[0], (np.linalg.norm(X, axis=1) / np.linalg.norm(Z, axis=1)).max(), abs(np.trace(X).real) / a.min() ** 2, K


def finish(a, B, D, p, most=12):
    """Newton for the end itself: D = W W^H with p columns, P W = 0.  P is then never asked to be small beyond rounding.  Returns the best D and its certificate"""
    n, r = len(a), a ** 2
    c = np.sqrt(r + np.diag(D).real)
    e, U = np.linalg.eigh(half(D / c[:, None] / c))
    W = c[:, None] * U[:, n - p:] * np.sqrt(np.maximum(e[n - p:], 1e-300))
    best, idle = None, 0
    for _ in range(most):
        D = half(W @ H(W))
        now = certificate(a, B, D)
        size = max(now[1], -now[0])
        if not np.isfinite(size):
            best = best or (D, now, size)
            break
        idle = 0 if best is None or size < 0.5 * best[2] else idle + 1
        if best is None or size < best[2]:
            best = (D, now, size)
        if idle > (0 if best[2] < 1e-10 else 3):
            break
        c = np.sqrt(r + np.diag(D).real)
        W = W @ np.linalg.svd(W / c[:, None], full_matrices=False)[2].conj().T    # columns made plain; the same D
        N = np.linalg.norm(W, axis=0)
        Zi = half(np.linalg.inv((np.diag(r) + D) / c[:, None] / c)) / c[:, None] / c
        K = now[3]
        Q = K @ H(K)
        P = np.eye(n) - Q
        QW, ZW = Q @ W, Zi @ W
        # change of P W for a change X: Zi X (W^H Q W) + Zi W X^H Q W + Q X (W^H Zi W) + Q W X^H Zi W + P X;  X = c x N, columns over N
        J1 = np.kron(Zi * c, ((H(W) @ QW) * N[:, None] / N).T) + np.kron(Q * c, ((H(W) @ ZW) * N[:, None] / N).T) + np.kron(P * c, np.eye(p))
        J2 = np.einsum("ij,lk,l->iklj", ZW * N, QW / N, c) + np.einsum("ij,lk,l->iklj", QW * N, ZW / N, c)    # on conj(x)
        J2 = J2.reshape(n * p, n * p)
        F = (P @ W / N).ravel()
        A = np.block([[(J1 + J2).real, (J2 - J1).imag], [(J1 + J2).imag, (J1 - J2).real]])
        u = np.linalg.norm(A, axis=0) + 1e-300
        x = sl.lstsq(A / u, -np.r_[F.real, F.imag], cond=1e-14, lapack_driver="gelsy", check_finite=False)[0] / u
        W = W + c[:, None] * (x[: n * p] + 1j * x[n * p:]).reshape(n, p) * N
    return best[:2]


def cap(a, B, room=1e-8, price=1e-8, gap=1e-3, most=200, tell=None):
    """a > 0, B: n x m.  Returns K, D, certified?, (room, price, gap), steps.  M B = a K; M G = a Z^-1 a G, see `memory`.
    The way stays inside: D > 0, and P is always 1 - K K^H itself and > 0.  It starts at D = d 1, d large, where P is nearly 1, and follows D P = mu 1 down"""
    n = len(a)
    r = a ** 2
    T = a[:, None] * B

    def inside(D):
        """what belongs to D: the size c of each motion in Z (c^2 its diagonal), c Z^-1 c, K, Cholesky factors of D / c c and of P; None where K is too large"""
        c = np.sqrt(r + np.diag(D).real)
        Zi = half(np.linalg.inv((np.diag(r) + D) / c[:, None] / c))
        K = Zi @ (T / c[:, None]) / c[:, None]
        try:
            return c, Zi, K, np.linalg.cholesky(D / c[:, None] / c), np.linalg.cholesky(np.eye(n) - K @ H(K))
        except np.linalg.LinAlgError:
            return None
    D = 2 * np.linalg.norm(T, 2) * np.eye(n, dtype=complex)
    at, best, sink = inside(D), None, 0.1
    for it in range(most):
        now = certificate(a, B, D)
        ok = now[0] >= -room and now[1] <= price and now[2] <= gap
        if best is None or ok or max(now[1] / price, now[2] / gap) < max(best[1][1] / price, best[1][2] / gap):
            best = (D, now)
        if ok:
            break
        c, Zi, K, L1, L2 = at                                                   # D in units of c, P in units of 1/c
        _, s, Vh = np.linalg.svd(H(L2) @ (c[:, None] * L1))
        L = L1 @ H(Vh) / np.sqrt(s)                                             # L^-1 D L^-H = L^H P L = diag(s)
        KL = H(K) @ (c[:, None] * L)
        z, q = half(H(L) @ Zi @ L), H(KL) @ KL
        A = np.eye(n * n) + np.kron(z, q.T) + np.kron(q, z.T)
        mu = (s ** 2).mean()
        if tell:
            tell(it, now, mu, (s ** 2).min() / mu, sink)
        X = half(np.linalg.solve(A, np.diag(sink * mu / s - s).ravel().astype(complex)).reshape(n, n))
        w = np.linalg.eigvalsh(X / np.sqrt(s)[:, None] / np.sqrt(s))[0]
        t = min(1.0, 0.9 / max(-w, 1e-300))
        dD, new = half(c[:, None] * (L @ X @ H(L)) * c), None
        while t > 1e-4 and (new := inside(half(D + t * dD))) is None:
            t *= 0.7
        if new is None:
            break
        D, at = half(D + t * dD), new
        sink = 0.02 if t > 0.95 else 0.1 if t > 0.8 else 0.3 if t > 0.4 else 0.8
    lack = np.linalg.eigvalsh(np.eye(n) - best[1][3] @ H(best[1][3]))           # how many motions are cut: tried from the clearest count on
    counts = []
    for line in (1e-5, 1e-6, 1e-4, 1e-7, 1e-3, 1e-8, 1e-2, 1e-9):
        k = int((lack < line).sum())
        if k and k not in counts:
            counts.append(k)
    counts += [k + d for k in counts[:2] for d in (1, -1) if 0 < k + d <= n and k + d not in counts]
    worst = lambda now: max(-now[0] / room, now[1] / price, now[2] / gap)
    for k in counts:
        new = finish(a, B, best[0], k)
        if worst(new[1]) < worst(best[1]):
            best = new
        if worst(best[1]) < 1e-3:
            break
    D, now = best
    return now[3], D, bool(now[0] >= -room and now[1] <= price and now[2] <= gap), now[:3], it


def memory(a, D, G):
    """M G"""
    Z = np.diag(a ** 2) + D
    c = np.sqrt(np.diag(Z).real)
    return (a / c)[:, None] * np.linalg.solve(Z / c[:, None] / c, (a / c)[:, None] * G)


def cap_quick(a, B, room=1e-8, price=1e-8, gap=1e-3):
    """the same answer, sooner: the present cap (cap_newton) as the start, `certificate` as the judge, `finish` where it fails, `cap` if that fails too.  Returns K, D, certified?, (room, price, gap), which way"""
    from .cap_newton import cap as present
    good = lambda x: bool(x[0] >= -room and x[1] <= price and x[2] <= gap)
    _, _, V, _ = present(a ** 2, half(B @ H(B)), 1e-14)
    W = a[:, None] * V
    D = half(W @ H(W))
    now, way = certificate(a, B, D), "present"
    p = int((np.linalg.svd(V, compute_uv=False) > 1e-5).sum())
    if not good(now) and p:
        (D, now), way = finish(a, B, D, p), "finish"
    if not good(now):
        K, D, ok, now, _ = cap(a, B, room, price, gap)
        return K, D, ok, now, "inside"
    return now[3], D, True, now[:3], way


def cap_block(A, B, pool=None, solve=None):
    """for v2_bench_factors.py: A, B complex n x n in any frame, A invertible -> T = M B = A K, M, cert.
    cert: k, largest size of K above 1; slack, rows of (Z - A^H A)(1 - K K^H) over rows of Z, in the frame of R's motions; gap over the weakest energy; weakest, that energy over the largest; ok, way"""
    U, a, Wh = np.linalg.svd(A)
    top = a[0]
    a, b = a / top, H(U) @ B / top
    K, D, ok, (_, slack, gap), way = (solve or cap_quick)(a, b)
    T = top * U @ (a[:, None] * K)
    M = half(U @ memory(a, D, H(U)))
    return T, M, dict(k=max(0.0, float(np.linalg.norm(K, 2) - 1)), slack=float(slack), gap=float(gap), weakest=float(a[-1] ** 2), ok=ok, way=way)


def survivors(A, B, K=None, tol=1e-9, most=20000):
    """M B alone, for any A, also one with empty motions: the point A K, |K| <= 1, nearest to B, by projected gradient from K.
    Returns A K, K and a proof: |A K - M B| / |B| is at most the third number, from the slope at A itself"""
    def clip(K):
        u, s, v = np.linalg.svd(K, full_matrices=False)
        return (u * np.minimum(s, 1)) @ v
    G, T = H(A) @ A, H(A) @ B
    top, size = np.linalg.eigvalsh(G)[-1], np.linalg.norm(B)
    K = X = clip(np.linalg.lstsq(A, B, rcond=1e-14)[0] if K is None else K)
    t, best = 1.0, (np.inf, K)
    for i in range(most):
        if i % 50 == 0:
            g = G @ K - T
            off = np.sqrt(max(np.linalg.svd(g, compute_uv=False).sum() + np.vdot(g, K).real, 0)) / size
            if off < best[0]:
                best = (off, K)
            if off < tol:
                break
        K1 = clip(X - (G @ X - T) / top)
        t = 1.0 if np.vdot(X - K1, K1 - K).real > 0 else t
        t1 = (1 + np.sqrt(1 + 4 * t * t)) / 2
        X, K, t = K1 + (t - 1) / t1 * (K1 - K), K1, t1
    return A @ best[1], best[1], float(best[0])


def settled(A, steps, size=1e-5, line=1e-2, seed=0, solve=None, times=2):
    """is the memory settled at this A?  steps: the linear steps from age to age since birth.  A is changed at random by `size` of its largest amplitude and everything
    that hangs on A moves along: what is left is step x survivors, from birth on.  A motion under about size^2 of the largest energy is then as good as empty.
    Returns "settled", "not settled" or "not known" (a map wasn't certified), and how far the memories lie apart over the memory's size.  Its first form (solver2.md) held B fixed, which was wrong"""
    rng, top, got, sure = np.random.default_rng(seed), np.linalg.norm(A, 2), [], True
    for _ in range(times):
        X = rng.normal(size=A.shape) + 1j * rng.normal(size=A.shape)
        A1 = T = A + size * top * X / np.linalg.norm(X, 2)
        G = np.eye(len(A))
        for E in steps:
            T, M, cert = cap_block(A1, E @ T, solve=solve)
            G, sure = M @ E @ G, sure and cert["ok"]
        got.append(G)
    apart = max(float(np.linalg.norm(a - b, 2)) for i, a in enumerate(got) for b in got[:i]) / max(np.linalg.norm(got[0], 2), 1e-300)
    return "not settled" if apart > line else "settled" if sure else "not known", apart
