"""Trio reading in the moving frame. The base flow and every signed nudge are carried back to the particles' starting points (labels = place at the nudge),
the nudge with its own shift of the paths: u_L(a, t) = u(X(a, t), t), du_L = du(X) + dX . grad u(X). Freed of divergence, signed wave by wave in label space, read with F_C.
The label grid has N/2 points a side, so legs stay below N/4: S is cut to 16 <= |k| < 23.5 everywhere (N >= 96). The product is taken on the full grid, so nothing folds back."""
import numpy as np
import box, theory
from box import Box
from run import Path
STOP = 23.5
box.EDGE["S"] = (16.0, STOP); theory.SHELLS[5] = (16.0, STOP); theory.SHELLS[6] = (STOP, 1e9)


class Trios(Path):
    """particles once, and one path shift for each nudge"""
    def __init__(self, b, m, minus=None):
        """minus: a field left out of the legs (used by the check only)"""
        super().__init__(b); self.minus = minus; self.dX = np.zeros((m,) + self.X.shape); n = self.n
        self.i = np.r_[0:n // 2, b.N - n // 2:b.N]; self.ok = (np.abs(self.kk) < n // 2).all(0)

    def advance(self, u, tang, h):
        """as Path.advance, for several nudges; h = 0 only refreshes the values"""
        k = self.b.k; U = self.at(u); J = self.at(np.stack([1j * k[j] * u[i] for i in range(3) for j in range(3)])).reshape(3, 3, -1)
        now = (U, np.stack([self.at(d) for d in tang]) + np.einsum("ijp,mjp->mip", J, self.dX)); old = self.old or now; a, c = (1.0, 0.0) if self.old is None else (1.5, -0.5)
        self.old = self.vel = now
        self.legs = U if self.minus is None else U - self.at(self.minus)
        if h:
            self.X = self.X + h * (a * now[0] + c * old[0]); self.dX = self.dX + h * (a * now[1] + c * old[1])

    def full(self, v):
        """label field on the full wave table"""
        s = self.spec(v) * self.ok; o = np.zeros((3,) + self.b.k2.shape, self.b.ct); j = np.ix_(range(3), self.i, self.i, range(self.n // 2 + 1)); o[j] = s
        return np.where(self.b.keep, o, 0)

    def read(self, classes, signs):
        """F_C of every nudge at the time of the last advance"""
        u = self.full(self.legs)
        return [self.b.reading(c, z * u, z * self.full(d)) for c, z, d in zip(classes, signs, self.vel[1])]
