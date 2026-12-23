#!/usr/bin/env python3
"""The one table of the F3 side columns (S-A-RC, SST-VRC), with the published S-A and SST results beside. Labels and
rules: judge/b1d_rc_open_gate.md. Side columns: never scored, never counted, never in a headline.

    python tools/b1d_rc_table.py RUN_DIR SA_SCORES.md SST_SCORES.md > table.md

RUN_DIR holds side_records/ and breakdowns.json. The status is worked out from the records' raw numbers by the frozen
scorer (tools/b1d_score.py, imported). One held row is released, by the judge's ruling for that row, column and record
(judge/b1d_rc_held_row.md); it is refused if the record is another one or its shift is not below 0.1. A held row and a row without an accepted pair in both starts print no value and no
start value. It refuses to print if a row does not fit the label the judge wrote for it.
"""
from __future__ import annotations

import hashlib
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
CURVED_R3_NONE = ("Unconverged: no accepted pair in either start up to 25600 intervals. The iteration converged on some grids, "
                  "but no two successive grids agreed.")
LAMINAR = "Laminar: the correction removes the turbulence here; no turbulent answer to compare."
UNCOMPARED = "No turbulent two-code comparison at this rotation."
NOT_CONFIRMED = "not confirmed by finer grids; possibly a coarse-grid state"
REPEAT = "repeat; first attempt broke off"

# the record's own notes that the judge's words replace, and the one they capitalise
REPLACED = ("SST-VRC, from NASA's page; no published result reproduced; primary paper not read.",
            "not converged to 3200 intervals; SPEC's 25600 not tried")
UNCOMPARED_RECORD = "no turbulent two-code comparison at this rotation"
# the judge's release of one held row (judge/b1d_rc_held_row.md): row, column, sha256 of the record file
RELEASED = ("rotating_pipe.lambda.Re0_3020.16.N4.case35", "sst_vrc",
            "8f0322c9287adb7a0e24ef89349f672e9297b4e50ed3a1d4ba9cf347ebc302ab")
ACCEPTED = ("Held by SPEC's correction test, then accepted by the judge without seeing the value: in at least one solve the "
            "Newton correction is above 1e-5, but adding it moves lambda by less than a tenth of the grid limit. This does "
            "not show that every unknown is solved.")
ACCEPTED_LAMINAR = "Off the rows, at N 3.5, the same flag came from the vanished k alone; the velocity was solved."
PIPE_N1_ROW = "rotating_pipe.lambda.Re0_3020.16.N1.case33"
R3_ROWS = ("curved_channel.Cf_convex.R3.Re87000", "curved_channel.Cf_concave.R3.Re87000")


def records(run):
    """{(row_id, model): (row record, commit, sha256 of the record file)}."""
    out = {}
    for path in sorted((Path(run) / "side_records").glob("*.json")):
        data = path.read_bytes()
        d = json.loads(data)
        assert d["format"] == "b1d-rc-side-1" and not d["trial"], path.name
        for rid, rec in d["rows"].items():
            out[rid, d["model"]] = (rec, d["provenance"]["commit"], hashlib.sha256(data).hexdigest())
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
    if model == "sst_vrc" and rid == R3_ROWS[0] and have == 1:           # convex
        return "unconverged", CURVED_R3
    if model == "sst_vrc" and rid == R3_ROWS[1] and have == 0:           # concave (judge/b1d_rc_r3_label.md)
        return "unconverged", CURVED_R3_NONE
    raise SystemExit(f"refused: {rid} [{model}] has an accepted pair in {have} starts and no label of the judge fits")


def released(rid, model, rec, digest):
    """is this the held row the judge accepted?  Refused if it is that row but not the record or shift ruled on."""
    held, small = HELD.held(rec)
    if not held or (rid, model) != RELEASED[:2]:
        return False
    if digest != RELEASED[2]:
        raise SystemExit(f"refused: {rid} [{model}] is held and is not the record the judge ruled on")
    if not small:
        raise SystemExit(f"refused: {rid} [{model}] is held and its newton_shift is not below 0.1")
    return True


def judged(rid, row, model, rec, digest=None):
    """dict(status, value, error, starts, labels): what may be printed of one record row."""
    out = dict(status=None, value=None, error=None, starts=None, labels=[])
    notes = [x for x in rec["notes"] if x not in REPLACED and x != UNCOMPARED_RECORD]
    accepted = released(rid, model, rec, digest)
    if HELD.held(rec)[0] and not accepted:
        out.update(status="held", labels=notes)
        return out
    words_first = [ACCEPTED] if accepted else []
    starts = rec["solves"]["main"]["starts"]
    pairs = [H.accepted(s, row) for s in starts]
    finer = sorted({x for f in rec.get("finer_grids", {}).get("main", []) for x in f["labels"]})
    notes += [f"finer grids: {x}" for x in finer]
    if any(p is None for p in pairs):
        if accepted:
            unconfirmed = bool(finer) and HELD.grid_case(rec) == HELD.NOT_CONFIRMED
            out.update(status="unconverged", labels=words_first + ([NOT_CONFIRMED] if unconfirmed else []) + notes)
        else:
            out["status"], label = no_pair_label(rid, row, model, pairs)
            out["labels"] = [label] + notes
        return out
    words = [dict(t, status=start_word(t, row, {}, rid)) for t in starts]
    state, value, both, _, _ = S.row_state(dict(solves=dict(main=dict(starts=words))), row, {}, rid)
    # the finer-grid case from the grids alone: for the released row "held" no longer hides it
    unconfirmed = bool(finer) and HELD.grid_case(rec) == HELD.NOT_CONFIRMED
    out["status"] = state
    if state == "laminar":
        if accepted:
            words_first += [LAMINAR, ACCEPTED_LAMINAR]
        else:
            words_first = [LAMINAR]
        out["labels"] = words_first + ([NOT_CONFIRMED] if unconfirmed else []) + notes
        return out
    if state == "not unique":
        more = [NOT_CONFIRMED] if accepted and unconfirmed else []
        out.update(starts=[s["values"][1] for s in starts],
                   labels=words_first + ["possibly a coarse-grid state"] + more + notes)
        return out
    if state != "turbulent":
        out["labels"] = words_first + ([NOT_CONFIRMED] if accepted and unconfirmed else []) + notes
        return out
    if UNCOMPARED_RECORD in rec["notes"] or accepted:
        words_first += [UNCOMPARED]
    if unconfirmed:
        out["labels"] = words_first + [NOT_CONFIRMED] + notes
        return out
    error = S.signed_error(row, value)
    out.update(status="inside the limit" if S.inside(error, row) else "outside the limit", value=value, error=error,
               starts=both, labels=words_first + notes)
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
    done = {(rid, model): judged(rid, rows[rid], model, rec, digest) for (rid, model), (rec, _, digest) in got.items()}
    print("# F3 side columns: S-A-RC and SST-VRC\n")
    print(ABOVE + "\n")
    held = sorted(k for k, v in done.items() if v["status"] == "held")
    taken = sorted(k for k, v in done.items() if ACCEPTED in v["labels"])
    named = lambda keys: ", ".join(f"{r} [{COLUMNS[m][0]}]" for r, m in keys)
    print("Held rows (SPEC section 4): " + (named(held) or ("none open" if taken else "none")) + "."
          + (f" Held and accepted by the judge: {named(taken)}." if taken else "") + "\n")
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
