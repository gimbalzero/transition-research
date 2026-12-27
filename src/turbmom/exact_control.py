"""Exact equations of motion in a plane channel, cut to a small set of waves, many draws at once with one common mean flow.  Research code.
Plan, words and limits: reports/turbmom_ops/push/exact-control/plan.md.

Units: half gap 1, friction velocity 1, nu = 1/Re_tau, driving force 1.  Waves (kx, kz) = 2 pi (ix/Lx, iz/Lz), |ix| <= Kx, |iz| <= Kz, without (0, 0).
Per wave the velocity is a sum of solenoidal no-slip fields, with k = |(kx, kz)| and directions along the wave (par), y, and across it (perp):
    v-type    (i q'/k, q, 0)     q in span{P_j + a P_{j+2} + b P_{j+4}}, j < Nv        perp-type (0, 0, i f)     f in span{P_n - P_{n+2}}, n < Nd
taken as the eigenfunctions of the viscous operator (orthonormal in energy, loss rate lam), so viscosity is diagonal.  F(-k) = conj F(k).
    dc/dt = -lam c + <F, u x omega>,   u = U ex + swirls,   omega = curl u.        The pressure drops out; products are exact (Gauss points in y, 3 K + 1 in x and z).
Mean flow, one for all draws:  dU/dt = 1 + nu U'' - d<uv>/dy, <uv> averaged over the plane, over the draws and, if mirror, over their images y -> -y and z -> -z.
What u x omega leaves in the wave (0, 0) of a single draw is dropped (no plane-average swirl).  With one draw and mirror=False this is the ordinary simulation of the channel.
Time: fourth-order exponential Runge-Kutta (Krogstad 2005), viscosity exact.  A frame moving at a fixed speed along x only turns phases; no average feels it."""
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import scipy.fft as sf
import scipy.linalg as sl
from numpy.polynomial import legendre as leg

herm = lambda a: np.conj(np.swapaxes(a, -1, -2))  # noqa: E731


def table(y, n):
    """P_j, P_j', P_j'' at y for j < n"""
    I = np.eye(n)
    return [np.stack([leg.legval(y, leg.legder(I[j], m)) if j >= m else 0 * y for j in range(n)], 1) for m in range(3)]


def phis(z):
    """phi_1, phi_2, phi_3 of z <= 0"""
    small = np.abs(z) < 0.5
    s = np.where(small, z, 0.0)
    out, f = [], 1.0
    b = np.where(small, -1.0, z)
    p = np.exp(b)
    for m in (1, 2, 3):
        p = (p - 1 / f) / b                                              # phi_m = (phi_{m-1} - 1/(m-1)!) / z
        f *= m
        t, a = np.zeros_like(s), 1.0 / f
        for j in range(1, 20):
            t = t + a
            a = a * s / (m + j)
        out.append(np.where(small, t, p))
    return out


class Exact:
    def __init__(self, Kx, Kz, Lx, Lz, Nv, Nd, nu, draws, frame=8.0, mirror=True, swirls=True, threads=4):
        """swirls=False: swirls acting on swirls switched off (the control that must die)"""
        self.nu, self.draws, self.frame, self.mirror, self.swirls, self.threads = nu, draws, frame, mirror, swirls, threads
        iz, ix = np.meshgrid(np.arange(Kz + 1), np.arange(-Kx, Kx + 1), indexing="ij")
        keep = (iz > 0) | (ix > 0)                                       # one of k and -k
        self.ix, self.iz = ix[keep], iz[keep]
        self.kx, self.kz = 2 * np.pi / Lx * self.ix, 2 * np.pi / Lz * self.iz
        self.k = np.sqrt(self.kx ** 2 + self.kz ** 2)
        self.cx, self.cz = self.kx / self.k, self.kz / self.k
        self.nw, self.Nv, self.Nd, self.M = len(self.kx), Nv, Nd, Nv + Nd
        self.Mx, self.Mz = sf.next_fast_len(3 * Kx + 1, real=True), sf.next_fast_len(3 * Kz + 1, real=True)
        top = max(Nv + 3, Nd + 1)
        ny = (3 * top) // 2 + 1
        self.ny = ny + ny % 2
        self.y, self.w = leg.leggauss(self.ny)
        self.y, self.w = (self.y - self.y[::-1]) / 2, (self.w + self.w[::-1]) / 2
        # scalar functions: mean flow and perp-type
        P, D, DD = table(self.y, top + 1)
        n, j, w = np.arange(Nd), np.arange(Nv), self.w[:, None]
        self.mu, X = sl.eigh(((D[:, n] - D[:, n + 2]) * w).T @ (D[:, n] - D[:, n + 2]), ((P[:, n] - P[:, n + 2]) * w).T @ (P[:, n] - P[:, n + 2]))
        self.f, self.df = (P[:, n] - P[:, n + 2]) @ X, (D[:, n] - D[:, n + 2]) @ X
        a, b = -2 * (2 * j + 5) / (2 * j + 7), (2 * j + 3) / (2 * j + 7)
        q0, q1, q2 = (T[:, j] + a * T[:, j + 2] + b * T[:, j + 4] for T in (P, D, DD))
        g0, g1, g2 = ((q * w).T @ q for q in (q0, q1, q2))
        self.q, self.dq, self.cq = (np.zeros((self.nw, self.ny, Nv)) for _ in range(3))
        self.lam = np.zeros((self.nw, self.M))
        for m, k in enumerate(self.k):
            e, V = sl.eigh(g2 / k ** 2 + 2 * g1 + k ** 2 * g0, g1 / k ** 2 + g0)
            self.q[m], self.dq[m], self.cq[m] = q0 @ V, q1 @ V / k, k * (q0 @ V) - q2 @ V / k      # v;  u_par / i;  omega_perp / i
            self.lam[m] = nu * np.r_[e, k ** 2 + self.mu]
        self.lamU, self.force = nu * self.mu, self.f.T @ self.w
        self.pool = ThreadPoolExecutor(threads)
        self.parts = [slice(i[0], i[-1] + 1) for i in np.array_split(np.arange(draws), min(4 * threads, draws))]     # fixed cut: sums don't depend on the machine's threads
        self.c, self.U = np.zeros((self.nw, self.M, draws), complex), np.zeros(Nd)
        self.t, self.n, self.track, self.dt = 0.0, 0, [], None

    # ---- one right-hand side, viscosity left out
    @staticmethod
    def times(A, c):
        """real matrices on complex columns"""
        x = np.ascontiguousarray(c).view(float).reshape(*c.shape[:-1], 2 * c.shape[-1])
        return (A @ x).view(complex)

    def fields(self, c):
        """amplitudes at the points: u_par, v, u_perp, omega_par, omega_y, omega_perp, each [wave, y, draw]"""
        a, b = c[:, :self.Nv], c[:, self.Nv:]
        k = self.k[:, None, None]
        s = self.times(self.f, b)
        return 1j * self.times(self.dq, a), self.times(self.q, a), 1j * s, 1j * self.times(self.df, b), k * s, 1j * self.times(self.cq, a)

    def _part(self, c, U, dU):
        """swirls of some draws -> their forces, and sum over these draws of <uv>(y), <vw>(y)"""
        up, v, ut, op, oy, ot = self.fields(c)
        cx, cz = self.cx[:, None, None], self.cz[:, None, None]
        u, w = cx * up - cz * ut, cz * up + cx * ut
        uv, vw = 2 * (u * v.conj()).real.sum((0, 2)), 2 * (w * v.conj()).real.sum((0, 2))
        ox, oz = cx * op - cz * ot, cz * op + cx * ot
        if self.swirls:
            n = c.shape[-1]
            g = np.zeros((6, self.ny, n, self.Mx, self.Mz // 2 + 1), complex)
            for m, h in enumerate((u, v, w, ox, oy, oz)):
                g[m][:, :, self.ix % self.Mx, self.iz] = np.moveaxis(h, 0, -1)
                z = self.iz == 0                                         # the plane kz = 0 holds both k and -k
                g[m][:, :, -self.ix[z], 0] = np.conj(np.moveaxis(h[z], 0, -1))
            a = sf.irfft2(g, s=(self.Mx, self.Mz), axes=(3, 4), norm="forward")
            H = np.stack([a[1] * a[5] - a[2] * a[4], a[2] * a[3] - a[0] * a[5], a[0] * a[4] - a[1] * a[3]])
            H = np.moveaxis(sf.rfft2(H, axes=(3, 4), norm="forward")[..., self.ix % self.Mx, self.iz], -1, 1)        # (0, 0) isn't picked up
        else:
            H = np.zeros((3, *u.shape), complex)
        U, dU = U[:, None], dU[:, None]                                  # U ex x omega + u x (-U' ez)
        H[0] += -dU * v
        H[1] += dU * u - U * oz
        H[2] += U * oy
        hp, ht = cx * H[0] + cz * H[2], cx * H[2] - cz * H[0]
        W = self.w[:, None]
        N = np.concatenate([self.times(np.swapaxes(self.q, 1, 2), W * H[1]) - 1j * self.times(np.swapaxes(self.dq, 1, 2), W * hp), -1j * self.times(self.f.T, W * ht)], 1)
        return N, uv, vw

    def rates(self, c, U):
        u, du = self.f @ U - self.frame, self.df @ U
        out = list(self.pool.map(lambda p: self._part(c[..., p], u, du), self.parts))
        uv, vw = (sum(o[j] for o in out) / self.draws for j in (1, 2))
        if self.mirror:
            uv = (uv - uv[::-1]) / 2
        self.uv, self.vw = uv, vw
        return np.concatenate([o[0] for o in out], -1), self.force + self.df.T @ (self.w * uv)

    # ---- time
    def set_step(self, dt):
        self.dt = dt
        self.tab = []
        for lam in (self.lam[:, :, None], self.lamU):
            z = -lam * dt
            (p1, p2, p3), (h1, h2, _) = phis(z), phis(z / 2)
            self.tab.append(dict(E=np.exp(z), H=np.exp(z / 2), a21=dt * h1 / 2, a31=dt * (h1 / 2 - h2), a32=dt * h2, a41=dt * (p1 - 2 * p2), a43=dt * 2 * p2,
                                 b1=dt * (p1 - 3 * p2 + 4 * p3), b2=dt * (2 * p2 - 4 * p3), b4=dt * (4 * p3 - p2)))

    def step(self):
        x = (self.c, self.U)
        n1 = self.rates(*x)
        self.look()
        T = self.tab
        n2 = self.rates(*[t["H"] * a + t["a21"] * p for t, a, p in zip(T, x, n1)])
        n3 = self.rates(*[t["H"] * a + t["a31"] * p + t["a32"] * r for t, a, p, r in zip(T, x, n1, n2)])
        n4 = self.rates(*[t["E"] * a + t["a41"] * p + t["a43"] * r for t, a, p, r in zip(T, x, n1, n3)])
        self.c, self.U = [t["E"] * a + t["b1"] * p + t["b2"] * (r + s) + t["b4"] * q for t, a, p, r, s, q in zip(T, x, n1, n2, n3, n4)]
        self.n += 1
        self.t = self.n * self.dt

    # ---- readings.  Energies are integrals over the gap, as Channel.total of the bench
    def by_draw(self):
        return (np.abs(self.c) ** 2).sum((0, 1))                         # half of k and -k together

    def look(self):
        """called with the stress of the present state in self.uv.  t, energy, largest |<uv>|, loss of the swirls, energy and loss of the mean, work of the driving; then the energy of every draw"""
        e = self.by_draw()
        loss = 2 * (self.lam[:, :, None] * np.abs(self.c) ** 2).sum() / self.draws
        self.track.append(np.r_[self.t, e.mean(), np.abs(self.uv).max(), loss, (self.U ** 2).sum() / 2, (self.lamU * self.U ** 2).sum(), self.force @ self.U, e])

    def finish(self):
        """reading of the last state, without a step"""
        self.rates(self.c, self.U)
        self.look()

    def state(self):
        return dict(c=self.c, U=self.U, n=self.n, dt=self.dt, track=np.array(self.track))

    def load(self, s):
        self.c, self.U, self.n, self.track = s["c"].copy(), s["U"].copy(), int(s["n"]), list(s["track"])
        self.set_step(float(s["dt"]))
        self.t = self.n * self.dt


def bench_start(sim, energy=6.0, Kx=7, Kz=7, Lx=np.pi, Lz=np.pi / 2):
    """profile and averages R of the bench's start, R turned into sim's fields.  Returns U, R [wave, M, M], and the largest miss of the two bases spanning the same space"""
    from . import v2_bench as B
    from .v2_bench_run import start
    ch = B.Channel(B.Even(Kx, Kz, Lx, Lz), sim.Nv, sim.nu)
    Um, R = start(ch, energy)
    nh, miss, out = ch.nh, 0.0, np.zeros((sim.nw, sim.M, sim.M), complex)
    y = ch.y
    top = max(sim.Nv + 3, sim.Nd + 1)
    fit = lambda g: leg.legvander(y, top) @ np.linalg.lstsq(leg.legvander(sim.y, top), g, rcond=None)[0]          # noqa: E731  sim's functions at the bench's points
    f = fit(sim.f)
    U = np.linalg.lstsq(f, ch.phi @ Um, rcond=None)[0]
    miss = max(miss, np.abs(f @ U - ch.phi @ Um).max())
    for m in range(sim.nw):
        ix, iz = sim.ix[m], sim.iz[m]
        o = iz * (Kx + 1) + abs(ix)
        k, cx, cz = sim.k[m], abs(sim.cx[m]), sim.cz[m]
        q, dq = fit(sim.q[m]), fit(sim.dq[m])
        z = np.zeros((len(y), sim.Nd))
        F = np.concatenate([np.stack([1j * cx * dq, q + 0j, 1j * cz * dq]), np.stack([-1j * cz * f, z, 1j * cx * f])], 2)      # at (|kx|, kz)
        T = []
        for s in (0, 1):
            g = ch.f[s, o]
            whole = np.concatenate([g, ((1 - 2 * s) * B.RY)[:, None, None] * g[:, ::-1]], 1)
            T.append(np.einsum("cya,y,cyb->ab", F.conj(), ch.w, whole))
        miss = max(miss, np.abs(np.hstack(T) @ herm(np.hstack(T)) - np.eye(sim.M)).max())
        X = sum(T[s] @ R[s, o] @ herm(T[s]) for s in (0, 1))
        if ix < 0:                                                       # R(-kx, kz) = conj(D R(kx, kz) D)
            d = np.r_[np.ones(sim.Nv), -np.ones(sim.Nd)]
            X = np.conj(d[:, None] * X * d)
        out[m] = (X + herm(X)) / 2
    return U, out, miss, (ch, Um, R)


def draw(sim, R, seed):
    """Gaussian swirls with <c c^H> = R, <c c^T> = 0; every draw has its own stream, so draw j is the same whatever the number of draws"""
    e, V = np.linalg.eigh(R)
    root = V * np.sqrt(np.maximum(e, 0))[:, None, :]
    z = np.stack([np.random.default_rng([seed, j]).standard_normal((sim.nw, sim.M, 2)) @ np.array([1, 1j]) / np.sqrt(2) for j in range(sim.draws)], 2)
    return root @ z
