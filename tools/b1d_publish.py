#!/usr/bin/env python3
"""The one score document of B1D that is quoted: what the frozen scorer cannot say, then its tables unchanged.

    python tools/b1d_publish.py answers.json --run DIR -o scores.md

DIR is the run directory the records are in, wherever it now is.  Every call is appended to the publish list, refused or
done, and the list goes into the published file.  S-A and k-omega are published together or not at all.

`answers.json` and `answers.json.notes.json` come from tools/b1d_adapter.py; the second must be about the first.  In
front stand the held rows with their corrections, why each missing family is missing, the partial or wall-only label,
the released rows, rows solved more than once and the finer-grid labels.  Behind stand the tables of
tools/b1d_score.py, which is imported and not changed, and every grid's value.
"""
from __future__ import annotations

import argparse
import datetime
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_adapter as A  # noqa: E402
import b1d_score as S  # noqa: E402  (frozen; imported, never edited)

PUBLISH_LIST = "reports/turbmom_ops/b1d/publishes.jsonl"     # append-only; committed with the results
TOGETHER = ("sa", "kw")          # published once, together (launch1.md): neither without the other


def why_missing(result, notes, rows):
    """{family: {column: Counter of reasons}} for the families that are not in every headline."""
    held = {(h["row"], h["column"]) for h in notes["held"]}
    faults = {(h["row"], h["column"]) for h in notes["faults"]}
    out = {}
    for family in result["headline"]["with F7"]["left_out"]:
        for column in result["columns"]:
            why = Counter()
            for r in result["rows"][column]["rows"]:
                if r["family"] != family or r["status"] != "not run":
                    continue
                if (r["row_id"], column) in held:
                    why["held"] += 1
                elif (r["row_id"], column) in faults:
                    why["not run: machine fault"] += 1
                elif r["reasons"] != ["no answer given"]:
                    why[r["reasons"][0]] += 1
                elif notes["wall_only"] and rows[r["row_id"]]["family"] == "F7":
                    why["free shear not solved (wall rows alone)"] += 1
                else:
                    why["no answer given"] += 1
            if why:
                out.setdefault(family, {})[column] = why
    return out


def front(result, notes, rows):
    left = result["headline"]["with F7"]["left_out"]
    two = notes["wall_only"] and set(notes["models"]) == {"sa", "kw"}        # launch1.md rule 4
    label = [result["label"]] + (["wall flows only, two models"] if two else
                                 ["wall rows only"] if notes["wall_only"] else []) \
        + ([f"partial: {', '.join(left)} left out"] if left else []) \
        + ([f"{len(notes['held'])} rows held"] if notes["held"] else []) \
        + ([f"{len(notes['faults'])} rows not run: machine fault"] if notes["faults"] else [])
    lines = [f"# B1D published scores ({'; '.join(label)})", "",
             "Quote this file only. The tables further down come from the frozen scorer, which has no word for a held "
             "row or a machine fault: there both read \"not run: no answer given\".", ""]
    if any(run["out"] == A.ACCIDENT for r in notes["repeats"] for run in r["runs"]):
        lines[2:2] = [f"**Some of these rows were solved once before this run, by accident (run {A.ACCIDENT}; its "
                      "records are kept sealed). The scores here are from the scored run alone.**", ""]
    lines[2:2] = [f"**{column}: {why}, not shown.**" for column, why in notes["left_out"].items()] \
        + ([""] if notes["left_out"] else [])
    if result["invented"]:
        lines += ["**THE ANSWERS ARE INVENTED.**", ""]
    lines += [f"Made with{notes.get('stamp', '').replace(';', '', 1)}.", ""]
    lines += [f"## Held rows: {len(notes['held'])}", ""]
    lines += [f"- {h['row']} [{h['column']}]: **held**, neither passed nor failed; Newton correction "
              + ", ".join(f"{n} {v if isinstance(v, str) else format(v, '.3g')}" for n, v in h["corrections"].items())
              + f" (above {A.HELD_ABOVE:g}); record sha256 {h['record_sha256']}" for h in notes["held"]] or ["None."]
    lines += ["", "## Not run: machine fault", ""]
    lines += [f"- {h['row']} [{h['column']}]: {h['what']}" for h in notes["faults"]] or ["None."]
    if notes["repeated_after_fault"]:
        lines.append(f"- Faulted and then repeated: {', '.join(notes['repeated_after_fault'])}.")
    lines += ["", "## Why families are missing", ""]
    missing = why_missing(result, notes, rows)
    for family, per in missing.items():
        for column, why in per.items():
            lines.append(f"- {family} {S.FAMILY_NAMES[family]} [{column}]: "
                         + "; ".join(f"{n} rows {reason}" for reason, n in sorted(why.items())))
    if not missing:
        lines.append("No family is missing.")
    if notes["ruled"]:
        lines += ["", "## Held solves released by the judge", ""]
        lines += [f"- {r['row']} [{r['model']}] {r['solve']}: {r['ruling']} (correction {r['correction']}; {r['report']})"
                  for r in notes["ruled"]]
    lines += ["", "## Rows solved more than once", ""]
    for r in notes["repeats"]:
        lines.append(f"- {r['row']} [{r['column']}], record used {r['used']}:")
        lines += [f"  - run {x['out']} at {x['time']}: record {x['record_sha256']}"
                  + (f", repeat of {x['repeat_of']}: {x['reason']}" if x["repeat_of"] else "") for x in r["runs"]]
    if not notes["repeats"]:
        lines.append("None in the run list.")
    if notes["not_in_run_list"]:
        lines.append(f"- NOT IN THE RUN LIST ({len(notes['not_in_run_list'])} records): "
                     + ", ".join(notes["not_in_run_list"]))
    if notes["ruled_fails"]:
        lines += ["", "## Manufactured-solution lines that FAIL and bar no row", "",
                  f"Ruled line by line in {A.FREE_RULING}. They stay FAIL; the tables' \"pass\" of the check rests on "
                  "that ruling."]
        lines += [f"- {x['flow']} {x['model']} {x['fields']} {x['quantity']}: FAIL ({x['log']})"
                  for x in notes["ruled_fails"]]
    lines += ["", "## Failed check solves (SPEC section 4 step 3)", ""]
    lines += [f"- {x}" for x in notes["failed_checks"]] or ["None."]
    lines += ["", "## Finer-grid labels (SPEC section 4; no status changes; held rows' values are not shown)", ""]
    lines += [f"- {x}" for x in notes["labels"]] or ["None."]
    return "\n".join(lines) + "\n"


def same_tools(doc):
    """the answers name the adapter and publish step that made them: they must be the files here."""
    now = A.tool_stamp()
    found = [s["provenance"]["script"] for s in doc["answers"] if "tools/b1d_adapter.py" in s["provenance"]["script"]]
    if {s["column"] for s in doc["answers"]} != {s["column"] for s in doc["answers"]
                                                 if s["provenance"]["script"].endswith(now)} or \
            not all(x.endswith(now) for x in found):
        raise S.Refused("the answers were made with another adapter or publish step: run the adapter again (no row "
                        "is solved again)")
    return now


def run_must_be_at_rest(run_dir, notes):
    """the run directory the answers were made from, with no part of a published model running in it or anywhere."""
    mark = Path(run_dir) / "out_id"
    if not mark.is_file() or mark.read_text(encoding="utf-8").strip() != notes["run_id"]:
        raise S.Refused("--run is not the directory these answers were made from")
    there = {A.sha256_of(p) for p in (Path(run_dir) / "records").glob("*.json")}
    if not set(notes["records"].values()) <= there:
        raise S.Refused("--run does not hold every record these answers were made from")
    busy = A.running_models(run_dir, notes["runs"]) & (set(notes["models"]) | set(TOGETHER))
    if busy:
        raise S.Refused(f"parts of {', '.join(sorted(busy))} are running; wait, run the adapter again, then this")
    if set(TOGETHER) & set(notes["models"]) and not set(TOGETHER) <= set(notes["models"]):
        raise S.Refused("S-A and k-omega are published together: every wall row of both needs a record or a named "
                        "fault, and both must be in the answers")


def publish(answers_path, notes_path, run_dir):
    data = Path(answers_path).read_bytes()
    notes = json.loads(Path(notes_path).read_text(encoding="utf-8"))
    if notes.get("answers_sha256") != S.sha256(data):
        raise S.Refused(f"{notes_path} is not about {answers_path}")
    run_must_be_at_rest(run_dir, notes)
    rows = S.load_rows()
    doc = S.read_answers(answers_path, data)
    stamp = same_tools(doc)
    notes = dict(notes, stamp=stamp)
    result = S.build(doc, rows, answers_sha=S.sha256(data))
    return (front(result, notes, rows) + "\n---\n\n" + S.render(result, rows)
            + "\n---\n\n## Every grid's value\n\n" + (notes.get("labels_and_grids") or "None recorded.\n"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("answers")
    ap.add_argument("--run", required=True, help="the run directory the answers were made from")
    ap.add_argument("--notes", help="default: <answers>.notes.json")
    ap.add_argument("--publish-log", default=str(ROOT / PUBLISH_LIST), help="the append-only list of publish calls")
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args(argv)
    log = Path(args.publish_log)
    if not args.publish_log or not log.is_file():
        print(f"refused: no publish list at {args.publish_log!r}: --publish-log names an existing file", file=sys.stderr)
        return 2
    notes_path = args.notes or args.answers + ".notes.json"
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True)
    call = dict(time=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), models=None,
                commit=head.stdout.strip() or None)
    try:
        call["models"] = json.loads(Path(notes_path).read_text(encoding="utf-8"))["models"]
    except (OSError, ValueError, KeyError, TypeError):
        pass                                             # the refusal below says why; the call is listed all the same
    try:
        text = publish(args.answers, notes_path, args.run)
    except (S.Refused, A.AdapterError, OSError, KeyError, TypeError, ValueError) as e:
        append_call(log, dict(call, result="refused", why=A.scrub(e)[:300]))
        print(f"refused: {e}", file=sys.stderr)
        return 2
    append_call(log, dict(call, result="done"))
    calls = "".join(f"- {c['time']}: {', '.join(c['models'] or ['?'])} at {c['commit']}: {c['result']}"
                    + (f" ({c['why']})" if c.get("why") else "") + "\n"
                    for c in map(json.loads, log.read_text(encoding="utf-8").splitlines()))
    Path(args.out).write_text(text + "\n## Every publish call\n\n" + calls, encoding="utf-8")
    print(f"wrote {args.out}")
    return 0


def append_call(path, call):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(call, sort_keys=True) + "\n")


if __name__ == "__main__":
    sys.exit(main())
