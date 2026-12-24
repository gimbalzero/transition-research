"""Direct numerical simulation of homogeneous shear turbulence, with optional frame rotation about the span.

Page: reports/turbmom_ops/b1d/hst_dns.md.

Frame and signs (density 1).  The frame rotates with angular velocity Omega z relative to an inertial frame.  In that
frame the mean velocity is U = (S y, 0, 0), S >= 0, and u = (u, v, w) is the fluctuation:
    du_i/dt + S y du_i/dx + S v delta_i1 + 2 eps_i3k Omega u_k + (u.grad) u_i = -dp/dx_i + nu lap u_i,  div u = 0.
The Coriolis force is (2 Omega v, -2 Omega u, 0); the centrifugal force and the mean part of the Coriolis force are in
the mean pressure.  The mean vorticity is -S z in this frame and (2 Omega - S) z in the inertial one: 0 < 2 Omega / S < 1
is anticyclonic (destabilising), 2 Omega = S is zero absolute mean vorticity, Omega < 0 is cyclonic.

The run plan's rotation number (axes 1 stream, 2 gradient, 3 span) is R = 2 Omega / S **in its sense Omega_3 = -R S / 2**:
R = -1 is zero absolute vorticity, -1 < R < 0 anticyclonic.  `omega_from_R` is the one place where R becomes this
module's Omega (z component, right-handed x, y, z).

Method (Rogallo 1981).  Fourier modes in coordinates moving with the mean flow, wavevector
    k(t) = (2 pi m / Lx,  2 pi (n - m tau) / Ly,  2 pi l / Lz),   d tau / dt = S Ly / Lx,
remeshed (n -> n - m) each time tau reaches +1/2.  Pseudo-spectral u x omega with the 2/3 rule on a grid (Mx, My, Mz).
Third-order Runge-Kutta (Spalart, Moser & Rogers 1991) with the viscous term integrated exactly.

The pressure is split by the Poisson equation each part obeys:
    slow   lap p_s = -d_i d_j (u_i u_j)
    rapid  lap p_r = -2 S dv/dx + 2 Omega (dv/dx - du/dy)          (the Coriolis force is in the rapid part)
and each pressure-strain Pi_ij = < p (du_i/dx_j + du_j/dx_i) > is formed from its own p.

Budget of R_ij = <u_i u_j>:  dR_ij/dt = P_ij + C_ij + Pi^r_ij + Pi^s_ij - eps_ij - (energy dropped at remeshing),
P = mean-shear production, C = Coriolis, eps_ij = 2 nu < d_k u_i d_k u_j >.  Turbulent transport integrates to zero.
"""
from __future__ import annotations

import os

import numpy as np
from scipy import fft as sfft

IJ = ((0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2))          # order of every symmetric tensor below
NAMES = ("11", "22", "33", "12", "13", "23")
GAMMA = (8 / 15, 5 / 12, 3 / 4)
ZETA = (0.0, -17 / 60, -5 / 12)


def omega_from_R(R, S=1.0):
    """the run plan's rotation number R to the frame's angular velocity about z: Omega = -R S / 2."""
    return -R * S / 2


class HST:
    def __init__(self, M, L, S=1.0, Omega=0.0, nu=0.0, nonlinear=True, workers=4):
        """M = (Mx, My, Mz) physical grid (dealiased: modes |index| < M/3 are kept); L = (Lx, Ly, Lz)."""
        if S < 0:
            raise ValueError("S >= 0")
        self.M, self.L = tuple(int(m) for m in M), tuple(float(x) for x in L)
        self.S, self.Omega, self.nu = float(S), float(Omega), float(nu)
        self.nonlinear, self.workers = bool(nonlinear), int(workers)
        mx, my, mz = self.M
        kx, ky, kz = (mx - 1) // 3, (my - 1) // 3, (mz - 1) // 3
        self.m = np.arange(kx + 1)                                              # x index (half space, real field)
        self.n = np.r_[np.arange(ky + 1), np.arange(-ky, 0)]                    # y index in the moving frame
        self.l = np.r_[np.arange(kz + 1), np.arange(-kz, 0)]
        self.ky_max, self.shape = ky, (self.n.size, self.l.size, self.m.size)   # arrays are (comp, n, l, m)
        self.iy, self.iz = self.n % my, self.l % mz
        self.kx = (2 * np.pi / self.L[0]) * self.m[None, None, :]
        self.kz = (2 * np.pi / self.L[2]) * self.l[None, :, None]
        self.weight = np.where(self.m == 0, 1.0, 2.0)                           # <a b> = sum weight Re(a b*)
        self.u = np.zeros((3,) + self.shape, complex)
        self.t = 0.0
        self.tau = 0.0
        self.steps = 0
        self.remeshes = 0
        self.dropped = np.zeros(6)                                              # <u_i u_j> removed by remeshing so far

    # ---- wavevectors and transforms --------------------------------------------------------------------------------
    def ky_at(self, tau):
        return (2 * np.pi / self.L[1]) * (self.n[:, None, None] - self.m[None, None, :] * tau)

    def k2(self, ky):
        return self.kx**2 + ky**2 + self.kz**2

    def inv_k2(self, k2):
        out = np.zeros(np.broadcast_shapes(k2.shape, self.shape))
        np.divide(1.0, k2, out=out, where=k2 > 0)
        return out

    def to_physical(self, a):
        """one compact spectral field -> real values on the grid (Fourier-series amplitudes, no scaling)."""
        mx, my, mz = self.M
        kw = dict(norm="forward", workers=self.workers)
        t = np.zeros((my, self.shape[1], self.shape[2]), complex)
        t[self.iy] = a
        t = sfft.ifft(t, axis=0, overwrite_x=True, **kw)
        s = np.zeros((my, mz, self.shape[2]), complex)
        s[:, self.iz] = t
        s = sfft.ifft(s, axis=1, overwrite_x=True, **kw)
        return sfft.irfft(s, n=mx, axis=2, **kw)

    def to_spectral(self, f):
        kw = dict(norm="forward", workers=self.workers)
        s = sfft.rfft(f, axis=2, **kw)[:, :, : self.shape[2]]
        s = sfft.fft(s, axis=1, **kw)[:, self.iz]
        return sfft.fft(s, axis=0, overwrite_x=True, **kw)[self.iy]

    # ---- right-hand side --------------------------------------------------------------------------------------------
    def nonlinear_term(self, u, ky):
        """F(u x omega) on the kept modes, and the largest sum |u|/dx + |v|/dy + |w|/dz on the grid."""
        ux, uy, uz = (self.to_physical(u[i]) for i in range(3))
        wx = self.to_physical(1j * (ky * u[2] - self.kz * u[1]))
        wy = self.to_physical(1j * (self.kz * u[0] - self.kx * u[2]))
        wz = self.to_physical(1j * (self.kx * u[1] - ky * u[0]))
        N = np.stack([self.to_spectral(uy * wz - uz * wy), self.to_spectral(uz * wx - ux * wz),
                      self.to_spectral(ux * wy - uy * wx)])
        N[:, 0, 0, 0] = 0.0
        d = [self.L[i] / self.M[i] for i in range(3)]
        # the grid moves with the mean flow and is sheared: y at fixed moving x carries u - S t' v across the x spacing
        speed = np.abs(ux - (self.tau * self.L[0] / self.L[1]) * uy) / d[0] + np.abs(uy) / d[1] + np.abs(uz) / d[2]
        return N, float(speed.max())

    def linear_force(self, u):
        """mean shear and Coriolis terms of du/dt, without their pressure."""
        return (2 * self.Omega - self.S) * u[1], -2 * self.Omega * u[0]

    def rhs(self, u, ky):
        """du/dt without viscosity, at fixed moving-frame mode, and the grid speed (0 if linear)."""
        ik2 = self.inv_k2(self.k2(ky))
        Lx_, Ly_ = self.linear_force(u)
        speed = 0.0
        if self.nonlinear:
            F, speed = self.nonlinear_term(u, ky)
            F[0] += Lx_
            F[1] += Ly_
        else:
            F = np.stack([Lx_, Ly_, np.zeros_like(Lx_)])
        # keeps k(t).u = 0: the pressure removes k.F and the term from dk_y/dt = -S k_x
        lam = (self.S * self.kx * u[1] - (self.kx * F[0] + ky * F[1] + self.kz * F[2])) * ik2
        F[0] += self.kx * lam
        F[1] += ky * lam
        F[2] += self.kz * lam
        return F, speed

    # ---- time stepping ------------------------------------------------------------------------------------------------
    def rate_of_tau(self):
        return self.S * self.L[1] / self.L[0]

    def viscous_factor(self, tau0, tau1, dt):
        """exp(-nu int |k|^2 dt) over a stage in which tau goes linearly from tau0 to tau1."""
        if self.nu == 0:
            return 1.0
        a, b = self.ky_at(tau0), self.ky_at(tau1)
        return np.exp(-self.nu * dt * (self.kx**2 + self.kz**2 + (a * a + a * b + b * b) / 3))

    def step(self, dt=None, cfl=0.8, dt_max=None):
        """one time step; dt chosen from the CFL number if not given; lands exactly on the remeshing time."""
        ky = self.ky_at(self.tau)
        F0, speed = self.rhs(self.u, ky)
        if dt is None:
            dt = cfl / speed if speed > 0 else np.inf
            if dt_max is not None:
                dt = min(dt, dt_max)
            if not np.isfinite(dt):
                raise ValueError("no time step: give dt or dt_max")
        rate, remesh = self.rate_of_tau(), False
        if rate > 0 and self.tau + rate * dt >= 0.5 - 1e-12:
            dt, remesh = (0.5 - self.tau) / rate, True
        u, F, tau, prev = self.u, F0, self.tau, None
        for stage in range(3):
            share = GAMMA[stage] + ZETA[stage]
            tau1 = tau + rate * share * dt
            E = self.viscous_factor(tau, tau1, share * dt)
            new = u + dt * GAMMA[stage] * F
            if stage:
                new += dt * ZETA[stage] * prev
            new *= E
            if stage < 2:
                prev = F * E
                F, _ = self.rhs(new, self.ky_at(tau1))
            u, tau = new, tau1
        if remesh:
            tau = 0.5                                                         # exact, whatever the rounding of the sum
        ky = self.ky_at(tau)
        lam = (self.kx * u[0] + ky * u[1] + self.kz * u[2]) * self.inv_k2(self.k2(ky))
        u[0] -= self.kx * lam
        u[1] -= ky * lam
        u[2] -= self.kz * lam
        self.u, self.tau, self.t, self.steps = u, tau, self.t + dt, self.steps + 1
        if remesh:
            self.remesh()
        return dt

    def remesh(self):
        """tau -> tau - 1 and n -> n - m: the same field on a less sheared lattice; modes leaving the band are dropped."""
        before = self.stresses()
        new = np.zeros_like(self.u)
        ny = self.n.size
        for j, m in enumerate(self.m):
            n_new = self.n - m
            keep = np.abs(n_new) <= self.ky_max
            new[:, n_new[keep] % ny, :, j] = self.u[:, keep, :, j]
        self.u = new
        self.tau -= 1.0
        self.remeshes += 1
        self.dropped += before - self.stresses()

    # ---- statistics -------------------------------------------------------------------------------------------------
    def mean(self, a, b):
        return float(np.sum(self.weight * (a.real * b.real + a.imag * b.imag)))

    def stresses(self, u=None):
        u = self.u if u is None else u
        return np.array([self.mean(u[i], u[j]) for i, j in IJ])

    def sample(self):
        """one-point statistics of the present field: every term of every stress budget and the budget's residual."""
        u, ky = self.u, self.ky_at(self.tau)
        k = (self.kx, ky, self.kz)
        k2 = self.k2(ky)
        ik2 = self.inv_k2(k2)
        R = self.stresses()
        eps = np.array([2 * self.nu * self.mean(k2 * u[i], u[j]) for i, j in IJ])
        P = np.array([-self.S * ((i == 0) * R[_index(1, j)] + (j == 0) * R[_index(1, i)]) for i, j in IJ])
        W = self.Omega
        C = np.array([4 * W * R[3], -4 * W * R[3], 0.0, 2 * W * (R[1] - R[0]), 2 * W * R[5], -2 * W * R[4]])

        def strain(p):
            return np.array([self.mean(1j * (k[j] * u[i] + k[i] * u[j]), p) for i, j in IJ])

        p_rapid = 1j * (2 * self.S * self.kx * u[1] - 2 * W * (self.kx * u[1] - ky * u[0])) * ik2
        Pi_r = strain(p_rapid)
        Pi_s = np.zeros(6)
        N = None
        if self.nonlinear:
            N, _ = self.nonlinear_term(u, ky)
            ux, uy, uz = (self.to_physical(u[i]) for i in range(3))
            head = self.to_spectral(0.5 * (ux * ux + uy * uy + uz * uz))
            head[0, 0, 0] = 0.0
            # u x omega = -(u.grad)u + grad |u|^2/2, so its Poisson solution is p_s + |u|^2/2
            p_slow = -1j * (self.kx * N[0] + ky * N[1] + self.kz * N[2]) * ik2 - head
            Pi_s = strain(p_slow)
        # the tendency of R from the solver's own right-hand side (remeshing aside), against the sum of the terms
        F, _ = self.rhs(u, ky)
        dR = np.array([self.mean(F[i], u[j]) + self.mean(u[i], F[j]) for i, j in IJ]) - eps
        residual = dR - (P + C + Pi_r + Pi_s - eps)
        # the modes with no x or y dependence (m = n = 0): u(z), v(z), w = 0 are an exact nonlinear solution
        line = u[:, 0, :, 0]
        kz2 = self.kz[0, :, 0] ** 2                                     # their whole wavenumber
        R_line = np.array([float(np.sum((line[i] * line[j].conj()).real)) for i, j in IJ])
        eps_line = np.array([float(2 * self.nu * np.sum(kz2 * (line[i] * line[j].conj()).real)) for i, j in IJ])
        k_ = R[:3].sum() / 2
        e = eps[:3].sum() / 2
        out = dict(t=self.t, k=float(k_), eps=float(e),
                   Sk_over_eps=float(self.S * k_ / e) if e > 0 else float("nan"),
                   P_over_eps=float(P[:3].sum() / 2 / e) if e > 0 else float("nan"),
                   Re_lambda=float(2 * k_ * np.sqrt(5 / (3 * self.nu * e))) if e > 0 and self.nu > 0 else float("nan"),
                   line_share=float(R_line[:3].sum() / 2 / k_) if k_ > 0 else 0.0)
        for name, v in (("R", R), ("P", P), ("C", C), ("Pi_rapid", Pi_r), ("Pi_slow", Pi_s), ("eps", eps),
                        ("residual", residual), ("dropped", self.dropped), ("R_line", R_line),
                        ("eps_line", eps_line)):
            out.update({f"{name}_{n}": float(x) for n, x in zip(NAMES, v)})
        return out

    def divergence(self):
        ky = self.ky_at(self.tau)
        return float(np.max(np.abs(self.kx * self.u[0] + ky * self.u[1] + self.kz * self.u[2])))

    def kmax_eta(self, eps):
        """smallest of the three largest kept wavenumbers, times the Kolmogorov length."""
        kmax = min(2 * np.pi * (n.max()) / L for n, L in zip((self.m, self.n, self.l), self.L))
        return float(kmax * (self.nu**3 / eps) ** 0.25)

    # ---- initial fields -------------------------------------------------------------------------------------------------
    def random_field(self, seed, k_peak, energy):
        """solenoidal random field with E(k) ~ k^4 exp(-2 (k/k_peak)^2), kinetic energy `energy`."""
        rng = np.random.default_rng(seed)
        u = np.stack([self.to_spectral(rng.standard_normal((self.M[1], self.M[2], self.M[0]))) for _ in range(3)])
        ky = self.ky_at(self.tau)
        k2 = self.k2(ky)
        k = np.sqrt(k2)
        lam = (self.kx * u[0] + ky * u[1] + self.kz * u[2]) * self.inv_k2(k2)
        u[0] -= self.kx * lam
        u[1] -= ky * lam
        u[2] -= self.kz * lam
        # spectrum E(k) spread over shells of area k^2: amplitude^2 ~ k^4 exp(..) / k^2
        u *= k * np.exp(-((k / k_peak) ** 2))
        u[:, 0, 0, 0] = 0.0
        u *= np.sqrt(energy / (0.5 * self.stresses(u)[:3].sum()))
        self.u = u
        return self

    # ---- checkpoint -------------------------------------------------------------------------------------------------------
    def state(self):
        return dict(u=self.u, t=self.t, tau=self.tau, steps=self.steps, remeshes=self.remeshes, dropped=self.dropped,
                    params=np.array(self.M + self.L + (self.S, self.Omega, self.nu, float(self.nonlinear))))

    def load_state(self, z):
        if not np.array_equal(z["params"], self.state()["params"]):
            raise ValueError("the checkpoint belongs to another case")
        self.u, self.dropped = z["u"].copy(), z["dropped"].copy()
        self.t, self.tau = float(z["t"]), float(z["tau"])
        self.steps, self.remeshes = int(z["steps"]), int(z["remeshes"])
        return self


def _index(i, j):
    return IJ.index((min(i, j), max(i, j)))


def save_checkpoint(path, sim, series):
    """state and the samples so far in one file, replaced atomically: a resume never sees half of either."""
    tmp = f"{path}.tmp.npz"
    keys = sorted(series[0]) if series else []
    np.savez(tmp, series=np.array([[row[k] for k in keys] for row in series]), keys=np.array(keys), **sim.state())
    os.replace(tmp, path)


def load_checkpoint(path, sim):
    with np.load(path, allow_pickle=False) as z:
        sim.load_state(z)
        keys = [str(k) for k in z["keys"]]
        series = [dict(zip(keys, map(float, row))) for row in z["series"]]
    return sim, series
