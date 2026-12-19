"""Result 117, after the decisive pass: P86a (identity), P86c' (wall-jet sign), P86d (rival rules on code outputs).

T = principle, L = principle_lea (D86 item 9'), U = rival U (c' = 2c - 1 everywhere, today's anchor; = rival M's spec).
P86a compares L with a fresh T run of the same job, in this script, bit for bit (R117 §10 item 1): every scored value
and, for marched jobs, the final velocity profile; the anchor recorder counts edge calls where item 9' differs from
today's anchor (A86.3). Two levels per job (R117 §4). No held-out data.
    python validation/turbmom_r117_identity.py   -> .log, .json   (long: run with tools/run_resumable.sh)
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


IDENT = ([("sim", c, lev) for c in ("plane_jet", "round_jet", "plane_wake") for lev in ("B", "R2y")]
         + [("wakemarch", None, lev) for lev in ("B", "R2x", "R2y")]
         + [("zpg", None, lev) for lev in ("B", "R2x")]
         + [("apg", c, lev) for c in SC.APG for lev in ("B", "R2x")]
         + [("parallel", c, lev) for c in SC.PAR for lev in ("B", "R2y")]
         + [("kkh", c, "B") for c in SC.KKH])
WJ = [("walljet", None, "wjB"), ("walljet", None, "wjR")]
U_ROWS = [("sim", c, "B") for c in ("plane_jet", "round_jet", "plane_wake")] + [("walljet", None, "wjB")]
U_FROZEN = {"plane_jet": (0.274, 0.357), "round_jet": (0.163, 0.194), "plane_wake": (0.105, 0.137)}


def main():
    jobs = [(mk, k, c, lev) for (k, c, lev) in IDENT + WJ for mk in ("T", "L")] + [("M", k, c, lev) for (k, c, lev) in U_ROWS]
    R = K.run_all(jobs)
    g = lambda mk, k, c, lev: R[f"{mk}|{k}|{c}|{lev}"]  # noqa: E731
    P("Result 117, P86a / P86c' / P86d: T = principle, L = principle_lea, U = rival U (c' 1.236, today's anchor)")
    P(f"source hash {K.src_hash()}; levels B = FULL; R2y / R2x = Result 106 refined grids with its cap multipliers")
    P()
    P("P86a: identity rows, L against a fresh T run of the same job (bit for bit)")
    nbad = 0; summ = {}
    for (k, c, lev) in IDENT:
        t, l = g("T", k, c, lev), g("L", k, c, lev)
        strip = lambda d: {kk: vv for kk, vv in d.items() if not str(kk).startswith("_")} if isinstance(d, dict) else d  # noqa: E731
        same_vals = json.dumps(strip(t["raw"]), sort_keys=True) == json.dumps(strip(l["raw"]), sort_keys=True)
        same_prof = ("final_u" not in t) or (t["final_u"] == l["final_u"])
        diff = l["anchors"]["differ"]; calls = l["anchors"]["calls"]
        ok = same_vals and same_prof and diff == 0
        nbad += int(not ok)
        # the scorer's "_sec" field is a wall-clock time, not a scored value: it is left out of the comparison
        vals = t["raw"] if isinstance(t["raw"], dict) else {}
        show = ", ".join(f"{kk} {vv:.6g}" for kk, vv in list(vals.items())[:3] if isinstance(vv, (int, float)))
        P(f"P86a {k:9s} {str(c):16s} {lev:3s}: values {'IDENTICAL' if same_vals else 'DIFFERENT'}; final profile "
          f"{'IDENTICAL' if same_prof else 'DIFFERENT'}; anchor calls {calls}, differing {diff}; at-cap T {t['atcap']} "
          f"L {l['atcap']} | {show}")
        summ[f"{k}|{c}|{lev}"] = dict(ok=ok, calls=calls, differ=diff)
        if not ok:
            rel = []
            for kk, vv in strip(t["raw"]).items():
                a_, b_ = np.ravel(np.asarray(vv, float)), np.ravel(np.asarray(strip(l["raw"])[kk], float))
                if a_.size and a_.size == b_.size:
                    rel.append((kk, float(np.max(np.abs(b_ - a_)))))
            P(f"     differences (max |L - T| per scored field): {rel}")
            for d_ in l["anchors"].get("detail", [])[:6]:
                P(f"     anchor departs: a/y1% {d_['a_over_y1']:.4f}, edge change {d_['edge_change'] * 100:+.3f}%,"
                  f" u at a {d_['u_at_a']:.5f} vs U_e {d_['U_s']:.5f}")
    P(f"P86a: {len(IDENT) - nbad} of {len(IDENT)} identity jobs bit-identical: {'PASS' if nbad == 0 else 'FAIL'}")
    P()
    P("P86c': wall jet, same grid and settings for T and L")
    wj = {}
    for lev in ("wjB", "wjR"):
        t, l = g("T", "walljet", None, lev)["raw"], g("L", "walljet", None, lev)["raw"]
        wj[lev] = l["S"] / t["S"]
        P(f"P86c' {lev}: S_T {t['S']:.6f}  S_L {l['S']:.6f}  ratio {wj[lev]:.5f} ({'< 1' if wj[lev] < 1 else '>= 1'});"
          f" ym/y1/2 T {t['ym']:.4f}  L {l['ym']:.4f}; anchors at an interior extremum "
          f"{g('L', 'walljet', None, lev)['anchors']['interior']} of {g('L', 'walljet', None, lev)['anchors']['calls']}")
    below = [wj[k] < 1 for k in wj]
    v = "PASS (sign)" if all(below) else ("FAIL" if not any(below) else "NO VERDICT")
    P(f"P86c': {v}; magnitude (bound, not a test) {min(wj.values()):.4f}-{max(wj.values()):.4f} against 0.982-0.996;"
      f" two-grid change of S_L {abs(g('L', 'walljet', None, 'wjR')['raw']['S'] / g('L', 'walljet', None, 'wjB')['raw']['S'] - 1) * 100:.2f}%,"
      f" of S_T {abs(g('T', 'walljet', None, 'wjR')['raw']['S'] / g('T', 'walljet', None, 'wjB')['raw']['S'] - 1) * 100:.2f}%")
    P()
    P("P86d: rival rules on code outputs (L column frozen; U column a reading against its frozen ranges)")
    for c in ("plane_jet", "round_jet", "plane_wake"):
        sl = g("L", "sim", c, "B")["raw"]["S"]; st = g("T", "sim", c, "B")["raw"]["S"]; su = g("M", "sim", c, "B")["raw"]["S"]
        lo, hi = U_FROZEN[c]
        P(f"P86d S:{c}: L {sl:.5f} (T {st:.5f}, {'bit-identical' if sl == st else 'DIFFERENT'}); U {su:.4f}: "
          f"{'inside' if lo <= su <= hi else 'OUTSIDE'} its frozen {lo}-{hi}")
    su = g("M", "walljet", None, "wjB")["raw"]["S"] / g("T", "walljet", None, "wjB")["raw"]["S"]
    P(f"P86d wall jet: U/T S ratio {su:.4f}: {'inside' if 1.060 <= su <= 1.185 else 'OUTSIDE'} its frozen 1.060-1.185;"
      f" M = T on the wall jet by construction (not run)")
    P()
    P(f"VERDICT P86a: {'PASS' if nbad == 0 else 'FAIL'}; P86c': {v}")
    V.joinpath("turbmom_r117_identity.log").write_text("\n".join(out) + "\n")
    V.joinpath("turbmom_r117_identity.json").write_text(json.dumps(dict(p86a=summ, p86c=wj), indent=1))


if __name__ == "__main__":
    main()
