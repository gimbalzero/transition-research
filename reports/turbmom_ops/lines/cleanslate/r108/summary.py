"""R108 summary: the floor F and the gradeability class per geometry, cluster and region, from r1/r2/r3 JSON outputs
by the frozen rules (R108 sections 2-4):
  hills MAIN : F = max(upper 95% bootstrap bound of the median E_noise, E_cc of R3 for that region), always (C1);
               if R3 stopped, F = the upper bound, labelled "consistency only" (C5)
  hills CREST: F = upper bootstrap bound of the median E_noise, labelled "consistency only" (no second DNS); its
               interval comes from 3 alpha x L_x groups (10 distinct resamples) and is not calibrated (C7)
  Coleman    : F = max over cases B and C of E_noise (one geometry, two Re; no bootstrap), "consistency only" (C2)
  minimum for an F (C6): hills >= 5 cases with a finite E_noise and pooled coverage >= 0.80 (accepted cells / cells)
               per cluster and region; Coleman: both cases finite and pooled coverage >= 0.80; else "not evaluated"
  class: gradeable F <= 0.15; gross errors only 0.15 < F < 0.30; not gradeable F >= 0.30.
  If R1 classified the identity as limited by the precision of U, every E_noise-based F is labelled so.
  Omega check (Coleman, C4): committed Omega_z (= V,x - U,y by the source definition) against V,x - U,y beyond
  max(2 x the R1 Omega truncation level, 0.02) flags a differentiation/processing inconsistency; it cannot confirm
  or exclude the x-averaging commutator (rival L).
  Nulls of section 6 are printed when they apply. Screen-grade."""
import json
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import common as CM  # noqa: E402


def cls(F):
    if not np.isfinite(F):
        return "not evaluated"
    return "gradeable" if F <= 0.15 else ("gross errors only" if F < 0.30 else "not gradeable")


def main():
    sys.path.insert(0, os.path.join(HERE, os.pardir, "sketches"))
    import cs_data as cd
    print(cd.header())
    print("# R108 summary: floor F and gradeability")
    r1 = json.load(open(os.path.join(HERE, "r1_manufactured.json")))
    if r1["stop"]:
        print("NULL: R1 failed E1; no data statement")
        return
    tag = " [E_noise limited by the precision of U (R1)]" if r1["u_limited"] else ""
    r2 = json.load(open(os.path.join(HERE, "r2_consistency.json")))
    r3 = json.load(open(os.path.join(HERE, "r3_code_to_code.json")))
    r3_stopped = bool(r3.get("stopped", False))
    H = r2["hills"]
    allF = []
    for cname, names in CM.hill_clusters(list(H)).items():
        for reg in ("shear", "recirc"):
            byg, ncell, nok = {}, 0, 0
            for n in names:
                q = H[n].get(reg, {})
                e = q.get("E", np.nan)
                if q:
                    ncell += q["n"]; nok += q["coverage"] * q["n"]
                if e is not None and np.isfinite(e):
                    byg.setdefault(CM.hill_group(n), []).append(e)
            ncase = sum(len(v) for v in byg.values())
            cov = nok / ncell if ncell else 0.0
            basis = f"cases {ncase}, groups {len(byg)}, pooled coverage {cov:.2f}"
            if ncase < 5 or cov < 0.80:
                allF.append(np.nan)
                print(f"hills {cname} {reg}: {basis} -> not evaluated (C6 minimum)")
                continue
            med, lo, hi = CM.bootstrap_median(byg)
            F, note = hi, "consistency only"
            if cname == "CREST":
                note += f"; interval from {len(byg)} groups, not calibrated"
            if cname == "MAIN" and not r3_stopped and reg in r3 and np.isfinite(r3[reg].get("E_cc", np.nan)):
                F = max(hi, r3[reg]["E_cc"]); note = f"E_cc {r3[reg]['E_cc']:.3f}; {r3[reg].get('verdict', '')}"
                if r3[reg]["E_cc"] >= 0.30:
                    print(f"NULL (MAIN {reg}): E_cc >= 0.30, two DNS of the same hill differ by more than the screen line")
            elif cname == "MAIN" and r3_stopped:
                note = "R3 stopped: consistency only"
            allF.append(F)
            print(f"hills {cname} {reg}: {basis}; median E_noise {med:.3f} [95% upper {hi:.3f}]; {note}; F {F:.3f} -> {cls(F)}{tag}")
    for reg in ("upstream", "recirc", "shear", "recovery"):
        qs = [r2["coleman"][c][reg] for c in ("B", "C") if reg in r2["coleman"][c]]
        vals = [q["E"] for q in qs]
        ncell = sum(q["n"] for q in qs); nok = sum(q["coverage"] * q["n"] for q in qs)
        cov = nok / ncell if ncell else 0.0
        if len(vals) < 2 or not all(np.isfinite(v) for v in vals) or cov < 0.80:
            allF.append(np.nan)
            print(f"Coleman {reg}: cases {len(vals)}, pooled coverage {cov:.2f} -> not evaluated (C6 minimum)")
            continue
        F = max(vals)
        allF.append(F)
        print(f"Coleman {reg}: E_noise B/C {', '.join(f'{v:.3f}' for v in vals)}; pooled coverage {cov:.2f}; F {F:.3f} -> "
              f"{cls(F)} (consistency only){tag}")
    lim = max(2 * r1["omega_trunc"], 0.02)
    for c in ("B", "C"):
        for reg, q in r2["coleman"][c].items():
            if isinstance(q, dict) and "omega_check" in q:
                oc = q["omega_check"]
                if oc > lim:
                    print(f"FLAG Coleman {c} {reg}: committed Omega_z differs from V,x - U,y by {oc:.3f} > {lim:.3f} "
                          "(differentiation/processing inconsistency; says nothing about the averaging commutator)")
    if all((not np.isfinite(F)) or F >= 0.30 for F in allF):
        print("NULL: F >= 0.30 everywhere: the committed DNS torque cannot grade a closure; stage 2 is not proposed")


if __name__ == "__main__":
    main()
