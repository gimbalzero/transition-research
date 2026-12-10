"""Result 93: the decisive criterion, from the per-row records (.json) written by turbmom_r93_annulus.py and
turbmom_r93_cp_{kkh,zsf,corenflos,zhang}.py (run those first). Counts rows inside Result 87's / Result 92's gates under
D7 and D23 on sets 1 (annulus) and 2 (Couette-Poiseuille), and each set's mean absolute error, under the readings
committed in reports/turbmom_results/R93.md:
  E_ch for set 2: own (primary) or D7's table (reading B);
  set 1: Orlandi 16 (primary) or plus R87's Zhao/Wang annular cases (reading 1b);
  MAE: mean |deviation from the gate centre| of the %-gated quantities (primary) or of the raw errors;
  'more rows' with a difference of exactly +1: PASS if any increase counts (reading L), PARTIAL if +-1 is PARTIAL (reading S).
    python validation/turbmom_r93_verdict.py -> .log"""
import json
import numpy as np
import turbmom_r93_common as R

V = R.ROOT / "validation"
rows = []
for f in ("annulus", "cp_kkh", "cp_zsf", "cp_corenflos", "cp_zhang"):
    rows += json.loads((V / f"turbmom_r93_{f}.json").read_text())
SET = {"orlandi": 1, "zhao": 1, "wang": 1, "kkh": 2, "coleman": 2, "cheng": 2, "corenflos": 2, "zhang": 2}
log = R.Log(__file__)


def sel(var, fams):
    return [r for r in rows if r["var"] == var and r["family"] in fams]


def mae(rs, key):
    return float(np.mean([np.mean(np.abs(r[key])) for r in rs])) if rs else float("nan")


def verdict(d, rise):
    if d <= -2:
        return "FAIL", "FAIL"
    if d >= 1 and rise <= 1:                       # reading L: any increase is "more rows"; S: +1 is "within +-1"
        return "PASS", ("PASS" if d >= 2 else "PARTIAL")
    return "PARTIAL", "PARTIAL"


log("Per family: rows inside the gate (primary E_ch / reading B), MAE dev-from-centre / raw, D7 then D23")
for fam in SET:
    s = []
    for var in ("D7", "D23"):
        rs = sel(var, [fam])
        s.append(f"{var} {sum(r['ok'] for r in rs)}/{len(rs)} (B {sum(r['okB'] for r in rs)}) MAE {mae(rs, 'dev'):.2f}/{mae(rs, 'raw'):.2f}")
    log(f"  {fam:10s} | " + " | ".join(s))
log("")
for s1name, s1 in (("primary (Orlandi 16)", ["orlandi"]), ("reading 1b (+ Zhao, Wang)", ["orlandi", "zhao", "wang"])):
    s2 = ["kkh", "coleman", "cheng", "corenflos", "zhang"]
    for ech, okk, devk in (("own E_ch", "ok", "dev"), ("reading B: D7 E_ch table", "okB", "devB")):
        n = {v: sum(r[okk] for r in sel(v, s1 + s2)) for v in ("D7", "D23")}
        n1 = {v: sum(r[okk] for r in sel(v, s1)) for v in ("D7", "D23")}
        n2 = {v: sum(r[okk] for r in sel(v, s2)) for v in ("D7", "D23")}
        tot = len(sel("D7", s1 + s2))
        m = {(v, k): (mae(sel(v, s1), k), mae(sel(v, s2), k)) for v in ("D7", "D23") for k in (devk, "raw")}
        rise = {k: max(m[("D23", k)][i] - m[("D7", k)][i] for i in (0, 1)) for k in (devk, "raw")}
        d = n["D23"] - n["D7"]
        log(f"Set 1 {s1name}; set 2 with {ech}:")
        log(f"  rows inside: D7 {n['D7']}/{tot} (set 1 {n1['D7']}, set 2 {n2['D7']}); D23 {n['D23']}/{tot} (set 1 {n1['D23']}, set 2 {n2['D23']}); difference {d:+d}")
        for k, lab in ((devk, "MAE from gate centre"), ("raw", "MAE raw")):
            log(f"  {lab}: set 1 D7 {m[('D7', k)][0]:.2f} D23 {m[('D23', k)][0]:.2f}; set 2 D7 {m[('D7', k)][1]:.2f} D23 {m[('D23', k)][1]:.2f}; "
                f"largest rise {rise[k]:+.3f}")
        vL, vS = verdict(d, rise[devk])
        vLr, vSr = verdict(d, rise["raw"])
        log(f"  verdict (MAE from centre): reading L {vL}, reading S {vS};  (raw MAE): reading L {vLr}, reading S {vSr}")
log.save()
