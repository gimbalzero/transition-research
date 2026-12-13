"""Result 109: one judged rescoring of the benchmark after the numerics audit (scoring convention; no solver runs).

Applies the frozen convention of reports/turbmom_results/R109.md to every column of Result 106's verdict JSON and
reports, per column and family, the committed passes and the passes under three readings:

    S (strict, the reading frozen as the bar): a cell in the verdict JSON passes iff its label is CONVERGED, its
      refined value Vf is inside the band and the scorer's stop-test mark (*) is not set; NOT CONVERGED fails
      whatever its tags.
    N (display only): as S, except that a cell whose only tag is NODE or WALL-y1 passes if both Vf and the
      alternative read (Rn for NODE, Rw for WALL-y1) are inside the band (and no * is set).
    V (display only): every cell in the verdict JSON scored on Vf alone (band, no *), whatever its label.

Cells of these columns that are not in the verdict JSON keep their committed mark as read by tools/progress.py
row_marks (rule 3); the script asserts that every one of them is a committed fail. Columns Result 106 did not audit
are listed as not eligible (rule 4). Held-out lines are not re-read (rule 5).

Inputs (R109.md, "Implementation"): validation/turbmom_r106_verdict.json; the bands in turbmom.scorecard.ROW; the
committed scorecard logs that tools/progress.py reads (through its own functions); and
reports/turbmom_ops/progress_benchmark.json. Nothing else.

    python validation/turbmom_r109_rescore.py   -> validation/turbmom_r109_rescore.log, .json

On any mismatch with the frozen counts (S: the R109.md table; V: Result 106's second table, i.e. the verdict JSON's
`alt`; N: Result 61 boundary layers 21/34) or a failed assertion the script writes the log with a STOP line and
exits with status 2.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
from turbmom import scorecard as SC  # noqa: E402
import progress as PG  # noqa: E402

V = ROOT / "validation"
VERDICT = V / "turbmom_r106_verdict.json"
OUT_LOG, OUT_JSON = V / "turbmom_r109_rescore.log", V / "turbmom_r109_rescore.json"

# R109.md, "Predictions and stop conditions": counts under S, frozen before the run
FROZEN_S = {
    "Principle": dict(wall=20, bl=7, free=2, sep=0),
    "Result 61": dict(wall=20, bl=7, free=1, sep=0),
    "K2 c1.0": dict(wall=0, bl=6, free=6, sep=0),
    "K2B c1.0": dict(wall=16, bl=2, free=6, sep=0),
    "K1": dict(wall=3, bl=0, free=5, sep=0),
    "k-w 2006": dict(wall=18, bl=5, free=0, sep=0),
    "S-A": dict(wall=10, bl=16, free=2, sep=0),
}
FROZEN_N_R61_BL = 21
ALT_READ = {"NODE": "Rn", "WALL-y1": "Rw"}

L = []
P = lambda s="": (print(s), L.append(s))
stops = []


def stop(msg):
    stops.append(msg)
    P(f"STOP: {msg}")


def pct(x):
    return f"{round(100 * x, 1):.1f}%"


def in_band(row, x):
    return x is not None and row.lo <= x <= row.hi


def main():
    spec = json.loads(PG.SPEC.read_text())
    fams = spec["families"]
    fkeys = [f["key"] for f in fams]
    nrows = {f["key"]: sum(f["rows"].values()) for f in fams}
    vtext = PG.VERIFY.read_text()
    verdict = json.loads(VERDICT.read_text())
    cells = verdict["cells"]
    by_label = {(f"{r.flow}, {r.case}", r.quantity): r for r in SC.ROWS}

    P("Result 109: rescoring of the benchmark under the frozen convention of reports/turbmom_results/R109.md")
    P(f"benchmark: {PG.SPEC.relative_to(ROOT)} version {spec['version']}; verdict: {VERDICT.relative_to(ROOT)}"
      f" ({sum(len(c) for c in cells.values())} cells, columns {', '.join(cells)})")
    P("readings: S = CONVERGED and Vf in band and no * (the bar); N = S, plus NODE-only / WALL-y1-only cells pass when"
      " Vf and Rn / Rw are both in band (display only); V = Vf in band and no *, any label (display only)")
    P("cells not in the verdict JSON keep their committed mark (tools/progress.py row_marks: a pass is a ✓ without * or †)")
    P("percentages: Python round(100 * x, 1)")
    P("")

    # ------------------------------------------------------------------ assertions on the verdict JSON
    labels = {c["label"] for col in cells.values() for c in col.values()}
    if not labels <= {"CONVERGED", "NOT CONVERGED"}:
        stop(f"labels other than CONVERGED / NOT CONVERGED present: {sorted(labels)}")
    nstar_chg = 0
    for col, cc in cells.items():
        for key, c in cc.items():
            row = SC.ROW[key]
            if any(ch.startswith("star ") for ch in c.get("changes", [])):
                nstar_chg += 1
            if c["label"] == "CONVERGED":
                mine = in_band(row, c["Vf"]) and "*" not in c["committed"]
                if bool(c["new_pass"]) != mine:
                    stop(f"{col} {key}: new_pass {c['new_pass']} but Vf in band and no committed * gives {mine}")
    P(f"assertion (stop mark): on every CONVERGED cell new_pass == (Vf in band and no * in the committed cell): "
      f"{'HOLDS' if not stops else 'FAILS'}; cells whose * changes between committed and refined runs: {nstar_chg}")
    P("")

    # ------------------------------------------------------------------ columns
    audited, not_audited, fallback = [], [], []
    for rule in spec["rules"]:
        if "fallback_for" in rule:
            fallback.append(rule)
        elif rule.get("format") == "rows" and rule["column"] in cells:
            audited.append(rule)
        else:
            not_audited.append(rule)
    _, committed_res = PG.compute()
    committed_by_label = {r["rule"]["label"]: r for r in committed_res}

    out = dict(convention="R109 S (strict); N and V display only", version=spec["version"], columns={},
               changed_cells=[], rule3=[], eligible=[], not_audited=[], stops=stops)
    tables = {k: {} for k in ("committed", "S", "N", "V")}
    for rule in audited:
        col = rule["column"]
        if not PG.verified(rule["verified_as"], vtext):
            stop(f"{rule['label']}: log {rule['log']} not recorded PASS in verification.md")
            continue
        extra = [(x["log"], x["column"]) for x in rule.get("extra_logs", []) if PG.verified(x["verified_as"], vtext)]
        marks = PG.row_marks(rule["log"], col, fams)
        for xlog, xcol in extra:
            marks.update(PG.row_marks(xlog, xcol, fams))
        cnt = {k: {f: 0 for f in fkeys} for k in tables}
        for (fk, rlab, qty), cp in marks.items():
            row = by_label.get((rlab, qty))
            c = cells[col].get(row.key) if row is not None else None
            if c is None:                                                    # rule 3
                out["rule3"].append(dict(column=col, family=fk, row=rlab, quantity=qty,
                                         key=row.key if row else None, committed_pass=cp))
                if cp:
                    stop(f"rule 3: {col} '{rlab}' '{qty}' is not in the verdict JSON and is a committed pass")
                for k in tables:
                    cnt[k][fk] += cp
                continue
            star = "*" in c["committed"]
            s = c["label"] == "CONVERGED" and in_band(row, c["Vf"]) and not star
            n = s
            if c["label"] == "NOT CONVERGED" and len(c["tags"]) == 1 and c["tags"][0] in ALT_READ:
                n = in_band(row, c["Vf"]) and in_band(row, c.get(ALT_READ[c["tags"][0]])) and not star
            v = in_band(row, c["Vf"]) and not star
            for k, x in (("committed", cp), ("S", s), ("N", n), ("V", v)):
                cnt[k][fk] += x
            if len({cp, s, n, v}) > 1:
                out["changed_cells"].append(dict(
                    column=col, family=fk, key=row.key, row=rlab, quantity=qty, label=c["label"], tags=c["tags"],
                    committed=c["committed"], Vf=c["Vf"], Rn=c.get("Rn"), Rw=c.get("Rw"), band=[row.lo, row.hi],
                    committed_pass=cp, S=s, N=n, V=v))
        # absent families (no row in any log: separated flows) count as failed
        seen = {f: sum(1 for (fk, _, _) in marks if fk == f) for f in fkeys}
        for f in fkeys:
            if seen[f] == 0:
                out["rule3"].append(dict(column=col, family=f, row=f"all {nrows[f]} rows", quantity="not in the log",
                                         key=None, committed_pass=False))
            elif seen[f] != nrows[f]:
                stop(f"{col}: {seen[f]} rows for family {f}, benchmark has {nrows[f]}")
        tot = {k: sum(cnt[k][f] / nrows[f] for f in fkeys) / len(fkeys) for k in tables}
        cres = committed_by_label.get(rule["label"])
        if cres is None or abs(cres["total"] - tot["committed"]) > 1e-12:
            stop(f"{rule['label']}: committed total {tot['committed']} differs from tools/progress.py "
                 f"{None if cres is None else cres['total']}")
        out["columns"][col] = dict(label=rule["label"], reference=bool(rule.get("reference")),
                                   counts={k: cnt[k] for k in tables}, totals=tot, n=nrows)
        for k in tables:
            tables[k][col] = cnt[k]

    # ------------------------------------------------------------------ frozen checks
    for col, exp in FROZEN_S.items():
        got = tables["S"].get(col)
        if got != exp:
            stop(f"S {col}: got {got}, frozen {exp}")
    for col, b in verdict["bar"].items():
        if col not in tables["V"]:
            continue
        alt = {f: b["alt"][f][0] for f in fkeys}
        would = {f: b["would"][f][0] for f in fkeys}
        now = {f: b["now"][f][0] for f in fkeys}
        if tables["V"][col] != alt:
            stop(f"V {col}: got {tables['V'][col]}, Result 106 second table {alt}")
        if tables["S"][col] != would:
            stop(f"S {col}: got {tables['S'][col]}, Result 106 first table {would}")
        if tables["committed"][col] != now:
            stop(f"committed {col}: got {tables['committed'][col]}, Result 106 'now' {now}")
    if tables["N"].get("Result 61", {}).get("bl") != FROZEN_N_R61_BL:
        stop(f"N Result 61 bl: got {tables['N'].get('Result 61', {}).get('bl')}, frozen {FROZEN_N_R61_BL}")
    others_n = [c for c in tables["N"] if c != "Result 61" and tables["N"][c] != tables["S"][c]]
    P(f"frozen checks: S against the R109.md table and Result 106's first table; V against Result 106's second table;"
      f" committed against Result 106's 'now'; N Result 61 bl = {FROZEN_N_R61_BL}: "
      + ("ALL MATCH" if not stops else f"{len(stops)} MISMATCH(ES), see STOP lines"))
    P(f"N differs from S only in: {', '.join(c for c in tables['N'] if tables['N'][c] != tables['S'][c]) or 'none'}"
      + (f" (also in {others_n})" if others_n else ""))
    P("")

    # ------------------------------------------------------------------ tables
    P("1. Passes per column and family: committed -> S / N / V (rows passed of rows in family)")
    P("| Column | " + " | ".join(f"{f} ({nrows[f]})" for f in fkeys) + " | total committed -> S / N / V |")
    P("|---|" + "---|" * (len(fkeys) + 1))
    for col, c in out["columns"].items():
        k = c["counts"]
        t = c["totals"]
        P(f"| {c['label']} | " + " | ".join(f"{k['committed'][f]} -> {k['S'][f]} / {k['N'][f]} / {k['V'][f]}"
                                            for f in fkeys)
          + f" | {pct(t['committed'])} -> {pct(t['S'])} / {pct(t['N'])} / {pct(t['V'])} |")
    P("")
    for rule in not_audited:
        r = committed_by_label.get(rule["label"])
        sc = "not read (log not PASS)" if r is None else pct(r["total"])
        out["not_audited"].append(dict(label=rule["label"], column=rule["column"], log=rule["log"],
                                       committed_total=None if r is None else r["total"]))
        P(f"   {rule['label']}: committed {sc}, not audited (not eligible for the bar under the audited reading)")
    for rule in fallback:
        P(f"   {rule['label']}: fallback for '{rule['fallback_for']}', read only while that log is unverified; not audited")
        out["not_audited"].append(dict(label=rule["label"], column=rule["column"], log=rule["log"],
                                       fallback_for=rule["fallback_for"], committed_total=None))
    P("")

    # ------------------------------------------------------------------ bar
    elig = [c for c in out["columns"].values() if not c["reference"]]
    out["eligible"] = [c["label"] for c in elig]
    best = {k: max(elig, key=lambda c: c["totals"][k]) for k in ("S", "N", "V", "committed")}
    out["bar"] = {k: dict(label=b["label"], total=b["totals"][k]) for k, b in best.items()}
    out["references"] = {c["label"]: {k: c["totals"][k] for k in ("committed", "S", "N", "V")}
                         for c in out["columns"].values() if c["reference"]}
    P("2. The bar (best eligible law column; reference columns excluded as today)")
    P(f"   eligible columns: {', '.join(out['eligible'])}")
    P(f"   S (the audited bar): {best['S']['label']} {pct(best['S']['totals']['S'])}")
    P(f"   N (display only): {best['N']['label']} {pct(best['N']['totals']['N'])}")
    P(f"   V (display only): {best['V']['label']} {pct(best['V']['totals']['V'])}")
    P(f"   audited columns as committed (for comparison): {best['committed']['label']} "
      f"{pct(best['committed']['totals']['committed'])}")
    for lab, t in out["references"].items():
        P(f"   reference {lab}: committed {pct(t['committed'])} -> S {pct(t['S'])} (N {pct(t['N'])}, V {pct(t['V'])})")
    r61 = committed_by_label.get("Result 61")
    ho = r61["heldout"] if r61 else None
    lead_rule = next(r for r in audited if r["label"] == best["S"]["label"])
    out["heldout"] = dict(shown="Result 61", value=ho, audited=False,
                          leading_column_has_heldout_log=bool(lead_rule.get("heldout_log")))
    P(f"   held-out line (rule 5, not re-read): Result 61 {ho[0]}/{ho[1]} checks, not audited"
      + ("" if lead_rule.get("heldout_log") else "; leading column: no held-out log") if ho else
      "   held-out line: no verified held-out log")
    P("")

    # ------------------------------------------------------------------ changed cells
    P(f"3. Cells whose mark changes in any reading ({len(out['changed_cells'])}): columns c, S, N, V "
      "(✓ pass, ✗ fail; c = committed)")
    P("| Column | Key | Row | Quantity | Band | Committed | Vf | Rn | Rw | Label | Tags | c | S | N | V |")
    P("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    f6 = lambda x: "-" if x is None else f"{x:.4g}"
    ck = lambda b: "✓" if b else "✗"
    for c in out["changed_cells"]:
        P(f"| {c['column']} | {c['key']} | {c['row']} | {c['quantity']} | {c['band'][0]:g}..{c['band'][1]:g} | "
          f"{c['committed']} | {f6(c['Vf'])} | {f6(c['Rn'])} | {f6(c['Rw'])} | {c['label']} | "
          f"{' '.join(c['tags']) or '-'} | {ck(c['committed_pass'])} | {ck(c['S'])} | {ck(c['N'])} | {ck(c['V'])} |")
    P("")
    P(f"4. Rule-3 list: benchmark cells of the audited columns not in the verdict JSON ({len(out['rule3'])}); each"
      " must be a committed fail under tools/progress.py row_marks")
    for c in out["rule3"]:
        P(f"   {c['column']} | {c['family']} | {c['row']} | {c['quantity']} | committed "
          f"{'PASS' if c['committed_pass'] else 'fail'}")
    P(f"   assertion: every rule-3 cell is a committed fail: "
      f"{'HOLDS' if not any(c['committed_pass'] for c in out['rule3']) else 'FAILS'}")
    P("")
    P("VERDICT: " + ("frozen counts reproduced; S is the audited reading" if not stops else
                     f"STOPPED ({len(stops)} mismatch(es)); nothing may be changed"))
    OUT_LOG.write_text("\n".join(L) + "\n")
    OUT_JSON.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    return 2 if stops else 0


if __name__ == "__main__":
    sys.exit(main())
