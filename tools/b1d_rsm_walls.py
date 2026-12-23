#!/usr/bin/env python3
"""Two-wall cases of the SSG/LRR-omega column from SPEC's own starts (each wall's friction velocity).

    python tools/b1d_rsm_walls.py plan | start --out DIR [--run-rows] | part --index N --out DIR [--run-rows]
    python tools/b1d_rsm_walls.py answers DIR --answers A.json --notes N.md [--trial]      (also --blind, --rulings)

All 24 two-wall cases are run once from SPEC's starts, and these records are the ones that count for their rows (judge,
on 74e7983e: the start can matter even where both starts agree). The runs that started both walls from one rms value are
printed beside and never scored. The runner is
tools/b1d_rsm_rows.py, imported and unchanged (same permission, locks, hashes, SPEC section 4 procedure), with its own
run list; --out must be a directory of its own.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_answers as A  # noqa: E402
import b1d_rsm_other as O  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_run_rows as R  # noqa: E402

OWN_TOOL = "tools/b1d_rsm_walls.py"
ROW_FLOWS = ("rotating_channel", "curved_channel", "annulus_axial", "couette_poiseuille", "injection_suction")
EXTRA_SOURCES = ("src/turbmom/b1d_ssglrr_more.py", "src/turbmom/b1d_ssglrr_other.py",
                 "src/turbmom/b1d_ssglrr_walls.py")
LOWER = ("Cf_inner", "Cf_convex", "Cf_blown", "Retau_unstable")
TRIAL = tuple(t for t in T.TRIAL if t[0] in ("rotating_channel", "curved_channel")) + tuple(
    t for t in O.TRIAL if t[0] in ("annulus_axial", "injection_suction")
    or "Re_q" in t[1] or "Uw_delta_over_nu" in t[1])
_cases = T.cases


def wall_of(flow, key):
    """0: the lower (inner) wall, 1: the upper one."""
    if flow == "cp_kkh":
        return 0 if key == "Retau_fixed" else 1
    if flow == "cp_flowrate":                                   # the moving wall is at y = 0
        return 0 if key == "Retau_moving" else 1
    return 0 if key in LOWER else 1


def friction(case, key, centre):
    """the wall's friction velocity from its row's reference value, in the case's units."""
    if key.startswith("Cf"):
        return math.sqrt(centre / 2)
    nu = {"rotating_channel": lambda: 1 / case["Re_b"], "cp_kkh": lambda: 1 / case["Re_w"],
          "cp_flowrate": lambda: 2 / case["Re_q"]}[case["flow"]]()
    return centre * nu


def cases(rows):
    """the two-wall cases only, each with `utau_walls`; a wall without a row takes the other's value."""
    rows_map = R.load(ROOT, "b1d_rows_map")
    out = []
    for case, group in _cases(rows):
        if case["flow"] in ("cp_cpqs", "cp_cheng", "channel", "pipe", "couette", "open_channel", "rotating_pipe"):
            continue
        walls = [None, None]
        for row in group:
            key = rows_map.quantity_key(row)
            walls[wall_of(case["flow"], key)] = friction(case, key, row["value_centre"])
        walls = [walls[0] or walls[1], walls[1] or walls[0]]
        out.append((dict(case, utau_walls=walls), group))
    return out


def trial_rows():
    """the two-wall stand-ins of the other two runners."""
    six, other = _SIX_TRIAL(), O.trial_rows()
    rows = {i: r for i, r in six.items() if r["flow"] in ("rotating_channel", "curved_channel")}
    rows.update({i: r for i, r in other.items() if r["flow"] in ("annulus_axial", "injection_suction")
                 or "Re_q" in r["case_inputs"] or "Uw_delta_over_nu" in r["case_inputs"]})
    return rows


_SIX_TRIAL = T.trial_rows
_the_rows = T.the_rows
_solve_case = T.solve_case


def solve_case(case, group, log=None):
    walls = R.load(ROOT, "b1d_ssglrr_walls")
    with walls.installed():
        return _solve_case(case, group, log=log)


def install():
    T.__file__ = str(Path(__file__).resolve())
    T.LEDGER = "reports/turbmom_ops/b1d/rsm_walls_runs.jsonl"
    T.SOURCES = tuple(T.SOURCES) + tuple(f for f in EXTRA_SOURCES if f not in T.SOURCES)
    T.OWN_TOOL = O.OWN_TOOL = OWN_TOOL
    T.flows, T.trial_rows, T.cases, T.solve_case = lambda: ROW_FLOWS, trial_rows, cases, solve_case

    def provenance():
        out = O.provenance()
        out["tool_sha256"].update({f: R.committed(ROOT, f) for f in ("tools/b1d_rsm_other.py", OWN_TOOL)})
        return out

    T.provenance = provenance
    A.MODEL_FILES = tuple(dict.fromkeys(tuple(A.MODEL_FILES) + EXTRA_SOURCES))
    # the rows of this runner are those of the two-wall cases alone
    T.the_rows = lambda run_rows: {r["row_id"]: r for _, group in cases(_the_rows(run_rows)) for r in group}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    install()
    if argv[:1] == ["answers"]:
        walls = R.load(ROOT, "b1d_ssglrr_walls")
        with walls.installed():
            return A.main(argv[1:])
    return T.main(argv)


if __name__ == "__main__":
    sys.exit(main())
