#!/usr/bin/env python3
"""How far each scored model is from passing, by family of flow (no single error is printed).

It chooses which family to work on. It never sets a constant or a form. The final-check flow (family F4) is dropped
before anything is counted. Prints the table of reports/turbmom_ops/b1d/distance.md; --write puts it there.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import b1d_score as B  # noqa: E402

D = ROOT / "reports/turbmom_ops/b1d"
PAGE = D / "distance.md"
# model: answer files in order; a later file replaces the rows it answers
MODELS = {
    "ours (1r)": ("run3", "run_v1_free", "v1r_run"),
    "S-A": ("run1", "ke_free_run/joint"),
    "k-omega": ("run1", "ke_free_run/joint"),
    "SST": ("run2", "ke_free_run/joint"),
    "k-epsilon": ("ke_run1", "ke_free_run/joint"),
    "SSG/LRR": ("rsm_column",),
}
START = {"S-A": "S-A", "k-omega": "k-omega", "SST": "SST", "k-epsilon": "Launder"}
STATES = ("pass", "near", "far", "none")


def group(row):
    if row["flow"] == "pipe" or row["flow"] == "superpipe":
        return "Superpipe" if row["row_id"].startswith("superpipe") else "pipe"
    return row["flow"].replace("_", " ")


def state(result, row):
    if result is None or result["error"] is None or result["status"] not in ("pass", "fail"):
        return "none"
    if result["status"] == "pass":
        return "pass"
    return "near" if B.inside(result["error"], row, 2.0) else "far"


def outcomes(model, rows, use):
    out = {rid: "none" for rid in use}
    for name in MODELS[model]:
        columns, results = B.evaluate(json.loads((D / name / "answers.json").read_text(encoding="utf-8")), rows)
        cols = [c for c in columns if c.startswith(START.get(model, ""))]
        assert len(cols) == 1, (model, name, list(columns))
        for rid in use:
            if (rid, cols[0]) in results:
                out[rid] = state(results[rid, cols[0]], rows[rid])
    return out


def calibration_rows(rows):
    """rows our own rule was made with: version 1's list, and all roughness rows (SPEC section 9, version 1r)."""
    listed = json.loads((D / "v1_beside_score.json").read_text(encoding="utf-8"))["calibration_rows"]
    return {r for ids in listed.values() for r in ids} | {r for r, row in rows.items() if row["flow"].startswith("rough_wall")}


def table():
    rows = B.load_rows()
    use = [r for r, row in rows.items() if row["scored"] and row["family"] != "F4"]
    got = {m: outcomes(m, rows, use) for m in MODELS}
    ours, fitted = got["ours (1r)"], calibration_rows(rows)
    groups = {}
    for r in use:
        groups.setdefault(group(rows[r]), []).append(r)
    lines = ["| Family | Rows | Ours: pass / near / far / no answer | Ours outside its calibration rows | Best other model | Rows no model passes | No model passes, one is near |",
             "|---|---|---|---|---|---|---|"]

    def line(name, ids):
        n = [sum(ours[r] == s for r in ids) for s in STATES]
        free = [r for r in ids if r not in fitted]
        best = max((sum(got[m][r] == "pass" for r in ids), m) for m in MODELS if m != "ours (1r)")
        tied = [m for m in MODELS if m != "ours (1r)" and sum(got[m][r] == "pass" for r in ids) == best[0]]
        never = [r for r in ids if all(got[m][r] != "pass" for m in MODELS)]
        close = sum(any(got[m][r] == "near" for m in MODELS) for r in never)
        who = ", ".join(tied) if best[0] else "none"
        return (f"| {name} | {len(ids)} | {' / '.join(map(str, n))} | {sum(ours[r] == 'pass' for r in free)} of {len(free)} "
                f"| {best[0]} ({who}) | {len(never)} | {close} |")
    lines += [line(g, ids) for g, ids in groups.items()]
    lines.append(line("**all**", use))
    counts = ["", "| Model | Pass | Near (within twice the limit) | Far | No answer | Pass on the rows outside OUR calibration list |", "|---|---|---|---|---|---|"]
    for m, o in got.items():
        n = [sum(o[r] == s for r in use) for s in STATES]
        free = [r for r in use if r not in fitted]
        counts.append(f"| {m} | {' | '.join(map(str, n))} | {sum(o[r] == 'pass' for r in free)} of {len(free)} |")
    return "\n".join(lines + counts)


if __name__ == "__main__":
    text = table()
    if "--write" in sys.argv:
        page = PAGE.read_text(encoding="utf-8")
        a, b = "<!-- table -->\n", "\n<!-- end -->"
        PAGE.write_text(page[:page.index(a) + len(a)] + text + page[page.index(b):], encoding="utf-8")
    print(text)
