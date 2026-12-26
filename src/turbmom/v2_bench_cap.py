"""The cap of form 1c for the test bench: M is the least of tr(S M) + tr(R M^-1) over 0 < M <= 1, one problem per block, wave and age.
The solver `few` is Ragnar's (ideas/round_4/ragnar/capfast.py.txt, tested by Thorvald): M = (1 + V V^H)^-1 with few columns in V, a trust-region Newton method, and a certificate."""
import numpy as np

H = lambda a: a.conj().T


def few(r, E, extra=3, tol=1e-9, maxit=60):
    """R = diag(r), S = r^1/2 (1 + E) r^1/2.  Returns V and whether R - M S M >= -tol max(r) and the price condition are met"""
    n = len(r)
    w, U = np.linalg.eigh(E)
    p = min(n, (w > 0).sum() + extra)
    idx = np.argsort(-w)[:p]
    sr = np.sqrt(r)
    S = (sr[:, None] * (np.eye(n) + E)) * sr
    V = U[:, idx] * np.sqrt(np.maximum(w[idx], 1e-3 * max(w[-1], 1e-9)))
    ri = lambda a, b: np.vdot(a, b).real

    def parts(V):
        C = np.linalg.inv(np.eye(p) + H(V) @ V)
        SV = S @ V
        B = H(V) @ SV
        return C, SV, B, ri(V, r[:, None] * V) - np.trace(C @ B).real
    C, SV, B, f = parts(V)
    rad = np.linalg.norm(sr[:, None] * V)
    for it in range(maxit):
        a, Q = np.linalg.eigh(H(V) @ V)
        V, SV, B, C = V @ Q, SV @ Q, H(Q) @ B @ Q, np.diag(1 / (1 + a))
        CBC = C @ B @ C
        G = r[:, None] * V - SV @ C + V @ CBC
        if it % 3 == 2 or it == maxit - 1:
            M = np.eye(n) - V @ C @ H(V)
            Z = np.diag(r) - M @ S @ M
            low, comp = np.linalg.eigvalsh((Z + H(Z)) / 2)[0], np.trace(H(V) @ Z @ V).real
            if low >= -tol * r.max() and abs(comp) <= tol * r.max() * n:
                return V, True
        P = r[:, None] * (0.05 + a / (1 + a)) + np.real(np.diag(CBC)) + 1e-7 * r.min()

        def hess(D):
            X = H(V) @ D
            dC = -C @ (X + H(X)) @ C
            Y = H(D) @ SV
            dCBC = dC @ B @ C + C @ (Y + H(Y)) @ C + C @ B @ dC
            return r[:, None] * D - S @ D @ C - SV @ dC + D @ CBC + V @ dCBC
        D, R_ = np.zeros_like(V), -G
        z = R_ / P
        d, rz, HD = z.copy(), ri(R_, z), np.zeros_like(V)
        rz0 = rz
        for _ in range(60):
            Hd = hess(d)
            k, dd, Dd, DD = ri(d, Hd), ri(d, P * d), ri(D, P * d), ri(D, P * D)
            edge = lambda: (-Dd + np.sqrt(max(Dd * Dd + dd * (rad ** 2 - DD), 0))) / max(dd, 1e-300)
            if k <= 0 or DD + 2 * (rz / k) * Dd + (rz / k) ** 2 * dd >= rad ** 2:
                al = edge()
                D, HD = D + al * d, HD + al * Hd
                break
            al = rz / k
            D, HD, R_ = D + al * d, HD + al * Hd, R_ - al * Hd
            z = R_ / P
            rn = ri(R_, z)
            if rn < rz0 * min(1e-2, np.sqrt(rz0 / max(abs(f), 1e-300))) ** 2 or rn < 1e-26:
                break
            d, rz = z + rn / rz * d, rn
        pred = -(2 * ri(G, D) + ri(D, HD))
        new = parts(V + D)
        q = (f - new[3]) / pred if pred > 1e-13 * abs(f) + 1e-16 else 1
        if q > 0.1:
            V = V + D
            C, SV, B, f = new
        if q < 0.25:
            rad *= 0.3
        elif q > 0.7:
            rad *= 2.5
    return V, False


def one(job):
    """r, S -> M, certified?, number of cut motions"""
    r, S, border = job
    q = np.sqrt(r)
    E = S / q[:, None] / q - np.eye(len(r))
    E = (E + H(E)) / 2
    for extra, most in ((3, 60), (15, 300)):
        V, ok = few(r, E, extra, 1e-3 * border, most)
        if ok:
            break
    M = np.linalg.inv(np.eye(len(r)) + V @ H(V))
    M = (M + H(M)) / 2
    return M, ok, int((np.linalg.eigvalsh(M) < 1 - 1e-4).sum())


class Cap:
    def __init__(self, R, border, pool=None):
        """border: motions of R with less than this share of the largest one of their block and wave are left out, of R, S and G alike"""
        self.R, self.border, self.pool = R, border, pool
        self.e, self.V = {}, {}
        self.low = 0.0
        for s in range(2):
            for w in range(1, R.shape[1]):
                e, v = np.linalg.eigh(R[s, w])
                top = max(e[-1], 1e-300)
                self.low = min(self.low, e[0] / top)
                k = e > border * top
                self.e[s, w], self.V[s, w] = e[k] / top, v[:, k]
        self.tops = np.maximum(np.linalg.eigvalsh(R)[..., -1], 1e-300)
        self.maps = self.bad = 0
        self.cuts = []

    def start(self, G):
        for (s, w), v in self.V.items():
            G[s, w] = v @ H(v)
        return G

    def __call__(self, G, birth=None):
        """G -> M G with G birth G^H <= R.  birth: the averages at the birth of these G; None: a steady state, where they are R itself"""
        birth = self.R if birth is None else birth
        jobs, keys, W = [], [], {}
        for (s, w), v in self.V.items():
            X = W[s, w] = H(v) @ G[s, w]
            r = self.e[s, w]
            S = X @ (birth[s, w] / self.tops[s, w]) @ H(X)
            q = np.sqrt(r)
            if np.linalg.eigvalsh(S / q[:, None] / q)[-1] > 1 + 1e-9:
                jobs.append((r, (S + H(S)) / 2, self.border))
                keys.append((s, w))
        out = self.pool.map(one, jobs, chunksize=4) if self.pool else map(one, jobs)
        M = dict(zip(keys, out))
        G, n = G.copy(), 0
        for (s, w), v in self.V.items():
            if (s, w) in M:
                m, ok, c = M[s, w]
                self.bad += not ok
                n = max(n, c)
                G[s, w] = v @ (m @ W[s, w])
            else:
                G[s, w] = v @ W[s, w]
        self.maps += len(jobs)
        self.cuts.append(n)
        return G

    def info(self):
        return dict(emptiest=float(self.low), maps=self.maps, uncertified=self.bad, cuts=self.cuts, kept=[min(map(len, self.e.values())), max(map(len, self.e.values()))])
