"""Result 105 verdict: the frozen readings of reports/turbmom_results/R105.md ("Frozen readings: one verdict for r61"),
applied in the frozen order (first match wins) to the logged quantities in the json files of the run scripts
(turbmom_r105_s1, _s2_g0, _s2_dx, _s2_g226, _s2_g1801, _s2_f, _s2_d). Also the separate reports (outer grid, R6 for
y_m), which are not part of the verdict. Log: stdout.
"""
import itertools

import turbmom_r105_common as C


def good(a):
    return a["converged"] and not a["flagged"]


def main():
    s1 = C.load_json("turbmom_r105_s1.json")
    runs, ref = s1["runs"], s1["reference"]
    print("Result 105 verdict (r61 wall jet), frozen readings in order, first match wins")
    for s in ("P", "Cb", "Ca"):
        print(f"  {s}: converged run {'yes' if runs[s]['converged'] else 'no'}, flagged {'yes' if runs[s]['flagged'] else 'no'}, "
              f"S {C.fmt(runs[s]['S_raw'])}, interpolated y_m/y_1/2 {runs[s]['ym_interp']:.5f}")
    print(f"  Cc (control, never a reference): converged run {'yes' if runs['Cc']['converged'] else 'no'}, flagged "
          f"{'yes' if runs['Cc']['flagged'] else 'no'}, S {C.fmt(runs['Cc']['S_raw'])}, interpolated y_m/y_1/2 {runs['Cc']['ym_interp']:.5f}")
    # 1. NO CONVERGED SCHEME
    if ref is None:
        print("VERDICT 1: NO CONVERGED SCHEME. The rows stay NOT CONVERGED.")
        for s in ("P", "Cb", "Ca"):
            print(f"  {s}: {'converged' if runs[s]['converged'] else 'not converged'}, {'flagged' if runs[s]['flagged'] else 'not flagged'}")
        return
    g0, dx, g226, g1801 = (C.load_json(f"turbmom_r105_s2_{t}.json") for t in ("g0", "dx", "g226", "g1801"))
    f, d = C.load_json("turbmom_r105_s2_f.json"), C.load_json("turbmom_r105_s2_d.json")
    Sst, yst = g0["Aref"]["S_raw"], g0["Aref"]["ym_interp"]
    print(f"reference scheme {ref}; S* {Sst:.5f}, ym* (interpolated) {yst:.5f}")
    ok3 = [s for s in ("P", "Cb", "Ca") if good(runs[s])]
    pairs = list(itertools.combinations(ok3, 2))
    dis = [(a, b) for a, b in pairs if not (C.agree(runs[a]["S_raw"], runs[b]["S_raw"])
                                            and C.agree(runs[a]["ym_interp"], runs[b]["ym_interp"]))]
    B1, D = g0["B1"], d["D"]
    print(f"  B1: converged run {'yes' if B1['converged'] else 'no'}, flagged {'yes' if B1['flagged'] else 'no'}, state {B1['state']}")
    print(f"  D: state {D['state']}")
    fine = [("G0, dx 0.0025", dx), ("G(1801), dx 0.005", g1801)]
    res4 = []
    for nm, j in fine:
        r4 = good(j["Aref"]) and C.agree(j["Aref"]["S_raw"], j["A40"]["S_raw"])
        res4.append(r4)
        print(f"  {nm}: reference converged run {'yes' if j['Aref']['converged'] else 'no'}, flagged {'yes' if j['Aref']['flagged'] else 'no'}, "
              f"S {C.fmt(j['Aref']['S_raw'])}; cap-40 baseline raw S {C.fmt(j['A40']['S_raw'])} (flagged {'yes' if j['A40']['flagged'] else 'no'}); "
              f"within 2%: {'yes' if C.agree(j['Aref']['S_raw'], j['A40']['S_raw']) else 'no'}")
    Fok = [good(f[k]) and abs(f[k]["S_raw"] - Sst) <= 0.005 * (f[k]["S_raw"] + Sst) / 2 for k in ("F1", "F2")]
    for k, o in zip(("F1", "F2"), Fok):
        print(f"  {k}: converged run {'yes' if f[k]['converged'] else 'no'}, flagged {'yes' if f[k]['flagged'] else 'no'}, "
              f"S {C.fmt(f[k]['S_raw'])}, |S - S*| <= 0.5%: {'yes' if o else 'no'}")
    dxok = good(dx["Aref"]) and C.agree(dx["Aref"]["S_raw"], Sst) and C.agree(dx["Aref"]["ym_interp"], yst)
    print(f"  reference (G0, 0.0025) converged, unflagged and within 2% of (G0, 0.005) in S and interpolated y_m: {'yes' if dxok else 'no'}")
    if len(ok3) >= 2 and dis:
        r3 = any("Cb" in p for p in dis)
        print(f"VERDICT 2: SEVERAL FIXED POINTS (R2{'; with Cb also R3' if r3 else ''}). Disagreeing pairs: "
              + ", ".join(f"{a}-{b}" for a, b in dis))
    elif good(B1) and B1["state"] == "sharp":
        print(f"VERDICT 3: NON-UNIQUE ({'R5, the branch is carried by the lagged edge length' if D['state'] == 'soft' else 'R2'}); "
              f"D state {D['state']}")
    elif any(res4):
        print("VERDICT 4: RESOLUTION (R4) on " + ", ".join(nm for (nm, _), r in zip(fine, res4) if r))
    else:
        cond = {"at least two of P, Cb, Ca converged, unflagged and agreeing within 2%": len(ok3) >= 2 and not dis,
                "B1 converged, unflagged and soft": good(B1) and B1["state"] == "soft",
                "both F repeats converged, unflagged, |S - S*| <= 0.5%": all(Fok),
                "reference (G0, 0.0025) converged, unflagged, within 2% of (G0, 0.005)": dxok}
        if all(cond.values()):
            print("VERDICT 5: CLAIM UPHELD (R1), on G0 only")
        else:
            print("VERDICT 6: UNDECIDED. The rows stay NOT CONVERGED. Conditions of verdict 5 that failed:")
            for k, v in cond.items():
                if not v:
                    print(f"  failed: {k}")
    print("Separate reports (not part of the verdict):")
    a, b = g226["Aref"], g1801["Aref"]
    og = a["converged"] and b["converged"] and C.agree(a["S_raw"], b["S_raw"]) and C.agree(a["ym_interp"], b["ym_interp"])
    print(f"  outer grid, reference scheme G(226) vs G(1801): S {C.fmt(a['S_raw'])} vs {C.fmt(b['S_raw'])}, interpolated y_m "
          f"{a['ym_interp']:.5f} vs {b['ym_interp']:.5f}; converged runs {'yes' if a['converged'] else 'no'}/{'yes' if b['converged'] else 'no'}: "
          + ("outer-grid converged" if og else "the wall-jet values are not outer-grid converged"))
    y40 = g0["A40"]["ym_interp"]
    r6 = abs(y40 - yst) <= 0.01 * (y40 + yst) / 2
    print(f"  R6 for y_m (G0, 0.005): interpolated y_m/y_1/2 cap 40 {y40:.5f}, reference {yst:.5f}; within 1%: {'yes' if r6 else 'no'}"
          f" (node values {g0['A40']['ym_node']:.5f}, {g0['Aref']['ym_node']:.5f})")


if __name__ == "__main__":
    main()
