#!/usr/bin/env python3
"""The six cases added to the per-wall list: the five CPQS rows and Corenflos intermediate, each wall's own start and a
grid graded at each wall by that wall's own value (baseline_rsm.md section 18).

    python tools/b1d_rsm_walls_add.py plan | start --out DIR [--run-rows] | part --index N --out DIR [--run-rows]
    python tools/b1d_rsm_walls_add.py answers DIR --answers A.json --notes N.md [--trial]   (also --blind, --rulings)

Both have a reference value for the wall without a row: CPQS in tau_APG/tau_FPG (data/couette_poiseuille_cpqs/
README_source.txt, u_tau on the APG wall = u_tau on the FPG wall times its square root), Corenflos intermediate in
u_tau_m (data/couette_poiseuille_corenflos/corenflos_cases.dat). These values only start the iteration. The results of
this runner count for its rows. The runner is tools/b1d_rsm_walls.py with these cases (same permission, locks, hashes
and SPEC section 4 procedure) and a run list of its own.
"""
from __future__ import annotations

import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_walls as W  # noqa: E402

A, O, R, T = W.A, W.O, W.R, W.T
OWN_TOOL = "tools/b1d_rsm_walls_add.py"
GRADED = "src/turbmom/b1d_ssglrr_graded.py"
CPQS = "data/couette_poiseuille_cpqs/README_source.txt"
CORENFLOS = "data/couette_poiseuille_corenflos/corenflos_cases.dat"
NU, GAP = 1.5e-5, 0.0297                     # Corenflos: air, m^2/s; the full gap h, m (the data file's header)


def cpqs_ratio(name):
    """|tau_APG / tau_FPG| of one CPQS zone."""
    found = re.search(rf"cpqs_{name}\.dat\s+\d+\s+[\d.]+\s+[\d.]+\s+([-+][\d.]+e[-+]\d+)",
                      (ROOT / CPQS).read_text(encoding="utf-8"))
    return abs(float(found.group(1)))


def corenflos_moving():
    """u_tau on the moving wall over U_q, intermediate case."""
    for line in (ROOT / CORENFLOS).read_text(encoding="utf-8").splitlines():
        words = line.split()
        if words and words[0] == "intermediate_type":
            return float(words[4]) / (float(words[1]) * NU / GAP)
    raise ValueError("no intermediate case in the Corenflos file")


def stretches(case, walls):
    """each wall's own grid parameter, by the rule the case's one-wall grid uses (b1d_ssglrr_more.build)."""
    model = R.load(ROOT, "b1d_ssglrr")
    scale = {"cp_cpqs": lambda: case["Re"], "cp_flowrate": lambda: case["Re_q"] / 2}[case["flow"]]()
    return [model.stretch_for(ut * scale, n=200) for ut in walls]


def cases(rows):
    rows_map = R.load(ROOT, "b1d_rows_map")
    out = []
    for case, group in W._cases(rows):
        if case["flow"] == "cp_cpqs":
            keys = {rows_map.quantity_key(r): r for r in group}
            ut = keys["Retau_fpg"]["value_centre"] / case["Re"]
            name = group[0]["row_id"].split(".")[-1]
            ratio = cpqs_ratio(name) if name.startswith("C") else 1e-3          # a stand-in has no zone
            walls = [ut, ut * math.sqrt(ratio)]
        elif case["flow"] == "cp_flowrate" and any("intermediate" in r["row_id"] or r["row_id"].startswith("trial")
                                                  for r in group):
            fixed = [W.friction(case, rows_map.quantity_key(r), r["value_centre"]) for r in group
                     if rows_map.quantity_key(r) == "Retau_fixed"][0]
            trial = group[0]["row_id"].startswith("trial")
            walls = [0.25 * fixed if trial else corenflos_moving(), fixed]     # the moving wall is at y = 0
        else:
            continue
        out.append((dict(case, utau_walls=walls, stretch_walls=stretches(case, walls)), group))
    return out


def trial_rows():
    return {i: r for i, r in O.trial_rows().items()
            if "Re_Uw_h_over_nu" in r["case_inputs"] or "Re_q" in r["case_inputs"]}


def solve_case(case, group, log=None):
    graded = R.load(ROOT, "b1d_ssglrr_graded")
    with graded.installed():
        return W._solve_case(case, group, log=log)


def install():
    W.install()
    T.__file__ = str(Path(__file__).resolve())
    T.LEDGER = "reports/turbmom_ops/b1d/rsm_walls_add_runs.jsonl"
    T.SOURCES = tuple(T.SOURCES) + tuple(f for f in (GRADED, CPQS, CORENFLOS) if f not in T.SOURCES)
    A.MODEL_FILES = tuple(dict.fromkeys(tuple(A.MODEL_FILES) + (GRADED,)))
    T.solve_case = solve_case
    T.OWN_TOOL = O.OWN_TOOL = OWN_TOOL
    T.flows, T.trial_rows, T.cases = lambda: ("couette_poiseuille",), trial_rows, cases
    before = T.provenance

    def provenance():
        out = before()
        out["tool_sha256"].update({f: R.committed(ROOT, f) for f in ("tools/b1d_rsm_walls.py", OWN_TOOL)})
        return dict(out, script=OWN_TOOL)

    T.provenance = provenance
    T.the_rows = lambda run_rows: {r["row_id"]: r for _, group in cases(W._the_rows(run_rows)) for r in group}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    install()
    if argv[:1] == ["answers"]:
        graded = R.load(ROOT, "b1d_ssglrr_graded")
        with graded.installed():
            return A.main(argv[1:])
    return T.main(argv)


if __name__ == "__main__":
    sys.exit(main())
