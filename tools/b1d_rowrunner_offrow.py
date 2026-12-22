"""What the judge asks to see with the real wall solver (judge/b1d_row_runner_diffcheck.md, "to show with the real
solvers", items 1 to 5), on the solver's own verification cases.  None is a row.

A line says PASS or FAIL and never a solved value.  Failures are forced by wrapping the solver in this process; the
solver is not changed.  Items 6 and 7 (the committed logs, and the real commands through to the published file) wait
for the regenerated logs and are not here.

    B1D_WALL_ROOT=<checkout of the wall solver> python tools/b1d_rowrunner_offrow.py
"""
import hashlib
import json
import math
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WALL = Path(os.environ.get("B1D_WALL_ROOT", ROOT)).resolve()
sys.path[:0] = [str(ROOT / "tools"), str(WALL / "src")]
import b1d_adapter as A  # noqa: E402
import b1d_run_rows as R  # noqa: E402
import b1d_score as S  # noqa: E402

b1d, rows_map = R.load(WALL, "b1d"), R.load(WALL, "b1d_rows_map")
CASES = json.loads((WALL / "reports/turbmom_ops/b1d/solver_cases.json").read_text(encoding="utf-8"))["cases"]
TOL, N0, NMAX = 1e-7, 200, 25600          # the solver's defaults (b1d.records)
QUANTITY = {"channel": ("Ub_plus",), "rough_channel": ("dUplus",), "sink": ("Re_theta", "H")}
failed, texts = [], []


def report(item, what, ok):
    print(f"item {item}  {what}: {'PASS' if ok else 'FAIL'}", flush=True)
    if not ok:
        failed.append(what)


def limits(case):
    return {q: (lambda v: 1e-3 * abs(v)) for q in QUANTITY[case]}


def records(case, model, tol=TOL):
    """one start: (records, check solves that failed)."""
    lines = []
    out = b1d.records(CASES[case], model, 1.0, limits(case), tol=tol, failed=lines)
    texts.extend(lines)
    for solves in out.values():
        for t in solves.values():
            texts.extend(t.get("attempts", []))
    return out, lines


class Forced:
    """the solves that `when(run, n, over)` picks come back as not converged; `once`: on the first such grid only."""

    def __init__(self, when, once):
        self.when, self.once, self.grid = when, once, None

    def __enter__(self):
        self.real = real = b1d.CaseRun._solve

        def solve(run, n, guess, **over):
            sol = real(run, n, guess, **over)
            if self.when(run, n, over) and (not self.once or self.grid in (None, n)):
                self.grid = n
                sol.converged = run.ok = False
            return sol

        b1d.CaseRun._solve = solve
        return self

    def __exit__(self, *exc):
        b1d.CaseRun._solve = self.real


def grid_of(start):
    return start["grids"][1] if "grids" in start else start.get("grid")


FAILURES = (
    # name, case, model, line's words, which solves
    ("tighter tolerance", "channel", "sa", "tighter tolerance", lambda run, n, over: run.tol < TOL / 5),
    ("tighter tolerance, roughness function", "rough_channel", "sa", "tighter tolerance",
     lambda run, n, over: run.tol < TOL / 5),
    ("ambient value of the sink flow", "sink", "kw", "ambient step",
     lambda run, n, over: over.get("kinf", 1.0) < 2e-7 and run.tol > TOL / 5 and run.stretch < 4),
    ("doubled domain of the sink flow", "sink", "sa", "doubled domain", lambda run, n, over: run.stretch > 4))


def one_grid():
    for name, case, model, words, when in FAILURES:
        plain, _ = records(case, model)
        with Forced(when, once=True):
            one, lines = records(case, model)
        ok = bool(lines) and all(words in x for x in lines)
        for q, solves in one.items():
            for s, t in solves.items():
                ok &= t["iteration_converged"] and grid_of(t) > grid_of(plain[q][s])
        report(2, f"{name}: forced on one grid, the next grid is taken and the failure is listed", ok)
        if case == "rough_channel":
            report(2, "roughness function: the smooth and rough solves move together",
                   len({tuple(t["grids"]) for t in one["dUplus"].values()}) == 1)


def every_grid(sink):
    """item 3; the sink-flow cases are slow and stand last."""
    for name, case, model, words, when in FAILURES:
        if (case == "sink") != sink:
            continue
        with Forced(when, once=False):
            every, lines = records(case, model)
        ok = bool(lines)
        for q, solves in every.items():
            for s, t in solves.items():
                ok &= t["iteration_converged"] is False and t["grid"] == NMAX
            ok &= not A.unfinished_starts(dict(solves=dict(main=dict(starts=[solves[s] for s in solves]))))
        report(3, f"{name}: forced on every grid, unconverged on {NMAX} intervals and not refused as unfinished", ok)


def held_fields():
    for case, model in (("channel", "sa"), ("rough_channel", "sa"), ("sink", "sa")):
        row = dict(row_id=case, w=0.01, value_centre=1.0, value_unit="fraction of the centre")
        group = [dict(row, row_id=f"{case}.{q}", quantity=q) for q in QUANTITY[case]]
        real_key, rows_map.quantity_key = rows_map.quantity_key, lambda r: r["quantity"]
        beside = {}
        try:
            out = rows_map.run_case(CASES[case], group, model, beside=beside)
        finally:
            rows_map.quantity_key = real_key
        ok = True
        for r in group:
            note, solves = beside[r["row_id"]], set(out[r["row_id"]])
            ok &= set(note["newton_correction"]) == solves == set(note["newton_shift"])
            ok &= all(note["newton_shift"][s] == 0.0 for s in solves if note["newton_correction"][s] <= b1d.HELD)
            ok &= isinstance(note["failed_checks"], list)
        report(1, f"{case}: a correction and a shift for every solve, shift 0 where not flagged, and the failed checks",
               ok)


def shift_recomputed():
    """a solve left loose, so that it is flagged: the solver's shift against the change that a tighter solve from the
    same fields makes, which does not use the solver's correction."""
    case = CASES["channel"]
    for loose in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
        run = b1d.CaseRun(case, "sa", 1.0, loose)
        run.measure = True
        out = run.level(N0)
        if out is not None and run.ok and run.newton.get("main", 0.0) > b1d.HELD:
            tight = b1d.solve(run.sol.prob.su, "sa", N0, 1.0, 1e-10, guess=run.sol)
            said = run.shift["main"]["Ub_plus"]
            found = abs(b1d.outputs(case, tight)["Ub_plus"] - out["Ub_plus"])
            report(1, "a flagged solve: the shift agrees with a tighter solve within a factor 2",
                   tight.converged and found > 0 and 0.5 <= said / found <= 2.0)
            return
    report(1, "a flagged solve could be made", False)


def fault_outside_solve():
    real = b1d.outputs

    def outputs(case, sol, *args):
        if sol.prob.n == 401:                                   # points: 400 intervals
            raise MemoryError("forced")
        return real(case, sol, *args)

    b1d.outputs = outputs
    try:
        records("channel", "sa")
        ok = False
    except MemoryError:
        ok = True
    finally:
        b1d.outputs = real
    report(4, "a memory error outside solve, on 400 intervals only, ends the part", ok)


def no_value_in_texts():
    slot = r"start [12]\b|\b\d+ intervals\b|ambient step \d+\b"
    bad = [x for x in texts if re.search(r"\d", re.sub(slot, "", x))]
    report(5, f"no failed-check or attempt text holds a number beyond start, grid and ambient step "
              f"({'some' if texts else 'no'} texts read)", bool(texts) and not bad)


def main():
    tag = "; ".join(f"{f} sha256:{hashlib.sha256((WALL / f).read_bytes()).hexdigest()}" for f in A.SOURCES["wall"])
    print(f"B1D row runner with the real wall solver, off the rows [solver {tag}]")
    held_fields()
    shift_recomputed()
    one_grid()
    fault_outside_solve()
    every_grid(sink=False)
    every_grid(sink=True)
    no_value_in_texts()
    print(f"failed: {len(failed)}")


if __name__ == "__main__":
    main()
