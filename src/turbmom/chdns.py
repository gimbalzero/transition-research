"""Direct simulation of a plane channel: Fourier in x and z, Legendre-Galerkin in y, no modelling and nothing fitted.

How to use it, and how to put your own swirl-on-swirl term in: reports/turbmom_ops/push/truth-library/howto.md.

Equations (density 1, walls at y = -1 and +1, velocity in units of u_tau, so nu = 1/Re_tau and the push G = 1):
    du/dt = u x omega + G ex - grad Pi + nu lap u,   div u = 0,   u = 0 on the walls.
For each wave (kx, kz) != 0 the state is v(y) and eta(y) = du/dz - dw/dx, expanded in polynomials that obey the walls:
    v   = sum_j a_j psi_j,   psi of degree j + 4, psi = psi' = 0 on the walls,   int psi_i'' psi_j'' = delta_ij
    eta = sum_j b_j chi_j,   chi of degree j + 2, chi = 0 on the walls,          int chi_i'  chi_j'  = delta_ij
and u = i (kx v' - kz eta)/k2, w = i (kz v' + kx eta)/k2 have no divergence by construction.  The equations are projected on the
same functions, so the pressure is gone.  Every product is integrated exactly (Gauss points >= 1.5 x degree, 3/2 rule in x and z):
swirls acting on swirls conserve energy trio by trio to round-off, before any step in time.
Time: third-order Runge-Kutta with implicit viscosity (Spalart, Moser & Rogers 1991).
The mean U(y), W(y) is the wave (0, 0), expanded in chi and stepped with the rest.
A frame moving at speed c along x carries the grid (larger steps); fields are stored in it, `offset` = int c dt.
"""
from __future__ import annotations

import ctypes
import hashlib
import os
import subprocess
import tempfile
from pathlib import Path

import numpy as np

SRC = Path(__file__).with_name("_chdns.cpp")
FLAGS = ["-O3", "-march=native", "-fopenmp", "-fPIC", "-shared", "-std=c++17", "-fno-fast-math"]
GAMMA, ZETA = (8 / 15, 5 / 12, 3 / 4), (0.0, -17 / 60, -5 / 12)
ALPHA, BETA = (29 / 96, -3 / 40, 1 / 6), (37 / 160, 5 / 24, 1 / 6)
_LIB = None
_I, _D, _P = ctypes.c_int64, ctypes.c_double, ctypes.c_void_p


def library():
    """compile once per machine into $TURBMOM_BUILD_DIR or ~/.cache/turbmom, then load"""
    global _LIB
    if _LIB is not None:
        return _LIB
    cpu = next((ln for ln in open("/proc/cpuinfo") if ln.startswith("flags")), "") if os.path.exists("/proc/cpuinfo") else ""
    h = hashlib.sha256(SRC.read_bytes() + " ".join(FLAGS).encode() + cpu.encode()).hexdigest()[:16]
    out = Path(os.environ.get("TURBMOM_BUILD_DIR", Path.home() / ".cache" / "turbmom")) / f"chdns_{h}.so"
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(suffix=".so", dir=out.parent)
        os.close(fd)
        r = subprocess.run([os.environ.get("CXX", "g++"), *FLAGS, str(SRC), "-o", tmp], capture_output=True, text=True)
        if r.returncode:
            os.unlink(tmp)
            raise RuntimeError(f"building {SRC.name} failed:\n{r.stderr}")
        os.replace(tmp, out)
    os.environ.setdefault("OMP_WAIT_POLICY", "passive")                       # waiting threads sleep: two jobs on one machine don't stall
    lib = ctypes.CDLL(str(out))
    lib.chdns_plan.restype, lib.chdns_plan.argtypes = _P, [_I] * 5
    lib.chdns_free.restype, lib.chdns_free.argtypes = None, [_P]
    lib.chdns_cross.restype = _D
    lib.chdns_cross.argtypes = [_P, _P, _P, _P, _D, _P, _D, _I, _P, _P]
    for f in (lib.chdns_to_physical, lib.chdns_to_spectral):
        f.restype, f.argtypes = None, [_P, _P, _P]
    lib.chdns_synth.restype, lib.chdns_synth.argtypes = None, [_I] * 5 + [_P] * 7
    lib.chdns_project.restype, lib.chdns_project.argtypes = None, [_I] * 5 + [_P] * 6
    lib.chdns_advance.restype = None
    lib.chdns_advance.argtypes = [ctypes.c_int, _I, _I, _I, _P, _P, _P, _P, _D, _D, _D, _D, _P, _D, _P, _D, _P]
    _LIB = lib
    return lib


def _p(a):
    return None if a is None else a.ctypes.data


class Basis:
    """psi (nv of them), chi (ne), at any points y; Gauss points and weights; mass matrices as bands"""

    def __init__(self, N, nq):
        if nq % 2 or 2 * nq < 3 * N:
            raise ValueError("nq must be even and at least 1.5 N")
        self.N, self.nq, self.nv, self.ne = N, nq, N - 3, N - 2
        self.y, self.w = np.polynomial.legendre.leggauss(nq)
        self.y = 0.5 * (self.y - self.y[::-1])
        self.w = 0.5 * (self.w + self.w[::-1])
        t = self.at(self.y)
        self.psi, self.dpsi, self.ddpsi, self.chi, self.dchi = t
        band = lambda f: np.stack([np.r_[np.zeros(2 * h), np.einsum("qj,qj,q->j", f[:, 2 * h:], f[:, :f.shape[1] - 2 * h], self.w)]  # noqa: E731
                                   for h in range(3)])
        self.Mv, self.Dv, self.Me = band(self.psi), band(self.dpsi), band(self.chi)
        self.Dv[2] = 0.0
        self.Me[2] = 0.0
        self.De = np.zeros_like(self.Me)
        up = slice(nq // 2, None)
        self.tab = np.concatenate([f[up][:, par::2].ravel() for f in t for par in (0, 1)])
        self.tabT = np.concatenate([(f[up][:, par::2] * self.w[up, None]).T.ravel() for f in t[:2] + t[3:4] for par in (0, 1)])
        self.Mchi = (self.chi * self.w[:, None]).T @ self.chi
        self.int_chi = self.w @ self.chi

    def at(self, y):
        """psi, psi', psi'', chi, chi' at the points y, arrays [point, j]"""
        y = np.asarray(y, float)
        L = np.polynomial.legendre.legvander(y, self.N + 1)
        j = np.arange(self.nv)
        c = 1 / np.sqrt(2.0 * (2 * j + 3) ** 2 * (2 * j + 5))
        psi = c * (L[:, j] - 2 * (2 * j + 5) / (2 * j + 7) * L[:, j + 2] + (2 * j + 3) / (2 * j + 7) * L[:, j + 4])
        i = np.arange(self.ne)
        chi = (L[:, i] - L[:, i + 2]) / np.sqrt(4 * i + 6)
        dchi = -np.sqrt(i + 1.5) * L[:, i + 1]
        dpsi = -(L[:, j + 1] - L[:, j + 3]) / np.sqrt(4 * j + 10)
        return [psi, dpsi, np.sqrt(j + 2.5) * L[:, j + 2], chi, dchi]


def _good(n, multiple=1):
    """the next length 2^a 3^b 5^c that is a multiple of `multiple`"""
    while True:
        m = n
        for r in (2, 3, 5):
            while m % r == 0:
                m //= r
        if m == 1 and n % multiple == 0:
            return n
        n += 1


class Channel:
    def __init__(self, Re_tau, Lx, Lz, Kx, Kz, N, nq=None, push=1.0, flux=None, frame=0.0, Mx=None, Mz=None):
        """Waves kx = 0..Kx times 2 pi/Lx, kz = -Kz..Kz times 2 pi/Lz; v of degree N in y.
        push: the fixed G.  flux: hold int U dy at this value instead, G then follows.  frame: speed c of the grid."""
        self.par = dict(Re_tau=float(Re_tau), Lx=float(Lx), Lz=float(Lz), Kx=int(Kx), Kz=int(Kz), N=int(N))
        self.nu, self.Lx, self.Lz, self.Kx, self.Kz = 1.0 / Re_tau, float(Lx), float(Lz), int(Kx), int(Kz)
        self.G, self.flux, self.frame = float(push), flux, float(frame)
        self.nx, self.nz = Kx + 1, 2 * Kz + 1
        self.basis = B = Basis(N, nq or 2 * -(-3 * N // 4))
        self.nq, self.nv, self.ne, self.y, self.w = B.nq, B.nv, B.ne, B.y, B.w
        self.Mx, self.Mz = Mx or _good(3 * Kx + 1), Mz or _good(3 * Kz + 1, 16)
        self.lib = library()
        self.plan = self.lib.chdns_plan(self.nx, self.nz, self.nq, self.Mx, self.Mz)
        if not self.plan:
            raise ValueError("Mx, Mz must be 2^a 3^b 5^c, Mz a multiple of 16, and large enough for the 3/2 rule")
        self.kx = 2 * np.pi / self.Lx * np.arange(self.nx)
        self.l = np.r_[np.arange(Kz + 1), np.arange(-Kz, 0)]                   # noqa: E741
        self.kz = 2 * np.pi / self.Lz * self.l
        self.k2 = self.kz[:, None] ** 2 + self.kx[None, :] ** 2
        self.weight = np.where(np.arange(self.nx) == 0, 1.0, 2.0)[None, :]     # <f g> = sum weight Re(f g*)
        s = (self.nz, self.nx)
        self.a, self.b = np.zeros((self.nv, *s), complex), np.zeros((self.ne, *s), complex)
        self.U, self.W = np.zeros(self.ne), np.zeros(self.ne)                  # mean, coefficients of chi, wall frame
        self.t = self.offset = 0.0
        self.steps = 0
        self.uh, self.oh, self.H = (np.zeros((3, self.nq, *s), complex) for _ in range(3))
        self._N = [[np.zeros_like(self.a), np.zeros_like(self.b)] for _ in range(2)]
        self.dy = np.gradient(self.y)
        self.classes = None
        self.speed = 0.0

    def __del__(self):
        if getattr(self, "plan", None):
            self.lib.chdns_free(self.plan)
            self.plan = None

    # ---- the pieces of one right-hand side ------------------------------------------------------------------------
    def synth(self, a=None, b=None, U=None, W=None, frame=None):
        """fill uh, oh [3, nq, nz, nx]: velocity (in the moving frame) and vorticity amplitudes at the Gauss points"""
        a, b, U, W = (x if x is not None else y for x, y in ((a, self.a), (b, self.b), (U, self.U), (W, self.W)))
        B = self.basis
        self.lib.chdns_synth(self.nx, self.nz, self.nq, self.nv, self.ne, _p(B.tab), _p(self.kx), _p(self.kz), _p(a), _p(b),
                             _p(self.uh), _p(self.oh))
        self.uh[0, :, 0, 0] = B.chi @ U - (self.frame if frame is None else frame)
        self.uh[2, :, 0, 0] = B.chi @ W
        self.oh[0, :, 0, 0] = B.dchi @ W
        self.oh[2, :, 0, 0] = -(B.dchi @ U)
        return self.uh, self.oh

    def cross(self, uh, oh, H):
        """the exact term u x omega, or its weighted version if set_classes was called.  Returns the grid speed."""
        c = self.classes
        return self.lib.chdns_cross(self.plan, _p(uh), _p(oh), _p(H), self.Lx / self.Mx, _p(self.dy), self.Lz / self.Mz,
                                    0 if c is None else c[1].shape[0], None if c is None else _p(c[0]), None if c is None else _p(c[1]))

    def set_classes(self, cls=None, weight=None):
        """cls[nz, nx]: integer class of every wave (the mean is cls[0, 0]); weight[n, n, n]: factor on every trio by the classes
        of its three waves.  It must not depend on the order of the three, or energy is no longer conserved.  None: exact."""
        if cls is None:
            self.classes = None
            return
        cls, weight = np.ascontiguousarray(cls, np.int32), np.ascontiguousarray(weight, float)
        n = weight.shape[0]
        if cls.shape != (self.nz, self.nx) or weight.shape != (n, n, n) or cls.min() < 0 or cls.max() >= n:
            raise ValueError("cls must be [nz, nx] with values 0..n-1, weight [n, n, n]")
        perms = [weight.transpose(p) for p in ((0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0))]
        if not all(np.allclose(weight, p, rtol=1e-12, atol=0) for p in perms):
            raise ValueError("weight must not depend on the order of the three classes")
        weight = np.ascontiguousarray(np.sort(perms, 0).mean(0))               # the same bits in every order
        if not np.array_equal(cls[1:, 0], cls[:0:-1, 0]):
            raise ValueError("a wave and its mirror (kx = 0, +-kz) must have the same class")
        m = cls[0, 0]
        if self.frame and any(weight[m, c, c] != 1 for c in range(n)):
            raise ValueError("the mean carries some class with a weight other than 1: use frame=0")
        self.classes = (cls, weight)

    def project(self, H, out):
        """force amplitudes H at the Gauss points -> right-hand sides (Na, Nb), and those of the mean (x, z)"""
        B = self.basis
        self.lib.chdns_project(self.nx, self.nz, self.nq, self.nv, self.ne, _p(B.tabT), _p(self.kx), _p(self.kz), _p(H), _p(out[0]), _p(out[1]))
        return (B.chi * self.w[:, None]).T @ H[0, :, 0, 0].real, (B.chi * self.w[:, None]).T @ H[2, :, 0, 0].real

    def advance(self, kind, c, al, bt, g, N, zt=0.0, No=None, keep=1.0):
        B = self.basis
        M, D, n = (B.Mv, B.Dv, self.nv) if kind == 0 else (B.Me, B.De, self.ne)
        self.lib.chdns_advance(kind, self.nx, self.nz, n, _p(M), _p(D), _p(self.kx), _p(self.kz), self.nu, al, bt, g, _p(N), zt, _p(No), keep, _p(c))

    # ---- time ------------------------------------------------------------------------------------------------------
    def step(self, dt=None, cfl=None, dt_max=np.inf, nonlinear=None):
        """one step.  Give dt, or cfl (then dt = cfl / max(|u|/dx + |v|/dy + |w|/dz), at most dt_max).
        nonlinear(sim, uh, oh, H): your own term; fill H and return the grid speed (or None).  Default: sim.cross."""
        B = self.basis
        old = None
        for i in range(3):
            self.synth()
            sp = (nonlinear(self, self.uh, self.oh, self.H) if nonlinear else self.cross(self.uh, self.oh, self.H))
            if i == 0:
                self.speed = sp or 0.0
                if dt is None:
                    dt = min(cfl / self.speed if self.speed else np.inf, dt_max)
                if not np.isfinite(dt):
                    raise FloatingPointError("no finite time step: the run has blown up or no dt was given")
            new = self._N[i % 2]
            f = self.project(self.H, new)
            prev = self._N[1 - i % 2]
            for kind, c in ((0, self.a), (1, self.b)):
                self.advance(kind, c, ALPHA[i] * dt, BETA[i] * dt, GAMMA[i] * dt, new[kind], ZETA[i] * dt, prev[kind] if i else None)
            S = B.Mchi + BETA[i] * dt * self.nu * np.eye(self.ne)
            fx = f[0] + (self.G * B.int_chi if self.flux is None else 0)
            r = [B.Mchi @ m - ALPHA[i] * dt * self.nu * m + dt * (GAMMA[i] * n + (ZETA[i] * o if i else 0))
                 for m, n, o in ((self.U, fx, old and old[0]), (self.W, f[1], old and old[1]))]
            sol = np.linalg.solve(S, np.stack([*r, dt * (GAMMA[i] + ZETA[i]) * B.int_chi], 1))
            self.U, self.W = sol[:, 0].copy(), sol[:, 1].copy()
            if self.flux is not None:
                self.G = (self.flux - B.int_chi @ self.U) / (B.int_chi @ sol[:, 2])
                self.U += self.G * sol[:, 2]
            old = (fx, f[1])
        for c in (self.a, self.b):                                             # the field is real: a(-kz) = conj a(kz) at kx = 0
            K = self.Kz
            m = 0.5 * (c[:, 1:K + 1, 0] + np.conj(c[:, :K:-1, 0]))
            c[:, 1:K + 1, 0], c[:, :K:-1, 0] = m, np.conj(m)
        self.t += dt
        self.offset += self.frame * dt
        self.steps += 1
        return dt

    # ---- readings --------------------------------------------------------------------------------------------------
    def energy_by_wave(self, a=None, b=None):
        """(energy, viscous loss) of every wave, volume averages over the gap; sum(weight * ...) gives <u_i u_i>/2 and its loss"""
        a, b = self.a if a is None else a, self.b if b is None else b
        B, k2 = self.basis, np.where(self.k2 == 0, 1, self.k2)

        def quad(M, c):
            s = np.einsum("j,jlm->lm", M[0], np.abs(c) ** 2)
            for h in (1, 2):
                s = s + 2 * np.einsum("j,jlm->lm", M[h, 2 * h:], (c[2 * h:] * np.conj(c[:-2 * h])).real)
            return s
        Ma, Da, Ia = quad(B.Mv, a), quad(B.Dv, a), np.sum(np.abs(a) ** 2, 0)
        Mb, Ib = quad(B.Me, b), np.sum(np.abs(b) ** 2, 0)
        return 0.25 * (Ma + (Da + Mb) / k2), 0.5 * self.nu * ((Ia + Ib) / k2 + 2 * Da + k2 * Ma + Mb)

    def mean(self, y=None):
        """y, U, dU/dy, W in the wall frame"""
        chi, dchi = (self.basis.chi, self.basis.dchi) if y is None else self.basis.at(y)[3:]
        return self.y if y is None else y, chi @ self.U, dchi @ self.U, chi @ self.W

    def summary(self):
        """volume averages: fluctuation energy k, its loss eps, loss of the mean, work of the push, both wall stresses"""
        e, d = self.energy_by_wave()
        _, _, dU, _ = self.mean(np.array([-1.0, 1.0]))
        return dict(t=self.t, k=float((self.weight * e).sum()), eps=float((self.weight * d).sum()),
                    eps_mean=float(0.5 * self.nu * (self.U @ self.U + self.W @ self.W)), Ub=float(0.5 * self.basis.int_chi @ self.U),
                    work=float(self.G * 0.5 * self.basis.int_chi @ self.U), Em=float(0.25 * (self.U @ self.basis.Mchi @ self.U + self.W @ self.basis.Mchi @ self.W)),
                    wall_low=float(self.nu * dU[0]), wall_up=float(-self.nu * dU[1]), speed=float(self.speed))

    def to_physical(self, h):
        """amplitudes [nq, nz, nx] -> values [nq, Mz, Mx]"""
        h, f = np.ascontiguousarray(h, complex), np.empty((self.nq, self.Mz, self.Mx))
        self.lib.chdns_to_physical(self.plan, _p(h), _p(f))
        return f

    def to_spectral(self, f):
        f, h = np.ascontiguousarray(f, float), np.empty((self.nq, self.nz, self.nx), complex)
        self.lib.chdns_to_spectral(self.plan, _p(f), _p(h))
        return h

    # ---- start, save, load -----------------------------------------------------------------------------------------
    def set_mean(self, fun):
        """mean U(y) from a function that vanishes on the walls"""
        self.U = np.linalg.solve(self.basis.Mchi, (self.basis.chi * self.w[:, None]).T @ fun(self.y))

    def add_noise(self, size, seed, kmax=6):
        """random v and eta on the lowest waves, rms velocity about `size`; the same waves get the same numbers on every grid"""
        r = np.random.default_rng(seed)
        z = r.standard_normal((2, 6, 2 * kmax + 1, kmax + 1, 2)) @ np.array([1, 1j])
        a, b = np.zeros_like(self.a), np.zeros_like(self.b)
        for l in range(-kmax, kmax + 1):                                       # noqa: E741
            for m in range(kmax + 1):
                if (m or l > 0) and m <= self.Kx and abs(l) <= self.Kz:
                    a[:6, l, m], b[:6, l, m] = z[0, :, l, m], z[1, :, l, m]
                    if m == 0:
                        a[:6, -l, 0], b[:6, -l, 0] = np.conj(z[0, :, l, 0]), np.conj(z[1, :, l, 0])
        for c, kw in ((a, dict(b=0 * b)), (b, dict(a=0 * a))):                 # equal energy in v and in eta
            e = (self.weight * self.energy_by_wave(**(dict(a=c) if c is a else dict(b=c)), **kw)[0]).sum()
            c *= size * np.sqrt(0.75 / e)
        self.a += a
        self.b += b

    def save(self, path, single=False):
        """all of the state.  Double precision resumes bit for bit; single=True is for snapshots (half the size)"""
        t = np.complex64 if single else complex
        tmp = str(path) + ".tmp.npz"
        np.savez(tmp, a=self.a.astype(t), b=self.b.astype(t), U=self.U, W=self.W, G=self.G, t=self.t, offset=self.offset, steps=self.steps,
                 frame=self.frame, flux=np.nan if self.flux is None else self.flux, **self.par)
        os.replace(tmp, path)

    def load(self, path):
        """state from a file; another set of waves or another N is fine: shared ones are copied, new ones start at zero"""
        with np.load(path) as f:
            for k in ("Re_tau", "Lx", "Lz"):
                if float(f[k]) != self.par[k]:
                    print(f"note: the file has {k} = {float(f[k])}, this run {self.par[k]}")
            Kx, Kz = min(int(f["Kx"]), self.Kx), min(int(f["Kz"]), self.Kz)
            ls = np.arange(-Kz, Kz + 1)
            for name in ("a", "b"):
                src, dst = f[name], getattr(self, name)
                n = min(len(src), len(dst))
                dst[:] = 0
                dst[np.ix_(range(n), ls, range(Kx + 1))] = src[np.ix_(range(n), ls, range(Kx + 1))]
            for name in ("U", "W"):
                v = np.zeros(self.ne)
                n = min(self.ne, len(f[name]))
                v[:n] = f[name][:n]
                setattr(self, name, v)
            self.t, self.offset, self.steps = float(f["t"]), float(f["offset"]), int(f["steps"])
            if self.flux is None:
                self.G = float(f["G"])
        return self


def from_file(path, **kw):
    """a Channel with the grid, viscosity and frame of a saved state; kw replaces any of them"""
    with np.load(path) as f:
        p = {k: f[k].item() for k in ("Re_tau", "Lx", "Lz", "Kx", "Kz", "N", "frame")}
    p.update(kw)
    return Channel(**p).load(path)
