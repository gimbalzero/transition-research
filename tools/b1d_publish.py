#!/usr/bin/env python3
"""The one score document of B1D that is quoted: what the frozen scorer cannot say, then its tables unchanged.

    python tools/b1d_publish.py answers.json -o scores.md

`answers.json` and `answers.json.notes.json` come from tools/b1d_adapter.py; the second must be about the first.  In
front stand the held rows with their corrections, why each missing family is missing, the partial or wall-only label,
the released rows, rows solved more than once and the finer-grid labels.  Behind stand the tables of
tools/b1d_score.py, which is imported and not changed, and every grid's value.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_adapter as A  # noqa: E402
import b1d_score as S  # noqa: E402  (frozen; imported, never edited)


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
    label = [result["label"]] + (["wall rows only"] if notes["wall_only"] else []) \
        + ([f"partial: {', '.join(left)} left out"] if left else []) \
        + ([f"{len(notes['held'])} rows held"] if notes["held"] else []) \
        + ([f"{len(notes['faults'])} rows not run: machine fault"] if notes["faults"] else [])
    lines = [f"# B1D published scores ({'; '.join(label)})", "",
             "Quote this file only. The tables further down come from the frozen scorer, which has no word for a held "
             "row or a machine fault: there both read \"not run: no answer given\".", ""]
    lines[2:2] = [f"**{column}: still running, not shown.**" for column in notes["still_running"]] \
        + ([""] if notes["still_running"] else [])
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


def publish(answers_path, notes_path):
    data = Path(answers_path).read_bytes()
    notes = json.loads(Path(notes_path).read_text(encoding="utf-8"))
    if notes.get("answers_sha256") != S.sha256(data):
        raise S.Refused(f"{notes_path} is not about {answers_path}")
    busy = A.running_models(notes["run_dir"]) & set(notes["models"]) if notes["run_dir"] else set()
    if busy:
        raise S.Refused(f"parts of {', '.join(sorted(busy))} are running again; run the adapter again, then this")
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
    ap.add_argument("--notes", help="default: <answers>.notes.json")
    ap.add_argument("-o", "--out", required=True)
    args = ap.parse_args(argv)
    try:
        text = publish(args.answers, args.notes or args.answers + ".notes.json")
    except (S.Refused, OSError, KeyError, TypeError, ValueError) as e:
        print(f"refused: {e}", file=sys.stderr)
        return 2
    Path(args.out).write_text(text, encoding="utf-8")
    print(f"wrote {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
