"""Result 93, held-out set 2 (part): Kuroda-Kasagi-Hirata plane Couette-Poiseuille DNS (data/couette_poiseuille_kkh),
D7 against D23 (eps_cap = 1), cap W (R89/R92 column B), R89 criteria as in turbmom_r92_cp_kkh.py. E_ch: each variant's
own channel table (primary); D23 against D7's table (reading B). Grids 800/1600. Rule: reports/turbmom_results/R93.md.
    python validation/turbmom_r93_cp_kkh.py -> .log (+ .json)"""
import numpy as np
import turbmom_r93_common as R
from turbmom import cpflow as CP

CASES = {"CP1": (1800, 4.34e-3, 148, 79.0, 1.556, 1.471), "CP2": (2640, 1.86e-3, 152, 49.0, 1.813, 1.659),
         "CP3": (3000, 1.33e-3, 154, 17.7, 1.974, 1.974)}
log = R.Log(__file__); rows = R.Rows(__file__)
log("KKH DNS. V = Uw/u_tau,f; ratio = tau_m/tau_f (signed); positions y/delta from the fixed wall; E_ch own (B: D7 table)")
npass = {"D7": [0, 0], "D23": [0, 0]}
for nm, (Re, a, Rf, Rm, y0, ym) in CASES.items():
    Vd, rd = Re / Rf, -(Rm / Rf) ** 2
    for var, ec in R.VARIANTS:
        res = []
        for n in R.GRIDS:
            o = CP.solve(Re, mode="G", U0=0.0, U2=1.0, G=a, cap="W", n=n, ret=Rf, eps_cap=ec)
            T1, T2 = o["T1"][0], o["T2"][0]
            res.append((1 / np.sqrt(T1), T2 / T1, o["ssp"], o))
        (V8, r8, z8, o8), (V, r, z, o) = res
        cv = R.conv(V, V8) and (abs(r8 - r) <= 0.02 * max(abs(r), 0.1)) and abs(z - z8) < 0.02 and R.solved(o) and R.solved(o8)
        eV = 100 * (V / Vd - 1); er = 100 * (r / rd - 1)
        pr = (abs(er) <= 5) if abs(rd) >= 0.1 else (abs(r - rd) <= 0.005)
        pz, pm = abs(z - y0) <= 0.05, abs(z - ym) <= 0.05
        e1, e2 = R.E_ch(Rf, var), R.E_ch(Rf, var, "D7")
        ok = abs(eV - e1) <= 2 and pr and pz and pm and cv
        okB = abs(eV - e2) <= 2 and pr and pz and pm and cv
        npass[var][0] += ok; npass[var][1] += okB
        pct = [er] if abs(rd) >= 0.1 else []
        rows.add("kkh", nm, var, ok, okB, [eV - e1] + pct, [eV - e2] + pct, [eV] + pct)
        log(f"{nm} {var:3s} | V DNS {Vd:.3f} model {V8:.3f}/{V:.3f} err {eV:+.2f}% (E_ch {e1:+.2f}, diff {eV-e1:+.2f}; B {e2:+.2f}, diff {eV-e2:+.2f}) | "
            f"Re_tau,f {np.sqrt(T1)*Re:.1f} Re_tau,m {np.sqrt(abs(T2))*Re:.1f} (DNS {Rf}, {Rm}) | "
            f"ratio DNS {rd:+.4f} model {r8:+.4f}/{r:+.4f} err {er:+.1f}% {'ok' if pr else 'FAIL'} | "
            f"zero-stress DNS {y0} model {z:.3f} {'ok' if pz else 'FAIL'} | U max DNS {ym} {'ok' if pm else 'FAIL'} | "
            f"caps {R.fcap(o['caps'][0])} {R.fcap(o['caps'][1])} | conv {cv} | {'PASS' if ok else 'FAIL'} (B {'PASS' if okB else 'FAIL'})")
log("cases passing (primary / reading B): " + "; ".join(f"{v} {p[0]}/3 / {p[1]}/3" for v, p in npass.items()))
log.save(); rows.save()
