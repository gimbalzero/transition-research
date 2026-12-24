"""The other wall flows (annulus, open channel, Couette-Poiseuille, injection/suction) under the same SPEC section 4
procedure, solver and settings as the six flows: b1d_ssglrr_rows.start_run and run_case are used unchanged. Only what a
case is, and which quantities it gives, are supplied here (geometries: b1d_ssglrr_more).

`installed()` puts these in place of the six flows' `build`, `outputs` and solver factory for the length of a block.
"""
import contextlib

import numpy as np

from . import b1d_ssglrr as m
from . import b1d_ssglrr_more as more
from . import b1d_ssglrr_rows as base

FLOWS = ("annulus", "open_channel", "cp_kkh", "cp_flowrate", "cp_cpqs", "cp_cheng", "injection")


def build(case):
    ut = case["utau"]
    ut = float(ut) if np.isscalar(ut) else float(np.sqrt(np.mean(np.square(ut))))
    inputs = {k: v for k, v in case.items() if k not in ("flow", "utau")}
    out, cls = more.build(case["flow"], inputs, ut)
    out.cheng = cls is more.Cheng
    return out


class _Model:
    """b1d_ssglrr, with the Cheng flow's own drive condition."""

    def __getattr__(self, name):
        return getattr(m, name)

    @staticmethod
    def Solver(case, n):
        return (more.Cheng if getattr(case, "cheng", False) else m.Solver)(case, n)


@contextlib.contextmanager
def installed():
    old = base.build, base.outputs, base.m
    base.build, base.outputs, base.m = build, lambda flow, sol, q: more.outputs(flow, sol, q), _Model()
    try:
        yield base
    finally:
        base.build, base.outputs, base.m = old
