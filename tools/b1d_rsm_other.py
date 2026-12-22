#!/usr/bin/env python3
"""The SSG/LRR-omega column on annulus, open channel, Couette-Poiseuille and injection/suction.

    python tools/b1d_rsm_other.py plan | start --out DIR [--run-rows] | part --index N --out DIR [--run-rows]
    python tools/b1d_rsm_other.py answers DIR --answers A.json --notes N.md [--trial]      (also --blind, --rulings)

The runner is tools/b1d_rsm_rows.py and the reader tools/b1d_rsm_answers.py, both imported and unchanged: the same
permission, locks, hashes and SPEC section 4 procedure, with this file's flows, stand-ins, run list and source list.
The second code's comparison on these flows is validation/turbmom_b1d_ssglrr_more_compare.log (off-row inputs).
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_answers as A  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_run_rows as R  # noqa: E402

OWN_TOOL = "tools/b1d_rsm_other.py"
FLOWS = ("annulus_axial", "open_channel", "couette_poiseuille", "injection_suction")
EXTRA_SOURCES = ("src/turbmom/b1d_ssglrr_more.py", "src/turbmom/b1d_ssglrr_other.py")
# off-row cases (b1d/solver_cases.json): (row flow, inputs, guessed friction velocity, only to start the iteration)
TRIAL = (("annulus_axial", {"alpha": 0.3, "R_b": 8000}, 0.06), ("open_channel", {"Re_b": 30000}, 0.05),
         ("couette_poiseuille", {"Uw_delta_over_nu": 2200, "minus_dP_dx_delta_over_rhoUw2": 0.0025}, 0.06),
         ("couette_poiseuille", {"Re_q": 6000, "Re_w": 5000}, 0.05),
         ("couette_poiseuille", {"Re_Uw_h_over_nu": 8000, "P": 0.0036}, 0.08),
         ("couette_poiseuille", {"Re": 5000}, 0.07), ("injection_suction", {"Re_m": 6000, "v0_over_Um": 0.002}, 0.06))


def trial_rows():
    rows = {}
    for n, (flow, inputs, ut) in enumerate(TRIAL):
        if flow == "annulus_axial":
            parts = [("Cf", "annulus_axial.Cf_inner", 2 * ut**2), ("Cf", "annulus_axial.Cf_outer", 2 * ut**2)]
        elif flow == "open_channel":
            parts = [("Ub+", "open_channel.Ub_plus", 1 / ut)]
        elif flow == "injection_suction":
            parts = [("Cf", "injection.Cf_blown", 2 * ut**2), ("Cf", "injection.Cf_suction", 2 * ut**2)]
        elif "Re_q" in inputs:
            parts = [("Retau", f"cp.Retau_{w}", ut * inputs["Re_q"] / 2) for w in ("fixed", "moving")]
        elif "Re_Uw_h_over_nu" in inputs:
            parts = [("Retau", "cp.Retau_fpg", ut * inputs["Re_Uw_h_over_nu"])]
        elif "Re" in inputs:
            parts = [("Retau", "cp.Retau_top", ut * inputs["Re"])]
        else:
            parts = [("Retau", f"cp.Retau_{w}", ut * inputs["Uw_delta_over_nu"]) for w in ("fixed", "moving")]
        for quantity, group, centre in parts:
            rid = f"trial{n}.{group}"
            rows[rid] = dict(row_id=rid, family="F1", flow=flow, flow_kind="wall", quantity=quantity,
                             quantity_group=group, value_unit="fraction of the centre", value_centre=centre, w=0.05,
                             case_inputs=dict(inputs), parameters={}, scored=False)
    return rows


def provenance():
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                            check=True).stdout.strip()
    return dict(commit=commit, script=OWN_TOOL,
                source_sha256={f: R.committed(ROOT, f) for f in T.SOURCES},
                tool_sha256={f: R.committed(ROOT, f) for f in (OWN_TOOL, "tools/b1d_rsm_rows.py",
                                                              "tools/b1d_run_rows.py", "tools/b1d_score.py",
                                                              "tools/b1d_adapter.py")})


_solve_case = T.solve_case


def solve_case(case, group, log=None):
    other = R.load(ROOT, "b1d_ssglrr_other")
    with other.installed():
        return _solve_case(case, group, log=log)


def install():
    """this file's flows in place of the six, in this process only."""
    T.__file__ = str(Path(__file__).resolve())          # the shards and parts are started through this file
    T.TRIAL, T.LEDGER = TRIAL, "reports/turbmom_ops/b1d/rsm_other_runs.jsonl"
    T.SOURCES = tuple(T.SOURCES) + tuple(f for f in EXTRA_SOURCES if f not in T.SOURCES)
    T.OWN_TOOL = OWN_TOOL
    T.flows, T.trial_rows, T.provenance, T.solve_case = lambda: FLOWS, trial_rows, provenance, solve_case
    A.LAMINAR_LOG = "validation/turbmom_b1d_ssglrr_laminar_other.log"
    A.MODEL_FILES = tuple(A.MODEL_FILES) + EXTRA_SOURCES
    A.TWO_CODE_LOGS = ("validation/turbmom_b1d_ssglrr_more_compare.log",)
    A.COVERED = {}


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    install()
    if argv[:1] == ["answers"]:
        other = R.load(ROOT, "b1d_ssglrr_other")
        with other.installed():                        # the laminar distances need these geometries
            return A.main(argv[1:])
    return T.main(argv)


if __name__ == "__main__":
    sys.exit(main())
