"""Result 93, held-out set 2 (part): Corenflos et al. 1993 Couette-Poiseuille experiment (data/couette_poiseuille_corenflos),
D7 against D23 (eps_cap = 1), cap W, R89 criteria as in turbmom_r92_cp_corenflos.py. E_ch own (primary) / D7 table (B).
Grids 800/1600. Rule: reports/turbmom_results/R93.md.   python validation/turbmom_r93_cp_corenflos.py -> .log (+ .json)"""
import numpy as np
import turbmom_r93_common as R
from turbmom import cpflow as CP

H, NU = 0.0297, 1.5e-5
CASES = [("pure_poiseuille", 5100, 0, 0.162, 0.162, -1), ("poiseuille_type", 5080, 3960, 0.083, 0.145, -1),
         ("intermediate_type", 5020, 5940, 0.036, 0.141, 0), ("couette_type", 4800, 9900, 0.116, 0.116, +1)]
log = R.Log(__file__); rows = R.Rows(__file__)
log("Corenflos experiment. V = Uq/u_tau (f: fixed wall, m: moving wall); ratio = tau_m/tau_f (as turbmom_r92_cp_corenflos.py)")
npass = {"D7": [0, 0], "D23": [0, 0]}
for nm, Rq, Rw, um, uf, sg in CASES:
    Uq = Rq * NU / H; Vf, Vm = Uq / uf, Uq / um; rd = (um / uf) ** 2 * (sg if sg else 1)
    Rtf = uf * H / 2 / NU
    for var, ec in R.VARIANTS:
        res = []
        for n in R.GRIDS:
            o = CP.solve(Rq / 2, mode="bulk", U0=Rw / Rq, U2=0.0, Ub=1.0, cap="W", n=n, ret=0.1 * Rq / 2, eps_cap=ec)
            T1, T2 = o["T1"][0], o["T2"][0]
            res.append((1 / np.sqrt(abs(T2)), 1 / np.sqrt(abs(T1)), T1 / T2, o))
        (f8, m8, r8, o8), (fV, mV, r, o) = res
        cv = R.conv(fV, f8) and R.conv(mV, m8) and abs(r - r8) <= 0.02 * max(abs(r), 0.1) and R.solved(o) and R.solved(o8)
        rc = r if sg else abs(r)
        ef, em = 100 * (fV / Vf - 1), 100 * (mV / Vm - 1); er = 100 * (rc / rd - 1)
        e1, e2 = R.E_ch(Rtf, var), R.E_ch(Rtf, var, "D7")
        pr = (abs(er) <= 5) if abs(rd) >= 0.1 else abs(rc - rd) <= 0.005
        extra, pz = "", True
        if nm == "poiseuille_type":
            z = o["ssp"] / 2
            pz = abs(z - 0.25) <= 0.025
            extra = f" | U max y/h DNS 0.25 model {z:.3f} {'ok' if pz else 'FAIL'}"
        ok = abs(ef - e1) <= 2 and pr and pz and cv
        okB = abs(ef - e2) <= 2 and pr and pz and cv
        npass[var][0] += ok; npass[var][1] += okB
        pct = [er] if abs(rd) >= 0.1 else []
        rows.add("corenflos", nm, var, ok, okB, [ef - e1] + pct, [ef - e2] + pct, [ef] + pct)
        log(f"{nm:17s} {var:3s} | Vf exp {Vf:.2f} model {f8:.2f}/{fV:.2f} err {ef:+.2f}% (E_ch {e1:+.2f}, diff {ef-e1:+.2f}; B {e2:+.2f}, diff {ef-e2:+.2f}) | "
            f"Vm exp {Vm:.2f} model {mV:.2f} err {em:+.1f}% | ratio exp {rd:+.4f} model {r8:+.4f}/{r:+.4f} err {er:+.1f}% {'ok' if pr else 'FAIL'} | "
            f"split s {o['ssp']:.3f} caps {R.fcap(o['caps'][0])} {R.fcap(o['caps'][1])} | conv {cv}{extra} | {'PASS' if ok else 'FAIL'} (B {'PASS' if okB else 'FAIL'})")
log("cases passing (primary / reading B): " + "; ".join(f"{v} {p[0]}/4 / {p[1]}/4" for v, p in npass.items()))
log.save(); rows.save()
