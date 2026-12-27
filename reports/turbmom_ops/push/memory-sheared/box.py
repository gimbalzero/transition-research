"""Copied unchanged but for this line from ../memory-measured/box.py (Dashiell, branch claude/push-memory-measured).
Steady stirred box turbulence without mean flow, with exact linear nudges (tangent fields) and fluid particles.
du/dt = P(u x curl u) + nu lap u + f,  f white in time, solenoidal, round, on |k| <= KF, mean power EPS.  Box 2 pi, waves |k| <= N/3 (sphere).
A nudge is a small change du of the field at one moment; it obeys the linearised equation with the same f, so it is exact and has no size.
Classes of trios (all legs of a trio are nudged, so a nudge keeps energy trio by trio):
   L: two legs in H=[5,12.7), one in [1,2.5)   M: one in [2.5,5)   E (like-sized): all three in H   S: one leg in A=[5,8), two in [16,32)
A signed nudge z N_C(z u, z u), read as F_C(z u) with the same random signs z, keeps only what a trio does to itself: its own sign squares to one,
energy changes and one trio's effect on another average to zero over the signs.
Reading F_C: energy per time that class C hands to B=[8,12.7) (L, M, E) or to [16,32) (S)."""
import numpy as np
from scipy import fft as sfft

EPS, KF = 1.0, 2.5
EDGE = {"Q1": (0.5, 2.5), "Q2": (2.5, 5.0), "A": (5.0, 8.0), "B": (8.0, 12.7), "H": (5.0, 12.7), "S": (16.0, 32.0)}
CLASSES = ("L", "M", "E", "S")
G3, Z3 = (8 / 15, 5 / 12, 3 / 4), (0.0, -17 / 60, -5 / 12)


class Box:
    def __init__(self, N, nu, dtype=np.float32):
        self.N, self.nu, self.rt = N, nu, dtype
        self.ct = np.complex64 if dtype == np.float32 else np.complex128
        f = np.fft.fftfreq(N, 1 / N)
        kz, ky, kx = np.meshgrid(f, f, np.arange(N // 2 + 1), indexing="ij")
        self.k = np.stack([kx, ky, kz]).astype(dtype)
        k2 = kx**2 + ky**2 + kz**2
        self.k2 = k2.astype(dtype)
        self.keep = (k2 <= (N / 3) ** 2) & (k2 > 0)
        self.ik2 = np.where(self.keep, 1 / np.where(k2 > 0, k2, 1), 0).astype(dtype)
        self.w = np.where((kx == 0), 1.0, 2.0)                                   # weight of the stored half
        kk = np.sqrt(k2)
        self.band = {n: self.keep & (kk >= a) & (kk < b) for n, (a, b) in EDGE.items()}
        self.kf = self.keep & (kk <= KF)
        self.idx = np.nonzero(self.kf)
        self.visc = {}

    # transforms: physical u(x) = sum_k u_k exp(ikx)
    def phys(self, a):
        return sfft.irfftn(a, s=(self.N,) * 3, axes=(-3, -2, -1), norm="forward")

    def spec(self, a):
        return sfft.rfftn(a, axes=(-3, -2, -1), norm="forward", overwrite_x=True)

    def curl(self, u):
        k = self.k
        return 1j * np.stack([k[1] * u[2] - k[2] * u[1], k[2] * u[0] - k[0] * u[2], k[0] * u[1] - k[1] * u[0]])

    def proj(self, a):
        d = (self.k * a).sum(0) * self.ik2
        return np.where(self.keep, a - self.k * d, 0).astype(self.ct)

    @staticmethod
    def cross(a, b):
        return np.stack([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]])

    def pair(self, u):
        return self.phys(u), self.phys(self.curl(u).astype(self.ct))

    def rhs(self, u, tang):
        """nonlinear terms of the base and of every tangent field"""
        U, W = self.pair(u)
        out = [self.proj(self.spec(self.cross(U, W)))]
        for d in tang:
            D, V = self.pair(d)
            out.append(self.proj(self.spec(self.cross(U, V) + self.cross(D, W))))
        return out

    def B(self, a, b):
        """symmetric: B(u,u) = P(u x curl u), a and b spectral"""
        A, Wa = self.pair(a)
        C, Wb = (A, Wa) if a is b else self.pair(b)
        return self.proj(self.spec(0.5 * (self.cross(A, Wb) + self.cross(C, Wa))))

    def ip(self, a, b):
        """mean over the box of a.b"""
        return float((self.w * (np.conj(a) * b).real.sum(0)).sum(dtype=np.float64))

    def cut(self, u, n):
        return np.where(self.band[n], u, 0)

    # classes
    def nudge(self, c, u):
        X = self.cut(u, "H")
        if c == "E":
            return self.cut(self.B(X, X), "H")
        if c == "S":
            a, s = self.cut(u, "A"), self.cut(u, "S")
            return self.cut(self.B(s, s), "A") + 2 * self.cut(self.B(a, s), "S")
        q, n = (self.cut(u, "Q1"), "Q1") if c == "L" else (self.cut(u, "Q2"), "Q2")
        return 2 * self.cut(self.B(X, q), "H") + self.cut(self.B(X, X), n)

    def reading(self, c, u, d=None):
        """F_C(u), or its first-order change under d"""
        if c == "S":
            legs, out = ("A", "S"), "S"
        elif c == "E":
            legs, out = ("H", "H"), "B"
        else:
            legs, out = ("H", "Q1" if c == "L" else "Q2"), "B"
        m = 1 if c == "E" else 2
        a, b = self.cut(u, legs[0]), self.cut(u, legs[1])
        a, b = (a, a) if c == "E" else (a, b)
        N = self.B(a, b)
        if d is None:
            return m * self.ip(self.cut(u, out), N)
        da, db = self.cut(d, legs[0]), self.cut(d, legs[1])
        dN = 2 * self.B(da, a) if c == "E" else self.B(da, b) + self.B(a, db)
        return m * (self.ip(self.cut(d, out), N) + self.ip(self.cut(u, out), dN))

    # signed nudges: a random sign z on every wave, the same for k and -k; a trio gets z_k z_p z_q in the nudge and again in the reading
    def signs(self, rng):
        z = rng.standard_normal(self.k2.shape); p = z[..., 0]; z[..., 0] = p + np.roll(p[::-1, ::-1], 1, axis=(0, 1))
        return np.where(z >= 0, 1, -1).astype(self.rt)

    def signed(self, c, u, z):
        return z * self.nudge(c, z * u)

    # stirring and steps
    def noise(self, rng, dt):
        n = len(self.idx[0])
        z = rng.standard_normal((2, 3, n))
        f = np.zeros((3,) + self.k2.shape, self.ct)
        f[(slice(None),) + self.idx] = z[0] + 1j * z[1]
        f = self.real_plane(self.proj(f))
        return f

    def real_plane(self, f):
        """makes the kx = 0 plane that of a real field"""
        p = f[..., 0]
        q = np.conj(np.roll(p[:, ::-1, ::-1], 1, axis=(1, 2)))
        f[..., 0] = (p + q) / np.sqrt(2)
        return f

    def noise_norm(self):
        """mean of <f.f>/2 for one draw, by its exact expectation: 2 directions, 2 real numbers of variance 1 for each wave"""
        return 0.5 * float((self.w * self.kf).sum()) * 4

    def factor(self, h):
        h = round(float(h), 12)
        if h not in self.visc:
            self.visc[h] = np.exp(-self.nu * self.k2 * h).astype(self.rt)
        return self.visc[h]

    def step(self, u, tang, dt, rng):
        """third-order Runge-Kutta, viscosity exact; the kick of the stirring at the end acts on the base only (tangents feel it through the base)"""
        fs, old = [u] + list(tang), None
        for g, z in zip(G3, Z3):
            new = self.rhs(fs[0], fs[1:])
            e = self.factor((g + z) * dt)
            for i in range(len(fs)):
                a = fs[i] + (g * dt) * new[i]
                if old is not None:
                    a = a + (z * dt) * old[i]
                fs[i] = (a * e).astype(self.ct)
            old = [n * e for n in new]
        if rng is not None:
            fs[0] = fs[0] + self.noise(rng, dt) * self.rt(np.sqrt(EPS * dt / self.noise_norm()))
        return fs[0], fs[1:]

    def random(self, rng, spectrum):
        """round Gaussian field; spectrum(k) = energy per wave number"""
        x = rng.standard_normal((3,) + (self.N,) * 3).astype(self.rt)
        a = self.proj(self.spec(x))
        k = np.sqrt(np.maximum(self.k2, 1))
        amp = np.sqrt(spectrum(k) / k**2) * self.keep
        a = (a * amp).astype(self.ct)
        return a

    def energy(self, u):
        return 0.5 * self.ip(u, u)

    def eps(self, u):
        return self.nu * float((self.w * self.k2 * (np.abs(u) ** 2).sum(0)).sum(dtype=np.float64))
