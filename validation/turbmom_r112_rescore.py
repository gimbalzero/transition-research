"""Result 112, rescoring (display; R112.md "Then: rescoring"): Result 109's readings S, N and V, re-implemented in
turbmom_r112_readings_common (checked against Result 109's committed counts by turbmom_r112_scheck), applied to the Result 52
column of validation/turbmom_r112_verdict.json.

Committed marks: tools/progress.py row_marks' definition applied to the per-row table of the unified log
(turbmom_r112_common.row_marks_unified; progress.row_marks itself stops at that log's grouped table; the adapter check
shows the marks give progress.py's committed counts).  Rule 3 (R109): Result 52 cells not in the verdict (marched
wake '–', wall jet S and y_m, the separated rows) keep their committed mark; each must be a committed fail, else STOP
(R112.md stop rule 3; nothing is adjusted).  Not applied to the bar: whether tools/progress.py reads this file is a
separate judged change, made by the coordinator after the judge's AUDIT (ruling 4).

    python validation/turbmom_r112_rescore.py   -> .log, .json
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_common as C  # noqa: E402
import turbmom_r112_readings_common as RD  # noqa: E402

sys.path.insert(0, str(C.ROOT / "tools"))
import progress as PG  # noqa: E402

V = C.V
COL = "Result 52"
L = []
P = lambda s="": (print(s), L.append(s))


def main():
    spec = json.loads(PG.SPEC.read_text())
    fams = spec["families"]
    fkeys = [f["key"] for f in fams]
    verdict = json.loads((V / "turbmom_r112_verdict.json").read_text())["cells"][COL]
    seen = json.loads((V / "turbmom_r112_seen.json").read_text())[COL]["seen"]
    marks = C.row_marks_unified(fams)
    stops = []
    P("Result 112: readings S (strict), N and V (display) of Result 109, applied to the Result 52 column of"
      " turbmom_r112_verdict.json (REPORTED, NOT APPLIED to the bar)")
    labels = sorted({c["label"] for c in verdict.values()})
    P(f"verdict cells {len(verdict)}; labels present: {', '.join(labels)}")
    if not set(labels) <= {"CONVERGED", "NOT CONVERGED"}:
        stops.append(f"labels other than CONVERGED / NOT CONVERGED present: {labels}")
    bad = RD.assert_stop_mark(verdict)
    P("assertion (stop mark) on every CONVERGED cell: " + ("HOLDS" if not bad else "FAILS: " + "; ".join(f"{k}: {m}" for k, m in bad)))
    stops += [f"stop-mark assertion: {k}: {m}" for k, m in bad]
    res = RD.score_column(COL, verdict, marks, fams)
    stops += res["stops"]
    P("")
    P("1. Result 52 passes per family: committed -> S / N / V (rows passed of rows in family)")
    P("| Column | " + " | ".join(f"{f} ({res['n'][f]})" for f in fkeys) + " | total committed -> S / N / V |")
    P("|---|" + "---|" * (len(fkeys) + 1))
    k, t = res["counts"], res["totals"]
    P(f"| {COL} | " + " | ".join(f"{k['committed'][f]} -> {k['S'][f]} / {k['N'][f]} / {k['V'][f]}" for f in fkeys)
      + f" | {RD.pct(t['committed'])} -> {RD.pct(t['S'])} / {RD.pct(t['N'])} / {RD.pct(t['V'])} |")
    _, cres = PG.compute()
    pg = next((r for r in cres if r["rule"]["label"] == COL), None)
    if pg is None or abs(pg["total"] - t["committed"]) > 1e-12:
        stops.append(f"committed total {t['committed']} differs from tools/progress.py {None if pg is None else pg['total']}")
    P(f"   committed total equals tools/progress.py's Result 52 total ({RD.pct(pg['total']) if pg else '-'}): "
      + ("yes" if pg is not None and abs(pg["total"] - t["committed"]) <= 1e-12 else "NO"))
    P("")
    P("2. S passes split by seen and blind cells (R112.md condition 8; verdict cells only)")
    for sv in (True, False):
        cs = [(key, c) for key, c in verdict.items() if (key in seen) == sv]
        sp = sum(c["label"] == "CONVERGED" and RD.in_band(RD.SC.ROW[key], c["Vf"]) and "*" not in c["committed"] for key, c in cs)
        cp = sum("✓" in c["committed"] and "*" not in c["committed"] and "†" not in c["committed"] for _, c in cs)
        P(f"   {'seen ' if sv else 'blind'}: {len(cs)} cells; committed passes {cp} -> S passes {sp}")
    P("")
    P(f"3. Cells whose mark changes in any reading ({len(res['changed'])}): c = committed, S, N, V (✓ pass, ✗ fail)")
    P("| Key | seen | Band | Committed | Vf | Rn | Label | Tags | c | S | N | V |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|")
    f6 = lambda x: "-" if x is None else f"{x:.4g}"
    ck = lambda b: "✓" if b else "✗"
    for c in res["changed"]:
        P(f"| {c['key']} | {'seen' if c['key'] in seen else 'blind'} | {c['band'][0]:g}..{c['band'][1]:g} | {c['committed']} |"
          f" {f6(c['Vf'])} | {f6(c['Rn'])} | {c['label']} | {' '.join(c['tags']) or '-'} | {ck(c['committed_pass'])} |"
          f" {ck(c['S'])} | {ck(c['N'])} | {ck(c['V'])} |")
    P("")
    P(f"4. Rule-3 list: benchmark cells of Result 52 not in the verdict JSON ({len(res['rule3'])}); each must be a"
      " committed fail")
    for c in res["rule3"]:
        P(f"   {c['family']} | {c['row']} | {c['quantity']} | committed {'PASS' if c['committed_pass'] else 'fail'}")
    P(f"   assertion: every rule-3 cell is a committed fail: "
      f"{'HOLDS' if not any(c['committed_pass'] for c in res['rule3']) else 'FAILS'}")
    P("")
    for s in stops:
        P(f"STOP: {s}")
    P("VERDICT: " + (f"Result 52 under S {RD.pct(t['S'])} (committed {RD.pct(t['committed'])}); N {RD.pct(t['N'])},"
                     f" V {RD.pct(t['V'])} display only; not applied to the bar" if not stops
                     else f"STOPPED ({len(stops)}); nothing is adjusted"))
    out = dict(column=COL, convention="R109 S (strict); N and V display only; re-implemented in turbmom_r112_readings_common",
               counts=res["counts"], totals=res["totals"], n=res["n"], changed_cells=res["changed"], rule3=res["rule3"],
               stops=stops, applied_to_bar=False)
    (V / "turbmom_r112_rescore.log").write_text("\n".join(L) + "\n")
    (V / "turbmom_r112_rescore.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    return 2 if stops else 0


if __name__ == "__main__":
    sys.exit(main())
