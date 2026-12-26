"""The cap of form 1c: M is the least of tr(S M) + tr(R M^-1) over 0 < M <= 1.  Numerics only; the problem is that of v2_bench_cap.py.

M^-1 = 1 + V V^H with few columns in V, R = diag(r).  With N = M S M and Y = R - N the gradient is 2 Y V and the second derivative
    D -> Y D + M D (V^H N V) + N D (V^H M V) + M V D^H N V + N V D^H M V.
The energies r span many decades, which makes iterative inner solves crawl.  The matrices are small, so the whole second derivative is
stiff part is factored exactly: with V turned so that V^H N V is diagonal, Y D + M D A + N D B is nearly one n x n matrix for each
column.  The weak rest is left to a few conjugate-gradient steps; a shift, raised after a bad step, keeps steps short (Levenberg)."""
import numpy as np
import scipy.linalg as sl

H = lambda a: a.conj().T


def certificate(r, S, V):
    """lowest eigenvalue of R - M S M and the price times the room, both over max(r)"""
    M = np.linalg.inv(np.eye(len(r)) + V @ H(V))
    M = (M + H(M)) / 2
    Y = np.diag(r) - M @ S @ M
    return np.linalg.eigvalsh((Y + H(Y)) / 2)[0] / r.max(), abs(np.vdot(V, Y @ V).real) / r.max(), M


def cap(r, S, tol, extra=3, most=1000, V=None, inner=40, count=None):
    """r > 0, S hermitian.  Returns M, certified?, V, steps.  tol: the certificate's tolerance over max(r); take at most 1e-3 min(r)/max(r),
    since weak motions are held only that well.  An uncertified M can be far off: never use it."""
    n, top = len(r), r.max()
    r, S = r / top, S / top
    if V is None:
        sr = np.sqrt(r)
        E = S / sr[:, None] / sr - np.eye(n)
        w, U = np.linalg.eigh((E + H(E)) / 2)
        p = min(n, int((w > 0).sum()) + extra)
        V = U[:, ::-1][:, :p] * np.sqrt(np.maximum(np.sqrt(1 + np.maximum(w[::-1][:p], 0)) - 1, 1e-3 * min(max(w[-1], 1e-9), 1)))      # exact if S and R commute
    I = np.eye(n)
    R = np.diag(r).astype(complex)
    ri = lambda a, b: np.vdot(a, b).real

    def parts(V):
        C = np.linalg.inv(np.eye(V.shape[1]) + H(V) @ V)
        M = I - V @ C @ H(V)
        M = (M + H(M)) / 2
        SM = S @ M
        return M, SM, np.trace(SM).real + (r[:, None] * np.abs(V) ** 2).sum()
    M, SM, f = parts(V)
    shift, since = 1e-3, 0
    for it in range(most):
        N = M @ SM
        N = (N + H(N)) / 2
        _, Q = np.linalg.eigh(H(V) @ N @ V)
        V = V @ Q
        Y = R - N
        G = Y @ V
        price = abs(ri(V, G))
        if price <= tol or since >= 12:
            low, y = np.linalg.eigh(Y)
            if price <= tol and low[0] >= -tol:
                return M, True, V, it
            # settled on too few columns: a motion that has to be cut shows up as a negative direction of R - M S M.  Let it in.
            new = y[:, low < -0.3 * tol][:, : max(1, n - V.shape[1])]
            if new.shape[1] and V.shape[1] < n:
                V = np.hstack([V, new * np.sqrt(0.1 * -low[: new.shape[1]] / (r @ np.abs(new) ** 2))])
                M, SM, f = parts(V)
                shift, since = 1e-3, 0
                N = M @ SM
                N = (N + H(N)) / 2
                Y = R - N
                G = Y @ V
        since += 1
        a, b = N @ V, M @ V
        A, B = H(V) @ a, H(V) @ b
        base = Y[None] + np.real(np.diag(A))[:, None, None] * M + np.real(np.diag(B))[:, None, None] * N      # one matrix per column
        weight = (r + np.maximum(np.diag(N).real, 0))[:, None]
        for _ in range(30):
            try:
                back = np.linalg.inv(np.linalg.cholesky(base + shift * np.diag(weight[:, 0])))
                break
            except np.linalg.LinAlgError:
                shift = max(4 * shift, 1e-10)
        else:
            break
        back = np.conj(np.swapaxes(back, 1, 2)) @ back
        solve = lambda X: (back @ X.T[..., None])[..., 0].T

        def hess(D):
            Da, Db = H(D) @ a, H(D) @ b
            return Y @ D + M @ D @ A + N @ D @ B + b @ Da + a @ Db + shift * weight * D
        D, HD, res = np.zeros_like(V), np.zeros_like(V), -G
        z = solve(res)
        d, rz = z, ri(res, z)
        rz0 = rz
        for j in range(inner):
            Hd = hess(d)
            k = ri(d, Hd)
            if k <= 0:                                                       # not a valley in this direction: go as far as the last step tells
                if j == 0:
                    D = d
                    HD = Hd
                break
            t = rz / k
            D, HD, res = D + t * d, HD + t * Hd, res - t * Hd
            z = solve(res)
            rn = ri(res, z)
            if rn < 1e-4 * rz0 or rn < 1e-30:
                break
            d, rz = z + rn / rz * d, rn
        if count is not None:
            count.append(j + 1)
        hope = -(2 * ri(G, D) + ri(D, HD))
        new = parts(V + D)
        q = (f - new[2]) / hope if hope > 1e-13 * abs(f) else 1.0
        if q > 0.05:
            V, (M, SM, f) = V + D, new
            shift = max(shift * (0.1 if q > 0.7 else 0.5), 1e-14)
        else:
            shift *= 5 if k > 0 else 20
    return M, False, V, most
