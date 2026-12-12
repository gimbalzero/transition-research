"""R108 summary: the floor F and the gradeability class per geometry, cluster and region, from r1/r2/r3 JSON outputs
by the frozen rules (R108 sections 2-4):
  hills MAIN : F = max(upper 95% bootstrap bound of the median E_noise, E_cc of R3 for that region)
  hills CREST: F = upper bootstrap bound of the median E_noise, labelled "consistency only" (no second DNS)
  Coleman    : F = max over cases B and C of E_noise (one geometry, two Re; no bootstrap), "consistency only"
  class: gradeable F <= 0.15; gross errors only 0.15 < F < 0.30; not gradeable F >= 0.30.
  If R1 classified the identity as limited by the precision of U, every E_noise-based F is labelled so.
  Rival L (Coleman): committed Omega_z against V,x - U,y beyond max(2 x the R1 Omega truncation level, 0.02).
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
    H = r2["hills"]
    allF = []
    for cname, names in CM.hill_clusters(list(H)).items():
        for reg in ("shear", "recirc"):
            byg = {}
            for n in names:
                e = H[n].get(reg, {}).get("E", np.nan)
                if e is not None and np.isfinite(e):
                    byg.setdefault(CM.hill_group(n), []).append(e)
            med, lo, hi = CM.bootstrap_median(byg)
            F, note = hi, "consistency only"
            if cname == "MAIN" and reg in r3 and np.isfinite(r3[reg].get("E_cc", np.nan)):
                F = max(hi, r3[reg]["E_cc"]); note = f"E_cc {r3[reg]['E_cc']:.3f}; {r3[reg].get('verdict', '')}"
                if r3[reg]["E_cc"] >= 0.30:
                    print(f"NULL (MAIN {reg}): E_cc >= 0.30, two DNS of the same hill differ by more than the screen line")
            allF.append(F)
            print(f"hills {cname} {reg}: median E_noise {med:.3f} [95% upper {hi:.3f}]; {note}; F {F:.3f} -> {cls(F)}{tag}")
    for reg in ("upstream", "recirc", "shear", "recovery"):
        vals = [r2["coleman"][c][reg]["E"] for c in ("B", "C") if reg in r2["coleman"][c]]
        F = max(vals) if vals else np.nan
        allF.append(F)
        print(f"Coleman {reg}: E_noise B/C {', '.join(f'{v:.3f}' for v in vals)}; F {F:.3f} -> {cls(F)} (consistency only){tag}")
    lim = max(2 * r1["omega_trunc"], 0.02)
    for c in ("B", "C"):
        for reg, q in r2["coleman"][c].items():
            if isinstance(q, dict) and "omega_check" in q:
                oc = min(q["omega_check"], q["omega_check_flipped"])
                if oc > lim:
                    print(f"NULL (rival L) Coleman {c} {reg}: committed Omega differs from V,x - U,y by {oc:.3f} > {lim:.3f}; "
                          "Coleman graded 'consistency not established'")
    if all((not np.isfinite(F)) or F >= 0.30 for F in allF):
        print("NULL: F >= 0.30 everywhere: the committed DNS torque cannot grade a closure; stage 2 is not proposed")


if __name__ == "__main__":
    main()
