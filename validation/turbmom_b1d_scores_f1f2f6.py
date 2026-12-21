"""B1D stage three, step 4: score the three reference models (S-A, k-omega 2006 with klim, SST-Vm) on the frozen B1D rows of
families F1, F2 and F6 (design section 4 with A1.1, A2.1-A2.3, N1).  Reads only committed files: rows.json and the run
results reports/turbmom_ops/b1d/runs/<run>/<model>.json written by tools/b1d_su2.py; no solver is run here.

Per row and model:
  value  = the T1 quantity on the scored grid: G2 if G1 and G2 agree within min(2%, w/2), else G3 if G2 and G3 agree
           within min(2%, w/2); otherwise the row is "unconverged" (fail);
  3-D    = the 3-D G1 run must reproduce the 2-D G1 value within 0.5%, otherwise "3-D mismatch" (fail);
  band   = pass if |value/centre - 1| <= w, "marginal" (counted as fail) if <= 2w, else fail;
  path     = a fresh G1 run from the initial condition at a lower CFL cap must agree within the row's tolerance, else
             the row is "unconverged" (the pseudo-time iteration reached another steady state);
  a row whose run produced no number is "cannot run" and counts as fail (listed with the reason).
Flow score = share of its rows passed; family score = mean of its flows; every table also prints rows passed.
Writes reports/turbmom_ops/b1d/scores_f1f2f6.json and scores_f1f2f6.md; run from the repository root.
"""
import json
import sys
from collections import OrderedDict, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_su2 as B  # noqa: E402

RUNS = ROOT / "reports/turbmom_ops/b1d/runs"
OUT = ROOT / "reports/turbmom_ops/b1d"
MODELS = ("SA", "KW2006", "SST")
CALKEY = {"SA": "S-A", "KW2006": "k-omega-2006", "SST": "SST"}
NAME = {"SA": "S-A", "KW2006": "k-omega 2006", "SST": "SST-Vm"}

rows = B.load_rows()
specs = B.build_specs(rows)
rid2sid = {rid: sid for sid, sp in specs.items() for rid in sp["rows"]}


def score_row(r, model):
    sid = rid2sid[r["row_id"]]
    f = RUNS / sid / f"{model}.json"
    if not f.exists():
        ef = RUNS / sid / f"{model}.error.json"
        why = json.loads(ef.read_text())["error"][-200:].replace("\n", " ") if ef.exists() else "no run result"
        return dict(status="cannot run", note=why)
    u = json.loads(f.read_text())
    sg = u["scored_grid"]
    td = u["threeD"]
    centre, w = r["value_centre"], r["w"]
    g = u["levels"].get(sg or "G3") or u["levels"]["G2"]
    val = g["quantities"][r["row_id"]]
    err = val / centre - 1.0
    d = dict(value=val, centre=centre, rel_err=err, w=w, scored_grid=sg, run=sid,
             rel_diff_3d=td.get("rel_diff_to_2d_G1", {}).get(r["row_id"]),
             grids={k: v["quantities"][r["row_id"]] for k, v in u["levels"].items()})
    pc = u.get("path_check", {}).get("rel_diff", {}).get(r["row_id"])
    d["path_check_rel_diff"] = pc
    if sg is None:
        d["status"] = "unconverged"
    elif pc is not None and abs(pc) > u["tolerances"][r["row_id"]]:
        d["status"] = "unconverged"
        d["note"] = f"path-dependent: a fresh G1 run at a lower CFL cap differs by {100 * pc:+.2f}%"
    elif not td.get("ok", False):
        d["status"] = "3-D mismatch" if "error" not in td else "3-D failed"
        if "error" in td:
            d["note"] = td["error"][-160:].replace("\n", " ")
        else:
            bal = td.get("result", {}).get("momentum_balance")
            d["note"] = f"3-D G1 differs from 2-D G1 by {100 * (d['rel_diff_3d'] or 0):+.2f}%" + (
                f"; the 3-D run's measured wall shear is {100 * bal:+.1f}% off its force balance (not at steady state)" if bal is not None else "")
    elif abs(err) <= w:
        d["status"] = "pass"
    elif abs(err) <= 2 * w:
        d["status"] = "marginal"
    else:
        d["status"] = "fail"
    # information only (never scored): would the finest grid's value be inside the band?
    if "G3" in u["levels"] or "G2" in u["levels"]:
        gf = u["levels"].get("G3") or u["levels"]["G2"]
        d["finest_grid_value_inside_w"] = bool(abs(gf["quantities"][r["row_id"]] / centre - 1.0) <= w)
    # sensitivity: does the outcome flip at w/2 and 2w (only for rows with a scored number)
    if sg is not None and td.get("ok", False):
        d["pass_at_w/2"] = abs(err) <= w / 2
        d["pass_at_2w"] = abs(err) <= 2 * w
    return d


table = OrderedDict()
for r in rows:
    table[r["row_id"]] = {m: score_row(r, m) for m in MODELS}

flows = defaultdict(list)
for r in rows:
    flows[(r["family"], r["flow"])].append(r["row_id"])


def share(ids, m, filt=None):
    ids = [i for i in ids if filt is None or filt(i)]
    return (sum(table[i][m]["status"] == "pass" for i in ids), len(ids))


summary = {"flows": {}, "families": {}, "labels": {}}
for (fam, fl), ids in flows.items():
    summary["flows"][f"{fam}.{fl}"] = {m: dict(zip(("passed", "rows"), share(ids, m))) for m in MODELS}
rowmap = {r["row_id"]: r for r in rows}
for fam in sorted({k[0] for k in flows}):
    summary["families"][fam] = {}
    for m in MODELS:
        fs = [share(ids, m) for (f2, fl), ids in flows.items() if f2 == fam]
        summary["families"][fam][m] = dict(flow_mean=sum(a / b for a, b in fs) / len(fs), passed=sum(a for a, b in fs), rows=sum(b for a, b in fs))
for m in MODELS:
    lab = defaultdict(lambda: [0, 0])
    for rid in table:
        c = rowmap[rid]["cal"][CALKEY[m]]
        lab[c][1] += 1
        lab[c][0] += table[rid][m]["status"] == "pass"
    summary["labels"][m] = {k: dict(passed=v[0], rows=v[1]) for k, v in lab.items()}
allids = list(table)
summary["total"] = {m: dict(zip(("passed", "rows"), share(allids, m))) for m in MODELS}
summary["status_counts"] = {m: {s: sum(table[i][m]["status"] == s for i in allids) for s in
                              ("pass", "marginal", "fail", "unconverged", "3-D mismatch", "3-D failed", "cannot run")} for m in MODELS}
summary["flip"] = {m: {"pass_at_w/2": sum(bool(table[i][m].get("pass_at_w/2")) for i in allids),
                       "pass_at_w": summary["total"][m]["passed"],
                       "pass_at_2w": sum(bool(table[i][m].get("pass_at_2w")) for i in allids)} for m in MODELS}
summary["unconverged_but_finest_grid_inside_w"] = {m: sum(table[i][m]["status"] == "unconverged" and bool(table[i][m].get("finest_grid_value_inside_w")) for i in allids) for m in MODELS}
summary["flagged_non_discriminating"] = [r["row_id"] for r in rows if r.get("flag_non_discriminating")]
json.dump({"summary": summary, "rows": table, "scope": "F1, F2, F6 (design 4, A1.1, A2.1-A2.3, N1); reference models only"},
          open(OUT / "scores_f1f2f6.json", "w"), indent=1, default=float)

# ------------------------------------------------------------------ markdown and log
L = ["# B1D v1: reference models on F1, F2, F6 (SU2, scored G2/G3 2-D; 3-D G1 check)", "",
     "Reference models only: S-A (WITHFT2), k-omega 2006 (KLIM), SST-Vm (V1994m, VORTICITY). No rule of ours is run. "
     "Not blind; every w is a chosen floor (92 of 108 primaries not read). Pass = inside w, marginal (inside 2w) counts as fail; "
     "unconverged, 3-D mismatch and cannot-run rows count as fail and are listed below.", ""]
L += ["## Pass counts", "", "| flow | rows | " + " | ".join(NAME[m] for m in MODELS) + " |", "|---|---|" + "---|" * len(MODELS)]
for k, v in summary["flows"].items():
    L.append(f"| {k} | {v[MODELS[0]]['rows']} | " + " | ".join(f"{v[m]['passed']}/{v[m]['rows']}" for m in MODELS) + " |")
for fam, v in summary["families"].items():
    L.append(f"| **{fam} (mean of flows)** | {v[MODELS[0]]['rows']} | " + " | ".join(f"{v[m]['flow_mean']:.3f} ({v[m]['passed']}/{v[m]['rows']})" for m in MODELS) + " |")
L.append("| **all rows** | " + str(summary["total"]["SA"]["rows"]) + " | " + " | ".join(f"{summary['total'][m]['passed']}/{summary['total'][m]['rows']}" for m in MODELS) + " |")
L += ["", "Row outcomes: " + "; ".join(f"{NAME[m]} " + ", ".join(f"{k} {v}" for k, v in summary['status_counts'][m].items() if v) for m in MODELS), "",
      "Sensitivity (rows passing at w/2, w, 2w): " + "; ".join(f"{NAME[m]} {summary['flip'][m]['pass_at_w/2']}/{summary['flip'][m]['pass_at_w']}/{summary['flip'][m]['pass_at_2w']}" for m in MODELS), "",
      "Information only, not scored: unconverged rows whose finest-grid value is inside w: " + "; ".join(f"{NAME[m]} {summary['unconverged_but_finest_grid_inside_w'][m]}" for m in MODELS), "",
      "By calibration label (passed/rows): " + "; ".join(f"{NAME[m]}: " + ", ".join(f"{k} {v['passed']}/{v['rows']}" for k, v in summary['labels'][m].items()) for m in MODELS), "",
      "## Rows", "", "| row | centre | w | " + " | ".join(f"{NAME[m]} value (err %) status" for m in MODELS) + " |", "|---|---|---|" + "---|" * len(MODELS)]
for rid, t in table.items():
    cells = []
    for m in MODELS:
        d = t[m]
        if "value" in d:
            cells.append(f"{d['value']:.5g} ({100 * d['rel_err']:+.2f}) {d['status']} [{d['scored_grid']}]")
        else:
            cells.append(d["status"])
    r = rowmap[rid]
    L.append(f"| {rid} | {r['value_centre']:.5g} | {100 * r['w']:.2f}% | " + " | ".join(cells) + " |")
lists = {s: [(m, i) for m in MODELS for i in table if table[i][m]["status"] == s] for s in ("unconverged", "3-D mismatch", "3-D failed", "cannot run")}
for s, items in lists.items():
    L += ["", f"## {s} ({len(items)})", ""] + ([f"- {i} / {NAME[m]}: {table[i][m].get('note', '')}" for m, i in items] or ["none"])
(OUT / "scores_f1f2f6.md").write_text("\n".join(L) + "\n")

print("B1D reference models on F1, F2, F6: pass counts (rows passed / rows)")
for k, v in summary["flows"].items():
    print(f"  {k:32s} " + "  ".join(f"{NAME[m]} {v[m]['passed']}/{v[m]['rows']}" for m in MODELS))
for fam, v in summary["families"].items():
    print(f"  family {fam}: " + "  ".join(f"{NAME[m]} {v[m]['flow_mean']:.3f}" for m in MODELS))
print("  all rows: " + "  ".join(f"{NAME[m]} {summary['total'][m]['passed']}/{summary['total'][m]['rows']}" for m in MODELS))
for m in MODELS:
    print(f"  {NAME[m]} outcomes: " + ", ".join(f"{k} {v}" for k, v in summary["status_counts"][m].items() if v))
for s, items in lists.items():
    print(f"  {s}: {len(items)}" + "".join(f"\n    {i} / {NAME[m]}" for m, i in items))
