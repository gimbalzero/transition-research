#!/usr/bin/env python3
"""The one table of the F3 side columns (S-A-RC, SST-VRC): row, limit, value, error, status, labels, with the published
S-A and SST results beside.  Side values: never added to a headline or a score.

    python tools/b1d_rc_table.py RUN_DIR SA_SCORES.md SST_SCORES.md > table.md

A part that broke off leaves no record.  RUN_DIR/breakdowns.json, written by hand from the part's log and saved
solves ({"<model>_<index>": {"rows": [...], "grid": intervals, "start": 1 or 10}}), gives its rows the words "not
finished: ..."; they are neither passed nor the model's failure.

The status words are the frozen scorer's, worked out from the records' raw numbers (tools/b1d_score.py, imported).
A row with a Newton correction above the held limit is printed as held, without a value.  The capped column prints its
own words where no pair was accepted by 3200 intervals.  S-A and SST are copied from the published score files.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_score as S  # noqa: E402
from b1d_adapter import HELD_ABOVE, start_word  # noqa: E402

COLUMNS = ("sa_rc", "sst_vrc")
CAPPED = "not converged to 3200 intervals; SPEC's 25600 not tried"


LAUNCH = "214ddad"
SECOND = ("off the rows, at Ro 1.0 and 2.2, a second code does not converge either, though it does without the "
          "correction")


def guard_labels(run):
    """{(row_id, model): label}: whether the record was solved with the matrix guard (baseline_rc.md section 10)."""
    out = {}
    for path in sorted((Path(run) / "side_records").glob("*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        old = d["provenance"]["commit"].startswith(LAUNCH)
        for rid in d["rows"]:
            out[rid, d["model"]] = "solved without the guard" if old else "solved with the matrix guard"
    return out


def records(run):
    """{(row_id, model): (row record, grid cap)}."""
    out = {}
    for path in sorted((Path(run) / "side_records").glob("*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        assert d["format"] == "b1d-rc-side-1" and not d["trial"], path.name
        for rid, rec in d["rows"].items():
            out[rid, d["model"]] = (rec, d["grid_cap"])
    return out


def broken(run):
    """{(row_id, model): words} of the parts that broke off."""
    path = Path(run) / "breakdowns.json"
    out = {}
    for part, d in (json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}).items():
        words = f"not finished: singular matrix on {d['grid']} intervals, start {d['start']}"
        words += "; finer grids not tried" if d["grid"] < 25600 else ""
        for rid in d["rows"]:
            out[rid, part.rsplit("_", 1)[0]] = words
    return out


def judged(rid, row, rec, cap):
    """(status, value or None, error or None, [value of start 1, of start 2] on the finer grid of the pair)."""
    held = [v for v in rec.get("newton_correction", {}).values() if v == "inf" or (v is not None and v > HELD_ABOVE)]
    if held:
        return "held", None, None, None
    starts = rec["solves"]["main"]["starts"]
    shown = [t["values"][1] if t.get("values") else None for t in starts]
    if cap and any("value_tight" not in t for t in starts):
        return CAPPED, None, None, shown
    words = [dict(t, status=start_word(t, row, {}, rid)) for t in starts]
    answer = dict(solves=dict(main=dict(starts=words)))
    state, value, both, _, _ = S.row_state(answer, row, {}, rid)
    if state != "turbulent":
        return state, None, None, shown
    error = S.signed_error(row, value)
    status = "pass" if S.inside(error, row) else "fail (within 2w)" if S.inside(error, row, 2.0) else "fail"
    return status, value, error, both


def published(path, title):
    """{row_id: (status, value, error)} of one 'Scored rows' table of a published score file."""
    out, on = {}, False
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            on = line.startswith(f"## Scored rows: {title} ")
        elif on and line.startswith("|") and not line.startswith(("| row", "|---", "| ---")):
            c = [x.strip() for x in line.strip("|").split("|")]
            out[c[0]] = (c[3], c[4], c[6])
    return out


def cell(x):
    return "" if x is None else f"{x:.6g}"


def main(run, sa_file, sst_file):
    rows = {i: r for i, r in S.load_rows().items() if r["family"] == "F3"}
    got, off, guard = records(run), broken(run), guard_labels(run)
    missing = [(i, m) for i in rows for m in COLUMNS if (i, m) not in got and (i, m) not in off]
    base = {"sa_rc": ("S-A", published(sa_file, "S-A")), "sst_vrc": ("SST", published(sst_file, "SST"))}
    counts = {m: {} for m in COLUMNS}
    print("# F3 side columns: S-A-RC and SST-VRC (side values; never in a headline; no ranking on small differences)\n")
    print("`limit` is the row's w. `error` is (value - centre) / centre. `starts` are the two starts' values on the "
          "finer grid of the last pair compared.\nS-A-RC, S-A and SST status words as in the published files; a row "
          "that is not turbulent has no value.\n")
    if missing:
        print(f"**No record ({len(missing)}):** " + ", ".join(f"{i} [{m}]" for i, m in missing) + "\n")
    for model in COLUMNS:
        name, table = base[model]
        column = {"sa_rc": "S-A-RC", "sst_vrc": "SST-VRC"}[model]
        print(f"## {column}, with {name} beside\n")
        print(f"| row | limit | {column} value | error | status | starts | {name} value | {name} error | {name} status "
              "| labels |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for rid, row in rows.items():
            b = table[rid]                                        # published: (status, value, error)
            if (rid, model) not in got:
                words = off.get((rid, model), "not run")
                counts[model][words.split(":")[0]] = counts[model].get(words.split(":")[0], 0) + 1
                print(f"| {rid} | {100 * row['w']:.2f}% | | | {words} | | {b[1]} | {b[2]} | {b[0]} | |")
                continue
            rec, cap = got[rid, model]
            status, value, error, shown = judged(rid, row, rec, cap)
            counts[model][status] = counts[model].get(status, 0) + 1
            labels = list(rec["notes"])
            labels.append(guard[rid, model])
            if (rid, model) in off:
                labels.append(f"repeat; first attempt {off[rid, model]}")
            if status == CAPPED:
                labels = [x for x in labels if x != CAPPED]
                status_text = "**" + CAPPED + "**"
                if row["flow"] == "rotating_channel":
                    labels.append(SECOND)
            else:
                status_text = status
            labels += [f"finer grids: {x}" for x in sorted({y for s in rec.get("finer_grids", {}).values()
                                                            for f in s for y in f["labels"]})]
            labels += [f"failed check: {x}" for x in rec.get("failed_checks", [])]
            if row["flow"] == "curved_channel":
                labels.append("no Dean cells")
            starts = " / ".join(cell(v) or "-" for v in shown) if shown else ""
            print(f"| {rid} | {100 * row['w']:.2f}% | {cell(value)} | "
                  + ("" if error is None else f"{100 * error:+.2f}%")
                  + f" | {status_text} | {starts} | {b[1]} | {b[2]} | {b[0]} | {'; '.join(labels)} |")
        print()
    print("## Counts by status\n")
    for model in COLUMNS:
        print(f"- {model}: " + ", ".join(f"{k} {v}" for k, v in sorted(counts[model].items())))


if __name__ == "__main__":
    main(*sys.argv[1:])
