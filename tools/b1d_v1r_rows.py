#!/usr/bin/env python3
"""principle-c1r (version 1 plus the fully rough wall, turbmom.b1d_v1r) on the roughness rows of B1D.

    python tools/b1d_v1r_rows.py plan
    python tools/b1d_v1r_rows.py start --out DIR                  # trial: off-row stand-ins
    python tools/b1d_v1r_rows.py start --out DIR --run-rows       # the 7 fully rough rows: needs the launch's permission
    python tools/b1d_v1r_rows.py answers DIR --answers A.json --page P.md [--trial] [--rulings R.json]
    python tools/b1d_v1r_rows.py answers DIR --blind B.json       # held rows, for the judge

Only rows with flow rough_wall are solved.  rough_wall_transitional rows have no form and are answered "cannot run".  Every
other row is version 1's own function on the same input (validation/turbmom_b1d_v1r_check.log, E): it is not solved again and
version 1's published answer stands.  The permission, the frozen-row recognition, the run list and the record's parts are
tools/b1d_run_rows.py's, the status words tools/b1d_score.py's: both imported, neither edited.  Records go to DIR/v1r_records
with their own run list, so the frozen adapter and publisher never read them.  Nothing here compares a solution with a
centre or a band; the page's tables come from the frozen scorer.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]
import b1d_run_rows as R  # noqa: E402
import b1d_score as S  # noqa: E402
from b1d_adapter import AdapterError, ledger_of, missing_labels, out_id, read_runs, scrub  # noqa: E402
from turbmom import b1d_v1r as X  # noqa: E402

MODEL, COLUMN, FORMAT = "v1r", "principle-c1r", "b1d-v1r-1"
LEDGER = "reports/turbmom_ops/b1d/v1r_runs.jsonl"
SOURCES = ("src/turbmom/b1d_v1r.py", "src/turbmom/b1d_rough.py", "src/turbmom/b1d_v1.py", "src/turbmom/sigma.py")
TOOL = "tools/b1d_v1r_rows.py"
CHECK_LOG = "validation/turbmom_b1d_v1r_check.log"
SOLVED, NO_FORM = "rough_wall", "rough_wall_transitional"
HELD, SHIFT_ACCEPTED = 1e-5, 0.1                                  # SPEC section 4
FRONT = (
    "principle-c1r: version 1 (principle-c1, unchanged) plus the fully rough wall of D90 revision 2, one imported constant, B_s = 8.5.",
    "**All 13 roughness rows are calibration rows** (SPEC section 9). A pass here is a calibration result: it is no prediction and no "
    "evidence for the form.",
    "The form needs the row class rough_wall: a validity window, so this version is never a full pass. The six transitional rows "
    "have no form and read \"cannot run\", a fail.",
    "Every other row is version 1's own function on the same input and keeps version 1's published result; it is not in this table.",
)
# off-row stand-ins (flow, inputs, quantity, a start's centre); at least 2% from every row by tools/b1d_row_guard.py
TRIAL = (({"r_over_k": 40.0, "Re_D": 7e5}, "lambda", 0.04), ({"Re_tau": 600.0, "k_over_H": 0.08, "k_s_over_k": 1.05}, "dU+", 7.0))


class Refused(ValueError):
    """the records can't be turned into answers."""


def the_rows(run_rows):
    """the 13 roughness rows, or their stand-ins with invented centres."""
    if run_rows:
        return {i: r for i, r in S.load_rows().items() if r["flow"] in (SOLVED, NO_FORM)}
    real = {r["quantity"]: r for r in S.load_rows().values() if r["flow"] == SOLVED}
    return {f"trial.{q}.{n}": dict(real[q], row_id=f"trial.{q}.{n}", case_inputs=c, value_centre=v, cal={}, scored=True)
            for n, (c, q, v) in enumerate(TRIAL)}


def case_of(row):
    c = row["case_inputs"]
    if row["flow"] != SOLVED:
        raise Refused(f"{row['row_id']}: no form for the row class {row['flow']}")
    if row["quantity"] == "lambda":
        return dict(flow="rough_pipe", Re_b=c["Re_D"], ks=1 / c["r_over_k"], utau=math.sqrt(row["value_centre"] / 8), row_flow=row["flow"])
    return dict(flow="rough_channel", Re_tau=c["Re_tau"], ks=c["k_over_H"] * c["k_s_over_k"], row_flow=row["flow"])


def plan(rows):
    return [i for i, r in rows.items() if r["flow"] == SOLVED]


def ledgers(args):
    local = Path(args.out) / "v1r_runs.jsonl"
    if not args.run_rows:
        return [local]
    try:
        return [local, ledger_of(args.ledger)]
    except AdapterError as e:
        raise SystemExit(f"refused: {e}") from None


def part_path(out, index):
    return Path(out) / "v1r_records" / f"{index:03d}.json"


def provenance():
    prov = R.provenance(ROOT, R.V1)
    prov["source_sha256"].update({f: R.committed(ROOT, f) for f in SOURCES})
    prov["tool_sha256"][TOOL] = R.committed(ROOT, TOOL)
    prov["script"] = TOOL
    return prov


def solve_row(row):
    return dict(R.row_header(row), **X.records(case_of(row), lambda v: S.step2_limit(row, v)))


def run_part(args, index):
    if (Path(args.out) / "records").exists():
        raise SystemExit("refused: --out holds records of the reference runner")
    lists, rows = ledgers(args), the_rows(args.run_rows)
    rid = plan(rows)[index]
    R.require_permission(args, [MODEL], [rid], rows)                            # every route solves here
    lock = Path(args.out) / "running" / f"{index:03d}.lock"
    lock.parent.mkdir(parents=True, exist_ok=True)
    with open(lock, "ab") as held:
        try:
            fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise SystemExit(f"refused: part {index:03d} is running in another process") from None
        path = part_path(args.out, index)
        if path.exists():
            return
        events, mine = read_runs(lists), out_id(args.out)
        before = [e for e in events if e["event"] == "written" and e["rows"] == [rid]]
        if before and not (args.repeat_of in {e["out"] for e in before} and (args.reason or "").strip()):
            raise SystemExit(f"refused: {rid} was solved before; give --repeat-of <that run> and --reason")
        event = dict(model=MODEL, solver="wall", index=index, rows=[rid], out=mine, machine=R.machine(), trial=not args.run_rows,
                     attempt=1 + sum(e["event"] == "start" and e["rows"] == [rid] and e["out"] == mine for e in events))
        if before:
            event.update(repeat_of=args.repeat_of, reason=args.reason)
        began = R.now()
        R.append_run(lists, dict(event, event="start", time=began))
        try:
            solved = solve_row(rows[rid])
            lacks = missing_labels(rows[rid], solved)
            if lacks:
                raise RuntimeError(f"the solver gave no {lacks}; no record is written")
            R.write(path, dict(format=FORMAT, model=MODEL, trial=not args.run_rows, provenance=provenance(), rows={rid: solved},
                               run=dict(start=began, end=R.now(), machine=event["machine"], attempt=event["attempt"], out=mine)))
        except BaseException as exc:
            fault = isinstance(exc, (R.MachineFault, MemoryError, OSError, KeyboardInterrupt))
            R.append_run(lists, dict(event, event="failed", fault=fault, time=R.now(), error=scrub(f"{type(exc).__name__}: {exc}")[:500]))
            raise
        R.append_run(lists, dict(event, event="written", time=R.now(), record_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))


# -------------------------------------------------------------------------------------------------------------- answers

def checks():
    """(section 8 entry, largest difference of the two codes) from the committed check log."""
    text = (ROOT / CHECK_LOG).read_text(encoding="utf-8")
    if not text.rstrip().endswith("failed: 0"):
        raise Refused(f"{CHECK_LOG}: a check failed")
    if not all(re.search(rf"^{k} {f}\s.*PASS$", text, re.M) for k in "ABD" for f in ("rough_pipe", "rough_channel")):
        raise Refused(f"{CHECK_LOG}: a check of SPEC section 8 is missing")
    entry = dict(result="pass", log=CHECK_LOG)
    return dict(laminar=entry, manufactured=entry), max(float(x) for x in re.findall(r"^D .*diff (\S+)", text, re.M))


def word(function, choices, where):
    good = []
    for c in choices:
        try:
            function(c)
            good.append(c)
        except S.Refused:
            pass
    if len(good) != 1:
        raise Refused(f"{where}: the scorer accepts {len(good)} status words")
    return good[0]


def answer(rid, row, solves, prov, diff):
    out = dict(row_id=rid, column=COLUMN, inputs=S.inputs_of(row), single_code=False, solves={},
               provenance=dict(commit=prov["commit"], script=TOOL))
    for name, solve in solves.items():
        out["solves"][name] = dict(starts=[dict(s, status=word(lambda c, s=s: S.start_state(dict(s, status=c), row, None, rid), S.STATES, rid))
                                           for s in solve["starts"]])
    if diff is not None:
        out["second_code"] = dict(max_rel_difference=diff)

    def state(c):
        if S.row_state(dict(out, status=c), row, None, rid)[0] != c:
            raise S.Refused(c)
    out["status"] = word(state, S.ROW_STATES, rid)
    return out


def held(record):
    return any(v == "inf" or v > HELD for v in record["newton_correction"].values())


def ruled(record, digest, ruling, rid):
    accept = all(v != "inf" and v < SHIFT_ACCEPTED for v in record["newton_shift"].values())
    if ruling["record_sha256"] != digest or ruling["ruling"] not in ("accept", "unconverged") or (ruling["ruling"] == "accept") != accept:
        raise Refused(f"ruling on {rid}: another record, or not what the recorded shifts allow")
    if accept:
        return record["solves"]
    return {s: dict(starts=[dict(start=t["start"], iteration_converged=False, grid=(t.get("grids") or [t.get("grid")])[-1],
                                 attempts=[f"held solve ruled unconverged ({ruling['report']})"]) for t in v["starts"]])
            for s, v in record["solves"].items()}


def read(directory, rows, trial):
    got, stamps = {}, set()
    for path in sorted((Path(directory) / "v1r_records").glob("*.json")):
        rec = json.loads(path.read_text(encoding="utf-8"))
        if rec["format"] != FORMAT or rec["trial"] != trial or not set(rec["rows"]) <= set(plan(rows)):
            raise Refused(f"{path.name}: not a record of this set")
        stamps.add(json.dumps([rec["provenance"]["source_sha256"], rec["provenance"]["tool_sha256"]], sort_keys=True))
        got.update({rid: (r, rec["provenance"], hashlib.sha256(path.read_bytes()).hexdigest()) for rid, r in rec["rows"].items()})
    if set(got) != set(plan(rows)):
        raise Refused("a part has no record yet; nothing is read until every part is in")
    if len(stamps) != 1:
        raise Refused("the parts were not made by identical sources and tools")
    return got


def build(directory, trial, rulings=()):
    rows = the_rows(not trial)
    records, (section8, diff) = read(directory, rows, trial), checks()
    rulings = {r["row_id"]: r for r in rulings}
    if set(rulings) - {i for i, r in records.items() if held(r[0])}:
        raise Refused("a ruling on a row that is not held")
    lines, answers = [f"# B1D: {COLUMN}, roughness rows" + (" (trial: off-row stand-ins, invented centres)" if trial else ""), ""], []
    lines += [f"- {x}" for x in FRONT] + [f"- Checks of SPEC section 8 and the second code: `{CHECK_LOG}`; largest difference {diff:.1e}.", ""]
    for rid, row in rows.items():
        if row["flow"] == NO_FORM:
            answers.append(answer(rid, row, {s: X.V.cannot_run() for s in S.solve_names(row)}, dict(commit="none"), None))
            continue
        record, prov, digest = records[rid]
        solves = record["solves"]
        if held(record):
            if rid not in rulings:
                lines += [f"## {rid}", f"- HELD (SPEC section 4): correction {record['newton_correction']}; no answer; record sha256 {digest}", ""]
                continue
            solves = ruled(record, digest, rulings[rid], rid)
        a = answer(rid, row, solves, prov, diff)
        answers.append(a)
        lines += [f"## {rid}: {a['status']}", f"- Newton correction {record['newton_correction']}, shift in step-2 limits {record['newton_shift']}"]
        lines += [f"- finer grids ({s}), start {f['start']}: " + ", ".join(f"{n}: {'failed' if v is None else format(v, '.7g')}"
                  for n, v in zip(f["grids"], f["values"])) + (f"; LABEL {'; '.join(f['labels'])}" if f["labels"] else "")
                  for s, both in record["finer_grids"].items() for f in both]
        lines += [f"- failed solve: {x}" for x in record["failed_checks"]] + [""]
    doc = dict(format=S.FORMAT, answers=answers,
               columns={COLUMN: dict(cal_key=None, reference=None, section8={f: section8 for f in (SOLVED,)})})
    try:
        S.evaluate(json.loads(json.dumps(doc)), rows)
    except S.Refused as e:
        raise Refused(f"the scorer refuses the answers: {e}") from None
    return doc, "\n".join(lines) + "\n"


def tables(path):
    with tempfile.TemporaryDirectory() as tmp:
        md, js = Path(tmp) / "t.md", Path(tmp) / "t.json"
        got = subprocess.run([sys.executable, str(ROOT / "tools/b1d_score.py"), str(path), "--md", str(md), "--json", str(js)],
                             capture_output=True, text=True)
        if got.returncode:
            raise Refused(f"the scorer refuses the answers file: {got.stderr.strip()[-300:]}")
        return md.read_text(encoding="utf-8")


def read_answers(args):
    trial = args.trial
    if args.blind:
        rows = the_rows(not trial)
        found = [dict(row_id=i, record_sha256=d, correction=r["newton_correction"], shift_in_step2_limits=r["newton_shift"])
                 for i, (r, _, d) in read(args.directory, rows, trial).items() if held(r)]
        Path(args.blind).write_text(json.dumps(dict(held=found), indent=1) + "\n", encoding="utf-8")
        print(f"{len(found)} held rows written")
        return 0
    rulings = json.loads(Path(args.rulings).read_text(encoding="utf-8"))["rulings"] if args.rulings else ()
    doc, text = build(args.directory, trial, rulings)
    Path(args.answers).write_text(json.dumps(doc, indent=1, allow_nan=False) + "\n", encoding="utf-8")
    Path(args.page).write_text(text + ("" if trial else "\n" + tables(args.answers)), encoding="utf-8")
    print(f"{len(doc['answers'])} answers written")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("plan")
    st = sub.add_parser("start")
    st.add_argument("--out", required=True)
    st.add_argument("--run-rows", action="store_true")
    st.add_argument("--ledger", default=str(ROOT / LEDGER))
    st.add_argument("--repeat-of")
    st.add_argument("--reason")
    an = sub.add_parser("answers")
    an.add_argument("directory")
    for name in ("--answers", "--page", "--blind", "--rulings"):
        an.add_argument(name)
    an.add_argument("--trial", action="store_true")
    args = ap.parse_args(argv)
    if args.command == "plan":
        for run_rows in (False, True):
            print("rows (--run-rows):" if run_rows else "trial:")
            print("\n".join(f"  {i:03d} {rid}" for i, rid in enumerate(plan(the_rows(run_rows)))))
        return 0
    if args.command == "answers":
        if not args.blind and not (args.answers and args.page):
            raise SystemExit("give --answers and --page, or --blind")
        try:
            return read_answers(args)
        except Refused as e:
            raise SystemExit(f"refused: {e}") from None
    todo = plan(the_rows(args.run_rows))
    R.require_permission(args, [MODEL], todo, the_rows(args.run_rows))
    for index in range(len(todo)):                                             # seconds in all: one process, in order
        run_part(args, index)
        print(f"{index:03d}: written", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
