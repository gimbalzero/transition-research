#!/usr/bin/env python3
"""The SSG/LRR-omega column on the sink flow and the supersonic channel and pipe.

    python tools/b1d_rsm_layers.py plan | start --out DIR [--run-rows] | part --index N --out DIR [--run-rows]
    python tools/b1d_rsm_layers.py answers DIR --answers A.json --notes N.md [--trial]     (also --blind, --rulings)

The runner is tools/b1d_rsm_rows.py, imported and unchanged: the same permission, locks and hashes, with this file's
flows, stand-ins, run list and source list, and the SPEC section 4 procedure of src/turbmom/b1d_ssglrr_layer_rows.py.
The reader uses tools/b1d_rsm_answers.py for reading records, held rows and rulings; it differs where the sink's two
quantities are judged together and in the logs it names. No status is decided here and no row is compared.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_answers as A  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_run_rows as R  # noqa: E402
import b1d_score as S  # noqa: E402

OWN_TOOL = "tools/b1d_rsm_layers.py"
FLOWS = ("sink_flow", "compressible_channel", "compressible_pipe")
EXTRA_SOURCES = ("src/turbmom/b1d_ssglrr_layers.py", "src/turbmom/b1d_ssglrr_layer_rows.py")
LAMINAR_LOG = "validation/turbmom_b1d_ssglrr_laminar_layers.log"
MMS_LOG = "validation/turbmom_b1d_ssglrr_layers_mms.log"
TWO_CODE_LOG = "validation/turbmom_b1d_ssglrr_layers_compare.log"
MMS_NAMES = {"sink_flow": "sink F1", "compressible_channel": "supersonic channel F1",
             "compressible_pipe": "supersonic pipe F1"}
# off-row cases: (row flow, inputs, guessed friction velocity or sink (Re_theta, H), only to start the iteration)
TRIAL = (("compressible_channel", {"M_b": 2.0, "Re_b": 10000}, 0.062),
         ("compressible_pipe", {"M_b": 2.2, "Re_b": 8000}, 0.065), ("sink_flow", {"K": 2e-6}, (500.0, 1.45)))


def trial_rows():
    rows = {}
    for n, (flow, inputs, guess) in enumerate(TRIAL):
        if flow == "sink_flow":
            parts = [("Re_theta", "sink.Re_theta", guess[0]), ("H", "sink.H", guess[1])]
        else:
            parts = [("Cf", f"{flow}.Cf", 2 * guess**2)]
        for quantity, group, centre in parts:
            rid = f"trial{n}.{group}"
            rows[rid] = dict(row_id=rid, family="F1", flow=flow, flow_kind="sink" if flow == "sink_flow" else "wall",
                             quantity=quantity, quantity_group=group, value_unit="fraction of the centre",
                             value_centre=centre, w=0.05, case_inputs=dict(inputs), parameters={}, scored=False)
    return rows


def provenance():
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                            check=True).stdout.strip()
    return dict(commit=commit, script=OWN_TOOL,
                source_sha256={f: R.committed(ROOT, f) for f in T.SOURCES},
                tool_sha256={f: R.committed(ROOT, f) for f in (OWN_TOOL, "tools/b1d_rsm_rows.py",
                                                              "tools/b1d_run_rows.py", "tools/b1d_score.py",
                                                              "tools/b1d_adapter.py")})


def solve_case(case, group, log=None):
    rows_map, mine = R.load(ROOT, "b1d_rows_map"), R.load(ROOT, "b1d_ssglrr_layer_rows")
    solved = mine.run_case(case, group, rows_map.limits(group), rows_map.quantity_key, log=log)
    return {row["row_id"]: dict(R.row_header(row), column=T.COLUMN, **solved[row["row_id"]]) for row in group}


def install():
    """this file's flows in place of the six, in this process only."""
    T.__file__ = str(Path(__file__).resolve())          # the shards and parts are started through this file
    T.TRIAL, T.LEDGER = TRIAL, "reports/turbmom_ops/b1d/rsm_layers_runs.jsonl"
    T.SOURCES = tuple(T.SOURCES) + tuple(f for f in EXTRA_SOURCES if f not in T.SOURCES)
    T.OWN_TOOL = OWN_TOOL
    T.flows, T.trial_rows, T.provenance, T.solve_case = lambda: FLOWS, trial_rows, provenance, solve_case
    A.MODEL_FILES = tuple(A.MODEL_FILES) + EXTRA_SOURCES


def section8():
    """checks 1 and 2 per flow: the laminar log as a whole, and this flow's own lines of the manufactured-solution log
    (order 1.8 or more and error below 1e-3 on every field; that log also holds the free shear layers)."""
    laminar = "failed: 0" in (ROOT / LAMINAR_LOG).read_text(encoding="utf-8")
    lines = (ROOT / MMS_LOG).read_text(encoding="utf-8").splitlines()
    out = {}
    for flow, name in MMS_NAMES.items():
        mine = [x for x in lines if x.startswith(name)]
        found = [(float(e), float(o)) for x in mine for e, o in re.findall(r"(\d\.\de[-+]\d+)/(-?\d+\.\d+)", x)]
        mms = bool(mine) and bool(found) and all(e < 1e-3 and o >= 1.8 for e, o in found) \
            and not any("nan" in x or "inf" in x for x in mine)
        out[flow] = dict(laminar=dict(result="pass" if laminar else "fail", log=LAMINAR_LOG),
                         manufactured=dict(result="pass" if mms else "fail", log=MMS_LOG))
    return out


def two_code():
    """{flow: largest relative difference}: lines "<flow> ... difference X" of the comparison log, if there is one."""
    out = {}
    path = ROOT / TWO_CODE_LOG
    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
        words = line.split()
        found = re.search(r"difference (\d\.\d+e[-+]\d+)", line)
        if words and words[0] in FLOWS and found:
            out[words[0]] = max(out.get(words[0], 0.0), float(found.group(1)))
    return out


def siblings_of(row, rows):
    if row["flow_kind"] != "sink":
        return None
    return {r["quantity"]: r for r in rows.values()
            if r["flow_kind"] == "sink" and r["case_inputs"]["K"] == row["case_inputs"]["K"]}


def answer(rid, row, rows, record, prov, diff):
    siblings, starts = siblings_of(row, rows), []
    for s in record["solves"]["main"]["starts"]:
        def state(c, s=s):
            S.start_state(dict(s, status=c), row, siblings, rid)
        starts.append(dict(s, status=A.word(state, S.STATES, f"{rid} start {s['start']}")))
    out = dict(row_id=rid, column=T.COLUMN, inputs=S.inputs_of(row), single_code=diff is None,
               provenance=dict(commit=prov["commit"], script=prov["script"]), solves=dict(main=dict(starts=starts)))
    if diff is not None:
        out["second_code"] = dict(max_rel_difference=diff)

    def state(c):
        got = S.row_state(dict(out, status=c), row, siblings, rid)[0]
        if got != c:
            raise S.Refused(f"the numbers give {got}")

    out["status"] = A.word(state, S.ROW_STATES, rid)
    return out


def notes(row, record, status, diff):
    out = []
    low = [x for x in record["shear_ratio"] if x is not None and x < 1]
    if low:
        out.append(f"shear stress below viscous on a start (ratio {min(low):.3g}): {A.NOT_TRANSPORT}")
    shear = record["shear_ratio"][0]
    if status == "turbulent" and shear is not None and shear < 1:
        out.append(f"{A.BELOW} (largest |shear stress|/(nu |strain|) {shear:.3g})")
    elif shear is not None:
        out.append(f"largest |shear stress|/(nu |strain|) {shear:.3g}")
    if diff is None:
        out.append("single-code")
    what = "shear-only production" if row["flow_kind"] == "sink" else "p + rho R_nn uniform instead of p"
    if "beside" in record:
        out.append(f"{what}, printed beside and never scored: {record['beside']:.6g}")
    if "beside_failed" in record:
        out.append(f"{what}, not obtained: {record['beside_failed']}")
    for f in record.get("finer_grids", {}).get("main", []):
        values = ", ".join(f"{n}: {'failed' if v is None else format(v, '.6g')}" for n, v in zip(f["grids"], f["values"]))
        out.append(f"finer grids, start {f['start']}: {values}" + (f"; LABEL {'; '.join(f['labels'])}"
                                                                if f["labels"] else ""))
    for f in record["failed_solves"]:
        out.append("failed solve: start {start}, {grid} intervals ({stage}): largest k {k_max}, k/(omega nu) "
                   "{ratio_k_omega}, shear ratio {ratio_shear}, last residual {last_residual}".format(**f))
    return out


def build(directory, trial, rulings=None):
    rows = A.the_rows(trial)
    rulings = {r["row_id"]: r for r in (rulings or {}).get("rulings", [])}
    records = A.read(directory, rows, trial)
    unknown = [r for r in rulings if r not in records or not A.held(records[r][0])]
    if unknown:
        raise A.Refused(f"rulings on rows that are not held: {', '.join(unknown)}")
    diffs, answers, lines = two_code(), [], ["# Notes beside the SSG/LRR-omega answers: sink and supersonic", ""]
    for rid, row in rows.items():
        record, prov, digest = records[rid]
        said = []
        if A.held(record):
            if rid not in rulings:
                lines += [f"## {rid}", f"- HELD (SPEC section 4): correction {record['newton_correction']}; no answer; "
                          f"record sha256 {digest}", ""]
                continue
            record = A.ruled(record, digest, rulings[rid], rid)
            said = [f"held, ruled {rulings[rid]['ruling']} ({rulings[rid]['report']})"]
        a = answer(rid, row, rows, record, prov, diffs.get(row["flow"]))
        answers.append(a)
        lines += [f"## {rid}"] + [f"- {x}" for x in said + notes(row, record, a["status"], diffs.get(row["flow"]))] + [""]
    doc = dict(format=S.FORMAT, columns={T.COLUMN: dict(cal_key=None, reference=None, section8=section8())},
               answers=answers)
    try:
        S.evaluate(json.loads(json.dumps(doc)), rows)
    except S.Refused as e:
        raise A.Refused(f"the scorer refuses the answers: {e}") from None
    return doc, "\n".join(lines) + "\n"


def read_answers(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("directory")
    ap.add_argument("--answers")
    ap.add_argument("--notes")
    ap.add_argument("--blind", help="write the held rows for the judge and nothing else")
    ap.add_argument("--rulings")
    ap.add_argument("--trial", action="store_true")
    args = ap.parse_args(argv)
    try:
        if args.blind:
            held = A.blind(args.directory, args.trial)
            Path(args.blind).write_text(json.dumps(held, indent=1) + "\n", encoding="utf-8")
            print(f"{len(held['held'])} held rows written")
            return 0
        rulings = json.loads(Path(args.rulings).read_text(encoding="utf-8")) if args.rulings else None
        doc, text = build(args.directory, args.trial, rulings)
    except A.Refused as e:
        raise SystemExit(f"refused: {e}") from None
    Path(args.answers).write_text(json.dumps(doc, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    Path(args.notes).write_text(text, encoding="utf-8")
    print(f"{len(doc['answers'])} answers written")
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    install()
    return read_answers(argv[1:]) if argv[:1] == ["answers"] else T.main(argv)


if __name__ == "__main__":
    sys.exit(main())
