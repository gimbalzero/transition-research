"""Does it stay alive? Averages of waves without walls under any exchange (reports/turbmom_ops/pieces/wall/alive_test.md).  Research code, screen-grade.

Waves k (all with their mirror -k), R[k]^{ab} = <u^a u^b*>.  Triads k+p+q = 0, each stored once.  Exact exchange: for k+p+q = 0
    d u_k*/dt = sum over ordered pairs b_k(u_p, u_q),   b_k(a, c) = (i/2) P_k[(k.a) c + (k.c) a],
so a stored triad gives each of its legs 2 b_k T + h.c., and T is fed by sigma = 2 conj(b_k) R_p R_q + the two others.
Main flow U = S y along x: k_y falls at the rate S k_x and du/dt = -S u_y x + 2 S k_x u_y k/k^2 - nu k^2 u.
A form is a class with  begin(box),  exchange(R, k) -> dR/dt,  advance(R, k, dt),  scale(c),  remap(m).  hold=True keeps the first memory
(for a state whose stirrers don't change).  Two are here: Kept (eighth) and Noise (seventh)."""
import numpy as np

I3 = np.eye(3)
dag = lambda a: np.conj(np.swapaxes(a, -1, -2))
proj = lambda k: I3 - k[..., :, None] * k[..., None, :] / (k * k).sum(-1)[..., None, None]


def expm3(M):
    """exponential of many small matrices: scaling, Taylor, squaring"""
    n = max(0, int(np.ceil(np.log2(max(np.abs(M).sum(-1).max(), 1e-30) / 0.25))))
    M = M / 2 ** n
    E = I3 + M @ (I3 + M / 2 @ (I3 + M / 3 @ (I3 + M / 4 @ (I3 + M / 5 @ (I3 + M / 6 @ (I3 + M / 7))))))
    for _ in range(n):
        E = E @ E
    return E


class Box:
    def __init__(self, k, tri, nu, shear=0.0):
        """k [W, 3] with every mirror wave in the list; tri [t, 3] wave numbers with k+p+q = 0, one of each mirror pair"""
        self.k0, self.tri, self.nu, self.S, self.W = np.array(k, float), np.array(tri, int), nu, shear, len(k)
        d = np.abs(self.k0[:, None] + self.k0[None]).sum(-1)
        self.mirror = d.argmin(1)
        assert d.min(1).max() < 1e-12
        self.every = False       # True: a swirl is faded by every stirrer in the box, as the forms are written; False: only where the third wave is in the box too
        self.fade = 1.0          # factor on the pressure fading, for asking whether a test feels the memory at all; never chosen by an answer
        self.still = []          # waves held steady from outside: they neither fade nor decay
        # which pairs (k, p) have their third wave in the box, through a stored triad
        self.pair = np.zeros((self.W, self.W), bool)
        for a, b, c in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
            for s, t in ((b, c), (c, b)):
                x, y = self.tri[:, a], self.tri[:, s]
                self.pair[x, y] = True
                self.pair[self.mirror[x], self.mirror[y]] = True

    def at(self, t):
        k = self.k0.copy()
        k[:, 1] -= self.S * t * k[:, 0]
        return k

    def linear(self, k):
        k2 = (k * k).sum(1)
        L = -self.nu * k2[:, None, None] * I3
        L[:, 0, 1] -= self.S
        L[:, :, 1] += 2 * self.S * (k[:, 0] / k2)[:, None] * k
        L[self.still] = 0
        return L

    def coef(self, k):
        """2 b for the three legs, [leg][t, out, in1, in2] (in1, in2: the next two legs in turn)"""
        out = []
        for a in range(3):
            K = k[self.tri[:, a]]
            P = proj(K)
            out.append(1j * (np.einsum("ti,tdj->tdij", K, P) + np.einsum("tj,tdi->tdij", K, P)))
        return out

    def source(self, B, R):
        r = [R[self.tri[:, a]] for a in range(3)]
        s = np.einsum("tade,tbd,tce->tabc", B[0].conj(), r[1], r[2], optimize=True)
        s = s + np.einsum("tbde,tcd,tae->tabc", B[1].conj(), r[2], r[0], optimize=True)
        return s + np.einsum("tcde,tad,tbe->tabc", B[2].conj(), r[0], r[1], optimize=True)

    def receive(self, B, T):
        """dR/dt from the correlations"""
        X = [np.einsum("tdbc,tabc->tad", B[0], T), np.einsum("tdca,tabc->tbd", B[1], T), np.einsum("tdab,tabc->tcd", B[2], T)]
        return self.collect(X)

    def collect(self, X):
        N = np.zeros((self.W, 3, 3), complex)
        for a in range(3):
            np.add.at(N, self.tri[:, a], X[a] + dag(X[a]))
        return N + N[self.mirror].conj()

    def fading(self, k, S):
        """2 sum_p (k.S_p k) p p/q^2 over the pairs in the box: pressure fading of the seventh form, S = lag integral of the stirrers' averages"""
        kk = np.stack([k[:, 0]**2, k[:, 1]**2, k[:, 2]**2, 2 * k[:, 0] * k[:, 1], 2 * k[:, 0] * k[:, 2], 2 * k[:, 1] * k[:, 2]], 1)
        s = S.real
        w = kk @ np.stack([s[:, 0, 0], s[:, 1, 1], s[:, 2, 2], s[:, 0, 1], s[:, 0, 2], s[:, 1, 2]], 0) * self.iq2
        o = 2 * w @ np.stack([k[:, i] * k[:, j] for i, j in ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))], 1)
        return o[:, [0, 3, 4, 3, 1, 5, 4, 5, 2]].reshape(-1, 3, 3)

    def curve(self, R, k, s):
        """memory A at the lags s (s[0] = 0) and the fading F between them: dA/ds = -(1/2) P(F+V)P A, F from the averages R as they are now"""
        q2 = ((k[:, None] + k[None]) ** 2).sum(-1)
        on = q2 > 1e-9 if self.every else self.pair
        self.iq2 = self.fade * np.where(on, 1 / np.where(on, q2, 1), 0.0)
        P, V = proj(k), self.nu * (k * k).sum(1)[:, None, None] * I3
        V[self.still] = 0
        A = [P.astype(complex)]
        F, S = [], np.zeros_like(A[0])
        for j in range(len(s) - 1):
            d = s[j + 1] - s[j]
            now = A[-1] @ R @ dag(A[-1])
            f0 = self.fading(k, S + d / 2 * now)                             # at the middle of the step
            f0[self.still] = 0
            mid = expm3(-d / 4 * (P @ (f0 + V) @ P)) @ A[-1]
            S1 = S + d * (mid @ R @ dag(mid))
            A.append(expm3(-d / 2 * (P @ (f0 + V) @ P)) @ A[-1])
            F.append(f0)
            S = S1
        return np.array(A), np.array(F)


class Off:
    def begin(self, box, dt): self.box = box
    def exchange(self, R, k): return np.zeros_like(R)
    def advance(self, R, k, kmid, dt): pass
    def scale(self, c): pass
    def remap(self, m): pass


class Kept(Off):
    """eighth form: T kept for every age, each age moved by the exact linear motion and faded by F(age); present averages in F"""
    def __init__(self, ages, hold=False): self.J, self.hold, self.G = ages, hold, None
    def begin(self, box, dt):
        self.box, self.dt, self.s = box, dt, dt * np.arange(self.J + 1)
        self.T = np.zeros((self.J, len(box.tri), 3, 3, 3), complex)          # ages dt ... J dt
        self.first = True                                                    # T = 0 at the start; the oldest age counts half in the trapezoid
    def exchange(self, R, k):
        if self.first:
            return np.zeros_like(R)
        B = self.box.coef(k)
        return self.box.receive(B, self.dt * (0.5 * self.box.source(B, R) + self.T.sum(0)))
    def advance(self, R, k, kmid, dt):
        b = self.box
        if not (self.hold and self.G is not None):
            F, P = b.curve(R, k, self.s)[1], proj(kmid)
            self.G = expm3(dt * (b.linear(kmid)[None] - P @ F @ P))          # [age, wave]
        G = self.G
        old = np.concatenate([(0.5 if self.first else 1.0) * b.source(b.coef(k), R)[None], self.T[:-1]])
        self.first = False
        g = [G[:, b.tri[:, a]] for a in range(3)]
        n, m = old.shape[:2]
        x = g[0] @ old.reshape(n, m, 3, 9)
        x = np.swapaxes(x.reshape(n, m, 3, 3, 3), 2, 3).reshape(n, m, 3, 9)
        x = (g[1] @ x).reshape(n, m, 3, 3, 3)                                # b, a, c
        self.T = np.swapaxes(x @ np.swapaxes(g[2], -1, -2)[:, :, None], 2, 3)
    def response(self, R, k):
        """state of the stirrers fixed: what R gives to dR/dt after each age 0, dt, ... J dt: [age, wave, 3, 3]"""
        b, B = self.box, self.box.coef(k)
        if self.G is None:
            F, P = b.curve(R, k, self.s)[1], proj(k)
            self.G = expm3(self.dt * (b.linear(k)[None] - P @ F @ P))
            C = [proj(k).astype(complex)]
            for g in self.G: C.append(g @ C[-1])
            self.C = np.array(C)
        g, s = [self.C[:, b.tri[:, a]] for a in range(3)], b.source(B, R)
        T = np.einsum("jtax,jtby,jtcz,txyz->jtabc", *g, s, optimize=True)
        X = [np.einsum("tdbc,jtabc->jtad", B[0], T, optimize=True), np.einsum("tdca,jtabc->jtbd", B[1], T, optimize=True), np.einsum("tdab,jtabc->jtcd", B[2], T, optimize=True)]
        N = np.zeros((len(T), b.W, 3, 3), complex)
        for a in range(3):
            np.add.at(N, (slice(None), b.tri[:, a]), X[a] + dag(X[a]))
        return N + N[:, b.mirror].conj()
    def scale(self, c): self.T = self.T * c
    def remap(self, m):
        new = np.zeros_like(self.T)
        for perm in {tuple(p) for p in m["perm"][m["ok"]]}:
            for cj in (False, True):
                i = np.where(m["ok"] & (m["perm"] == perm).all(1) & (m["conj"] == cj))[0]
                t = np.transpose(self.T[:, m["old"][i]], (0, 1) + tuple(2 + p for p in perm))
                new[:, i] = t.conj() if cj else t
        self.T = new


class Noise(Off):
    """seventh form: dR/dt = sum over s of A^H[...]A, present state, memory without shear.  s: lags with s[0] = 0"""
    def __init__(self, s, hold=False): self.s, self.hold, self.A = np.array(s, float), hold, None
    def density(self, R, k):
        """dR/dt per unit of lag, at every lag: [lag, wave, 3, 3]"""
        b, B = self.box, self.box.coef(k)
        if not (self.hold and self.A is not None):
            self.A = b.curve(R, k, self.s)[0]
        A = self.A
        S, K, X = A @ R @ dag(A), A @ dag(A), R @ dag(A)
        nl, nt = A.shape[0], len(b.tri)
        N = np.zeros((nl, b.W, 3, 3), complex)
        for a in range(3):
            l, m, n = [b.tri[:, (a + i) % 3] for i in range(3)]
            Bl, Bm, Bn = B[a], B[(a + 1) % 3], B[(a + 2) % 3]
            # Q^{a; b c}: what reaches the receiving leg, inner pair (b, c) still open
            g = S[:, m][:, :, None] @ Bl.conj()[None] @ np.swapaxes(S[:, n], -1, -2)[:, :, None]      # [lag, t, d, b, c]
            Q = (dag(A[:, l]) @ g.reshape(nl, nt, 3, 9)).reshape(nl, nt, 3, 3, 3)
            z = np.einsum("jtcd,txde,jtae->jtaxc", S[:, n], Bm.conj(), X[:, l], optimize=True)
            Q = Q + K[:, m][:, :, None] @ z                                      # b_m* takes (c, a)
            z = np.einsum("txde,jtad,jtbe->jtabx", Bn.conj(), X[:, l], S[:, m], optimize=True)
            Q = Q + z @ np.swapaxes(K[:, n], -1, -2)[:, :, None]                 # b_n* takes (a, b)
            Y = np.einsum("txbc,jtabc->jtax", Bl, Q, optimize=True) @ A[:, l].conj()
            Y = Y + dag(Y)
            for j in range(nl):
                np.add.at(N[j], l, Y[j])
        return N + N[:, b.mirror].conj()
    def exchange(self, R, k):
        f, d = self.density(R, k), np.diff(self.s)
        return np.einsum("j,j...->...", d / 2, f[1:] + f[:-1])


def step(box, form, R, t, dt):
    """second order: exact linear motion over the step, exchange by the trapezoid"""
    k, km, k1 = box.at(t), box.at(t + dt / 2), box.at(t + dt)
    M = expm3(dt * box.linear(km))
    N = form.exchange(R, k)
    lin = lambda X: M @ X @ dag(M)
    form.advance(R, k, km, dt)
    Rp = lin(R + dt * N)
    P = proj(k1)
    R1 = lin(R + dt / 2 * N) + dt / 2 * form.exchange(P @ Rp @ P, k1)
    return P @ (R1 + dag(R1)) @ P / 2, N


def net(K, unit=(0.5, 1.0, 1.0)):
    """all waves with |k| <= K and their triads, one of each mirror pair; map for putting the net back after S t = unit_y/unit_x"""
    n = [int(K / u + 1e-9) for u in unit]
    lab = [(a, b, c) for a in range(-n[0], n[0] + 1) for b in range(-n[1], n[1] + 1) for c in range(-n[2], n[2] + 1)
           if (a or b or c) and sum((x * u) ** 2 for x, u in zip((a, b, c), unit)) <= K * K + 1e-9]
    at = {l: i for i, l in enumerate(lab)}
    neg = lambda l: tuple(-x for x in l)
    tri = {}
    for i, p in enumerate(lab):
        for q in lab[i + 1:]:
            r = tuple(-x - y for x, y in zip(p, q))
            if r in at and any(np.cross(p, q)):
                key = tuple(sorted((p, q, r)))
                if tuple(sorted(map(neg, key))) not in tri:
                    tri.setdefault(key, len(tri))
    T = list(tri)
    back = lambda l: (l[0], l[1] + l[0], l[2])                                # new label -> label before the net is put back
    old, perm, cj, ok = [], [], [], []
    for x in T:
        o = [back(l) for l in x]
        key, kn = tuple(sorted(o)), tuple(sorted(map(neg, o)))
        c = key not in tri
        ref = kn if c else key
        good = ref in tri
        ok.append(good); cj.append(c); old.append(tri.get(ref, 0))
        perm.append([ref.index(neg(l) if c else l) for l in o] if good else [0, 1, 2])
    m = dict(wave=np.array([at.get(back(l), -1) for l in lab]), old=np.array(old), perm=np.array(perm), conj=np.array(cj), ok=np.array(ok))
    return np.array(lab) * np.array(unit), np.array([[at[l] for l in x] for x in T]), m


def chain(kx, ky, g, n=4):
    """streak +-(0,0,1) and waves (kx, ky, g+m), |m| <= n, with mirrors; only triads with the streak"""
    w = [np.array([kx, ky, g + m]) for m in range(-n, n + 1)]
    k = [np.array([0, 0, 1.0]), np.array([0, 0, -1.0])] + w + [-x for x in w]
    N = 2 * n + 1
    return np.array(k), np.array([[0, 2 + m, 2 + N + m + 1] for m in range(N - 1)]), slice(2, None)


def across(k):
    """two unit vectors across k, as columns"""
    return np.linalg.svd(np.asarray(k, float)[None])[2][1:].T


def exact_chain(kx, ky, g, nu, n=4, solenoidal=False):
    """matrix of du/dt for the waves on the streak u = sin(z) x; solenoidal: without the direction along each wave vector, which has no motion"""
    k, _, _ = chain(kx, ky, g, n)
    w, N = k[2:2 * n + 3], 2 * n + 1
    M = np.zeros((3 * N, 3 * N), complex)
    for m in range(N):
        P = proj(w[m])
        M[3*m:3*m+3, 3*m:3*m+3] -= nu * (w[m] @ w[m]) * P
        for s, a in ((1, 1 / 2j), (-1, -1 / 2j)):                             # sin z = (e^iz - e^-iz)/2i
            j = m - s
            if 0 <= j < N:
                M[3*m:3*m+3, 3*j:3*j+3] -= 1j * a * P @ (w[m][0] * I3 + np.outer([1, 0, 0], [0, 0, s]))
    if solenoidal:
        E = np.zeros((3 * N, 2 * N))
        for m in range(N):
            E[3*m:3*m+3, 2*m:2*m+2] = across(w[m])
        M = E.T @ M @ E
    return M
