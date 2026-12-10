"""Result 92 (after the decisive number): region length L_o (cap "region", R) against Result 89 cap B (W) on Corenflos et al. 1993 Couette-Poiseuille experiment (data/couette_poiseuille_corenflos).
Mode 'bulk': moving wall s = 0 at Uw/Uq, fixed wall s = 2, bulk velocity 1, Re = Re_q/2 (half gap). Grids 800/1600.
Rule: reports/turbmom_results/R92.md; targets and criteria: R89.md (unchanged).   python validation/turbmom_r92_cp_corenflos.py -> .log"""
import sys
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import turbmom_r89_common as R
CAPS = (("R", "region"), ("B", "W"))
from turbmom import cpflow as CP

NEXP = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
H, NU = 0.0297, 1.5e-5
CASES = [("pure_poiseuille", 5100, 0, 0.162, 0.162, -1), ("poiseuille_type", 5080, 3960, 0.083, 0.145, -1),
         ("intermediate_type", 5020, 5940, 0.036, 0.141, 0), ("couette_type", 4800, 9900, 0.116, 0.116, +1)]
log = R.Log(__file__)
log(f"Corenflos experiment, blend exponent {NEXP:g}. V = Uq/u_tau (f: fixed wall, m: moving wall); ratio = tau_m/tau_f "
    "(sign of dU/dy in one frame: README gives it for the Poiseuille and Couette types; the symmetric pure Poiseuille case is -1; magnitude only for the intermediate type)")
npass = {"R": 0, "B": 0}; sols = {}
for nm, Rq, Rw, um, uf, sg in CASES:
    Uq = Rq * NU / H; Vf, Vm = Uq / uf, Uq / um; rd = (um / uf) ** 2 * (sg if sg else 1)
    ec = R.E_ch(uf * H / 2 / NU, NEXP)
    sol = {}
    for lab, cap in CAPS:
        res = []
        for n in R.GRIDS:
            o = CP.solve(Rq / 2, mode="bulk", U0=Rw / Rq, U2=0.0, Ub=1.0, cap=cap, n=n, ret=0.1 * Rq / 2, nexp=NEXP)
            T1, T2 = o["T1"][0], o["T2"][0]       # s = 0 moving wall, s = 2 fixed wall; tau_f has the sign of -dU/ds there
            res.append((1 / np.sqrt(abs(T2)), 1 / np.sqrt(abs(T1)), T1 / T2, o))
        (f8, m8, r8, o8), (fV, mV, r, o) = res
        cv = R.conv(fV, f8) and R.conv(mV, m8) and abs(r - r8) <= 0.02 * max(abs(r), 0.1) and R.solved(o) and R.solved(o8)
        rc = r if sg else abs(r)
        ef, em = 100 * (fV / Vf - 1), 100 * (mV / Vm - 1); er = 100 * (rc / rd - 1)
        pV = abs(ef - ec) <= 2
        pr = (abs(er) <= 5) if abs(rd) >= 0.1 else abs(rc - rd) <= 0.005
        ok = pV and pr and cv
        extra = ""
        if nm == "poiseuille_type":
            z = o["ssp"] / 2                       # U max = zero of total stress, as fraction of the gap from the moving wall
            pz = abs(z - 0.25) <= 0.025; ok = ok and pz
            extra = f" | U max y/h DNS 0.25 model {z:.3f} {'ok' if pz else 'FAIL'} (uv zero 0.195)"
        npass[lab] += ok; sol[lab] = o
        log(f"{nm:17s} {lab} | Vf exp {Vf:.2f} model {f8:.2f}/{fV:.2f} err {ef:+.2f}% (E_ch {ec:+.2f}, diff {ef-ec:+.2f}) {'ok' if pV else 'FAIL'} | "
            f"Vm exp {Vm:.2f} model {mV:.2f} err {em:+.1f}% | ratio exp {rd:+.4f} model {r8:+.4f}/{r:+.4f} err {er:+.1f}% {'ok' if pr else 'FAIL'} | "
            f"split s {o['ssp']:.3f} caps {R.fcap(o['caps'][0])} {R.fcap(o['caps'][1])} | conv {cv}{extra} | {'PASS' if ok else 'FAIL'}")
    log(f"{nm:17s}   caps differ R vs B by > 1%: {R.caps_differ(sol['R'], sol['B'])}")
    sols[nm] = sol
log(f"cases passing all targets: R {npass['R']}/4, B {npass['B']}/4")
log("no existing principle number for this experiment")
log.save() if NEXP == 2.0 else None
