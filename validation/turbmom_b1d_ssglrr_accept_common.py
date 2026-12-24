"""The acceptance scripts' shared part: every off-row solve goes through tools/b1d_row_guard.py, with the inputs before
and with the inputs and outcomes after. The guard's lines go to stderr."""
import contextlib
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_row_guard  # noqa: E402

PLAIN = {"pipe": ("pipe", ("Re_b",)), "couette": ("couette", ("Re_c",)), "annulus_axial": ("annulus", ("alpha", "R_b")),
         "annulus": ("annulus", ("alpha", "R_b")), "rotating_channel": ("rotating_channel", ("Re_b", "Ro")),
         "rotating_pipe": ("rotating_pipe", ("Re_b", "N"))}


def inputs(case):
    """(the guard's problem, its numbers) of a stand-in's case before it is solved."""
    flow = case["flow"]
    if flow in PLAIN:
        problem, keys = PLAIN[flow]
        return problem, {k: case[k] for k in keys}
    if flow == "curved_channel":
        return flow, dict(Re_b=case["Re_b"], R=case.get("r_c_over_H", case.get("R")))
    if flow == "channel":
        return "plane", dict(Re_tau=case["Re_tau"])
    if flow == "open_channel":
        return "plane", dict(Re_b=case["Re_b"])
    if flow == "cp_kkh":
        return "couette_poiseuille", dict(Re_d=2 * case["Re_w"], G=2 * case["P"])
    if flow == "cp_flowrate":
        return "couette_poiseuille", dict(Re_d=case["Re_w"], Re_q=case["Re_q"])
    if flow == "cp_cpqs":
        return "couette_poiseuille", dict(Re_d=4 * case["Re"], G=case["P"] / 2)
    if flow == "cp_cheng":
        return "cp_stress_free_wall", dict(Re=case["Re"])
    if flow in ("sink", "sink_flow"):
        return "sink", dict(K=case["K"])
    if flow in ("compressible_channel", "compressible_pipe"):
        return flow, dict(M_b=case["M"], Re_b=case["Re_b"])
    raise ValueError(f"no guard problem for {flow}")


def outcomes(case, solver, q):
    """the numbers a solve came out with, for the comparison after it."""
    problem, numbers = inputs(case)
    if problem == "plane":
        c = solver.case
        h = c.b - c.a
        numbers = dict(Re_tau=math.sqrt(abs(float(c.f))) * h / c.nu, Re_b=abs(solver.bulk(q, 0)) * h / c.nu)
    elif problem == "couette_poiseuille":
        c = solver.case
        du, h = abs(c.Uhi[0] - c.Ulo[0]), c.b - c.a
        numbers = dict(Re_d=du * h / c.nu, G=float(c.f) * h / du**2, Re_q=solver.bulk(q, 0) * h / c.nu)
    return numbers


@contextlib.contextmanager
def guarded(guard, case, classes):
    """every `solve` and `march` of `classes` is one guarded solve of this case."""
    before = []
    problem, numbers = inputs(case)
    for cls in classes:
        for name in ("solve", "march"):
            real = getattr(cls, name)
            before.append((cls, name, real))

            def wrapped(self, *args, _real=real, **kwargs):
                with guard.solve(problem, own_term=True, **numbers) as entry:     # the model has pipe, rotation and curvature terms
                    q, info = _real(self, *args, **kwargs)
                    if info["converged"]:
                        entry.result(**outcomes(case, self, q))
                    else:
                        entry.failed("did not converge")
                return q, info

            setattr(cls, name, wrapped)
    try:
        yield
    finally:
        for cls, name, real in before:
            setattr(cls, name, real)


def guard(name):
    return b1d_row_guard.RowGuard(name, log=lambda line: print(line, file=sys.stderr, flush=True))
