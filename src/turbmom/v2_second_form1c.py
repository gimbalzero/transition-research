"""Second program for form 1c between plane walls, written from the equations alone (reports/turbmom_ops/push/second-program/method.md).

Units: half gap 1, friction velocity 1, nu = 1/Re_tau.  Wall-normal functions: polynomials (1-y^2) P_n and (1-y^2)^2 P_n, orthonormal in energy
(integral over -1..1 of u^H u), split into the two mirror blocks.  Nothing here is taken from the first program."""
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from numpy.polynomial import legendre as Leg

from turbmom.v2_second_cap import many

SYM = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]                       # pairs of a symmetric tensor
MULT = np.array([1, 1, 1, 2, 2, 2.0])
ZS = np.array([1, 1, -1])                                                  # sign of a component when z is mirrored


def poly(coefs, y, d=0):
    return Leg.legval(y, Leg.legder(coefs, d) if d else coefs)


def wall_poly(n, power):
    """(1-y^2)^power P_n as Legendre coefficients, scaled to unit size"""
    c = np.zeros(n + 1)
    c[n] = 1
    for _ in range(power):
        c = Leg.legmul(c, [2 / 3, 0, -2 / 3])
    return c


def orthonormal(M):
    """columns T with T^T M T = 1 (M real, symmetric, positive)"""
    s = 1 / np.sqrt(np.diag(M))
    return s[:, None] * np.linalg.inv(np.linalg.cholesky(M * s * s[:, None])).T


def herm(A):
    return 0.5 * (A + np.conj(np.swapaxes(A, -1, -2)))


def H(A):
    return np.conj(np.swapaxes(A, -1, -2))


def expm(A):
    """matrix exponential of a stack: scaling and squaring of a Taylor series of degree 12"""
    n = np.abs(A).sum(-1).max() if A.size else 0
    s = max(0, int(np.ceil(np.log2(max(n, 1e-300) / 0.25))))
    A = A / 2.0**s
    E = np.broadcast_to(np.eye(A.shape[-1], dtype=A.dtype), A.shape).copy()
    T = E.copy()
    for j in range(1, 13):
        T = T @ A / j
        E = E + T
    for _ in range(s):
        E = E @ E
    return E


class Channel:
    """net, basis, linear operator, exchange, fading.  Averages: R[s] of shape (waves, n, n) for the mirror blocks s = 0 (u even), 1 (u odd)"""

    def __init__(self, Re_tau, Lx, Lz, Kx, Kz, nv, ne, nU=None, span="poly", over=0, npress=None, threads=1):
        self.nu, self.Kx, self.Kz = 1 / Re_tau, Kx, Kz
        self.pool = ThreadPoolExecutor(threads) if threads > 1 else None
        self.threads = threads
        self.k = np.array([(2 * np.pi * i / Lx, 2 * np.pi * j / Lz) for i in range(Kx + 1) for j in range(Kz + 1)][1:])
        self.ij = np.array([(i, j) for i in range(Kx + 1) for j in range(Kz + 1)][1:])
        self.w = np.where(self.ij[:, 0] > 0, 2.0, 1.0) * np.where(self.ij[:, 1] > 0, 2.0, 1.0)     # how many waves a node stands for
        nw = len(self.k)
        big = over if span == "stokes" else 0                                   # extra polynomials when viscous eigenmodes are cut out of them
        pv, pe = nv + big, ne + big
        degree = max(2 * pv + 4, 2 * pe + 2, 2 * (nU or ne) + 2)
        ng = (3 * degree) // 2 + 2
        ng += ng % 2
        y, wy = Leg.leggauss(ng)
        self.y, self.wy, self.half = y, wy, slice(ng // 2, ng)
        self.nv, self.ne, self.n = nv, ne, nv + ne
        # fields e[s][wave, component, height, function] and their gradients' symmetric part D[s][wave, pair, height, function]
        self.e, self.D, self.stokes = [], [], []
        de_all = []
        for s in (0, 1):
            vc = [wall_poly(2 * n + (1 - s), 2) for n in range(pv)]              # block 0: v odd, u and w even
            ec = [wall_poly(2 * n + s, 1) for n in range(pe)]
            V = [np.array([poly(c, y, d) for c in vc]).T for d in range(3)]
            Z = [np.array([poly(c, y, d) for c in ec]).T for d in range(2)]
            e = np.zeros((nw, 3, ng, self.n), complex)
            de = np.zeros_like(e)
            st = np.zeros((nw, self.n, self.n))
            for m, (kx, kz) in enumerate(self.k):
                k2 = kx * kx + kz * kz
                q = lambda a, b: (a * wy[:, None]).T @ b
                T = orthonormal(q(V[0], V[0]) + q(V[1], V[1]) / k2)
                v, v1, v2 = V[0] @ T, V[1] @ T, V[2] @ T
                S = orthonormal(q(Z[0], Z[0]))
                f, f1 = Z[0] @ S, Z[1] @ S
                if span == "stokes":
                    A = k2 * np.eye(pv) + q(v1, v1) + q(v2, v2) / k2
                    v, v1, v2 = (x @ np.linalg.eigh(A)[1][:, :nv] for x in (v, v1, v2))
                    B = k2 * np.eye(pe) + q(f1, f1)
                    f, f1 = (x @ np.linalg.eigh(B)[1][:, :ne] for x in (f, f1))
                k0 = np.sqrt(k2)
                e[m, 0, :, :nv], e[m, 1, :, :nv], e[m, 2, :, :nv] = 1j * kx * v1 / k2, v, 1j * kz * v1 / k2
                de[m, 0, :, :nv], de[m, 1, :, :nv], de[m, 2, :, :nv] = 1j * kx * v2 / k2, v1, 1j * kz * v2 / k2
                e[m, 0, :, nv:], e[m, 2, :, nv:] = kz * f / k0, -kx * f / k0
                de[m, 0, :, nv:], de[m, 2, :, nv:] = kz * f1 / k0, -kx * f1 / k0
                g = np.einsum("iya,y,iyb->ab", de[m].conj(), wy, de[m])
                st[m] = (k2 * np.eye(self.n) + g.real)
            grad = np.zeros((nw, 3, 3, ng, self.n), complex)                     # d_j e_i as [j, i]
            grad[:, 0], grad[:, 1], grad[:, 2] = 1j * self.k[:, 0, None, None, None] * e, de, 1j * self.k[:, 1, None, None, None] * e
            self.e.append(e)
            de_all.append(de)
            self.D.append(np.stack([0.5 * (grad[:, i, j] + grad[:, j, i]) for i, j in SYM], 1))
            self.stokes.append(self.nu * st)
        # mean flow: even functions (1-y^2) P_2n, orthonormal
        nU = nU or ne
        Uc = [wall_poly(2 * n, 1) for n in range(nU)]
        P = [np.array([poly(c, y, d) for c in Uc]).T for d in range(2)]
        T = orthonormal((P[0] * wy[:, None]).T @ P[0])
        self.phi, self.dphi = P[0] @ T, P[1] @ T
        self.visc_U = self.nu * (self.dphi * wy[:, None]).T @ self.dphi
        self.push_U = self.phi.T @ wy
        # exact linear operator as a linear map of U's coefficients: L = sum_n U_n Lin[n] - Stokes
        self.Lin = []
        for s in (0, 1):
            e = self.e[s]
            a = -np.einsum("m,miya,yn,miyb->mnab", 1j * self.k[:, 0], e.conj(), wy[:, None] * self.phi, e, optimize=True)
            a -= np.einsum("mya,yn,myb->mnab", e[:, 0].conj(), wy[:, None] * self.dphi, e[:, 1], optimize=True)
            self.Lin.append(a)
        self._nets(Lx, Lz, npress or (pv + 6))

    # ---- transforms between waves and separations -------------------------------------------------------------------------------------
    def _waves(self, reach):
        """matrices for a net of separations that is exact for products of total reach `reach` (in units of the largest wave index)"""
        out = {}
        nx, nz = reach * self.Kx + 1, reach * self.Kz + 1
        nx, nz = nx + (nx % 2), nz + (nz % 2)
        X = 2 * np.pi * np.arange(nx) / nx
        Z = 2 * np.pi * np.arange(nz // 2 + 1) / nz
        wz = np.where((np.arange(nz // 2 + 1) == 0) | (np.arange(nz // 2 + 1) == nz // 2), 1.0, 2.0)
        i, j = self.ij[:, 0], self.ij[:, 1]
        ex = np.exp(1j * np.outer(X, i))
        cz, sz = np.cos(np.outer(Z, j)), np.sin(np.outer(Z, j))
        for sign, tz in ((1, cz), (-1, 1j * sz)):
            to = (ex[:, None] * tz[None] * self.w).reshape(-1, len(i))
            back = (ex.conj()[:, None] * np.conj(tz)[None] * wz[None, :, None]).reshape(-1, len(i)).T / (nx * nz)
            out[sign] = (np.concatenate([to.real, -to.imag], 1), np.concatenate([back.real, back.imag], 0))
        return out, (nx, nz, X, Z)

    def _to(self, net, A, sign):
        """waves -> separations: A (waves, ...) complex -> real (points, ...)"""
        B = A.reshape(len(A), -1)
        return (net[sign][0] @ np.concatenate([B.real, B.imag], 0)).reshape((-1,) + A.shape[1:])

    def _back(self, net, A, sign):
        B = net[sign][1] @ A.reshape(len(A), -1)
        n = len(B) // 2
        return (B[:n] + 1j * B[n:]).reshape((n,) + A.shape[1:])

    def _nets(self, Lx, Lz, npress):
        self.npress = 2 * npress
        self.net3, _ = self._waves(3)
        self.net4, (nx, nz, X, Z) = self._waves(4)
        y, wy = self.y, self.wy
        ng, h = len(y), self.half
        # weighted test fields; first height on the upper half only (mirror symmetry doubles it), second on all heights
        self.up = [(2 * wy[h])[None, None, :, None] * self.D[s][:, :, h].conj() * MULT[None, :, None, None] for s in (0, 1)]
        self.eup = [(2 * wy[h])[None, None, :, None] * self.e[s][:, :, h].conj() for s in (0, 1)]
        # pressure kernel K^{ij,i'j'}(X; y, y') = sum_q Pi^ij(y) Pi^i'j'(y')^* e^{iqX}, |q| up to twice the net; potentials orthonormal in gradient energy
        qs = [(a, b) for a in range(2 * self.Kx + 1) for b in range(2 * self.Kz + 1)]
        P = [np.array([poly(np.eye(npress * 2)[n], y, d) for n in range(npress * 2)]).T for d in range(3)]
        npts = nx * (nz // 2 + 1)
        self.K = np.zeros((6, 6, npts, ng // 2, ng))
        for a, b in qs:
            qx, qz = 2 * np.pi * a / Lx, 2 * np.pi * b / Lz
            q2 = qx * qx + qz * qz
            lo = 1 if q2 == 0 else 0
            p0, p1, p2 = (x[:, lo:] for x in P)
            T = orthonormal(q2 * (p0 * wy[:, None]).T @ p0 + (p1 * wy[:, None]).T @ p1)
            p0, p1, p2 = p0 @ T, p1 @ T, p2 @ T
            Pi = np.array([-qx * qx * p0, p2, -qz * qz * p0, 1j * qx * p1, -qx * qz * p0, 1j * qz * p1])
            ker = np.einsum("iyn,jzn->ijyz", Pi[:, h], Pi.conj(), optimize=True)
            mult = (2 if a else 1) * (2 if b else 1)
            ex = np.exp(1j * a * X)
            for i in range(6):
                for j in range(6):
                    sg = np.prod(ZS[list(SYM[i] + SYM[j])])
                    ph = (ex[:, None] * (np.cos(b * Z) if sg > 0 else 1j * np.sin(b * Z))[None]).reshape(-1) * mult
                    if np.any(ph):
                        self.K[i, j] += np.multiply.outer(ph, ker[i, j]).real

    # ---- fields -----------------------------------------------------------------------------------------------------------------------
    def _kernel(self, C, left, right):
        """sum over blocks of left_a(y) C_ab right_b(y')^H on upper half x all heights: [waves, comp, comp', y, y']"""
        out = 0
        for s in (0, 1):
            a, b = left[s][:, :, self.half], right[s]
            m, p, ny, n = a.shape
            r, nz = b.shape[1:3]
            A = a.reshape(m, p * ny, n) @ C[s]
            out = out + (A @ H(b.reshape(m, r * nz, n))).reshape(m, p, ny, r, nz).transpose(0, 1, 3, 2, 4)
        return out

    def _collect(self, A, left, right):
        """integrals against test fields: A [waves, comp, comp', y, y'], left already weighted and conjugated, right with weights here"""
        out = []
        for s in (0, 1):
            a, b = left[s], right[s] * self.wy[:, None]
            m, p, ny, n = a.shape
            r, nz = b.shape[1:3]
            B = A.transpose(0, 1, 3, 2, 4).reshape(m, p * ny, r * nz) @ b.reshape(m, r * nz, n)
            out.append(a.reshape(m, p * ny, n).transpose(0, 2, 1) @ B)
        return out

    def exchange(self, C, G):
        """F and S of one age (bench.md, E1): pushes given and taken"""
        net = self.net3
        c = self._kernel(C, self.e, self.e)
        g = self._kernel(G, self.e, self.D)
        cx = {(i, m): self._to(net, c[:, i, m], ZS[i] * ZS[m]) for i in range(3) for m in range(3)}
        gx = {(i, b): self._to(net, g[:, i, b], ZS[i] * ZS[SYM[b][0]] * ZS[SYM[b][1]]) for i in range(3) for b in range(6)}
        pair = {(m, n): b for b, (m, n) in enumerate(SYM)}
        pair.update({(n, m): b for (m, n), b in list(pair.items())})
        F = np.empty((len(self.k), 6, 6) + c.shape[3:], complex)
        S = np.empty((len(self.k), 6, 3) + c.shape[3:], complex)
        for a, (i, j) in enumerate(SYM):
            for b, (m, n) in enumerate(SYM):
                x = cx[i, m] * cx[j, n]
                if m != n and i != j:
                    x = 0.5 * (x + cx[i, n] * cx[j, m])
                F[:, a, b] = self._back(net, x, ZS[i] * ZS[j] * ZS[m] * ZS[n]) * MULT[b]
            for m in range(3):
                x = sum(cx[j, n] * gx[i, pair[m, n]] for n in range(3))
                if i != j:
                    x = 0.5 * (x + sum(cx[i, n] * gx[j, pair[m, n]] for n in range(3)))
                S[:, a, m] = self._back(net, x, ZS[i] * ZS[j] * ZS[m])
        return [2 * f for f in self._collect(F, self.up, self.D)], [4 * f for f in self._collect(S, self.up, self.e)]

    def fading_of(self, Rt):
        """h of the time integral Rt of the stirrers' survivors (bench.md, E3): h_ab = 2 sum_p int int e_a^i* [K_{k-p} R_p] e_b^i'"""
        r = self._kernel(Rt, self.e, self.e)
        rx = {(j, n): self._to(self.net4, r[:, j, n], ZS[j] * ZS[n]) for j in range(3) for n in range(3)}
        pair = {(m, n): b for b, (m, n) in enumerate(SYM)}
        pair.update({(n, m): b for (m, n), b in list(pair.items())})
        out = np.empty((len(self.k), 3, 3) + r.shape[3:], complex)

        def one(ii):
            i, m = ii
            x = sum(self.K[pair[i, j], pair[m, n]] * rx[j, n] for j in range(3) for n in range(3))
            out[:, i, m] = self._back(self.net4, x, ZS[i] * ZS[m])
        jobs = [(i, m) for i in range(3) for m in range(3)]
        list(self.pool.map(one, jobs)) if self.pool else [one(j) for j in jobs]
        return [herm(2 * f) for f in self._collect(out, self.eup, self.e)]

    # ---- plain averages -----------------------------------------------------------------------------------------------------------------
    def linear(self, U):
        return [np.einsum("n,mnab->mab", U, self.Lin[s], optimize=True) - self.stokes[s] for s in (0, 1)]

    def energy(self, R):
        """half the sum over all waves of the integral over -1..1 of <u^H u> (definition Q5)"""
        return 0.5 * sum(float(np.einsum("m,maa->", self.w, R[s]).real) for s in (0, 1))

    def uv(self, R):
        """<uv> over the heights self.y, summed over all waves"""
        return sum(np.einsum("m,mya,mab,myb->y", self.w, self.e[s][:, 0], R[s], self.e[s][:, 1].conj(), optimize=True).real for s in (0, 1))

    def stirred(self, U, loss, e5=5):
        """R of (L - loss) R + R (L - loss)^H + Q = 0, Q = exp(-e/e5) in the viscous eigenmotions of each wave and block"""
        import scipy.linalg as sl
        out, Qs = [], []
        for s, L in enumerate(self.linear(U)):
            Rs, Q = np.empty_like(L), np.empty_like(L)
            for m in range(len(L)):
                ev, V = np.linalg.eigh(self.stokes[s][m])
                Q[m] = (V * np.exp(-ev / ev[e5 - 1])) @ V.T
                A = L[m] - loss * np.eye(self.n)
                Rs[m] = herm(sl.solve_continuous_lyapunov(A, -Q[m]))
            out.append(Rs)
            Qs.append(Q)
        return out, Qs


class March:
    """real time with the memory carried: G(t, t'), R(t') for every birth on the net of steps"""

    def __init__(self, ch, U, R, dt, window, border=1e-8, force=None, exchange=True, use_cap=True, birth_cut=False):
        self.birth_cut = birth_cut                                            # a birth enters as the projector on motions above the border (Q9), not as 1
        self.ch, self.dt, self.border, self.on, self.use_cap = ch, dt, border, exchange, use_cap
        self.U, self.R, self.force = U.copy(), [r.copy() for r in R], force or [0 * r for r in R]
        self.nages = int(round(window / dt)) + 1
        one = [np.broadcast_to(np.eye(ch.n, dtype=complex), r.shape).copy() for r in R]
        self.G, self.B = [one], [[r.copy() for r in R]]                       # youngest first: G[0] = 1, B[0] = R(t)
        self.t, self.hlast, self.Ulast = 0.0, None, None
        self.one, self.warn, self.worst, self.cuts = one, 0, 0.0, 0
        if birth_cut:
            self.G = [self.born(self.R)]
        self.X = self.exchange(self.R, self.G, self.B)[0]

    def exchange(self, R, G, B):
        ch = self.ch
        if not self.on:
            return [0 * r for r in R], 0.0
        n = len(G)
        w = np.full(n, self.dt)
        w[0] = w[-1] = self.dt / 2
        if n == 1:
            return [0 * r for r in R], 0.0

        def one(j):
            C = [G[j][s] @ B[j][s] for s in (0, 1)]
            F, S = ch.exchange(C, G[j])
            return [w[j] * (F[s] @ H(G[j][s]) + S[s] @ H(C[s])) for s in (0, 1)]
        parts = list(ch.pool.map(one, range(n))) if ch.pool else [one(j) for j in range(n)]
        Y = [sum(p[s] for p in parts) for s in (0, 1)]
        miss = max(abs(sum(np.einsum("m,maa->", ch.w, p[s]).real for s in (0, 1))) for p in parts)
        return [y + H(y) for y in Y], miss

    def fading(self, R, n):
        """h at the ages 0, dt, .., n dt from the present R; the stirrers' own memory A by the exponential midpoint rule"""
        ch, dt = self.ch, self.dt
        A = [a.copy() for a in self.one]
        old, Rt = [r.copy() for r in R], [0 * r for r in R]
        hs = [[0 * r for r in R]]
        slope = ch.fading_of(R)
        for j in range(n):
            mid = [0.5 * dt * slope[s] for s in (0, 1)] if j == 0 else [1.5 * hs[j][s] - 0.5 * hs[j - 1][s] for s in (0, 1)]
            A = [expm(-0.5 * dt * (mid[s] + ch.stokes[s])) @ A[s] for s in (0, 1)]
            new = [A[s] @ R[s] @ H(A[s]) for s in (0, 1)]
            Rt = [Rt[s] + 0.5 * dt * (old[s] + new[s]) for s in (0, 1)]
            old = new
            hs.append(ch.fading_of(Rt))
        return hs

    def born(self, R):
        if not self.birth_cut:
            return self.one
        out = []
        for r in R:
            w, V = np.linalg.eigh(herm(r))
            out.append((V * (w > self.border * w[:, -1:])[:, None]) @ H(V))
        return out

    def capped(self, G, B, R):
        """form 1c's least change at every age and wave, against R"""
        n, nw = self.ch.n, len(self.ch.k)
        new = [self.born(R)] + [[None, None] for _ in G[1:]]
        for s in (0, 1):
            if len(G) == 1:
                break
            r, V = np.linalg.eigh(herm(R[s]))
            first = (r <= self.border * r[:, -1:]).sum(1)
            W = np.stack([H(V) @ g[s] for g in G[1:]])                        # ages, waves, n, n
            W = W * (np.arange(n) >= first[:, None])[None, :, :, None]
            S = herm(W @ np.stack([b[s] for b in B[1:]]) @ H(W))
            M, over, cuts, ok = many(S.reshape(-1, n, n), np.tile(r, (len(W), 1)), np.tile(first, len(W)), self.ch.threads)
            self.worst, self.warn = max(self.worst, over.max()), self.warn + int((~ok).sum())
            self.cuts = max(self.cuts, int(cuts.max()))
            P = V @ (M.reshape(W.shape) @ W)
            for j in range(len(P)):
                new[j + 1][s] = P[j]
        return new

    def step(self):
        ch, dt = self.ch, self.dt
        n = min(len(self.G), self.nages - 1)                                  # births that are still within the window after this step
        Un = self.U
        Xn = self.X
        drive = lambda R: ch.push_U + (ch.dphi * ch.wy[:, None]).T @ ch.uv(R)
        EU = expm(-dt * ch.visc_U)
        dn = drive(self.R)
        Umid = 1.5 * Un - 0.5 * self.Ulast if self.Ulast is not None else Un + 0.5 * dt * (dn - ch.visc_U @ Un)
        L = ch.linear(Umid)
        E = [expm(dt * l) for l in L]
        if self.on:
            hn = self.fading(self.R, n)
            if self.hlast is None:                                            # first step: h at its end from a first try
                R1 = [herm(E[s] @ (self.R[s] + dt * Xn[s] + dt * self.force[s]) @ H(E[s])) for s in (0, 1)]
                he = self.fading(R1, n)
                hm = [[0.5 * (hn[j][s] + he[j][s]) for s in (0, 1)] for j in range(n + 1)]
            else:
                old = self.hlast + [None] * (n + 1 - len(self.hlast))
                hm = [[1.5 * hn[j][s] - 0.5 * old[j][s] if old[j] is not None else hn[j][s] for s in (0, 1)] for j in range(n + 1)]
            G = [self.one] + [[expm(dt * (L[s] - 0.5 * (hm[j][s] + hm[j + 1][s]))) @ self.G[j][s] for s in (0, 1)] for j in range(n)]
            self.hlast = hn
        else:
            G = [self.one]
        half = [E[s] @ (self.R[s] + 0.5 * dt * (Xn[s] + self.force[s])) @ H(E[s]) + 0.5 * dt * self.force[s] for s in (0, 1)]
        full = [half[s] + 0.5 * dt * (E[s] @ Xn[s] @ H(E[s])) for s in (0, 1)]

        def close(R):
            R = [herm(r) for r in R]
            B = [R] + self.B[:len(G) - 1]
            g = self.capped(G, B, R) if self.use_cap else G
            X, miss = self.exchange(R, g, B)
            return R, g, B, X, miss
        R = full
        R, g, B, X, miss = close(R)
        R = [half[s] + 0.5 * dt * X[s] for s in (0, 1)]
        R, g, B, X, miss = close(R)
        U = EU @ (Un + 0.5 * dt * dn) + 0.5 * dt * drive(R)
        self.Ulast, self.U, self.R, self.G, self.B, self.X, self.miss = Un, U, R, g, B, X, miss
        self.t += dt

    def rates(self):
        """rate of change of all kinetic energy as the equation asks: driving and stirring less viscous loss"""
        ch = self.ch
        loss = self.U @ ch.visc_U @ self.U + sum(float(np.einsum("m,mab,mba->", ch.w, ch.stokes[s], self.R[s]).real) for s in (0, 1))
        return self.U @ ch.push_U + ch.energy(self.force) - loss, self.U @ ch.push_U + ch.energy(self.force)

    def lowest(self):
        ev = [np.linalg.eigvalsh(herm(r)) for r in self.R]
        return min(e[:, 0].min() for e in ev) / max(e[:, -1].max() for e in ev)

    def save(self, path):
        import os
        import pickle
        keep = {k: getattr(self, k) for k in ("U", "R", "G", "B", "X", "t", "hlast", "Ulast", "warn", "worst", "cuts")}
        with open(path + ".part", "wb") as f:
            pickle.dump(keep, f, protocol=5)
        os.replace(path + ".part", path)

    def load(self, path):
        """a state this program saved itself on this machine"""
        import pickle
        with open(path, "rb") as f:
            self.__dict__.update(pickle.load(f))
        self.G[0] = self.one
