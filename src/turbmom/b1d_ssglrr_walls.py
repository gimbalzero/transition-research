"""SPEC section 4's starts with each wall's own friction velocity, for two-wall cases (an option; the runs of 52dfa9cf
and 7989db2b start both walls from one rms value).

Only the starting fields differ: nu_t = factor min(0.41 u_tau d, 0.09 u_tau L), k = u_tau^2/0.3 falling as d^2 to the
wall, with d and u_tau those of the nearer wall. Grid, solver scales and every tolerance stay. A case without
`utau_walls` starts exactly as before (b1d_ssglrr.Solver.start).
"""
import contextlib

import numpy as np

from . import b1d_ssglrr as m
from . import b1d_ssglrr_more as more
from . import b1d_ssglrr_other as other
from . import b1d_ssglrr_rows as base


class OwnWalls(m.Solver):
    def start(self, factor=1.0):
        c, n, d = self.case, self.n, self.dist
        walls = getattr(c, "utau_walls", None)
        if walls is None:
            return super().start(factor)
        lower = (self.yc - c.a) <= (c.b - self.yc)
        ut = np.where(lower, walls[0], walls[1])
        nut = factor * np.minimum(0.41 * ut * d, 0.09 * ut * c.lref)
        k = ut**2 / 0.3
        for side in (lower, ~lower):
            above = side & (nut > c.nu)
            dk = d[above].min() if above.any() else d[side].max()
            k = np.where(side & (d < dk), k * (d / dk)**2, k)
        om = np.maximum(k / np.maximum(nut, m.TINY), 6 * c.nu / (m.COEF["be"][0] * d**2))
        q = np.zeros((n, m.NV))
        q[:, 2] = q[:, 3] = q[:, 4] = 2 * k / 3
        q[:, m.S] = om**-0.5
        nut0 = np.minimum(0.41 * ut * d * (1 - np.exp(-d * ut / (26 * c.nu)))**2, 0.09 * ut * c.lref)
        q = self.momentum(q, nu_t=nut0)
        x, _, _ = self.extended(q)
        gc = self.cell_grad(x)
        lim = 0.6 * k
        if self.cyl:
            q[:, 5] = np.clip(-nut * (gc[:, 0] - q[:, 0] / self.yc), -lim, lim)
            q[:, 6] = np.clip(-nut * gc[:, 1], -lim, lim)
        else:
            q[:, 5] = np.clip(-nut * gc[:, 0], -lim, lim)
        return q


class _Model:
    def __getattr__(self, name):
        return getattr(m, name)

    @staticmethod
    def Solver(case, n):
        return (more.Cheng if getattr(case, "cheng", False) else OwnWalls)(case, n)


@contextlib.contextmanager
def installed():
    """the six flows' and the other flows' cases, with `utau_walls` carried to the case and OwnWalls as solver."""
    old = base.build, base.outputs, base.m
    six, other_build, outputs = base.build, other.build, base.outputs

    def build(case):
        plain = {k: v for k, v in case.items() if k != "utau_walls"}
        out = six(plain) if case["flow"] in base.FLOWS else other_build(plain)
        out.utau_walls = case.get("utau_walls")
        return out

    def give(flow, sol, q):
        return outputs(flow, sol, q) if flow in base.FLOWS else more.outputs(flow, sol, q)

    base.build, base.outputs, base.m = build, give, _Model()
    try:
        yield base
    finally:
        base.build, base.outputs, base.m = old
