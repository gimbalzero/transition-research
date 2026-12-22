"""The B1D scorer (tools/b1d_score.py) on a made-up answer set for every row.

THE ANSWERS ARE INVENTED: no solver ran and no model is scored.  Each number is the row's centre moved by a fixed
multiple of its band that depends only on the row's position in the frozen files.  The columns are "made-up A",
"made-up B" and "made-up C".  A runs every row and is inside most bands; B runs every row and holds one of each
status; C leaves rows out.

    python validation/turbmom_b1d_score.py [--answers out.json]
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import b1d_score as S  # noqa: E402

STEPS = (0.0, 0.3, -0.7, 0.9, -1.0, 1.5, -2.5, 0.4)          # error of a row, in units of its band
ODD = {3: "unconverged", 17: "laminar", 29: "not unique", 41: "cannot run"}


def value_of(row, step):
    w = 0.1 if row["w"] is None else row["w"]
    return row["value_centre"] + step * w if S.is_absolute(row) else row["value_centre"] * (1 + step * w)


def start(k, row, value, odd):
    kind = row["flow_kind"]
    if odd == "cannot run":
        return dict(start=k, status="cannot run", iteration_converged=True, cannot_run="no defined form")
    lam = odd == "laminar"
    state = "laminar" if lam else "unconverged" if odd == "unconverged" else "turbulent"
    nut = (5e-5 if lam else 0.02) if kind == "free" else (0.5 if lam else 50.0)
    grid = 3 * S.step2_limit(row, value) if odd == "unconverged" else 0.0
    grids = [12800, 25600] if odd == "unconverged" else [200, 400]        # unconverged only on the finest grid
    out = dict(start=k, status=state, iteration_converged=True, grids=grids, values=[value - grid, value],
               value_tight=value, tol=1e-7, tol_tight=1e-8, nut_max=nut)
    if kind == "free":
        out.update(ambient_sequence=[value, value], domain_sequence=[value, value])
    if kind == "sink":
        pair = {"Re_theta": 600.0, "H": 1.5}
        out.update(ambient_sequence=[pair, pair], domain_sequence=[pair, pair])
    return out


def answer(column, row, step, odd=""):
    v = value_of(row, step)
    values = [v, v * (1 + 2 * (row["w"] or 0.01))] if odd == "not unique" else [v, v]
    if S.solve_names(row) == ("main",):
        solves = {"main": {"starts": [start(k + 1, row, x, odd) for k, x in enumerate(values)]}}
    else:                                                     # smooth U+ = 20 + Delta U+, rough U+ = 20
        solves = {"smooth": {"starts": [start(k + 1, row, 20.0 + x, odd) for k, x in enumerate(values)]},
                  "rough": {"starts": [start(k + 1, row, 20.0, odd) for k in range(2)]}}
    single = row["flow"] in ("sink_flow", "curved_channel") and column == "made-up B"
    out = dict(row_id=row["row_id"], column=column, inputs=S.inputs_of(row), single_code=single,
               status=odd or "turbulent",
               provenance=dict(commit="invented", script="validation/turbmom_b1d_score.py"), solves=solves)
    if not single:
        # one pair of the made-up set disagrees with its second code (the whole flow of that column is then not run)
        bad = column == "made-up B" and row["flow"] == "compressible_pipe"
        out["second_code"] = dict(max_rel_difference=0.002 if bad else 0.0002)
    if row["flow"] == "rotating_channel":
        out["side"] = dict(inertial_frame=round(1.02 * v, 6))
    if row["family"] == "F4":
        out["side"] = dict(wilcox_transpiration=round(1.03 * v, 8))
    return out


def checks(rows, column):
    """invented results of checks 1 and 2 of SPEC section 8; made-up C has not done one flow."""
    out = {}
    for flow in sorted({r["flow"] for r in rows.values()}):
        missing = column == "made-up C" and flow == "rotating_pipe"
        out[flow] = {n: dict(result="not done" if missing and n == "manufactured" else "pass",
                             log=None if missing and n == "manufactured" else f"invented/{n}_{flow}.log")
                     for n in S.SECTION8}
    return out


def made_up(rows):
    answers = []
    for i, row in enumerate(rows.values()):
        answers.append(answer("made-up A", row, 0.5 * STEPS[i % 3]))
        answers.append(answer("made-up B", row, STEPS[i % len(STEPS)], ODD.get(i, "")))
        if i % 10 and row["flow"] != "rough_wall_transitional":
            answers.append(answer("made-up C", row, STEPS[(i + 3) % len(STEPS)]))
    cols = {"made-up A": dict(cal_key="k-omega-2006", wilcox_rough_condition=True),
            "made-up B": dict(cal_key="principle-c1"), "made-up C": dict(cal_key=None)}
    for name, col in cols.items():
        col["section8"] = checks(rows, name)
        col["reference"] = None                             # no made-up column stands for a reference model
    return dict(format=S.FORMAT, invented=True, columns=cols, answers=answers)


def pick(doc, names):
    return dict(doc, columns={c: doc["columns"][c] for c in names},
                answers=[a for a in doc["answers"] if a["column"] in names])


def pct(x):
    return "   --" if x is None else f"{100 * x:5.1f}"


def show(title, out):
    cols = list(out["columns"])
    print(f"\n== {title} (label: {out['label']}{S.partial(out['left_out'])})")
    for name, h in out["headline"].items():
        scores = "  ".join(f"{c}: {pct(h['columns'][c]['score'])}%" for c in cols)
        print(f"headline {name:10s} [{h['label']}] families {','.join(h['families']) or 'none'}"
              f"{S.partial(h['left_out'])}: {scores}")
    print("family score (%) and rows passed at w/2, w, 2w of rows")
    for f in list(out["families"]) + ["all"]:
        cells = []
        for c in cols:
            p = out["rows_passed"][f][c]
            score = "" if f == "all" else pct(out["families"][f][c]["score"]) + "  "
            cells.append(f"{c}: {score}{p['passed_half_w']}/{p['passed_w']}/{p['passed_2w']} of {p['rows']} "
                         f"({p['run']} run)")
        print(f"  {f:4s} " + " | ".join(cells))
    print("flow score (%)")
    for f, flows in out["flows"].items():
        for flow, per in flows.items():
            print(f"  {f} {flow:24s}" + "".join(
                f"{pct(per[c]['score'])}{'*' if per[c]['single_code'] else ' '}" for c in cols))
    print("fitted rows counted apart: passed/rows")
    for f, per in out["fitted"].items():
        print(f"  {f} " + " | ".join(f"{c}: " + ", ".join(f"{g} {t['passed_w']}/{t['rows']}"
                                                          for g, t in per[c].items()) for c in cols))


def main(argv):
    rows = S.load_rows()
    doc = made_up(rows)
    if argv[:1] == ["--answers"]:
        Path(argv[1]).write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    print("THE ANSWERS ARE INVENTED. No solver ran; no model is scored. * = single-code.")
    print(f"rows: {len(rows)} ({sum(r['scored'] for r in rows.values())} scored)")
    show("made-up A and B: every row run", S.build(pick(doc, ["made-up A", "made-up B"]), rows))
    full = S.build(doc, rows)
    show("made-up A, B and C: C leaves rows out", full)
    cols = list(full["columns"])
    print("\n== status counts over all rows")
    for c in cols:
        n = Counter(r["status"] for k in ("rows", "reported") for r in full["rows"][c][k])
        print(f"  {c}: " + ", ".join(f"{k} {n[k]}" for k in sorted(n)))
    print("\n== every row: status and signed error (% of the centre; U+ for absolute bands), made-up A | B | C")
    for k in ("rows", "reported"):
        for i, first in enumerate(full["rows"][cols[0]][k]):
            cells = []
            for c in cols:
                r = full["rows"][c][k][i]
                scale = 1 if r["band_unit"] == "U+" else 100
                err = "       " if r["error"] is None else f"{scale * r['error']:+7.2f}"
                cells.append(f"{r['status']:11s} {err}{' near' if r['near'] else '     '}")
            print(f"  {first['row_id']:52s}" + " | ".join(cells))
    text = S.render(full, rows)
    print(f"\nMarkdown tables: {sum(l.startswith('## ') for l in text.splitlines())} sections; "
          f"notes on the full row set: {len(full['notes'])}")
    for note in full["notes"]:
        print(f"  - {note}")


if __name__ == "__main__":
    main(sys.argv[1:])
