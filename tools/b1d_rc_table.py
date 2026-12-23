#!/usr/bin/env python3
"""The one table of the F3 side columns (S-A-RC, SST-VRC), with the published S-A and SST results beside. Labels and
rules: judge/b1d_rc_open_gate.md. Side columns: never scored, never counted, never in a headline.

    python tools/b1d_rc_table.py RUN_DIR SA_SCORES.md SST_SCORES.md > table.md

RUN_DIR holds side_records/ and breakdowns.json. The status is worked out from the records' raw numbers by the frozen
scorer (tools/b1d_score.py, imported). A held row and a row without an accepted pair in both starts print no value and no
start value. It refuses to print if a row does not fit the label the judge wrote for it.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import b1d_rc_held as HELD  # noqa: E402
import b1d_rc_holes as H  # noqa: E402
import b1d_score as S  # noqa: E402
from b1d_adapter import start_word  # noqa: E402

COLUMNS = dict(sa_rc=("S-A-RC", "S-A"), sst_vrc=("SST-VRC", "SST"))
LAUNCH = "214ddad"

ABOVE = ("Side columns, never scored and not ranked. They show what two published rotation and curvature corrections do "
         "in this solver. Not blind: these rows' data were known. No equation residual has been read on these records. "
         "'Stands' means only that the grid and start checks agree; it does not mean turbulent or correct. Finer grids "
         "were not checked for signs. A false state shared by both starts on every grid to 3200 is not excluded.")
SOURCE = dict(
    sa_rc="S-A-RC, from NASA's page; primary paper not read; compared with one published low-Reynolds-number rotating "
          "channel, read off a reprinted figure; no published comparison for the pipe or the curved channel.",
    sst_vrc="SST-VRC, from NASA's page; no published result reproduced; primary paper not read.")
CHANNEL = ("Not converged to 3200 intervals; SPEC's 25600 not tried. Off the rows, at Ro 1.0 and 2.2, a second code does "
           "not converge either, though it does without the correction.")
PIPE_N1 = "Unconverged: no accepted pair in either start up to 25600 intervals."
CURVED_R3 = "Unconverged: only one start has an accepted pair; possibly a coarse-grid state. No value is given."
LAMINAR = "Laminar: the correction removes the turbulence here; no turbulent answer to compare."
UNCOMPARED = "No turbulent two-code comparison at this rotation."
NOT_CONFIRMED = "not confirmed by finer grids; possibly a coarse-grid state"
REPEAT = "repeat; first attempt broke off"

# the record's own notes that the judge's words replace, and the one they capitalise
REPLACED = ("SST-VRC, from NASA's page; no published result reproduced; primary paper not read.",
            "not converged to 3200 intervals; SPEC's 25600 not tried")
UNCOMPARED_RECORD = "no turbulent two-code comparison at this rotation"
PIPE_N1_ROW = "rotating_pipe.lambda.Re0_3020.16.N1.case33"
R3_ROWS = ("curved_channel.Cf_convex.R3.Re87000", "curved_channel.Cf_concave.R3.Re87000")


def records(run):
    """{(row_id, model): (row record, commit)}."""
    out = {}
    for path in sorted((Path(run) / "side_records").glob("*.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        assert d["format"] == "b1d-rc-side-1" and not d["trial"], path.name
        for rid, rec in d["rows"].items():
            out[rid, d["model"]] = (rec, d["provenance"]["commit"])
    return out


def repeated(run):
    """{(row_id, model)} of the rows whose first attempt broke off."""
    path = Path(run) / "breakdowns.json"
    parts = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return {(rid, part.rsplit("_", 1)[0]) for part, d in parts.items() for rid in d["rows"]}


def no_pair_label(rid, row, model, pairs):
    """(status, label) of a row without an accepted pair in both starts: the judge's words, where they fit."""
    have = sum(p is not None for p in pairs)
    if model == "sst_vrc" and row["flow"] == "rotating_channel" and have == 0:
        return "not converged to 3200 intervals", CHANNEL
    if model == "sst_vrc" and rid == PIPE_N1_ROW and have == 0:
        return "unconverged", PIPE_N1
    if model == "sst_vrc" and rid in R3_ROWS and have == 1:
        return "unconverged", CURVED_R3
    raise SystemExit(f"refused: {rid} [{model}] has an accepted pair in {have} starts and no label of the judge fits")


def judged(rid, row, model, rec):
    """dict(status, value, error, starts, labels): what may be printed of one record row."""
    out = dict(status=None, value=None, error=None, starts=None, labels=[])
    notes = [x for x in rec["notes"] if x not in REPLACED and x != UNCOMPARED_RECORD]
    if HELD.held(rec)[0]:
        out.update(status="held", labels=notes)
        return out
    starts = rec["solves"]["main"]["starts"]
    pairs = [H.accepted(s, row) for s in starts]
    if any(p is None for p in pairs):
        out["status"], label = no_pair_label(rid, row, model, pairs)
        out["labels"] = [label] + notes
        return out
    words = [dict(t, status=start_word(t, row, {}, rid)) for t in starts]
    state, value, both, _, _ = S.row_state(dict(solves=dict(main=dict(starts=words))), row, {}, rid)
    finer = sorted({x for f in rec.get("finer_grids", {}).get("main", []) for x in f["labels"]})
    notes += [f"finer grids: {x}" for x in finer]
    out["labels"] = notes
    if state == "laminar":
        out.update(status="laminar", labels=[LAMINAR] + notes)
        return out
    if finer and HELD.finer_case(rec) == HELD.NOT_CONFIRMED:
        out.update(status=state, labels=[NOT_CONFIRMED] + notes)
        return out
    if UNCOMPARED_RECORD in rec["notes"] and state == "turbulent":
        out["labels"] = [UNCOMPARED] + notes
    if state != "turbulent":
        out.update(status=state, starts=[s["values"][1] for s in starts], labels=["possibly a coarse-grid state"] + notes)
        return out
    error = S.signed_error(row, value)
    out.update(status="inside the limit" if S.inside(error, row) else "outside the limit", value=value, error=error,
               starts=both)
    return out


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
    got, again = records(run), repeated(run)
    parents = dict(sa_rc=published(sa_file, "S-A"), sst_vrc=published(sst_file, "SST"))
    done = {(rid, model): judged(rid, rows[rid], model, rec) for (rid, model), (rec, _) in got.items()}
    print("# F3 side columns: S-A-RC and SST-VRC\n")
    print(ABOVE + "\n")
    held = sorted(k for k, v in done.items() if v["status"] == "held")
    print("Held rows (SPEC section 4): " + (", ".join(f"{r} [{COLUMNS[m][0]}]" for r, m in held) or "none") + ".\n")
    print("`limit` is the row's w. `error` is (value - centre) / centre. `starts` are the two starts' values on the finer "
          "grid of the accepted pair. The parent's columns are copied from its published score file.\n")
    for model, (column, parent) in COLUMNS.items():
        print(f"## {column}, with {parent} beside\n")
        print(SOURCE[model] + "\n")
        print(f"| row | limit | {column} value | error | status | starts | {parent} value | {parent} error | "
              f"{parent} published status | labels |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        for rid, row in rows.items():
            b = parents[model][rid]
            limit = f"{100 * row['w']:.2f}%"
            if (rid, model) not in done:
                print(f"| {rid} | {limit} | | | not run | | {b[1]} | {b[2]} | {b[0]} | |")
                continue
            d = done[rid, model]
            labels = list(d["labels"])
            labels.append("solved without the guard" if got[rid, model][1].startswith(LAUNCH)
                          else "solved with the matrix guard")
            if row["flow"] == "curved_channel":
                labels.append("no Dean cells")
            if (rid, model) in again:
                labels.append(REPEAT)
            labels += [f"failed check: {x}" for x in got[rid, model][0].get("failed_checks", [])]
            error = "" if d["error"] is None else f"{100 * d['error']:+.2f}%"
            starts = "" if d["starts"] is None else " / ".join(cell(v) or "-" for v in d["starts"])
            print(f"| {rid} | {limit} | {cell(d['value'])} | {error} | {d['status']} | {starts} | {b[1]} | {b[2]} | "
                  f"{b[0]} | {' '.join(x.rstrip('.') + '.' for x in labels)} |")
        print()


if __name__ == "__main__":
    main(*sys.argv[1:])
