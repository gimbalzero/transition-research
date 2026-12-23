"""Acceptance test for the SSG/LRR-omega solver: reports/turbmom_ops/b1d/rsm_acceptance.md (its limits and their reasons
were committed there before this was run). The frozen solver files are not changed: `installed()` wraps `solve` and
`march` of the two solver classes for the length of a `with` block; `judge_value` reads a row record of the unchanged
procedure.

    with b1d_ssglrr_accept.installed() as log:
        records = b1d_ssglrr_rows.run_case(case, rows, limits, quantity_key)
    b1d_ssglrr_accept.judge_value(records[row_id], limit)

A false state that solves the coarse equations passes the tests of a single solve; only the values' rule can keep it out.
"""
from contextlib import contextmanager

import numpy as np

from . import b1d_ssglrr as wall
from . import b1d_ssglrr_layers as layers

RESIDUAL_LINE, ZERO_LINE, TERM_FLOOR, FINE = 1e-6, 1e-12, 1e-12, 3200
FINER_LABELS = ("finer grid moved more than the limit", "finer grid failed")
VALUE, NO_VALUE, TO_JUDGE = "value", "no value (unconverged or not unique)", "to the judge"


def symmetry_zero(case):
    """the columns of a wall solver's field that are zero by the case's inputs (baseline_rsm.md section 22); columns:
    0, 1 velocities, 2-4 normal stresses, 5-7 shear stresses. `case` None (sink and supersonic): none."""
    if case is None:
        return ()
    constrained = None if case.constraint is None else case.constraint[1]
    if case.geom != "cyl":
        return (1, 6, 7) if case.Ulo[1] == 0 and case.Uhi[1] == 0 else ()
    if case.omega == 0 and case.K == 0 and case.drive != "K" and case.Ulo[0] == 0 and case.Uhi[0] == 0:
        return (0, 5, 7)
    if case.f == 0 and constrained != 1 and case.Ulo[1] == 0 and case.Uhi[1] == 0:
        return (1, 6, 7)
    return ()


def layout(prob):
    """(columns of the normal stresses, column of omega^(-1/2), symmetry-zero columns)."""
    if isinstance(prob, layers.Problem):
        return [1, 2, 3], 5, ()
    return [2, 3, 4], wall.S, symmetry_zero(prob.case)


def fault(prob, q):
    """None if the state passes the tests of a single solve, else the reason."""
    normal, s, zero = layout(prob)
    if not np.all(np.isfinite(q)) or not np.all(q[:, normal + [s]] > 0):
        return "non-positive or non-finite omega or normal stress"
    scales = prob.scales() if hasattr(prob, "scales") else prob.scale(q)
    r = prob.residual(q)
    size = (abs(prob.jacobian(q, r, scales)) @ np.abs(q).ravel()).reshape(q.shape)
    top = size.max(axis=0)
    with np.errstate(all="ignore"):
        rel = np.where((size > TERM_FLOOR * top) & (top > 0), np.abs(r) / size, 0.0)
    if zero:
        for j in zero:
            family = np.abs(q[:, :2]).max() if j < 2 else np.abs(q[:, 2:5]).max()
            if not np.abs(q[:, j]).max() <= ZERO_LINE * family:
                return "a symmetry-zero component is not zero"
        rel[:, list(zero)] = 0.0
    if not np.nanmax(rel) <= RESIDUAL_LINE or not np.all(np.isfinite(r)):
        return "node residual above the line"
    return None


@contextmanager
def installed():
    """wrap the solvers; yields the list of the converged solves this test rejected: (class, method, cells, reason)."""
    rejected, before = [], []
    for cls in (wall.Solver, layers.Problem):
        for name in ("solve", "march"):
            real = getattr(cls, name)
            before.append((cls, name, real))

            def wrapped(self, *args, _real=real, _name=name, **kwargs):
                q, info = _real(self, *args, **kwargs)
                if info["converged"]:
                    reason = fault(self, q)
                    if reason:
                        rejected.append((type(self).__name__, _name, self.n, reason))
                        info = dict(info, converged=False, rejected=reason)
                return q, info

            setattr(cls, name, wrapped)
    try:
        yield rejected
    finally:
        for cls, name, real in before:
            setattr(cls, name, real)


def _pair(start, limit):
    if not ("grids" in start and "value_tight" in start):
        return None
    a, b = start["values"]
    return start["grids"] if abs(b - a) <= limit(b) else None


def judge_value(record_row, limit):
    """{"outcome", "value" (only with VALUE), "pair ends at 3200 or finer"} of one row record. limit: value -> the pair
    limit of the row (b1d_rows_map.limits)."""
    starts = record_row["solves"]["main"]["starts"]
    pairs = [_pair(s, limit) for s in starts]
    out = {"pair ends at 3200 or finer": any(p is not None and p[1] >= FINE for p in pairs)}
    if any(p is None for p in pairs):
        return dict(out, outcome=NO_VALUE)
    first, second = (s["values"][1] for s in starts)
    if not abs(second - first) <= limit(first):
        return dict(out, outcome=NO_VALUE)
    finer = record_row.get("finer_grids", {}).get("main", [])
    if any(label in FINER_LABELS for f in finer for label in f["labels"]):
        return dict(out, outcome=TO_JUDGE)
    # a pair that ends below 3200 cells needs finer grids that reach it
    for start, pair in enumerate(pairs, 1):
        reached = max([pair[1]] + [n for f in finer if f["start"] == start for n in f["grids"]])
        if reached < FINE:
            return dict(out, outcome=TO_JUDGE)
    return dict(out, outcome=VALUE, value=first)
