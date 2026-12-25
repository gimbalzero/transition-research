"""Exploration, screen-grade, paper only: does version 2's equation survive other shapes?  Page with the checks, pushed before the results:
reports/turbmom_ops/pieces/shapes/page.md"""
import itertools

import numpy as np
import sympy as sp

rng = np.random.default_rng(6)


def draws_against_labels(N=5, n=2):
    """N places on a ring, n numbers each. Exchange by contraction with R, and as a sum over triads of ring waves."""
    base = rng.normal(size=(n, N, n, N, n))                                      # T(i0 a; j b; k c), shift-invariant
    T = np.zeros((N, n) * 3)
    for i, j, k in itertools.product(range(N), repeat=3):
        T[i, :, j, :, k, :] = base[:, (j - i) % N, :, (k - i) % N, :]
    m = N * n
    T = T.reshape(m, m, m)
    T = T + T.transpose(0, 2, 1)
    T = T - (T + T.transpose(1, 2, 0) + T.transpose(2, 0, 1)) / 3
    ring = lambda c: np.block([[c[(j - i) % N] for j in range(N)] for i in range(N)])
    half = ring(rng.normal(size=(N, n, n)))
    R = half @ half.T
    A = ring(rng.normal(size=(N, n, n)))                                         # a memory operator, not symmetric
    T = np.einsum("li,lpq,pj,qk->ijk", A, T, A, A)
    gain = 2 * np.einsum("ijk,lmn,jm,kn->il", T, T, R, R)
    D = 2 * np.einsum("ijk,jm,kmn->in", T, R, T)
    total = gain + D @ R + R @ D.T
    F = np.kron(np.exp(2j * np.pi * np.outer(range(N), range(N)) / N) / np.sqrt(N), np.eye(n))   # columns: waves
    That = np.einsum("ai,abc,bj,ck->ijk", F.conj(), T, F, F).reshape((N, n) * 3)
    Rhat = (F.conj().T @ R @ F).reshape(N, n, N, n)
    out = np.zeros((N, n, N, n), complex)
    for K in range(N):
        g, d = np.zeros((n, n), complex), np.zeros((n, n), complex)
        for P in range(N):
            Q = (K - P) % N
            t = That[K, :, P, :, Q, :]
            g += 2 * np.einsum("ijk,lmn,jm,kn->il", t, t.conj(), Rhat[P, :, P], Rhat[Q, :, Q])
            back = That[Q, :, (-P) % N, :, K, :]
            d += 2 * np.einsum("ijk,jm,kmn->in", t, Rhat[P, :, P], back)
        out[K, :, K] = g + d @ Rhat[K, :, K] + Rhat[K, :, K] @ d.conj().T
    labels = F @ out.reshape(m, m) @ F.conj().T
    size = np.abs(gain).max()
    return np.abs(labels - total).max() / size, abs(np.trace(total)) / np.trace(gain)


def bend():
    x, y, z, r, th = sp.symbols("x y z r theta", positive=True)
    e = [sp.Matrix([sp.cos(th), sp.sin(th), 0]), sp.Matrix([-sp.sin(th), sp.cos(th), 0]), sp.Matrix([0, 0, 1])]

    def grad(vec):                                                               # G[i, j] = d_i v_j, Cartesian indices
        rows = [vec.diff(r), vec.diff(th) / r, vec.diff(z)]
        return sum((e[i] * rows[i].T for i in range(3)), sp.zeros(3, 3))

    U = sp.Function("U")(r)
    u = [sp.Function(s)(r, th, z) for s in ("ur", "ut", "uz")]
    vec = lambda c: sum((c[i] * e[i] for i in range(3)), sp.zeros(3, 1))
    Uv, uv = U * e[1], vec(u)
    adv = grad(uv).T * Uv + grad(Uv).T * uv
    want = [U / r * u[0].diff(th) - 2 * U * u[1] / r, U / r * u[1].diff(th) + (U.diff(r) + U / r) * u[0], U / r * u[2].diff(th)]
    four = all(sp.simplify(adv.dot(e[i]) - want[i]) == 0 for i in range(3))
    f = sp.Function("f")(r, z)
    v = [sp.Function(s)(r, z) for s in ("vr", "vt", "vz")]
    tr = (grad(f * e[1]) * grad(vec(v))).trace()
    streak = sp.simplify(tr + sp.diff(f * v[1], r) / r) == 0
    a, b = [sp.Function(s)(r, th, z) for s in ("at", "az")], [sp.Function(s)(r, th, z) for s in ("bt", "bz")]
    slide = grad(vec([0, *b])).T * vec([0, *a])                                  # both without radial part near r = R
    wall = sp.simplify(slide.dot(e[0]) + a[0] * b[0] / r) == 0
    g = sp.Function("g")(r, th)
    w = [sp.Function(s)(r, th) for s in ("wr", "wt", "wx")]
    pipe = sp.simplify((grad(g * e[2]) * grad(vec(w))).trace()) == 0             # streaks along a pipe
    return four, streak, wall, pipe


class Layer:
    """Whole space, waves in x and z, three Chebyshev elements in y; vorticity only for |y| < 1."""

    def __init__(self, n, far=14.0):
        c = np.cos(np.pi * np.arange(n + 1) / n)[::-1]
        w = np.r_[2, np.ones(n - 1), 2] * (-1.0) ** np.arange(n + 1)
        dx = c[:, None] - c[None] + np.eye(n + 1)
        d = np.outer(w, 1 / w) / dx
        d -= np.diag(d.sum(1))
        self.n, m = n + 1, 3 * (n + 1)
        self.y, self.D = np.zeros(m), np.zeros((m, m))
        for e, (lo, hi) in enumerate(((-far, -1), (-1, 1), (1, far))):
            s = slice(e * (n + 1), (e + 1) * (n + 1))
            self.y[s], self.D[s, s] = lo + (c + 1) * (hi - lo) / 2, d * 2 / (hi - lo)
        self.out = slice(2 * (n + 1), m)
        self.inside = slice(n + 1, 2 * (n + 1))

    def poisson(self, q, f):
        """(d2 - q2) phi = f, decaying on both sides"""
        n, D = self.n, self.D
        M, b = D @ D - q * q * np.eye(3 * n), np.array(f, complex)
        for j in (n, 2 * n):                                                     # continuity of value and slope
            M[j - 1] = 0; M[j - 1, j - 1], M[j - 1, j] = 1, -1; b[j - 1] = 0
            M[j] = D[j - 1] - D[j]; b[j] = 0
        M[0] = D[0]; M[0, 0] -= q; b[0] = 0
        M[-1] = D[-1]; M[-1, -1] += q; b[-1] = 0
        return np.linalg.solve(M, b)

    def swirl(self, k):
        """a random solenoidal motion with wave k = (kx, kz)"""
        y, k2 = self.y, k @ k
        bump = lambda: np.where(abs(y) <= 1, (1 - np.minimum(y * y, 1)) ** 3 * np.polyval(rng.normal(size=3) + 1j * rng.normal(size=3), y), 0)
        v, eta = self.poisson(np.sqrt(k2), bump()), bump()
        dv = self.D @ v
        return np.array([1j * (k[0] * dv - k[1] * eta) / k2, v, 1j * (k[1] * dv + k[0] * eta) / k2])

    def grad(self, k, a):                                                        # G[i, j] = d_i a_j
        return np.array([1j * k[0] * a, a @ self.D.T, 1j * k[1] * a])

    def curl(self, k, a):
        G = self.grad(k, a)
        return np.array([G[1, 2] - G[2, 1], G[2, 0] - G[0, 2], G[0, 1] - G[1, 0]])

    def grad0(self, k, s):
        return np.array([1j * k[0] * s, self.D @ s, 1j * k[1] * s])

    def loss(self, stir, k, v):
        """P E[C^H C] P v over the stirrers (p, a_p); returns it and the most that B(a, v) makes of vorticity outside, relative"""
        X, worst, Gv = 0, 0, self.grad(k, v)
        for p, a in stir:
            Ga, q = self.grad(p, a), k + p
            phi = self.poisson(np.sqrt(q @ q), 2 * np.einsum("ijy,jiy->y", Ga, Gv))
            X = X + 2 * np.einsum("ijy,jy->iy", Ga.conj(), self.grad0(q, phi))
            pair = np.einsum("iy,ijy->jy", a, Gv) + np.einsum("iy,ijy->jy", v, Ga)
            worst = max(worst, np.abs(self.curl(q, pair)[:, self.out]).max() / (np.sqrt(q @ q) * np.abs(pair[:, self.out]).max()))
        div = np.einsum("iiy->y", self.grad(k, X))
        return X - self.grad0(k, self.poisson(np.sqrt(k @ k), div)), worst

    def stirrers(self, mirror=False):
        out = []
        for size in (0.6, 1.2, 2.4):
            for t in np.arange(4) * np.pi / 4 + 0.3:
                p = size * np.array([np.cos(t), np.sin(t)])
                a = self.swirl(p)
                for sx, sz in (((1, 1), (-1, 1), (1, -1), (-1, -1)) if mirror else ((1, 1),)):
                    b, s = a * np.array([sx, 1, sz])[:, None], np.array([sx, sz])
                    out += [(p * s, b), (-p * s, b.conj())]
        return out


def edge(n):
    global rng
    rng = np.random.default_rng(6)
    L = Layer(n)
    stir = L.stirrers()
    rows = []
    for k in (np.array([0.0, 1.0]), np.array([1.0, 0.0]), np.array([0.7, 1.1])):
        v = L.swirl(k)
        hv, ctrl = L.loss(stir, k, v)
        kk, spin = np.sqrt(k @ k), np.abs(L.curl(k, hv))
        near = L.out.start + np.argmin(abs(L.y[L.out] - 2))
        rows.append((spin[:, L.out].max() / (kk * np.abs(hv[:, L.out]).max()), spin[:, near].max() / (kk * np.abs(hv[:, near]).max()),
                     np.abs(L.curl(k, v)[:, L.out]).max() / (kk * np.abs(v[:, L.out]).max()), ctrl))
    return rows


def uniform(n, mirror):
    global rng
    rng = np.random.default_rng(7)
    L = Layer(n)
    stir = L.stirrers(mirror)
    size, work = [], []
    for s in (0.04, 0.02, 0.01):
        k = np.array([0.0, s])
        v = np.zeros((3, L.y.size), complex); v[0] = 1
        hv, _ = L.loss(stir, k, v)
        size.append(np.abs(hv[:, L.inside]).max())
        total = 0
        for p, a in stir:                                                        # <v, h v> = the energy of C v, a sum of squares
            q = k + p
            g = 2 * np.einsum("ijy,jiy->y", L.grad(p, a), L.grad(k, v))
            phi = L.poisson(np.sqrt(q @ q), g)
            w = np.gradient(L.y); w = np.where(np.isfinite(w), w, 0)
            total += np.sum(w * np.sum(abs(L.grad0(q, phi)) ** 2, 0))
        work.append(total)
    return [np.log2(size[i] / size[i + 1]) for i in (0, 1)], [np.log2(work[i] / work[i + 1]) for i in (0, 1)]


def exponents():
    d, p = sp.symbols("delta p")
    share = lambda power: sp.simplify(2 * p - power)                             # share^2 = J^2 / (u_s^2 delta^power), u_s = delta^-p
    grow = {0: 1, 1: sp.Rational(1, 2), 2: sp.Rational(1, 3)}                    # delta = x^grow, from d delta/dx = u_s
    return [(name, share(pw).subs(p, q), share(pw).subs(p, q) * grow[q]) for name, pw, q in
            (("mixing layer in time, random", 4, 0), ("mixing layer in time, rolls", 3, 0), ("plane wake, random", 4, 1), ("plane wake, rolls", 3, 1), ("round wake, random", 5, 2))]


def other_fadings():
    """what two fadings built on vorticity do to streaks, uniform motion and plane turning: zero or not"""
    x, y, z, W, c = sp.symbols("x y z W c")
    X = (x, y, z)
    grad = lambda v: sp.Matrix(3, 3, lambda i, j: sp.diff(v[j], X[i]))
    curl = lambda v: sp.Matrix([v[2].diff(y) - v[1].diff(z), v[0].diff(z) - v[2].diff(x), v[1].diff(x) - v[0].diff(y)])
    cross = lambda a, v: curl(curl(a).cross(v))                                  # curl removes the gradient part: zero means no fading
    stretch = lambda a, v: grad(v).T * curl(a) + grad(a).T * curl(v)
    f, g, s = [sp.Function(n) for n in "fgs"]
    streak = lambda h: sp.Matrix([h(y, z), 0, 0])
    plane = sp.Matrix([s(x, y).diff(y), -s(x, y).diff(x), 0])
    cases = {"streak on streak": (streak(f), streak(g)), "eddy on uniform motion": (plane, sp.Matrix([c, 0, 0])),
             "uniform motion on eddy": (sp.Matrix([c, 0, 0]), plane), "turning on plane eddy": (sp.Matrix([-W * y, W * x, 0]), plane)}
    return [(n, *(sp.simplify(F(a, v)) == sp.zeros(3, 1) for F in (cross, stretch))) for n, (a, v) in cases.items()]


if __name__ == "__main__":
    a, b = draws_against_labels()
    print(f"1. draws against labels: largest difference {'below' if a < 1e-12 else 'ABOVE'} 1e-12; energy {'below' if b < 1e-12 else 'ABOVE'} 1e-12")
    print("2. bend: four 1/r terms {}, streak formula {}, wall formula {}; pipe: streaks give exactly zero {}".format(*bend()))
    print("3. vorticity outside over |k| x size of the motion there (largest anywhere outside; at y = 2)")
    for n in (24, 36):
        for name, (big, near, start, ctrl) in zip(("spanwise wave", "streamwise wave", "oblique wave"), edge(n)):
            print(f"   {n} points, {name:16s}: loss h v {big:.3f}; {near:.3f}.  below 1e-6: the swirl itself {start < 1e-6}, pair motion B(a,v) {ctrl < 1e-6}")
    for mirror in (False, True):
        s, w = uniform(30, mirror)
        print(f"4. uniform motion, {'mirror-symmetric' if mirror else 'lopsided'} stirrers: slope of |h v| {s[0]:.2f} {s[1]:.2f}; of <v, h v> {w[0]:.2f} {w[1]:.2f}")
    print("5. effect of the start on S, power of delta and of x")
    for name, u, v in exponents():
        print(f"   {name:30s} {u}  {v}")
    print("6. no fading? (page, part 12)          vorticity x swirl   change of vorticity by stretching")
    for name, c, t in other_fadings():
        print(f"   {name:34s} {str(c):18s}  {t}")
