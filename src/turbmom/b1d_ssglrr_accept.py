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
LAMINAR = "laminar"
HELD, LAMINAR_LINE = 1e-5, 1.0                  # SPEC section 4: the held correction; largest k/(omega nu) below 1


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


def _number(x):
    return isinstance(x, (int, float, np.floating)) and np.isfinite(x)


def _pair(start, limit):
    """the start's accepted pair, or None: two grids within the limit, and a tighter-tolerance value that moves by less
    than a tenth of it. A missing field is not passed."""
    values, grids, tight = start.get("values"), start.get("grids"), start.get("value_tight")
    if not (grids and values and len(values) == 2 and all(map(_number, values)) and _number(tight)):
        return None
    a, b = values
    lim = limit(b)
    return grids if abs(b - a) <= lim and abs(tight - b) < lim / 10 else None


def _still(sequence, limits):
    """True if the last step of an ambient or domain sequence changes no quantity of `limits` by more than its limit.
    A missing or short sequence, or a missing number, is not passed."""
    if not (isinstance(sequence, list) and len(sequence) >= 2):
        return False
    before, after = sequence[-2:]
    return all(isinstance(x, dict) for x in (before, after)) and all(
        _number(before.get(q)) and _number(after.get(q)) and abs(after[q] - before[q]) <= lim(after[q])
        for q, lim in limits.items())


def judge_value(record_row, limit, *, sink):
    """{"outcome", "value" (only with VALUE), "pair ends at 3200 or finer"} of one row record of the unchanged row
    procedure. limit: value -> the pair limit of the row (b1d_rows_map.limits). sink: None for every flow but the sink
    flow; for a sink row {"Re_theta": limit, "H": limit} of its case, and then each start's doubled domain must move
    neither by more than its limit and its ambient sequence must have settled (SPEC section 4: both fields are required).
    This is not a SPEC status: published rows still go through the scorer; free-shear records are not read."""
    if sink is not None and set(sink) != {"Re_theta", "H"}:
        raise ValueError("a sink row is judged with the limits of Re_theta and of H")
    starts = record_row["solves"]["main"]["starts"]
    pairs = [_pair(s, limit) for s in starts]
    out = {"pair ends at 3200 or finer": any(p is not None and p[1] >= FINE for p in pairs)}
    if any(_number(s.get("nut_max")) and s["nut_max"] < LAMINAR_LINE for s in starts):
        return dict(out, outcome=LAMINAR)
    if any(p is None for p in pairs) or not all(_number(s.get("nut_max")) for s in starts):
        return dict(out, outcome=NO_VALUE)
    if sink is not None and not all(_still(s.get("domain_sequence"), sink) and _still(s.get("ambient_sequence"), sink)
                                    for s in starts):
        return dict(out, outcome=NO_VALUE)
    first, second = (s["values"][1] for s in starts)
    if not abs(second - first) <= limit(first):
        return dict(out, outcome=NO_VALUE)
    correction = record_row.get("newton_correction", {}).get("main")
    if not (_number(correction) and correction <= HELD):
        return dict(out, outcome=TO_JUDGE)
    finer = record_row.get("finer_grids", {}).get("main", [])
    if any(label in FINER_LABELS for f in finer for label in f["labels"]):
        return dict(out, outcome=TO_JUDGE)
    for start, pair in enumerate(pairs, 1):            # a pair that ends below 3200 cells needs finer grids reaching it
        reached = max([pair[1]] + [n for f in finer if f["start"] == start for n in f["grids"]])
        if reached < FINE:
            return dict(out, outcome=TO_JUDGE)
    return dict(out, outcome=VALUE, value=first)


def classify(solves, values, limits, finest):
    """names for the converged solves further than the pair limit from the returned value (the gate's wording).
    solves: {(start, cells): {quantity: value}} of the converged grid solves; values: {quantity: returned value};
    limits: {quantity: value -> pair limit}; finest: {(start, quantity): the start's value on its finest grid}.
    -> {(start, cells): (name, largest distance from the returned value in %)}."""
    def off(s, n):
        return any(not abs(solves[s, n][q] - v) <= limits[q](v) for q, v in values.items())

    def distance(s, n, q):
        return abs(solves[s, n][q] / finest[s, q] - 1)

    def twins_differ(s, n):
        return any((t, m) != (s, n) and m == n and any(
            abs(solves[t, m][q] - solves[s, n][q]) > limits[q](values[q]) / 10 for q in values) for t, m in solves)

    def ratios(s, n):
        """distance over that on twice the cells, per quantity; None where there is no finer solve. A quantity already
        within 1e-10 on both has nothing to fall and is left out."""
        if (s, 2 * n) not in solves:
            return None
        out = []
        for q in values:
            a, b = distance(s, n, q), distance(s, 2 * n, q)
            if max(a, b) > 1e-10:
                out.append(a / b if b > 0 else np.inf)
        return out

    names = {}

    def name(s, n):
        if (s, n) not in names:
            r = ratios(s, n)
            meets = (r is not None and all(2 <= x <= 8 for x in r)
                     and (not off(s, 2 * n) or name(s, 2 * n) == ORDINARY))
            if meets and not twins_differ(s, n):
                names[s, n] = ORDINARY
            elif not meets and (twins_differ(s, n) or (r is not None and any(x > 8 for x in r))):
                names[s, n] = FALSE
            else:
                names[s, n] = UNCLASSIFIED
        return names[s, n]

    return {(s, n): (name(s, n), 100 * max(abs(solves[s, n][q] / v - 1) for q, v in values.items()))
            for s, n in sorted(solves) if off(s, n)}


ORDINARY, FALSE, UNCLASSIFIED = "ordinary grid error", "false coarse-grid state", "not classified"
