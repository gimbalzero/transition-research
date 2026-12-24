"""Exploration, screen-grade, paper only: does the eighth form keep averages non-negative?  Page with the test, pushed before the results: reports/turbmom_ops/ideas/v2_equation_8.md"""
import itertools
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.linalg import expm

K = np.array([k for k in itertools.product(range(-3, 4), repeat=3) if 0 < k[0] ** 2 + k[1] ** 2 + k[2] ** 2 <= 9], float)
N = len(K)
at = {tuple(k): i for i, k in enumerate(K)}
F = np.zeros((N, 3, 2))                                                  # two directions across each wave, the same for k and -k
for i, k in enumerate(K):
    s = k if tuple(k) > tuple(-k) else -k
    a = np.cross(s, [0.31, 0.52, 0.79]); a /= np.linalg.norm(a)
    F[i] = np.stack([a, np.cross(s, a) / np.linalg.norm(s)], 1)
TRI = np.array([(i, j, at[tuple(-K[i] - K[j])]) for i in range(N) for j in range(N) if tuple(-K[i] - K[j]) in at])      # k + p + q = 0, both orders


def coefficients():
    """d u_k* / dt = b_abc u_p u_q, half of the exact term because every pair comes twice"""
    k, p, q = (F[TRI[:, m]] for m in range(3))
    kp, kq = K[TRI[:, 1]], K[TRI[:, 2]]
    x = np.einsum("nib,ni->nb", p, kq)
    y = np.einsum("nic,ni->nc", q, kp)
    return -0.5j * (np.einsum("nb,nia,nic->nabc", x, k, q) + np.einsum("nc,nia,nib->nabc", y, k, p))


B = coefficients()
where = {tuple(t): n for n, t in enumerate(TRI)}
BP = np.array([B[where[(j, i, l)]].transpose(1, 0, 2) for i, j, l in TRI])                   # member p, indices in the order k, p, q
BQ = np.array([B[where[(l, i, j)]].transpose(1, 2, 0) for i, j, l in TRI])


FULL = (TRI, B, BP, BQ)
half = np.array([tuple(K[i]) > (0, 0, 0) and j <= l for i, j, l in TRI])        # R(-k) is the conjugate of R(k); the pair p, q counts twice
MIRROR = np.array([at[tuple(-k)] for k in K])
TRI, B, BP, BQ = (x[half] for x in FULL)
W = np.where(TRI[:, 1] == TRI[:, 2], 1.0, 2.0)


def linear(strain, spin):
    S = strain * np.array([[0, 0.5, 0], [0.5, 0, 0], [0, 0, 0]])
    O = np.array([0.3, -0.2, 0.93]) * spin
    X = np.array([[0, -O[2], O[1]], [O[2], 0, -O[0]], [-O[1], O[0], 0]])
    return np.einsum("nia,ij,njb->nab", F, -S - X, F)                     # pressure is taken care of by the projection


class Closure:
    def __init__(self, strain, spin):
        self.L = linear(strain, spin)
        h = np.linalg.norm(K, axis=1) ** (2 / 3)
        I, L = np.eye(2), self.L
        i, j, l = TRI.T
        M = np.einsum("nax,by,cz->nabcxyz", L[i], I, I) + np.einsum("ax,nby,cz->nabcxyz", I, L[j], I) + np.einsum("ax,by,ncz->nabcxyz", I, I, L[l])
        M = (h[i] + h[j] + h[l])[:, None, None] * np.eye(8) - M.reshape(-1, 8, 8)
        self.low, self.M = np.linalg.eigvals(M).real.min(), M
        self.Mi = np.linalg.inv(M)

    def source(self, R):
        i, j, l = TRI.T
        s = np.einsum("nade,nbd,nce->nabc", B.conj(), R[j], R[l]) + np.einsum("ndbe,nad,nce->nabc", BP.conj(), R[i], R[l]) + np.einsum("ndeb,nad,nce->nacb", BQ.conj().transpose(0, 1, 2, 3), R[i], R[j])
        return s.reshape(-1, 8)

    def exchange(self, R):
        return self.read(np.einsum("nxy,ny->nx", self.Mi, self.source(R)))

    def read(self, T):
        T = T.reshape(-1, 2, 2, 2)
        d = np.einsum("nabc,ndbc->nad", T, B)
        out, i = np.zeros((N, 2, 2), complex), TRI[:, 0]
        np.add.at(out, i, d * W[:, None, None])
        out = out + out.conj().transpose(0, 2, 1)
        return out + out[MIRROR].conj()

    def follow(self, R, dt, time=20.0):
        """exact linear motion for half a step, exchange (midpoint), linear motion again, energy set back"""
        E = np.array([expm(l * dt / 2) for l in self.L])
        move = lambda R: E @ R @ E.transpose(0, 2, 1)
        low = 0.0
        for _ in range(int(round(time / dt))):
            R = move(R)
            R = R + dt * self.exchange(R + dt / 2 * self.exchange(R))
            R = move(R)
            R = R / np.einsum("naa->", R).real
            if not np.isfinite(R).all() or abs(R).max() > 10:
                return R, -np.inf
            low = min(low, np.linalg.eigvalsh(R).min() * N)
        return R, low


    def kept(self, R, dt, time=40.0):
        """the three-swirl correlation as a state of its own; the drag that holds the energy acts on it too"""
        E = np.array([expm(l * dt / 2) for l in self.L])
        D = np.array([expm(-m * dt / 2) for m in self.M])
        T, low = np.zeros((len(TRI), 8), complex), 0.0
        for step in range(int(round(time / dt))):
            R = E @ R @ E.transpose(0, 2, 1)
            T = np.einsum("nxy,ny->nx", D, T)
            T1, R1 = T + dt / 2 * self.source(R), R + dt / 2 * self.read(T)
            T, R = T + dt * self.source(R1), R + dt * self.read(T1)
            T = np.einsum("nxy,ny->nx", D, T)
            R = E @ R @ E.transpose(0, 2, 1)
            g = np.einsum("naa->", R).real
            R, T = R / g, T / g ** 1.5
            if not np.isfinite(R).all() or abs(R).max() > 10:
                return R, -np.inf, np.inf
            low = min(low, np.linalg.eigvalsh(R).min() * N)
        X = self.exchange(R)
        return R, low, np.linalg.norm(self.read(T) - X) / np.linalg.norm(X)


def start(kind):
    R = np.zeros((N, 2, 2), complex)
    for i, k in enumerate(K):
        if kind == "round":
            R[i] = np.eye(2) * np.linalg.norm(k) ** (-11 / 3)
        else:                                                            # nearly all motion along x, as in streaks
            v = F[i].T @ np.array([1.0, 0, 0]); n = np.linalg.norm(v)
            v = v / n if n > 1e-9 else np.array([1.0, 0])
            R[i] = (np.outer(v, v) + 1e-3 * (np.eye(2) - np.outer(v, v))) * np.linalg.norm(k) ** (-11 / 3)
    return R / np.einsum("naa->", R).real


CASES = [(s, 0) for s in (0.3, 1, 3)] + [(0, w) for w in (1, 3, 10)] + [(1, 3), (3, 3), (3, 10)]


def run(job):
    kind, case, dt = job[:3]
    c = Closure(*case)
    if len(job) == 4 and c.low > 0:
        R, low, off = c.kept(start(kind), dt)
        return low, off, np.linalg.eigvalsh(R).min() * N
    if c.low <= 0:
        return None
    R0 = start(kind)
    X = c.exchange(R0)
    R, low = c.follow(R0, dt)
    return low, abs(np.einsum("naa->", X)) / abs(X).sum(), np.linalg.norm(R - R0) / np.linalg.norm(R0), R


if __name__ == "__main__":
    jobs = [(k, c, dt) for k in ("round", "one-component") for c in CASES for dt in (0.1, 0.05)]
    jobs += [("one-component", c, dt, "kept") for c in CASES for dt in (0.1, 0.05)]
    with ProcessPoolExecutor(4) as ex:
        out = dict(zip(jobs, ex.map(run, jobs)))
    worst, energy = {"round": 0.0, "one-component": 0.0}, 0.0
    print("%d waves, %d triads" % (N, len(FULL[0])))
    for kind in worst:
        for c in CASES:
            a, b = out[kind, c, 0.1], out[kind, c, 0.05]
            if a is None:
                print("%-14s stretch %4.1f turn %4.1f: joint correlation grows without end" % (kind, *c)); continue
            energy = max(energy, a[1], b[1]); worst[kind] = min(worst[kind], a[0], b[0])
            print("%-14s stretch %4.1f turn %4.1f: lowest eigenvalue %9.1e and %9.1e   state moved by %.2f   two steps differ by %.1f%%" % (kind, *c, a[0], b[0], b[2], 100 * np.linalg.norm(a[3] - b[3]) / np.linalg.norm(b[3])))
    print("(A) start round, lowest %.1e, asked above -1e-6:" % worst["round"], "holds" if worst["round"] > -1e-6 else "FAILS")
    print("(B) start nearly one-component, lowest %.1e: reported" % worst["one-component"])
    print("(C) energy of the exchange %.0e:" % energy, "holds" if energy < 1e-12 else "FAILS")
    print("the three-swirl correlation kept as a state, start nearly one-component:")
    worst = 0.0
    for c in CASES:
        a, b = out["one-component", c, 0.1, "kept"], out["one-component", c, 0.05, "kept"]
        if a is None:
            continue
        worst = min(worst, a[0], b[0])
        print("    stretch %4.1f turn %4.1f: lowest on the way %9.1e and %9.1e   at the end %9.1e   exchange at the end against the eighth form's: %.1f%% off" % (*c, a[0], b[0], b[2], 100 * b[1]))
    print("(D) lowest %.1e, asked above -1e-3:" % worst, "holds" if worst > -1e-3 else "FAILS")
