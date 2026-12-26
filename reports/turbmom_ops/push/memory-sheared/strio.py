"""Trio reading in the moving frame, with shear. After Dashiell's trio.py (branch claude/push-memory-measured, cd52fbd), in coordinates that move with the mean flow.
Base flow and nudges are carried back to the particles' starting points: u_L(a,t) = u(X), du_L = du(X) + dX . grad u(X). Made perpendicular to the present wave k(t) of the label, signed by label, read with reading3
(couplings at the present waves). Label grid N/2 points a side: legs below N/4."""
import numpy as np
from srun import Path


class Trios(Path):
    def __init__(self, b, m, minus=False):
        super().__init__(b); self.m, self.minus = m, minus; self.dX = np.zeros((m,) + self.X.shape); n = self.n; self.i = np.r_[0:n // 2, b.N - n // 2:b.N]; self.ok = (np.abs(self.kk) < n // 2).all(0)

    def advance(self, u, tang, h, minus=None):
        """minus: a field left out of the legs, not of the carrying (gate only)"""
        b = self.b; k = b.k0; F = list(u) + [1j * k[j] * u[i] for i in range(3) for j in range(3)] + [c for d in tang for c in d] + (list(minus) if minus is not None else [])
        A = np.concatenate([self.at(np.stack(F[i:i + 15])) for i in range(0, len(F), 15)]); U, J = A[:3], A[3:12].reshape(3, 3, -1); D = A[12:12 + 3 * self.m].reshape(self.m, 3, -1) + np.einsum("ijp,mjp->mip", J, self.dX)
        self.vel = (U if minus is None else U - A[-3:], D); W, Y = U.copy(), D.copy(); st = b.S * b.t; W[b.a] -= st * U[b.b_]; Y[:, b.a] -= st * D[:, b.b_]; old = self.old; self.old = (W, Y)
        if h: f, g = (1.0, 0.0) if old is None else (1.5, -0.5); old = old or (W, Y); self.X = self.X + h * (f * W + g * old[0]); self.dX = self.dX + h * (f * Y + g * old[1])

    def full(self, v):
        s = self.spec(v) * self.ok; o = np.zeros((3,) + self.b.k2.shape, self.b.ct); o[np.ix_(range(3), self.i, self.i, range(self.n // 2 + 1))] = s; return np.where(self.b.keep, o, 0)

    def read(self, cl, sg):
        u = self.full(self.vel[0]); return [self.b.reading3(c, z * u, z * self.full(d)) for c, z, d in zip(cl, sg, self.vel[1])]


def window(b, cl, u, tang, sg, S, plane, kicks, nlag, every, dt, minus=None):
    """trio answers of one run: [lag, nudge, (energy, direction, tensor)]"""
    b.setup(S, *plane); p = Trios(b, len(cl)); tang = list(tang); F = []; m = None if minus is None else [minus]
    for i in range(nlag * every + 1):
        if i % 2 == 0:
            p.advance(u, tang[:len(cl)], 0 if i == nlag * every else 2 * dt, None if m is None else m[0])
            if i % every == 0: F.append(p.read(cl, sg))
        if i < nlag * every:
            k = None if kicks is None else kicks[i]
            if m is not None: t0 = b.t; m[0], _x = b.step(m[0], [], dt, k); b.at_time(t0)
            u, tang = b.step(u, tang, dt, k)
    return {"F": np.array(F)}, u
