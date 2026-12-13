"""Result 112, check of the re-implemented reading S (R112.md, judge GATE condition 6), before any solver run.

Applies turbmom_r112_readings_common (S, N, V and rule 3, re-implemented from the frozen text of R109.md) to Result 106's
verdict JSON (validation/turbmom_r106_verdict.json, read only) for every column it holds, with the committed marks read
exactly as Result 109 read them (tools/progress.py row_marks on each rule's log, extra logs included when verified),
and compares, column by column and family by family, the counts under committed, S, N and V, the totals, the
rule-3 list length and the changed-cell list with Result 109's committed output (validation/turbmom_r109_rescore.json,
read only).  Any difference: STOP (exit 2).  No solver is run; no R106 or R109 file is written.

    python validation/turbmom_r112_scheck.py   -> .log
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_r112_readings_common as RD  # noqa: E402

ROOT = RD.ROOT
V = ROOT / "validation"
sys.path.insert(0, str(ROOT / "tools"))
import progress as PG  # noqa: E402

L = []
P = lambda s="": (print(s), L.append(s))


def main():
    spec = json.loads(PG.SPEC.read_text())
    fams = spec["families"]
    fkeys = [f["key"] for f in fams]
    vtext = PG.VERIFY.read_text()
    verdict = json.loads((V / "turbmom_r106_verdict.json").read_text())["cells"]
    ref = json.loads((V / "turbmom_r109_rescore.json").read_text())
    stops = []
    P("Result 112: check of reading S re-implemented from R109.md (applied to Result 106's verdict JSON) against"
      " Result 109's committed counts (turbmom_r109_rescore.json)")
    P("")
    bad = [(col, k, m) for col, vc in verdict.items() for k, m in RD.assert_stop_mark(vc)]
    P(f"assertion (stop mark) on every CONVERGED cell: {'HOLDS' if not bad else 'FAILS: ' + str(bad)}")
    P("")
    P("| Column | reading | " + " | ".join(fkeys) + " | total | R109 | match |")
    P("|---|---|" + "---|" * (len(fkeys) + 3))
    n_rule3, n_changed = 0, 0
    for rule in spec["rules"]:
        col = rule["column"]
        if "fallback_for" in rule or rule.get("format") != "rows" or col not in verdict:
            continue
        extra = [(x["log"], x["column"]) for x in rule.get("extra_logs", []) if PG.verified(x["verified_as"], vtext)]
        marks = PG.row_marks(rule["log"], col, fams)
        for xlog, xcol in extra:
            marks.update(PG.row_marks(xlog, xcol, fams))
        res = RD.score_column(col, verdict[col], marks, fams)
        stops += res["stops"]
        n_rule3 += len(res["rule3"]); n_changed += len(res["changed"])
        rc = ref["columns"].get(col)
        for k in ("committed", "S", "N", "V"):
            ok = rc is not None and rc["counts"][k] == res["counts"][k] and abs(rc["totals"][k] - res["totals"][k]) < 1e-12
            if not ok:
                stops.append(f"{col} {k}: {res['counts'][k]} vs R109 {None if rc is None else rc['counts'][k]}")
            P(f"| {rule['label']} | {k} | " + " | ".join(str(res["counts"][k][f]) for f in fkeys)
              + f" | {RD.pct(res['totals'][k])} | {RD.pct(rc['totals'][k]) if rc else '-'} | {'yes' if ok else 'NO'} |")
        mine = sorted((c["key"], c["S"], c["N"], c["V"]) for c in res["changed"])
        theirs = sorted((c["key"], c["S"], c["N"], c["V"]) for c in ref["changed_cells"] if c["column"] == col)
        if mine != theirs:
            stops.append(f"{col}: changed-cell list differs from R109's")
    P("")
    r3 = len(ref["rule3"]); ch = len(ref["changed_cells"])
    P(f"rule-3 cells: {n_rule3} (R109: {r3}); changed cells: {n_changed} (R109: {ch})")
    if n_rule3 != r3:
        stops.append(f"rule-3 count {n_rule3} vs R109 {r3}")
    if n_changed != ch:
        stops.append(f"changed-cell count {n_changed} vs R109 {ch}")
    if bad:
        stops.append("stop-mark assertion fails")
    P("")
    for s in stops:
        P(f"STOP: {s}")
    P("VERDICT: " + ("re-implemented reading S reproduces Result 109's committed counts for every column (committed, S,"
                     " N, V; rule 3; changed cells): PASS" if not stops else f"STOPPED ({len(stops)} mismatch(es))"))
    (V / "turbmom_r112_scheck.log").write_text("\n".join(L) + "\n")
    return 2 if stops else 0


if __name__ == "__main__":
    sys.exit(main())
