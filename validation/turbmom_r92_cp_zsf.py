"""Result 92 (after the decisive number): region length L_o (cap "region", R) against Result 89 cap B (W) on zero-skin-friction plane Couette-Poiseuille flows (stress zero at one wall).
Coleman, Pirozzoli, Quadrio & Spalart 2017 Table 1 (data/couette_poiseuille) and Cheng, Pullin, Samtaney & Luo 2023
Table 1 (data/couette_poiseuille_cheng2023, DNS and WRLES rows). Wall units: stressed wall s = 0 (tau 1), zero stress
at s = 2, nu = 1/Re_tau; Re_tau found so that the given Re is matched. One wall owns the whole gap; B cap = h; R: one
layer (zero at a wall), L_o = 1/sqrt(2). Grids 800/1600. Rule: reports/turbmom_results/R92.md; targets and criteria: R89.md (unchanged).
    python validation/turbmom_r92_cp_zsf.py -> .log"""
import sys
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import turbmom_r89_common as R
CAPS = (("R", "region"), ("B", "W"))

NEXP = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
log = R.Log(__file__)
log(f"Zero-skin-friction family, blend exponent {NEXP:g}")
log("Coleman 2017: V = Uw/u_tau = 1/sqrt(2P) at the P of exactly zero APG stress (interpolated as in turbmom_couette_poiseuille.py)")
COL = {3000: 0.0044, 6000: float(np.mean([0.0037836, 0.0038240 + (0.0039440 - 0.0038240) * 3.4e-3 / (3.4e-3 + 1.5e-3)])),
       12000: 0.0034514 + (0.0034514 - 0.0032894) * 1.6e-3 / (6.5e-3 - 1.6e-3)}
npass = {"R": 0, "B": 0}; ntot = 0
for Re, P in COL.items():
    Vd = 1 / np.sqrt(2 * P); Rtd = Re * np.sqrt(2 * P); ec = R.E_ch(Rtd, NEXP)
    for lab, cap in CAPS:
        res = []
        for n in R.GRIDS:
            Rt = R.zsf_root(lambda x: x * R.zsf(x, cap, n, NEXP)[0] - Re, Re / 30, Re / 6)
            Uw, Ub, o = R.zsf(Rt, cap, n, NEXP)
            res.append((Uw, Rt, o))
        (V8, Rt8, o8), (V, Rt, o) = res
        cv = R.conv(V, V8) and R.solved(o) and R.solved(o8)
        eV = 100 * (V / Vd - 1); ok = abs(eV - ec) <= 2 and cv
        npass[lab] += ok
        log(f"Re {Re:5d} {lab} | P DNS {P:.6f} model {0.5/V**2:.6f} | V DNS {Vd:.3f} model {V8:.3f}/{V:.3f} err {eV:+.2f}% "
            f"(E_ch {ec:+.2f}, diff {eV-ec:+.2f}) | Re_tau DNS {Rtd:.1f} model {Rt:.1f} | cap {R.fcap(o['caps'][0])} | conv {cv} | {'PASS' if ok else 'FAIL'}")
    ntot += 1
log("reference (principle, turbmom_couette_poiseuille.log mode b): P err -0.9/-1.5/-5.4%, i.e. V about +0.5/+0.8/+2.8%")

log("\nCheng 2023 (DNS: 4000, 6000; WRLES: 1e4, 2e4): V1 = Re/Re_tau,t; V2 = tan(theta_c) = Ub/Uc")
CH = [(4000, 304, 36.0), (6000, 433, 36.7), (1e4, 685, 37.0), (2e4, 1256, 37.7)]
for Re, Rtd, thd in CH:
    V1d, V2d = Re / Rtd, np.tan(np.radians(thd)); ec = R.E_ch(Rtd, NEXP)
    for lab, cap in CAPS:
        res = []
        for n in R.GRIDS:
            Rt = R.zsf_root(lambda x: x * np.hypot(*R.zsf(x, cap, n, NEXP)[:2]) - Re, Re / 30, Re / 6)
            Uc, Ub, o = R.zsf(Rt, cap, n, NEXP)
            res.append((Re / Rt, Ub / Uc, o))
        (a8, b8, o8), (V1, V2, o) = res
        cv = R.conv(V1, a8) and R.conv(V2, b8) and R.solved(o) and R.solved(o8)
        e1, e2 = 100 * (V1 / V1d - 1), 100 * (V2 / V2d - 1)
        ok = abs(e1 - ec) <= 2 and abs(e2) <= 2 and cv
        npass[lab] += ok
        log(f"Re {Re:7.0f} {lab} | Re_tau,t DNS {Rtd} model {Re/V1:.1f} | V1 DNS {V1d:.3f} model {a8:.3f}/{V1:.3f} err {e1:+.2f}% "
            f"(E_ch {ec:+.2f}, diff {e1-ec:+.2f}) | theta_c DNS {thd} model {np.degrees(np.arctan(V2)):.2f} | V2 err {e2:+.2f}% | "
            f"conv {cv} | {'PASS' if ok else 'FAIL'}")
    ntot += 1
log("reference (principle, turbmom_cp_cheng.log): Re_tau,t -1.5/-1.0/-1.4/+0.1%, theta_c +0.10/-0.13/+0.06/-0.08 deg")
log(f"cases passing all targets: R {npass['R']}/{ntot}, B {npass['B']}/{ntot}  (R: one layer, zero stress at a wall, L_o = 1/sqrt(2); B: W = h)")
log.save() if NEXP == 2.0 else None
