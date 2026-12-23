#!/usr/bin/env python3
"""Join the SSG/LRR-omega runs into one answers document for the frozen scorer, and write the column's quoted page.

    python tools/b1d_rsm_join.py --six DIR --other DIR --walls DIR --answers A.json --notes N.md [--document D.md]
                                 [--trial] [--six-rulings R.json] [--other-rulings R.json] [--walls-rulings R.json]

DIR: the run directory of tools/b1d_rsm_rows.py (--six), tools/b1d_rsm_other.py (--other) and tools/b1d_rsm_walls.py
(--walls); --add, when given, is tools/b1d_rsm_walls_add.py's (the five CPQS cases and
Corenflos intermediate from their own wall values), whose answers count for their rows. --layers, when given, is tools/b1d_rsm_layers.py's (sink and supersonic). Each is read by its own reader, in its own process, so nothing is written unless all three are complete; all
must have been solved with identical model files. For the rows of the two-wall cases the answers of --walls (SPEC's own
starts) count and those of the rms-start runs are printed beside; no other mixing. The rough-wall rows are answered
"cannot run": the published model has no roughness condition. The free-shear rows are not answered, and the sink and supersonic rows only with --layers.
The joined answers must pass the frozen scorer (tools/b1d_score.py). --document writes the front matter and notes
followed by the scorer's own tables; tools/b1d_publish.py cannot take these records (it reads the reference adapter's
notes and record layout), so this document is the column's quoted page. Only counts are printed.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rsm_answers as A  # noqa: E402
import b1d_rsm_other as O  # noqa: E402
import b1d_rsm_rows as T  # noqa: E402
import b1d_score as S  # noqa: E402

READERS = (("six", ["tools/b1d_rsm_answers.py"]), ("other", ["tools/b1d_rsm_other.py", "answers"]),
           ("walls", ["tools/b1d_rsm_walls.py", "answers"]), ("layers", ["tools/b1d_rsm_layers.py", "answers"]),
           ("add", ["tools/b1d_rsm_walls_add.py", "answers"]))
OPTIONAL = ("layers", "add")
ROUGH = ("rough_wall", "rough_wall_transitional")
FRONT = (
    "Column: SSG/LRR-omega (SSGLRR-RSM-w2012, NASA TMR), a further yardstick with transport equations for the stresses. "
    "Page: reports/turbmom_ops/b1d/baseline_rsm.md.",
    "Rows of two-wall cases are started from each wall's own friction velocity (SPEC section 4) and only those results "
    "are scored. The earlier runs of the same cases from one rms value for both walls are printed beside, never scored.",
    "Laminar test for this column: the largest k/(omega nu) below 1. Algebraic stress models are not covered by that "
    "sentence of SPEC section 4.",
    "Rough-wall rows read \"cannot run\", a fail: no roughness condition is published for this model.",
    "Free shear is absent: it is not solved for this column (unfinished). Its rows read \"not run\".",
    "Second code: this model's own, written from the TMR text; no other model's comparison is used. Logs: "
    "validation/turbmom_b1d_ssglrr_compare.log, _extremes.log, _rotation.log, _more_compare.log.",
    "Sign: omega^(-1/2) and every normal stress (so k) are positive at every node of every accepted and check solve by "
    "the solvers' starts, grid transfers and step limiter (baseline_rsm.md section 20; "
    "validation/turbmom_b1d_ssglrr_positivity.log, off the rows).",
    "Acceptance of a solve: one full, unlimited Newton step changes no unknown by more than the tolerance (relative; "
    "1e-7, the tighter check 1e-8) at a pseudo-time step above 1e4 flow times, the driving value and its constraint "
    "included. No node-by-node residual is tested in acceptance, neither on limited nor on unlimited unknowns; the "
    "residual enters through SPEC section 4's held-row correction J^-1 R (central differences, no pseudo-time, held "
    "above 1e-5).",
)


ABSENT = ("Part one of two: the wall flows. Sink flow and supersonic channel and pipe (13 rows) are part two, frozen "
          "before part one was opened (baseline_rsm_part2.md) and published whatever it shows. Their rows read "
          "\"not run\" here.")
ALWAYS = (
    "Held rows (SPEC section 4) appear in the tables as \"not run: no answer given\".",
    "Six verdicts have no second-code comparison at their rotation rate: rotating channel Ro 2.1 and 2.7 (both walls), "
    "rotating pipe N 2 and 4. Off the rows, at Ro 2.5 and at N 3, neither code converged.",
    "Couette-Poiseuille near zero stress: the per-wall runner reaches its answer by carrying up the 100-cell field. "
    "Started directly on 200 cells both starts fail there, and on 400 the tenfold one (judge, off the rows), so "
    "agreement of the two starts is weak evidence of a unique solution there.",
)
NOT_ADDED = ("Corenflos intermediate and the five CPQS rows: the source gives a reference value for the wall that has no "
             "row, but the runs joined here did not start that wall from it (Corenflos started it from the other wall's "
             "value; the CPQS rows are from the rms-start run).")
ADDED = ("The five CPQS rows and Corenflos intermediate are started from each wall's own reference value (the wall "
         "without a row from the source's value), on a grid graded at each wall by that wall's value; those results count "
         "and the earlier ones are printed beside. \"unconverged\" on these six means this iteration on this grid; off the rows the same "
         "start reached the common solution on another grid.")
LAYERS = ("Sink flow and supersonic channel and pipe: second code turbmom_b1d_ssglrr_layers_compare.log; checks of SPEC "
          "section 8 from turbmom_b1d_ssglrr_laminar_layers.log and the flow's own lines of "
          "turbmom_b1d_ssglrr_layers_mms.log. That second code covers one condition per flow; the judge's own solver adds "
          "the sink at K 2e-6 and the channel at Mach 2 and 3.3, within 2e-5.")


def front(layers, added=False):
    quote = ("The partial headline and the \"of 117\" in the tables below are not to be quoted. The count to quote is "
             "the one stated here; other models are compared on the same " + ("112" if layers else "99 wall") +
             " rows only.")
    return FRONT + ALWAYS + (quote, ADDED if added else NOT_ADDED, LAYERS if layers else ABSENT)


def take_added(parts, added, held):
    """(parts without the rows of the added run, then it; {row_id: the answer it replaces})."""
    ids = {a["row_id"] for a in added["answers"]} | set(held)
    beside, out = {}, []
    for doc in parts:
        beside.update({a["row_id"]: a for a in doc["answers"] if a["row_id"] in ids})
        out.append(dict(doc, answers=[a for a in doc["answers"] if a["row_id"] not in ids]))
    return out + [added], beside


def wall_rows(rows):
    return [i for i, r in rows.items() if r["scored"] and r["flow_kind"] == "wall"
            and not r["flow"].startswith("compressible")]


def first_edition():
    return S.load_rows(tuple(S.B1D / "edition1" / p.name for p in S.ROW_FILES))


def layer_rows(rows):
    """the sink and supersonic rows that are scored."""
    return [i for i, r in rows.items() if r["scored"]
            and (r["flow_kind"] == "sink" or r["flow"].startswith("compressible"))]


def count_line(doc, rows, edition, layers=False):
    """rows passed in one edition: among the wall rows, and with the sink and supersonic run joined among those too;
    how many of them this model cannot run."""
    results = S.evaluate(json.loads(json.dumps(doc)), rows)[1]
    others = layer_rows(rows)
    ids = wall_rows(rows) + (others if layers else [])
    states = [r["status"] for (rid, _), r in results.items() if rid in set(ids)]
    rough = sum(rows[i]["flow"] in ROUGH for i in ids)
    what = f"rows passed (wall rows, with the {len(others)} sink and supersonic rows)" if layers else "wall rows passed"
    tail = "." if layers else f"; {len(others)} sink and supersonic rows not run."
    return f"{edition}: {states.count('pass')} of {len(ids)} {what}, {rough} of them rough rows it cannot run{tail}"


def edition_text():
    """SPEC section 13's text for the top of every table, as it stands there."""
    spec = (S.B1D / "SPEC.md").read_text(encoding="utf-8").split("## 13. Limits of the freeze")[1]
    block = spec.split("the tables:")[1].lstrip("\n").split("\n")
    out = []
    for line in block:
        if not line.lstrip().startswith(">"):
            break
        out.append(line.strip())
    if not out:
        raise A.Refused("SPEC section 13's text for the tables was not found")
    return "\n".join(out)


def above_tables(rendered, text):
    """the text directly above every table of the scorer's output."""
    out, pending = [], False
    for line in rendered.split("\n"):
        if line.startswith("## "):
            pending = True
        elif pending and line.startswith("|"):
            out += [text, ""]
            pending = False
        out.append(line)
    return "\n".join(out)


def same_model(dirs):
    """every source file the runs have in common has one hash."""
    seen = {}
    for directory in dirs:
        for path in sorted((Path(directory) / "rsm_records").glob("*.json")):
            for name, digest in json.loads(path.read_text(encoding="utf-8"))["provenance"]["source_sha256"].items():
                if seen.setdefault(name, digest) != digest:
                    raise A.Refused(f"the runs were not solved with identical model files: {name}")


def join(docs):
    """one answers document from several: same columns merged, a row answered twice or a check declared twice with a
    different result refused."""
    columns, answers, seen = {}, [], set()
    for doc in docs:
        for name, col in doc["columns"].items():
            have = columns.setdefault(name, dict(cal_key=col["cal_key"], reference=col["reference"], section8={}))
            if (have["cal_key"], have["reference"]) != (col["cal_key"], col["reference"]):
                raise A.Refused(f"column {name} is declared in two ways")
            for flow, checks in col["section8"].items():
                if have["section8"].setdefault(flow, checks) != checks:
                    raise A.Refused(f"column {name}: two different checks for {flow}")
        for a in doc["answers"]:
            key = (a["row_id"], a["column"])
            if key in seen:
                raise A.Refused(f"{a['row_id']} is answered twice")
            seen.add(key)
            answers.append(a)
    return dict(format=S.FORMAT, columns=columns, answers=answers)


def blocks(text):
    """{row_id: [lines]} of a reader's notes."""
    out, row = {}, None
    for line in text.splitlines():
        if line.startswith("## "):
            row = line[3:]
            out[row] = []
        elif row and line.startswith("- "):
            out[row].append(line)
    return out


def take_walls(six, other, walls, walls_notes):
    """(documents to join, {row_id: rms answer}) with the two-wall rows of the rms runs set aside. `walls_notes` holds
    the rows of the walls run that have no answer (held)."""
    two = {a["row_id"] for a in walls["answers"]} | set(walls_notes)
    beside, docs = {}, []
    for doc in (six, other):
        beside.update({a["row_id"]: a for a in doc["answers"] if a["row_id"] in two})
        docs.append(dict(doc, answers=[a for a in doc["answers"] if a["row_id"] not in two]))
    return docs + [walls], beside


def said(answer):
    """one line on an rms-start answer: its status and each start's values."""
    values = "; ".join(f"start {s['start']}: " + (" ".join(format(v, '.6g') for v in s["values"])
                                                   if "values" in s else "no value")
                       for s in answer["solves"]["main"]["starts"])
    return f"- rms start, printed beside and never scored: {answer['status']}; {values}"


def cannot_run(rows, column, commit):
    """the answers of the rough-wall rows."""
    out = []
    for rid, row in rows.items():
        if row["flow"] not in ROUGH:
            continue
        starts = [dict(start=i, status="cannot run", iteration_converged=False, cannot_run=S.NO_FORM) for i in (1, 2)]
        out.append(dict(row_id=rid, column=column, inputs=S.inputs_of(row), status="cannot run", single_code=False,
                        provenance=dict(commit=commit, script="tools/b1d_rsm_join.py"),
                        solves={name: dict(starts=starts) for name in S.solve_names(row)}))
    return out


def run_lists(dirs):
    """faults, further attempts and repeats from the runs' own lists."""
    out = []
    for name, directory in dirs:
        path = Path(directory) / "rsm_runs.jsonl"
        events = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()] \
            if path.is_file() else []
        out.append(f"- {name}: {sum(e['event'] == 'written' for e in events)} records written, "
                   f"{sum(e['event'] == 'failed' for e in events)} failed parts")
        for e in events:
            if e["event"] == "failed":
                out.append(f"  - {name} part {e['index']}: {'machine fault' if e.get('fault') else 'failed'}: "
                           f"{e.get('error', '')}")
            elif e["event"] == "start" and (e["attempt"] > 1 or e.get("repeat_of")):
                out.append(f"  - {name} part {e['index']}: attempt {e['attempt']}"
                           + (f", repeat of {e['repeat_of']}: {e.get('reason')}" if e.get("repeat_of") else ""))
    return out


CHECK_SETS = dict(six="run1", other="run2", walls="walls", add="added", layers="layers")
SPEC_STATUS = "SPEC status applies (possibly a coarse-grid state)"
STANDS = "stands"
FAILED_READINGS = (
    "Failed node-residual readings, all listed, none solved again (baseline_rsm.md sections 22 and 23). By the reading "
    "as ruled: run 1 part 029 (rotating pipe, a check solve), per-wall part 008 (Couette-Poiseuille CP3, a solve in the "
    "accepted grids), sink part 007 (K 1.5e-6) and part 008 (K 2.5e-6), each a solve in the accepted grids. Their rows "
    "stand by the check for false coarse-grid states: both starts have an accepted pair and agree, neither carries a "
    "finer-grid label, no failure is on the finest grid and |R| is at most 1e-9 of the column.",
    "Above the line by the first reading only (run 1 part 013, per-wall parts 001 and 004): they pass the reading as "
    "ruled after the numbers had been seen (symmetry-zero components, section 22).",
    "The check cannot exclude a false state shared by both starts on every grid to 3200.",
)


def check_notes(check, replay, source, scored):
    """the statements the check for false coarse-grid states and the replay put on the page, for the record that counts
    for each scored row. `check`: the lines of b1d_rsm_holes.py; `replay`: the lines of the replay list; `source`:
    {row_id: run of CHECK_SETS whose record counts}. -> (front lines, {row_id: [lines]})."""
    got = {}
    for line in check:
        head = line.split(" | ")
        words = head[0].split()
        if len(head) > 2 and len(words) == 3:
            got[(words[0], words[2])] = (int(words[1]), head[3].endswith("yes"), head[-1])
    done = {(x["runner"], x["part"]) for x in replay}
    runner = dict(run1="b1d_rsm_rows", run2="b1d_rsm_other", walls="b1d_rsm_walls", added="b1d_rsm_walls_add",
                  layers="b1d_rsm_layers")
    missing = sorted(r for r in scored if r in source and (source[r], r) not in got)
    if missing:
        raise A.Refused(f"rows without a line of the check: {', '.join(missing)}")
    counted = {r: got[(source[r], r)] for r in scored if r in source}
    pending = sorted(r for r, (part, _, _) in counted.items() if (runner[source[r]], part) not in done)
    spec = sorted(r for r, (_, _, cat) in counted.items() if cat == SPEC_STATUS)
    judge = sorted(r for r, (_, _, cat) in counted.items() if cat not in (SPEC_STATUS, STANDS))
    if judge:
        raise A.Refused(f"rows waiting for the judge: {', '.join(judge)}")
    fine = sorted(r for r, (_, to, _) in counted.items() if to)
    front = (
        f"Check for false coarse-grid states, in scored rows ({len(scored)}): {len(counted) - len(spec)} stand, "
        f"{len(spec)} have SPEC's own status and are possibly a coarse-grid state, {len(scored) - len(counted)} have no "
        "record (cannot run or not answered). The record that counts: the per-wall run for the two-wall cases, the added "
        "run where it solved the row again, else run 1, run 2 or the sink and supersonic run.",
        "Possibly a coarse-grid state: " + (", ".join(spec) or "none") + ".",
        "Node-by-node replay pending: " + (", ".join(pending) or "none") + ".",
        "An accepted pair already ending at 3200 cells or finer, which no finer grid tests: " + (", ".join(fine) or "none")
        + ".",
    ) + FAILED_READINGS
    per_row = {}
    for r in spec:
        per_row.setdefault(r, []).append("- possibly a coarse-grid state (SPEC's own status applies)")
    for r in pending:
        per_row.setdefault(r, []).append("- node-by-node replay pending")
    return front, per_row


def page(front, per_row, lists):
    lines = ["# B1D: the SSG/LRR-omega column", ""] + [f"{x}" + "\n" for x in front]
    lines += ["## Runs: faults and repeats", ""] + lists + ["", "## Notes by row", ""]
    for rid, block in per_row.items():
        lines += [f"### {rid}"] + block + [""]
    return "\n".join(lines) + "\n"


def document(doc, notes, rows, answers_sha=None):
    """the front matter and notes, then the frozen scorer's tables."""
    rendered = S.render(S.build(doc, rows, answers_sha=answers_sha), rows)
    return notes + "\n---\n\n" + above_tables(rendered, edition_text())


def rows_of(trial):
    if not trial:
        return S.load_rows()
    return {i: dict(r, cal={}) for i, r in {**T.trial_rows(), **O.trial_rows()}.items()}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    for name, _ in READERS:
        ap.add_argument(f"--{name}", required=name not in OPTIONAL)
        ap.add_argument(f"--{name}-rulings")
    ap.add_argument("--answers", required=True)
    ap.add_argument("--notes", required=True)
    ap.add_argument("--document")
    ap.add_argument("--check", help="the output of tools/b1d_rsm_holes.py")
    ap.add_argument("--replay", help="the replay list (rsm_residual_replay.jsonl), with --check")
    ap.add_argument("--trial", action="store_true")
    args = ap.parse_args(argv)
    if args.document and args.trial:
        raise SystemExit("refused: the scorer's tables need the rows' own fields; no --document with --trial")
    try:
        readers = [(name, reader) for name, reader in READERS if getattr(args, name)]
        dirs = [(name, getattr(args, name)) for name, _ in readers]
        same_model([d for _, d in dirs])
        docs, notes = {}, {}
        with tempfile.TemporaryDirectory() as tmp:
            for name, reader in readers:
                a, n = Path(tmp) / f"{name}.json", Path(tmp) / f"{name}.md"
                cmd = [sys.executable, str(ROOT / reader[0]), *reader[1:], getattr(args, name), "--answers", str(a),
                       "--notes", str(n)] + (["--trial"] if args.trial else [])
                rulings = getattr(args, f"{name}_rulings")
                cmd += ["--rulings", rulings] if rulings else []
                done = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
                if done.returncode:
                    raise A.Refused(f"the {name} run: {done.stderr.strip().splitlines()[-1]}")
                docs[name] = json.loads(a.read_text(encoding="utf-8"))
                notes[name] = blocks(n.read_text(encoding="utf-8"))
        rows = rows_of(args.trial)
        unanswered = {r for r, block in notes["walls"].items() if any("HELD (SPEC" in x for x in block)}
        parts, beside = take_walls(docs["six"], docs["other"], docs["walls"], unanswered)
        per_row = {}
        for name in ("six", "other", "layers"):
            per_row.update(notes.get(name, {}))
        for rid in set(beside) | {a["row_id"] for a in docs["walls"]["answers"]} | unanswered:
            old = [x.replace("- ", "- rms start run: ", 1) for x in per_row.get(rid, [])]
            per_row[rid] = notes["walls"].get(rid, []) + ([said(beside[rid])] if rid in beside else []) + old
        if "add" in docs:
            held = {r for r, block in notes["add"].items() if any("HELD (SPEC" in x for x in block)}
            parts, replaced = take_added(parts, docs["add"], held)
            for rid in set(replaced) | {a["row_id"] for a in docs["add"]["answers"]} | held:
                old = [x.replace("- ", "- earlier run: ", 1) for x in per_row.get(rid, [])]
                line = [said(replaced[rid]).replace("rms start", "earlier start")] if rid in replaced else []
                per_row[rid] = notes["add"].get(rid, []) + line + old
        doc = join(parts + ([docs["layers"]] if "layers" in docs else []))
        if not args.trial:
            column = next(iter(doc["columns"]))
            doc["answers"] += cannot_run(rows, column, docs["six"]["answers"][0]["provenance"]["commit"])
        head = front("layers" in docs, "add" in docs)
        if args.check:
            source = {}
            for name in ("six", "other"):
                source.update({a["row_id"]: CHECK_SETS[name] for a in docs[name]["answers"]})
            source.update({r: "walls" for r in {a["row_id"] for a in docs["walls"]["answers"]} | unanswered})
            if "add" in docs:
                source.update({r: "added" for r in {a["row_id"] for a in docs["add"]["answers"]} | held})
            if "layers" in docs:
                source.update({a["row_id"]: "layers" for a in docs["layers"]["answers"]})
            scored = wall_rows(rows) + (layer_rows(rows) if "layers" in docs else [])
            replay = [json.loads(x) for x in Path(args.replay).read_text(encoding="utf-8").splitlines() if x.strip()]
            more, lines = check_notes(Path(args.check).read_text(encoding="utf-8").splitlines(), replay, source, scored)
            head = head + more
            for r, block in lines.items():
                per_row[r] = block + per_row.get(r, [])
        if not args.trial:
            head = (count_line(doc, rows, "Second edition", "layers" in docs),
                    count_line(doc, first_edition(), "First edition", "layers" in docs)) + head
        text = page(head, {r: per_row[r] for r in rows if r in per_row}, run_lists(dirs))
        data = (json.dumps(doc, indent=1, allow_nan=False) + "\n").encode()
        try:
            S.evaluate(json.loads(data), rows)
            out = document(json.loads(data), text, rows, S.sha256(data)) if args.document else None
        except S.Refused as e:
            raise A.Refused(f"the scorer refuses the joined answers: {e}") from None
    except A.Refused as e:
        raise SystemExit(f"refused: {e}") from None
    Path(args.answers).write_bytes(data)
    Path(args.notes).write_text(text, encoding="utf-8")
    if args.document:
        Path(args.document).write_text(out, encoding="utf-8")
    print(f"{len(doc['answers'])} answers joined")
    return 0


if __name__ == "__main__":
    sys.exit(main())
