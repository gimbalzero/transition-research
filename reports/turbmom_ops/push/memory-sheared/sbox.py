"""Uniform shear switched on in Dashiell's box: U_a = S x_b, in coordinates that move with it, so the box stays periodic and nothing is ever remeshed.
A wave keeps its label k0; its present wave is k(t) = k0 - S t k0_a e_b.  Trios of labels stay trios.
du/dt = P_k(u x curl u) - S u_b e_a + 2 k k_a S u_b / k^2 - nu k^2 u + f, with k = k(t).  Tangent fields obey the linearised equation.
Bands, classes, signs and the cut at N/3 go by label, i.e. by the size at birth.  Directional readings use the label too: w = 2 k0_a k0_b / k0^2."""
import numpy as np
from box import Box, EPS, G3, Z3
C3 = (0.0, 8 / 15, 2 / 3)                                                        # times of the three stages


class SBox(Box):
    def __init__(self, N, nu, dtype=np.float32, nonlinear=True):
        super().__init__(N, nu, dtype); self.k0, self.k20 = self.k.copy(), self.k2.copy(); self.nonlinear = nonlinear; self.setup(0.0, 0, 1)

    def setup(self, S, a, b):
        self.S, self.a, self.b_ = float(S), a, b; self.w2 = (2 * self.k0[a] * self.k0[b] / np.maximum(self.k20, 1)).astype(self.rt); self.at_time(0.0)

    def at_time(self, t):
        self.t = t; k = self.k0.copy(); k[self.b_] = (self.k0[self.b_].astype(np.float64) - self.S * t * self.k0[self.a]).astype(self.rt)
        self.k = k; self.k2 = (k.astype(np.float64)**2).sum(0).astype(self.rt); self.ik2 = np.where(self.keep, 1 / np.where(self.k2 > 0, self.k2, 1), 0).astype(self.rt)

    def linear(self, u):
        """shear and its pressure, without viscosity"""
        v = self.rt(self.S) * u[self.b_]; r = (2 * self.k * (self.k[self.a] * v * self.ik2)).astype(self.ct); r[self.a] -= v
        return r

    def rhs(self, u, tang):
        out = super().rhs(u, tang) if self.nonlinear else [0 * q for q in [u] + list(tang)]
        return [n + self.linear(q) for n, q in zip(out, [u] + list(tang))] if self.S else out

    def decay(self, t0, t1):
        """exp(-nu int k^2 dt), exact"""
        kb, ka = self.k0[self.b_].astype(np.float64), self.k0[self.a].astype(np.float64); S = self.S
        I = self.k20 * (t1 - t0) - S * ka * kb * (t1**2 - t0**2) + S * S * ka**2 * (t1**3 - t0**3) / 3
        return np.exp(-self.nu * I).astype(self.rt)

    def step(self, u, tang, dt, xi):
        """as Box.step; xi = raw random numbers of the kick (label space), made perpendicular to the present wave; None = no kick"""
        t0 = self.t; fs, old = [u] + list(tang), None; ends = (C3[1] * dt, C3[2] * dt, dt)
        for i, (g, z) in enumerate(zip(G3, Z3)):
            if self.S: self.at_time(t0 + C3[i] * dt)
            new = self.rhs(fs[0], fs[1:]); e = self.decay(t0 + C3[i] * dt, t0 + ends[i]) if self.S else self.factor(ends[i] - C3[i] * dt)
            for j in range(len(fs)):
                q = fs[j] + (g * dt) * new[j]
                if old is not None: q = q + (z * dt) * old[j]
                fs[j] = (q * e).astype(self.ct)
            old = [n * e for n in new]
        if self.S: self.at_time(t0 + dt); fs = [self.proj(q) for q in fs]
        else: self.t = t0 + dt
        if xi is not None:
            f = np.zeros((3,) + self.k2.shape, self.ct); f[(slice(None),) + self.idx] = xi[0] + 1j * xi[1]
            fs[0] = fs[0] + self.real_plane(self.proj(f)) * self.rt(np.sqrt(EPS * dt / self.noise_norm()))
        return fs[0], fs[1:]

    def draw(self, rng):
        return rng.standard_normal((2, 3, len(self.idx[0])))

    # readings: energy handed to the output shell (0), the same weighted by direction (1), and the product with the gradient's strain (2)
    def views(self, x, y):
        """sum over waves of x.y; of w x.y; of x_a y_b + x_b y_a"""
        q = self.w * (np.conj(x) * y).real.sum(0); a, b = self.a, self.b_
        r = self.w * ((np.conj(x[a]) * y[b]).real + (np.conj(x[b]) * y[a]).real)
        return np.array([q.sum(dtype=np.float64), (q * self.w2).sum(dtype=np.float64), r.sum(dtype=np.float64)])

    def reading3(self, c, u, d=None):
        legs, out = (("A", "S"), "S") if c == "S" else (("H", "H"), "B") if c == "E" else (("H", "Q1" if c == "L" else "Q2"), "B")
        m = 1 if c == "E" else 2; a, b = self.cut(u, legs[0]), self.cut(u, legs[1]); a, b = (a, a) if c == "E" else (a, b)
        N = self.B(a, b)
        if d is None: return m * self.views(self.cut(u, out), N)
        da, db = self.cut(d, legs[0]), self.cut(d, legs[1]); dN = 2 * self.B(da, a) if c == "E" else self.B(da, b) + self.B(a, db)
        return m * (self.views(self.cut(d, out), N) + self.views(self.cut(u, out), dN))
