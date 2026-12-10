"""Result 93, held-out set 2 (part): zero-skin-friction plane Couette-Poiseuille flows (Coleman et al. 2017,
data/couette_poiseuille; Cheng et al. 2023, data/couette_poiseuille_cheng2023), D7 against D23 (eps_cap = 1), cap W
(= h: one wall owns the gap), R89 criteria as in turbmom_r92_cp_zsf.py. E_ch own (primary) / D7 table (reading B).
Grids 800/1600. Rule: reports/turbmom_results/R93.md.   python validation/turbmom_r93_cp_zsf.py -> .log (+ .json)"""
import numpy as np
import turbmom_r93_common as R
import turbmom_r89_common as R89
from turbmom import cpflow as CP


def zsf(re_tau, ec, n):
    o = CP.solve(re_tau, mode="tau", T1=1.0, G=0.5, U0=0.0, cap="W", n=n, ret=re_tau, eps_cap=ec)
    dU = o["U"][-1, 0]
    return dU / 2, o["Ub"][0] - dU / 2, o


log = R.Log(__file__); rows = R.Rows(__file__)
log("Coleman 2017: V = Uw/u_tau = 1/sqrt(2P) at the P of exactly zero APG stress (as turbmom_r92_cp_zsf.py)")
COL = {3000: 0.0044, 6000: float(np.mean([0.0037836, 0.0038240 + (0.0039440 - 0.0038240) * 3.4e-3 / (3.4e-3 + 1.5e-3)])),
       12000: 0.0034514 + (0.0034514 - 0.0032894) * 1.6e-3 / (6.5e-3 - 1.6e-3)}
npass = {"D7": [0, 0], "D23": [0, 0]}
for Re, P in COL.items():
    Vd = 1 / np.sqrt(2 * P); Rtd = Re * np.sqrt(2 * P)
    for var, ec in R.VARIANTS:
        res = []
        for n in R.GRIDS:
            Rt = R89.zsf_root(lambda x: x * zsf(x, ec, n)[0] - Re, Re / 30, Re / 6)
            Uw, Ub, o = zsf(Rt, ec, n)
            res.append((Uw, Rt, o))
        (V8, Rt8, o8), (V, Rt, o) = res
        cv = R.conv(V, V8) and R.solved(o) and R.solved(o8)
        eV = 100 * (V / Vd - 1); e1, e2 = R.E_ch(Rtd, var), R.E_ch(Rtd, var, "D7")
        ok, okB = abs(eV - e1) <= 2 and cv, abs(eV - e2) <= 2 and cv
        npass[var][0] += ok; npass[var][1] += okB
        rows.add("coleman", str(Re), var, ok, okB, [eV - e1], [eV - e2], [eV])
        log(f"Re {Re:5d} {var:3s} | V DNS {Vd:.3f} model {V8:.3f}/{V:.3f} err {eV:+.2f}% (E_ch {e1:+.2f}, diff {eV-e1:+.2f}; "
            f"B {e2:+.2f}, diff {eV-e2:+.2f}) | Re_tau DNS {Rtd:.1f} model {Rt:.1f} | conv {cv} | {'PASS' if ok else 'FAIL'} (B {'PASS' if okB else 'FAIL'})")

log("\nCheng 2023 (DNS: 4000, 6000; WRLES: 1e4, 2e4): V1 = Re/Re_tau,t; V2 = tan(theta_c) = Ub/Uc")
CH = [(4000, 304, 36.0), (6000, 433, 36.7), (1e4, 685, 37.0), (2e4, 1256, 37.7)]
for Re, Rtd, thd in CH:
    V1d, V2d = Re / Rtd, np.tan(np.radians(thd))
    for var, ec in R.VARIANTS:
        res = []
        for n in R.GRIDS:
            Rt = R89.zsf_root(lambda x: x * np.hypot(*zsf(x, ec, n)[:2]) - Re, Re / 30, Re / 6)
            Uc, Ub, o = zsf(Rt, ec, n)
            res.append((Re / Rt, Ub / Uc, o))
        (a8, b8, o8), (V1, V2, o) = res
        cv = R.conv(V1, a8) and R.conv(V2, b8) and R.solved(o) and R.solved(o8)
        e1v, e2v = 100 * (V1 / V1d - 1), 100 * (V2 / V2d - 1)
        c1, c2 = R.E_ch(Rtd, var), R.E_ch(Rtd, var, "D7")
        ok = abs(e1v - c1) <= 2 and abs(e2v) <= 2 and cv
        okB = abs(e1v - c2) <= 2 and abs(e2v) <= 2 and cv
        npass[var][0] += ok; npass[var][1] += okB
        rows.add("cheng", f"{Re:.0f}", var, ok, okB, [e1v - c1, e2v], [e1v - c2, e2v], [e1v, e2v])
        log(f"Re {Re:7.0f} {var:3s} | Re_tau,t DNS {Rtd} model {Re/V1:.1f} | V1 DNS {V1d:.3f} model {a8:.3f}/{V1:.3f} err {e1v:+.2f}% "
            f"(E_ch {c1:+.2f}, diff {e1v-c1:+.2f}; B {c2:+.2f}, diff {e1v-c2:+.2f}) | theta_c DNS {thd} model {np.degrees(np.arctan(V2)):.2f} | "
            f"V2 err {e2v:+.2f}% | conv {cv} | {'PASS' if ok else 'FAIL'} (B {'PASS' if okB else 'FAIL'})")
log("cases passing (primary / reading B): " + "; ".join(f"{v} {p[0]}/7 / {p[1]}/7" for v, p in npass.items()))
log.save(); rows.save()
