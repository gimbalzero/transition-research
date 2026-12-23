"""A grid graded at each wall by that wall's own friction velocity, for two-wall flows (baseline_rsm.md section 18).

The one-wall rule gives a tanh grid with parameter g = stretch_for(u_tau Re, n=200) at both walls; its end slope is
d = 2g / sinh 2g. Here each wall has its own g, hence its own end slope, and the two are joined by Vinokur's two-sided
tanh function, which is the one-wall rule's grid itself when the two walls are equal. Nothing else changes: the solver,
the starts (b1d_ssglrr_walls.OwnWalls), the SPEC procedure and every setting are imported unchanged.

`installed()` puts this in place of b1d_ssglrr_walls.installed(): a case with `stretch_walls` = [g_lower, g_upper]
gets the two-sided grid.
"""
import contextlib

import numpy as np
from scipy.optimize import brentq

from . import b1d_ssglrr as m
from . import b1d_ssglrr_walls as walls


def faces(case, n):
    g0, g1 = case.stretch_walls
    d0, d1 = (2 * g / np.sinh(2 * g) for g in (g0, g1))
    target = 1.0 / np.sqrt(d0 * d1)
    delta = brentq(lambda x: np.sinh(x) / x - target, 1e-6, 100.0, xtol=1e-14)
    a = np.sqrt(d1 / d0)
    s = np.linspace(0.0, 1.0, n + 1)
    u = 0.5 * (1.0 + np.tanh(delta * (s - 0.5)) / np.tanh(0.5 * delta))
    x = u / (a + (1.0 - a) * u)
    x[0], x[-1] = 0.0, 1.0
    return case.a + (case.b - case.a) * x


def centres(case, n):
    return faces(case, 2 * n)[1::2]


class Graded(walls.OwnWalls):
    def __init__(self, case, n):
        if getattr(case, "stretch_walls", None) is None:
            super().__init__(case, n)
            return
        keep = m.faces, m.centres
        m.faces, m.centres = faces, centres
        try:
            super().__init__(case, n)
        finally:
            m.faces, m.centres = keep


class _Model:
    def __getattr__(self, name):
        return getattr(m, name)

    Solver = Graded


@contextlib.contextmanager
def installed():
    with walls.installed() as base:
        build, model = base.build, base.m

        def graded(case):
            out = build({k: v for k, v in case.items() if k != "stretch_walls"})
            out.stretch_walls = case.get("stretch_walls")
            return out

        base.build, base.m = graded, _Model()
        try:
            yield base
        finally:
            base.build, base.m = build, model
