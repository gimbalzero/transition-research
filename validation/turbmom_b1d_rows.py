"""B1D stage two: build the row list and check it against the judge's hand-derived lists (design section 16).

No turbulence model is run.  The rows come from tools/b1d_rows.py (committed data, thinning of section 3, bands of
SPEC section 5).  This script prints the row list, the band of every row, the exclusions, and compares
the five lists the judge derived by hand (judge/b1d_design_gate_rev5.md) with the tool's output.

    python validation/turbmom_b1d_rows.py          # output = validation/turbmom_b1d_rows.log
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import b1d_rows as B  # noqa: E402
from collections import Counter  # noqa: E402

fails = []


def check(name, got, want, tol=1e-4):
    ok = len(got) == len(want) and all(abs(g - w) <= tol * max(1.0, abs(w)) for g, w in zip(got, want))
    print(f"  [{'ok' if ok else 'FAIL'}] {name}: got {[float(f'{float(g):.6g}') for g in got]}  judge {want}")
    if not ok:
        fails.append(name)


doc = B.build_doc()
rows = doc["rows"]
by = {}
for r in rows:
    by.setdefault(r["quantity_group"], []).append(r)

print("B1D rows, stage two:", doc["design"])
print(f"rows {doc['counts']['rows']}, flows {doc['counts']['flows']}, by family {doc['counts']['by_family']}")
print("no turbulence model has been run on any row; F7 and F5-transitional are not read\n")

print("== 1. Judge's hand-derived row lists (design section 16) ==")
rc = by["rotating_channel.Retau_unstable"]
check("rotating channel Re_b", [r["parameters"]["Re_b"] for r in rc], [31600, 31600, 31600, 30000, 30000, 30000])
check("rotating channel Ro", [r["parameters"]["Ro"] for r in rc], [0.45, 0.9, 1.2, 1.5, 2.1, 2.7])
check("rotating channel Re_tau unstable", [r["value_centre"] for r in rc], [1445, 988, 670, 462, 318, 302])
check("rotating channel Re_tau stable", [r["value_centre"] for r in by["rotating_channel.Retau_stable"]], [925, 613, 428, 363, 319, 300])

cv = sorted(by["curved_channel.Cf_convex"], key=lambda r: r["parameters"]["R_c_over_H"])
cc = sorted(by["curved_channel.Cf_concave"], key=lambda r: r["parameters"]["R_c_over_H"])
check("curved R", [r["parameters"]["R_c_over_H"] for r in cv], [3, 6, 10, 20, 40.5])
check("curved Re_b", [r["parameters"]["Re_b"] for r in cv], [87000] * 5)
check("curved C_f convex", [r["value_centre"] for r in cv], [2.4633e-3, 2.9179e-3, 3.0905e-3, 3.2779e-3, 3.4755e-3], tol=2e-4)
check("curved C_f concave", [r["value_centre"] for r in cc], [5.3248e-3, 5.4221e-3, 5.4066e-3, 5.2316e-3, 4.9931e-3], tol=2e-4)

rp = by["rotating_pipe.lambda"]
check("rotating pipe N", [r["parameters"]["N"] for r in rp], [0.25, 0.5, 1, 2, 4])
check("rotating pipe Re_tau0", [r["parameters"]["Re_tau0_nominal"] for r in rp], [3020.16] * 5)
check("rotating pipe lambda x1e3", [r["value_centre"] * 1e3 for r in rp], [14.3904, 12.1004, 9.3645, 6.4135, 5.2243])

sp = by["pipe.lambda_superpipe"]
check("Superpipe surveys", [r["parameters"]["survey"] for r in sp], [4, 8, 11, 14, 18, 21])
ex = [e for e in doc["excluded"] if e["quantity"] == "pipe.lambda_superpipe"]
print("  Superpipe step 1 (roughness):", sorted(e["id"].split(".")[-1] for e in ex if e["step"] == 1),
      "| step 2 duplicates:", sorted(e["id"].split(".")[-1] for e in ex if e["step"] == 2))
ch = by["cp_cheng.Retau_top"]
check("Cheng Re", [r["parameters"]["Re"] for r in ch], [4000, 6000])
check("Cheng Re_tau,t", [r["value_centre"] for r in ch], [304, 433])

an = sorted(by["annulus_axial.Cf_inner"], key=lambda r: r["parameters"]["alpha"])
check("annulus r_i/delta (reading A, alpha = r_i/r_o)", [r["parameters"]["r_i_over_gap"] for r in an], [0.025, 0.05, 0.125, 0.25, 1.0, 95.5])

print("\n== 1b. Amendment 2 readings ==")
cr = [r for r in rows if r["row_id"].startswith("cp_corenflos")]
print("  Corenflos rows:", [r["row_id"].replace("cp_corenflos.", "") for r in cr])
if any("pure_poiseuille" in r["row_id"] for r in cr):
    fails.append("pure Poiseuille present")
if not any("couette_type.typcou4" in r["row_id"] for r in cr) or any("typcou5" in r["row_id"] for r in cr):
    fails.append("typcou4 not kept")
co = [r for r in rows if r["row_id"] == "couette.Cf.Re509"][0]
pr = co["primary_reference"]
print(f"  Couette Re 509: centre {co['value_centre']:.6g} from {pr['ref']} run {pr['run']} (row source {co['row_source_value']:.6g}); w {co['w']} ({co['w_set']})")
if abs(co["value_centre"] - 0.0050274) > 2e-6 or "main case" not in (pr["run"] or ""):
    fails.append("Couette Re509 not the LM2018 main run")
print("  rows flagged non-discriminating (w > 25% of the centre, w a fraction):", sum(r["flag_non_discriminating"] for r in rows), "of", len(rows))
if any(r["flag_non_discriminating"] for r in rows):
    fails.append("flag")
print("  wi_source counts:", dict(Counter(r["wi_source"] for r in rows)))
print("  digitisation flags (not w_i):", [(r["row_id"], r["digitisation_flag"][:30]) for r in rows if r["digitisation_flag"]])
print("  sink flow w:", [(r["row_id"].split(".")[-1], r["quantity"], round(r["w"], 4)) for r in rows if r["flow"] == "sink_flow"])
print("  seen rows:", sum(1 for r in rows if r["seen"]["seen"]), "of", len(rows), "; not seen:", sorted({r["flow"] for r in rows if not r["seen"]["seen"]}))
print("\n== 2. Alternative variables the judge said give the same result ==")
# Superpipe thinning on Re_tau instead of Re_D
cands = [g for g in B.GROUPS if g["qid"] == "pipe.lambda_superpipe"][0]["cands"]
cs = B.step2_duplicates(list(cands))
saved = list(B.EXCLUDED)
alt = B.step5(cs, [], "pm")
B.EXCLUDED[:] = saved
print("  Superpipe, p = Re_tau:", [c["params"]["survey"] for c in alt], "vs p = Re_D:", [r["parameters"]["survey"] for r in sp])
if [c["params"]["survey"] for c in alt] != [r["parameters"]["survey"] for r in sp]:
    fails.append("superpipe Re_tau vs Re_D")
# Rotating pipe grouped by Re_b instead of nominal Re_tau0
cands = [g for g in B.GROUPS if g["qid"] == "rotating_pipe.lambda"][0]["cands"]
cs = B.step2_duplicates(list(cands))
for c in cs:
    c["re"] = c["params"]["Re_b"]
alt = B.step4(list(cs), [])
B.EXCLUDED[:] = saved
print("  Rotating pipe grouped by Re_b: kept N", sorted(c["q"] for c in alt), "at Re_b", sorted({round(c["re"]) for c in alt}))
if sorted(c["q"] for c in alt) != [0.25, 0.5, 1.0, 2.0, 4.0]:
    fails.append("rotating pipe Re_b grouping")

print("\n== 3. Thinning log per quantity group ==")
for qid, log in doc["thinning"].items():
    print(qid)
    for l in log:
        print("   ", l)

print("\n== 4. Rows: centre, band half-width w (SPEC section 5), which part set it, T2 window points, calibration flags ==")
print("(w as a fraction of the centre, absolute for dU+; log/outer = points in the T2 windows of 4.2; cal = S-A / k-omega 2006 / SST with")
print(" cal = cal (named in source read), nn = not named in source read (source cited), snr = source not read; w_i = wi_source: full/part(ial)/none/not (obtained);")
print(" seen = the row's data directory is referenced by our own committed files, tools/b1d_seen.py)")
for qid, rs in by.items():
    print(f"\n{qid}  [{rs[0]['quantity_label']}]  {len(rs)} rows")
    for r in rs:
        t2 = r["t2"]
        def fmt(t):
            if "unavailable" in t:
                return "T2 n/a"
            lg = t["log"].get("n", 0) if "skipped" not in t["log"] else "skip"
            return f"{t.get('wall', '')[:8]} log {lg} outer {t['outer']['n']}"
        ab = {B.CAL: "cal", B.NOT_NAMED: "nn", B.NOT_READ: "snr"}
        c = {k: ab[v] for k, v in r["cal"].items()}
        print(f"  {r['row_id']:55s} {r['value_centre']:11.5g} w={r['w']:.4g} ({r['w_set']})"
              f"{' WIDE' if r['flag_non_discriminating'] else ''}  {'; '.join(fmt(t) for t in t2)}  cal {c['S-A']}/{c['k-omega-2006']}/{c['SST']}  w_i {r['wi_source'][:4]}  seen {r['seen']['seen']}")
        if not r["primary_reference"]["is_row_source"]:
            print(f"      primary reference is {r['primary_reference']['ref']} (fixed order of 4.1), centre {r['value_centre']:.6g}; "
                  f"row-source value {r['row_source_value']:.6g}; w_ii {r['w_ii']:.3g}")

print("\n== 5. Band summary ==")
print("w set:", dict(Counter(r["w_set"] for r in rows)))
print("non-discriminating rows (w > 25% of centre):", [r["row_id"] for r in rows if r["flag_non_discriminating"]] or "none")
print("rows with w_ii > 0:", [(r["row_id"], round(r["w_ii"], 5)) for r in rows if r["w_ii"] > 0] or "none")
print("rows with w_i > 0:", [(r["row_id"], round(r["w_i"], 5)) for r in rows if r["w_i"] > 0] or "none")
print("near-miss matches (independent reference within 2.5% of the row parameter but not within 2%):")
for r in rows:
    for m in r["other_references"]["nearest_non_matching"]:
        if m["distance"] <= 0.025:
            print(f"   {r['row_id']}: {m['ref']} at {m['param']} is {100 * m['distance']:.2f}% away")

print("\n== 6. Exclusions by step ==")
cnt = Counter((e["quantity"], e["step"]) for e in doc["excluded"])
for (q, s), n in sorted(cnt.items()):
    print(f"  {q:34s} step {s}: {n}")
print("  examples of reasons:")
seen = set()
for e in doc["excluded"]:
    k = (e["quantity"], e["step"], e["reason"][:50])
    if k not in seen:
        seen.add(k)
        print(f"   {e['id']}: {e['reason']}")

print("\n== 7. rows.json reproduced ==")
out = ROOT / "reports" / "turbmom_ops" / "b1d" / "rows.json"
same = out.exists() and B.same_doc(json.loads(out.read_text()), json.loads(json.dumps(doc, indent=1, sort_keys=False)))
print("  committed rows.json equals the rebuilt list:", "yes" if same else "NO (run tools/b1d_rows.py)")
if not same:
    fails.append("rows.json differs")

print("\n== result ==")
print("ALL CHECKS PASS" if not fails else f"FAILED: {fails}")
sys.exit(1 if fails else 0)
