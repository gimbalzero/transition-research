"""Result 117, audit correction 1 (judge/R117_audit.md): the frozen run items not run before.
  A. Boundary layers at R2y (bl_n 639, Result 106 caps): ZPG and the five APG cases, T against L (P86a); and the
     three KKH Couette-Poiseuille cases at R2y (kkh_n 2401), the frozen level they were missing (referee/R117.md).
  B. The bar's APG levels (Result 115 F8 inflow clip on; Result 116 step sequence apg_dx 0.005 / 0.0025 / 0.00125
     and bl_n 639 at 0.005): every APG case, T against L, scored C_f errors and anchor departures.
  C. The full scorecard, fresh: score('principle_lea', 'full') against score('principle', 'full'), cell by cell, and
     mode full_mlconv with SC.unconverged (R117 §4 step 3).
T = principle, L = principle_lea (D86 item 9').  No held-out data.
    python validation/turbmom_r117_supplement.py   -> .log
"""
import json
import sys
from pathlib import Path

import numpy as np

V = Path(__file__).resolve().parent
sys.path.insert(0, str(V))
import turbmom_r117_common as K  # noqa: E402
from turbmom import scorecard as SC  # noqa: E402

out = []


def P(s=""):
    out.append(s)
    print(s, flush=True)


def strip(d):
    return {k: v for k, v in d.items() if not str(k).startswith("_")} if isinstance(d, dict) else d


def same(t, l):
    sv = json.dumps(strip(t["raw"]), sort_keys=True) == json.dumps(strip(l["raw"]), sort_keys=True)
    sp = ("final_u" not in t) or (t["final_u"] == l["final_u"])
    return sv, sp


def main():
    A = [("zpg", None, "R2y")] + [("apg", c, "R2y") for c in SC.APG] + [("kkh", c, "R2y") for c in SC.KKH]   # KKH: referee R117
    B = [("apg", c, lev) for c in SC.APG for lev in ("F8x1", "F8x2", "F8x3", "F8y")]
    jobs = [(mk, k, c, lev) for (k, c, lev) in A + B for mk in ("T", "L")]
    R = K.run_all(jobs)
    g = lambda mk, k, c, lev: R[f"{mk}|{k}|{c}|{lev}"]  # noqa: E731
    P("Result 117 supplement (audit correction 1): T = principle, L = principle_lea")
    P(f"source hash {K.src_hash()}")
    P()
    P("A. boundary layers at R2y (bl_n 639) and KKH at R2y (kkh_n 2401), Result 106 cap multipliers: L against a fresh T run, bit for bit")
    nA = 0
    for (k, c, lev) in A:
        t, l = g("T", k, c, lev), g("L", k, c, lev)
        sv, sp = same(t, l)
        ok = sv and sp and l["anchors"]["differ"] == 0
        nA += int(ok)
        P(f"A {k:4s} {str(c):5s} {lev}: values {'IDENTICAL' if sv else 'DIFFERENT'}; final profile "
          f"{'IDENTICAL' if sp else 'DIFFERENT'}; L anchor calls {l['anchors']['calls']}, differing {l['anchors']['differ']}")
    P(f"A: {nA} of {len(A)} bit-identical")
    P()
    P("B. the bar's APG levels (F8 apg_clip on): apg_dx 0.005 (x1), 0.0025 (x2), 0.00125 (x3); bl_n 639 at 0.005 (y)")
    nB = 0
    for (k, c, lev) in B:
        t, l = g("T", k, c, lev), g("L", k, c, lev)
        sv, sp = same(t, l)
        ok = sv and sp and l["anchors"]["differ"] == 0
        nB += int(ok)
        et, el = np.array(t["raw"]["err"]), np.array(l["raw"]["err"])
        P(f"B {c:5s} {lev:4s}: values {'IDENTICAL' if sv else 'DIFFERENT'}; final profile {'IDENTICAL' if sp else 'DIFFERENT'};"
          f" L anchor calls {l['anchors']['calls']}, differing {l['anchors']['differ']}; err T "
          f"{[round(100 * v, 4) for v in et]}%; max |L - T| {100 * float(np.max(np.abs(el - et))):.2e} points")
    P(f"B: {nB} of {len(B)} bit-identical")
    P()
    P("C. full scorecard, fresh (mode full), principle_lea against principle, cell by cell")
    res = SC.score_many({"T": "principle", "L": "principle_lea"}, mode="full", processes=4)
    VT, VL = res["T"]["values"], res["L"]["values"]
    nd = 0
    for row in SC.ROWS:
        if row.key not in VT:
            continue
        a, b = VT[row.key][0], VL[row.key][0]
        d = (a != b) and not (isinstance(a, float) and isinstance(b, float) and np.isnan(a) and np.isnan(b))
        if d:
            nd += 1
            P(f"C differs: {row.key:22s} T {a}  L {b}")
    P(f"C: {len(VT)} cells; {len(VT) - nd} identical, {nd} differ; passed T {res['T']['passed']}/{res['T']['scored']},"
      f" L {res['L']['passed']}/{res['L']['scored']}")
    P()
    P("C2. mode full_mlconv (mixing layers n 2401 / 4801, Richardson order 1), with SC.unconverged")
    rc = SC.score_many({"T": "principle", "L": "principle_lea"}, mode="full_mlconv", processes=4)
    for r_ in (0.0, 0.6, 0.9):
        key = f"S:mix{r_:g}"
        P(f"C2 {key}: T {rc['T']['values'].get(key)}  L {rc['L']['values'].get(key)}")
    P(f"C2 passed T {rc['T']['passed']}/{rc['T']['scored']}, L {rc['L']['passed']}/{rc['L']['scored']}")
    un = SC.unconverged(rc)
    P(f"C2 SC.unconverged: {len(un)} line(s)")
    for ln in un:
        P(f"   {ln}")
    V.joinpath("turbmom_r117_supplement.log").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
