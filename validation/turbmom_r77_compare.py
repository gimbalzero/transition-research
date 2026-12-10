"""Result 77, step 3: compare the committed predictions (turbmom_r77_predict.json) with the Superpipe and HRTF data.

Criteria (reports/turbmom_results/R77.md, fixed before this script was run):
 1 pipe lambda within 2% at every survey with Re_tau > 12055, at the measured Re_tau (DECISIVE); at Re_D reported
 2 pipe log region max |dU+| <= 1 over 3 Re_tau^0.5 <= y+ <= 0.15 Re_tau (0.3 mm files)
 3 BL C_f within 3% at every HRTF NSTAP station at the measured Re_theta (Pitot = in-facility spread)
 4 BL log region max |dU+| <= 1 (NSTAP profiles), same band
 5 a row counts only if its two resolutions agree within 2% (U+ rows: within 0.1)
Writes turbmom_r77_compare.json and prints the log.
"""
import csv
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
V = ROOT / "validation"
P = json.loads((V / "turbmom_r77_predict.json").read_text())
YP = np.array(P["YP_OUT"])
MODELS = ("principle", "sa", "komega")
RT_DNS = 12055


def band(Re_tau):
    return 3 * Re_tau**0.5, 0.15 * Re_tau


def model_U(rec, yp):
    U = np.array([np.nan if v is None else v for v in rec["U_plus"]])
    ok = np.isfinite(U)
    return np.interp(np.log(yp), np.log(YP[ok]), U[ok], left=np.nan, right=np.nan)


def main():
    out = {}
    fr = list(csv.DictReader(open(ROOT / "data/superpipe_mckeon2004/friction.csv")))
    meas = {}
    for r in fr:
        meas.setdefault(int(r["survey"]), dict(lam=float(r["lambda"]), Re_D=float(r["Re_D"]), Re_tau=float(r["Re_tau"])))
    prof = defaultdict(list)
    for r in csv.DictReader(open(ROOT / "data/superpipe_mckeon2004/profiles.csv")):
        prof[r["file"]].append((float(r["y_plus"]), float(r["U_plus"])))
    pfile = {}
    for r in fr:
        s = int(r["survey"])
        if r["file"].endswith("af") or not r["file"][-2].isalpha():
            pfile[s] = r["file"]
    pr = {(q["model"], q["survey"], q["res"]): q for q in P["pipe"]}

    print("Result 77 comparison. PIPE: Superpipe (McKeon et al. 2004). err = model/measured - 1 (%).")
    print(" r1/r2 = two resolutions; conv = agree within 2% (lambda) / 0.1 (U+). dU+ = max |U+model - U+meas| over"
          " 3 Re_tau^0.5 <= y+ <= 0.15 Re_tau (signed value at the max).")
    print(" model      surv  Re_tau     lam_meas  | err@Re_tau r1    r2   conv | err@Re_D r2 | dU+ r1  r2   (npts) | flags")
    res_pipe = []
    for m in MODELS:
        for s in sorted(meas):
            d = meas[s]
            a1, a2 = pr[(m, s, "r1")], pr[(m, s, "r2")]
            e1, e2 = a1["lam_at_Re_tau"] / d["lam"] - 1, a2["lam_at_Re_tau"] / d["lam"] - 1
            eD = a2["lam_at_Re_D"] / d["lam"] - 1
            conv = abs(a1["lam_at_Re_tau"] / a2["lam_at_Re_tau"] - 1) <= 0.02
            yp, Um = np.array(prof[pfile[s]]).T
            lo, hi = band(d["Re_tau"]); k = (yp >= lo) & (yp <= hi)
            du = []
            for a in (a1, a2):
                dd = model_U(a, yp[k]) - Um[k]
                j = int(np.nanargmax(np.abs(dd)))
                du.append(float(dd[j]))
            convU = abs(du[0] - du[1]) <= 0.1
            flags = ("DNS-range " if d["Re_tau"] <= RT_DNS else "") + ("rough? " if s >= 22 else "")
            print(f" {m:10s} {s:3d}  {d['Re_tau']:9.4g}  {d['lam']:.6f} | {100*e1:+6.2f} {100*e2:+6.2f}  {'Y' if conv else 'N'}  |"
                  f" {100*eD:+6.2f}     | {du[0]:+5.2f} {du[1]:+5.2f} ({int(k.sum())}) {'Y' if convU else 'N'} | {flags}")
            res_pipe.append(dict(model=m, survey=s, Re_tau=d["Re_tau"], err_Re_tau=[e1, e2], err_Re_D=eD, conv=conv,
                                 dU=du, convU=convU, npts=int(k.sum())))
    out["pipe"] = res_pipe

    # ------------------------------------------------------------------ BL
    props = list(csv.DictReader(open(ROOT / "data/bl_hrtf_vallikivi2015/properties.csv")))
    bprof = defaultdict(list)
    for r in csv.DictReader(open(ROOT / "data/bl_hrtf_vallikivi2015/profiles.csv")):
        bprof[(r["probe"], r["case"])].append((float(r["y_plus"]), float(r["U_plus"])))
    br = {(q["model"], q["res"]): q for q in P["bl"]}
    print()
    print("BOUNDARY LAYER: HRTF (Vallikivi et al. 2015). C_f err at the measured Re_theta (%), r1 r2; dU+ as above (r2).")
    nst = {r["Re"]: r for r in props if r["probe"] == "NSTAP"}
    pit = {r["Re"]: r for r in props if r["probe"] == "Pitot"}
    lnRt_p = np.log([float(pit[c]["Re_Theta"]) for c in pit]); cf_p = [float(pit[c]["Cf"]) for c in pit]
    print(" in-facility spread: Pitot C_f interpolated to the NSTAP Re_theta / NSTAP C_f - 1:")
    for c, r in nst.items():
        rt = float(r["Re_Theta"])
        if lnRt_p.min() <= np.log(rt) <= lnRt_p.max():
            print(f"   case {c:>6s} Re_theta {rt:9.4g}: {100*(np.interp(np.log(rt), lnRt_p, cf_p)/float(r['Cf'])-1):+5.2f}%")
    res_bl = []
    print(" model      probe case  Re_theta   Cf_meas   | err r1   r2   conv | dU+ r1  r2  (npts) conv")
    for m in ("principle", "komega", "sa"):
        a1, a2 = br[(m, "r1")], br[(m, "r2")]
        for probe, D in (("NSTAP", nst), ("Pitot", pit)):
            for c, r in D.items():
                rt, cfm, Rtau = float(r["Re_Theta"]), float(r["Cf"]), float(r["Re_tau"])
                e = [float(np.interp(rt, a["Re_theta"], a["cf"])) / cfm - 1 for a in (a1, a2)]
                conv = abs((1 + e[0]) / (1 + e[1]) - 1) <= 0.02
                du = [np.nan, np.nan]; n = 0
                key = f"{rt:.6g}"
                yp, Um = np.array(bprof[(probe, "Re" + c[:-3] + "k")]).T
                lo, hi = band(Rtau); k = (yp >= lo) & (yp <= hi); n = int(k.sum())
                for i, a in enumerate((a1, a2)):
                    if key in a["profiles"] and n:
                        dd = model_U(a["profiles"][key], yp[k]) - Um[k]
                        j = int(np.nanargmax(np.abs(dd))); du[i] = float(dd[j])
                convU = bool(abs(du[0] - du[1]) <= 0.1)
                print(f" {m:10s} {probe:5s} {c:>6s} {rt:9.4g}  {cfm:.6f} | {100*e[0]:+6.2f} {100*e[1]:+6.2f}  {'Y' if conv else 'N'}  |"
                      f" {du[0]:+5.2f} {du[1]:+5.2f} ({n}) {'Y' if convU else 'N'}")
                res_bl.append(dict(model=m, probe=probe, case=c, Re_theta=rt, err=e, conv=conv, dU=du, convU=convU, npts=n))
    out["bl"] = res_bl

    # ------------------------------------------------------------------ verdicts
    print()
    print("VERDICTS (r2 values; a row counts only if converged)")
    for m in MODELS:
        hi = [q for q in res_pipe if q["model"] == m and q["Re_tau"] > RT_DNS]
        c1 = [q for q in hi if q["conv"] and abs(q["err_Re_tau"][1]) <= 0.02]
        allp = [q for q in res_pipe if q["model"] == m]
        c2 = [q for q in allp if q["convU"] and abs(q["dU"][1]) <= 1.0]
        e = [100 * q["err_Re_tau"][1] for q in hi]; eD = [100 * q["err_Re_D"] for q in hi]
        first = next((q["Re_tau"] for q in hi if abs(q["err_Re_tau"][1]) > 0.02), None)
        print(f" {m:10s} 1 pipe lambda (Re_tau > 12055): {len(c1)}/{len(hi)} within 2%  (err {min(e):+.2f}% to {max(e):+.2f}%;"
              f" at Re_D {min(eD):+.2f}% to {max(eD):+.2f}%; first fail at Re_tau {first})  -> {'PASS' if len(c1) == len(hi) else 'FAIL'}")
        print(f" {m:10s} 2 pipe log-region U+: {len(c2)}/{len(allp)} within 1  (dU+ {min(q['dU'][1] for q in allp):+.2f}"
              f" to {max(q['dU'][1] for q in allp):+.2f})  -> {'PASS' if len(c2) == len(allp) else 'FAIL'}")
        bn = [q for q in res_bl if q["model"] == m and q["probe"] == "NSTAP"]
        c3 = [q for q in bn if q["conv"] and abs(q["err"][1]) <= 0.03]
        c4 = [q for q in bn if q["convU"] and np.isfinite(q["dU"][1]) and abs(q["dU"][1]) <= 1.0]
        eb = [100 * q["err"][1] for q in bn]
        print(f" {m:10s} 3 BL C_f (NSTAP): {len(c3)}/{len(bn)} within 3% (err {min(eb):+.2f}% to {max(eb):+.2f}%)"
              f"  -> {'PASS' if len(c3) == len(bn) else 'FAIL'}")
        print(f" {m:10s} 4 BL log-region U+ (NSTAP): {len(c4)}/{len(bn)} within 1  -> {'PASS' if len(c4) == len(bn) else 'FAIL'}")
    # ------------------------------------------------------------------ data-only diagnosis (added after the decisive
    # answer; reads committed data only, no model solve): Superpipe vs the pipe DNS the principle is scored against
    import sys
    sys.path.insert(0, str(ROOT / "src"))
    from turbmom.data import load_all
    dns = sorted((p.Re_tau, 8 / p.bulk() ** 2, 2 * p.bulk() * p.Re_tau) for p in load_all() if p.geometry == "pipe")
    rt_d, lam_d, reb_d = (np.array(c) for c in zip(*dns))
    print()
    print("DATA-ONLY DIAGNOSIS (after the decisive answer; no model solve). Pipe DNS (Pirozzoli et al., data/pipe_dns)")
    print(" vs Superpipe in the overlap, DNS lambda interpolated in ln Re_tau / ln Re_b (lambda in ln-ln):")
    diag = []
    for s in sorted(meas):
        d = meas[s]
        if not (rt_d.min() <= d["Re_tau"] <= rt_d.max()):
            continue
        lt = np.exp(np.interp(np.log(d["Re_tau"]), np.log(rt_d), np.log(lam_d)))
        lb = np.exp(np.interp(np.log(d["Re_D"]), np.log(reb_d), np.log(lam_d)))
        print(f"  survey {s:3d} Re_tau {d['Re_tau']:8.4g} Re_D {d['Re_D']:9.4g}: Superpipe/DNS - 1 = {100*(d['lam']/lt-1):+5.2f}% (matched Re_tau)"
              f" {100*(d['lam']/lb-1):+5.2f}% (matched Re_D)")
        diag.append(dict(survey=s, at_Re_tau=d["lam"] / lt - 1, at_Re_D=d["lam"] / lb - 1))
    out["superpipe_vs_dns"] = diag
    off = {m: np.mean([q["err_Re_tau"][1] for q in res_pipe if q["model"] == m and q["Re_tau"] <= RT_DNS]) for m in MODELS}
    print(" Extrapolation drift: err(Re_tau) minus the model's mean err over the overlap surveys 4-11 (removes the")
    print(" facility offset):")
    for m in MODELS:
        dr = [(q["survey"], 100 * (q["err_Re_tau"][1] - off[m])) for q in res_pipe if q["model"] == m and q["Re_tau"] > RT_DNS]
        print(f"  {m:10s} overlap mean err {100*off[m]:+5.2f}%; drift " + " ".join(f"{s}:{v:+.2f}" for s, v in dr))
    out["overlap_offset"] = off
    (V / "turbmom_r77_compare.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
