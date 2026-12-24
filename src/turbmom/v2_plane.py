"""Version 2, fifth form, between smooth plane walls (reports/turbmom_ops/ideas/v2_equation_5.md).  Research code, not solved for any flow yet.

Units: half gap 1, friction velocity 1, viscosity nu.  Waves k = (kx, kz) of a box; per wave everything is a matrix of coefficients:
  scalar basis phi_n(y): polynomials zero at the walls, orthonormal, eigenfunctions of -d2/dy2 (eigenvalue mu_n);
  flow basis F_a(y) = sum_n phi_n U_c[n, a], c = x, y, z: solenoidal, no slip, orthonormal (v-type and vorticity-type);  F(-k) = conj F(k).
R[k] = <c c^H>, h[k] in the scalar basis.  Products are exact: Gauss points in y for cubic terms, 3/2 padding in x and z.  The wave (0, 0) is left out of all fluctuations.
With A = exp(-s P(h+V)P/2), S = A R A, K = A A, b(u) = -div(u u) and b'(v) its linearisation, per value of s (weight g):
  dR/dt = L R + (sum g A <b'(v) K b'(v)> A) R + h.c. + sum 2 g A <b b^H> A.
"""
import numpy as np
import scipy.fft as sf
from numpy.polynomial import legendre as G

SYM = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
MULT = np.array([1, 1, 1, 2, 2, 2.0])
herm = lambda a: np.conj(np.swapaxes(a, -1, -2))


def expsum(xmin, xmax, n):
    """1/x = sum g exp(-s x) for x in [xmin, xmax]: trapezoid in ln s, double-exponential at the small end"""
    t = np.linspace(-3.2, 3.2, n) if n else None
    # s = exp(u), integrand exp(u - x e^u); the range of u covers both ends, error printed by the checks
    u = np.linspace(np.log(1e-3 / xmax), np.log(12.0 / xmin), n) if n else t
    du = u[1] - u[0]
    g = du * np.exp(u)
    s = np.exp(u)
    # the missing part below the first point, where exp(-s x) is about 1
    g[0] += s[0] - du * s[0] / 2
    return s, g


class Plane:
    def __init__(self, Nx, Nz, Lx, Lz, Nv, nu, ns=12, workers=4, mirror=False, single=False):
        """mirror: R is unchanged by y -> -y (true for the averages of a plain channel); products are then formed for one half of the first height.
        single: products and transforms in single precision, matrices of each wave in double"""
        self.nu, self.ns, self.workers, self.mirror = nu, ns, workers, mirror
        self.ct, self.rt = (np.complex64, np.float32) if single else (complex, float)
        self.Kx, self.Kz = Nx // 2 - 1, Nz // 2 - 1
        self.Mx, self.Mz = 3 * Nx // 2, 3 * Nz // 2
        ix, iz = np.meshgrid(np.arange(-self.Kx, self.Kx + 1), np.arange(0, self.Kz + 1), indexing="ij")
        keep = (ix != 0) | (iz != 0)
        self.ix, self.iz = ix[keep], iz[keep]
        self.kx, self.kz = 2 * np.pi / Lx * self.ix, 2 * np.pi / Lz * self.iz
        self.k2 = self.kx ** 2 + self.kz ** 2
        self.nw = len(self.kx)
        self.mult = np.where(self.iz > 0, 2.0, 1.0)     # stored waves stand for -k too, except on kz = 0 where both are stored
        self.Nd = Nv + 2
        ny = (3 * (Nv + 3)) // 2 + 2
        ny += ny % 2
        self.y, self.w = G.leggauss(ny)
        self.nh = ny // 2 if mirror else ny
        self._bases(Nv)
        self.h = np.zeros((self.nw, self.Nd, self.Nd), complex)

    def _bases(self, Nv):
        y, w = self.y, self.w
        P = G.legvander(y, Nv + 5)
        dP = np.stack([G.legval(y, G.legder(np.eye(Nv + 6)[j])) if j else 0 * y for j in range(Nv + 6)], 1)
        d2 = np.stack([G.legval(y, G.legder(np.eye(Nv + 6)[j], 2)) if j > 1 else 0 * y for j in range(Nv + 6)], 1)
        n = np.arange(self.Nd)
        f, df = P[:, n] - P[:, n + 2], dP[:, n] - dP[:, n + 2]
        M, K = (f.T * w) @ f, (df.T * w) @ df
        import scipy.linalg as sl
        self.mu, X = sl.eigh(K, M)
        self.phi, self.dphi = f @ X, df @ X
        j = np.arange(Nv)
        a, b = -2 * (2 * j + 5) / (2 * j + 7), (2 * j + 3) / (2 * j + 7)
        c = lambda T: T[:, j] + a * T[:, j + 2] + b * T[:, j + 4]
        proj = lambda g: (self.phi.T * w) @ g
        v, dv = proj(c(P)), proj(c(dP))                # both vanish at the walls and lie in the scalar basis
        U = np.zeros((self.nw, 3, self.Nd, Nv + self.Nd), complex)
        for m in range(self.nw):
            k2 = self.k2[m]
            Lc = np.linalg.cholesky(dv.T @ dv / k2 + v.T @ v)
            q = np.linalg.inv(Lc).T
            vv, dd = v @ q, dv @ q / k2
            U[m, 0, :, :Nv], U[m, 1, :, :Nv], U[m, 2, :, :Nv] = 1j * self.kx[m] * dd, vv, 1j * self.kz[m] * dd
            e = np.eye(self.Nd) / np.sqrt(k2)
            U[m, 0, :, Nv:], U[m, 2, :, Nv:] = -1j * self.kz[m] * e, 1j * self.kx[m] * e
        self.U, self.M = U, Nv + self.Nd
        ny = len(y)
        self.F = np.einsum("yn,wcna->wcya", self.phi, U).reshape(self.nw, 3 * ny, self.M)
        dF = [1j * self.kx[:, None, None, None] * self.F.reshape(self.nw, 3, ny, self.M), np.einsum("yn,wcna->wcya", self.dphi, U),
              1j * self.kz[:, None, None, None] * self.F.reshape(self.nw, 3, ny, self.M)]
        self.Gs = np.stack([(dF[j][:, i] + dF[i][:, j]) / 2 for i, j in SYM], 1)      # symmetric gradient, (wave, 6, y, a)
        self.dF = dF
        self.V = self.nu * (self.k2[:, None] + self.mu)
        self.lnL = 0.5 * np.log(self.k2[:, None] + self.mu)
        self.stokes = np.einsum("wcna,wn,wcnb->wab", U.conj(), self.V, U)
        sv, sn = -((-1.0) ** np.arange(Nv)), (-1.0) ** np.arange(self.Nd)           # sign of each basis field under y -> -y
        sg = np.r_[sv, sn]
        self.keepF, self.keepS = (2.0 * (sg[:, None] == sg), 2.0 * (sn[:, None] == sn)) if self.mirror else (1.0, 1.0)
        self.dphi3 = np.stack([1j * self.kx[:, None, None] * self.phi, np.repeat(self.dphi[None], self.nw, 0) + 0j, 1j * self.kz[:, None, None] * self.phi], 1)

    # ---- transforms: coefficient of each stored wave <-> values on the padded (x, z) grid, sum convention
    def phys(self, f):
        g = np.zeros((self.Mx, self.Mz // 2 + 1) + f.shape[1:], self.ct)
        g[self.ix % self.Mx, self.iz] = f
        return sf.irfft2(g, s=(self.Mx, self.Mz), axes=(0, 1), workers=self.workers) * (self.Mx * self.Mz)

    def wave(self, g):
        return sf.rfft2(g, axes=(0, 1), workers=self.workers)[self.ix % self.Mx, self.iz] / (self.Mx * self.Mz)

    def linear(self, Um):
        """exact linear operator for a mean flow given by its scalar coefficients, in the flow basis"""
        u, du = self.phi @ Um, self.dphi @ Um
        ny = len(self.y)
        F = self.F.reshape(self.nw, 3, ny, self.M)
        adv = -1j * self.kx[:, None, None] * np.einsum("wcya,y,wcyb->wab", F.conj(), self.w * u, F)
        lift = -np.einsum("wya,y,wyb->wab", F[:, 0].conj(), self.w * du, F[:, 1])
        return adv + lift - self.stokes

    def nodes(self, lam):
        return expsum(2 * lam.min(), 3 * lam.max(), self.ns)

    def exchange(self, R, update_h=True):
        """returns D (damping operator, dR = D R + h.c.), Q (what is received) and the new h"""
        nw, ny, nh, F, ct = self.nw, len(self.y), self.nh, self.F, self.ct
        if self.mirror:
            assert np.abs(R * (self.keepF == 0)).max() <= 1e-10 * np.abs(R).max(), "state is not mirror symmetric"
        P = np.einsum("wcna,wnm,wcmb->wab", self.U.conj(), self.h, self.U, optimize=True) + self.stokes
        lam, X = np.linalg.eigh((P + herm(P)) / 2)
        T = self.h + self.V[:, :, None] * np.eye(self.Nd)
        le, Y = np.linalg.eigh((T + herm(T)) / 2)
        s, g = self.nodes(np.r_[lam.ravel(), le.ravel()])
        D, Q, hn = np.zeros_like(R), np.zeros_like(R), np.zeros_like(self.h)
        wF = self.w[:, None]
        Gall = (self.Gs * (MULT[:, None] * self.w)[None, :, :, None]).astype(ct)                       # (wave, 6, y, a)
        Gh = herm(Gall[:, :, :nh]).copy()                                                          # (wave, 6, a, y half)
        Fc = F.reshape(nw, 3, ny, self.M).astype(ct)
        Fh, FH = Fc[:, :, :nh].reshape(nw, 3 * nh, self.M).copy(), herm(F).astype(ct)
        GH = herm(self.Gs.reshape(nw, 6 * ny, self.M)).astype(ct)
        Fw = (Fc * wF).astype(ct)
        idx = {}
        for a, (i, j) in enumerate(SYM):
            idx[i, j] = idx[j, i] = a
        for sl, gl in zip(s, g):
            A = (X * np.exp(-sl * lam / 2)[:, None]) @ herm(X)
            S = Fh @ (A @ R @ A).astype(ct) @ FH
            Sp = self.phys(S.reshape(nw, 3, nh, 3, ny).transpose(0, 1, 3, 2, 4))                      # (x, z, i, i', y, y')
            Kp = self.phys((Fh @ (A @ A).astype(ct) @ GH).reshape(nw, 3, nh, 6, ny).transpose(0, 1, 3, 2, 4))
            Qs, Ds = 0, 0
            for a, (i, j) in enumerate(SYM):
                q = np.empty(Sp.shape[:2] + (6 - a, nh, ny), self.rt)
                for b, (m, n) in enumerate(SYM[a:]):
                    q[:, :, b] = Sp[:, :, i, m] * Sp[:, :, j, n] + Sp[:, :, i, n] * Sp[:, :, j, m]
                q = self.wave(q)
                q[:, 0] /= 2                                                                      # block (a, a) once, (a, b) and (b, a) together through + h.c.
                Qs = Qs + Gh[:, a] @ (q @ Gall[:, a:]).sum(1)
                J = np.empty(Sp.shape[:2] + (3, nh, ny), self.rt)
                for l in range(3):
                    J[:, :, l] = sum(Sp[:, :, i, n] * Kp[:, :, j, idx[n, l]] for n in range(3))
                    if i != j:
                        J[:, :, l] = 0.5 * (J[:, :, l] + sum(Sp[:, :, j, n] * Kp[:, :, i, idx[n, l]] for n in range(3)))
                Ds = Ds + Gh[:, a] @ (self.wave(J) @ Fw).sum(1)
            Qs = Qs * self.keepF
            Q += 2 * gl * A @ (Qs + herm(Qs)) @ A
            D += 4 * gl * A @ (Ds * self.keepF) @ A
            if update_h:
                hn += gl * self._fade(Sp, Y, le, sl)
        return D, (Q + herm(Q)) / 2, (hn + herm(hn)) / 2 if update_h else self.h

    def _fade(self, Sp, Y, le, s):
        """<D_s^H D_s> in the scalar basis, D_s = e_q (ln L a.grad - a.grad ln L) e_k"""
        l, nh, ct = self.lnL, self.nh, self.ct
        E, e = (Y * np.exp(-s * le)[:, None]) @ herm(Y), (Y * np.exp(-s * le / 2)[:, None]) @ herm(Y)
        g = (self.dphi3 * self.w[None, None, :, None]).astype(ct)
        gh = herm(g[:, :, :nh]).copy()
        out = []
        for a, b in ((1, 1), (1, 0), (0, 0)):
            K = self.phi[:nh] @ (E * (l[:, :, None] if a else 1) * (l[:, None] if b else 1)) @ self.phi.T
            Kp = self.phys(K.astype(ct))[:, :, None]
            out.append(sum(gh[:, j] @ (self.wave(Kp * Sp[:, :, j]) @ g).sum(1) for j in range(3)) * self.keepS)
        X2, X1, X0 = out
        # (l_q a.grad - a.grad l_k)^H E (l_q a.grad - a.grad l_k)
        return e @ (X2 - X1 * l[:, None] - herm(X1 * l[:, None]) + l[:, :, None] * X0 * l[:, None]) @ e

    def energy(self, X):
        return (self.mult * np.einsum("waa->w", X).real).sum() / 2

    def uv(self, R):
        """<u v>(y) of all waves"""
        F = self.F.reshape(self.nw, 3, len(self.y), self.M)
        return np.einsum("w,wya,wab,wyb->y", self.mult, F[:, 0], R, F[:, 1].conj(), optimize=True).real

    def settle(self, R, tol=1e-3, most=30):
        """solves h = F(h; R) by h <- (h + F(h)) / 2 (F falls about as 1/h, so plain repetition swings; the average converges like a square root); returns the last change"""
        for n in range(most):
            new = self.exchange(R)[2]
            d = np.linalg.norm(new - self.h) / max(np.linalg.norm(new), 1e-300)
            self.h = (self.h + new) / 2 if np.any(self.h) else new
            if d < tol:
                break
        self.lag = d
        return d

    def march(self, R, L, D, Q, dt):
        """exact solution over dt of dR/dt = (L + D) R + h.c. + Q with D, Q held fixed: never negative, and a steady state doesn't depend on dt"""
        import scipy.linalg as sl
        out, M = np.empty_like(R), self.M
        for m in range(self.nw):
            K = L[m] + D[m]
            B = np.block([[-K, Q[m]], [np.zeros((M, M)), herm(K)]])
            n = max(0, int(np.ceil(np.log2(max(1e-9, np.linalg.norm(K, 1) * dt)))))         # short step by the block formula, then doubling
            X = sl.expm(B * dt / 2 ** n)
            E = herm(X[M:, M:])
            G = E @ X[:M, M:]
            for _ in range(n):
                G, E = G + E @ G @ herm(E), E @ E
            out[m] = E @ R[m] @ herm(E) + G
        return (out + herm(out)) / 2

    def step(self, R, Um, dt, force=1.0, second=False):
        """one step of fluctuations and mean flow (scalar coefficients Um), pressure force per volume `force`; returns R, Um.
        second: predictor and corrector (two evaluations), second order in dt.  self.lag: relative distance of h from its own equation"""
        def push(R):
            return force * (self.phi.T @ self.w) + self.dphi.T @ (self.w * self.uv(R))

        def ev(R):
            """repeats the evaluation until the h used fits its own equation to 1%, at most 8 times; steady phases need one"""
            for _ in range(8):
                D, Q, new = self.exchange(R)
                self.lag = np.linalg.norm(new - self.h) / max(np.linalg.norm(new), 1e-300)
                self.h = (self.h + new) / 2 if np.any(self.h) else new
                if self.lag < 0.01:
                    break
            return D, Q

        v = self.nu * self.mu
        D, Q = ev(R)
        f = push(R)
        R1, U1 = self.march(R, self.linear(Um), D, Q, dt), (Um + dt * f) / (1 + dt * v)
        if not second:
            return R1, U1
        D1, Q1 = ev(R1)
        U2 = (Um * (1 - dt * v / 2) + dt * (f + push(R1)) / 2) / (1 + dt * v / 2)
        return self.march(R, self.linear((Um + U2) / 2), (D + D1) / 2, (Q + Q1) / 2, dt), U2
