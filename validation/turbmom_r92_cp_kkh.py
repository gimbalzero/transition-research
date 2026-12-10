"""Result 92 (after the decisive number): region length L_o (cap "region", R) against Result 89 cap B (W) on Kuroda-Kasagi-Hirata plane Couette-Poiseuille DNS (data/couette_poiseuille_kkh).
Mode 'G': fixed wall s = 0, moving wall s = 2 at Uw = 1, G = a, nu = 1/(Uw delta/nu). Grids 800/1600.
Rule: R92.md; targets and criteria: R89.md (unchanged).   python validation/turbmom_r92_cp_kkh.py -> .log"""
import sys
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import turbmom_r89_common as R
CAPS = (("R", "region"), ("B", "W"))
from turbmom import cpflow as CP

NEXP = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
CASES = {"CP1": (1800, 4.34e-3, 148, 79.0, 1.556, 1.471), "CP2": (2640, 1.86e-3, 152, 49.0, 1.813, 1.659),
         "CP3": (3000, 1.33e-3, 154, 17.7, 1.974, 1.974)}
log = R.Log(__file__)
log(f"KKH DNS, blend exponent {NEXP:g}. V = Uw/u_tau,f; ratio = tau_m/tau_f (signed); positions in y/delta from the fixed wall")
log("(in an eddy-viscosity model U max and the zero of total stress coincide: (nu + nu_t) dU/dy = tau)")
npass = {"R": 0, "B": 0}; ntot = 0
for nm, (Re, a, Rf, Rm, y0, ym) in CASES.items():
    Vd, rd = Re / Rf, -(Rm / Rf) ** 2; ec = R.E_ch(Rf, NEXP)
    sol = {}
    for lab, cap in CAPS:
        res = []
        for n in R.GRIDS:
            o = CP.solve(Re, mode="G", U0=0.0, U2=1.0, G=a, cap=cap, n=n, ret=Rf, nexp=NEXP)
            T1, T2 = o["T1"][0], o["T2"][0]
            res.append((1 / np.sqrt(T1), T2 / T1, o["ssp"], o))
        (V8, r8, z8, o8), (V, r, z, o) = res
        ok_conv = R.conv(V, V8) and (abs(r8 - r) <= 0.02 * max(abs(r), 0.1)) and abs(z - z8) < 0.02 and R.solved(o) and R.solved(o8)
        eV = 100 * (V / Vd - 1); er = 100 * (r / rd - 1)
        pV = abs(eV - ec) <= 2; pr = (abs(er) <= 5) if abs(rd) >= 0.1 else (abs(r - rd) <= 0.005)
        pz, pm = abs(z - y0) <= 0.05, abs(z - ym) <= 0.05
        ok = pV and pr and pz and pm and ok_conv
        npass[lab] += ok; sol[lab] = o
        log(f"{nm} {lab} | V DNS {Vd:.3f} model {V8:.3f}/{V:.3f} err {eV:+.2f}% (E_ch {ec:+.2f}, diff {eV-ec:+.2f}) {'ok' if pV else 'FAIL'} | "
            f"Re_tau,f {np.sqrt(o['T1'][0])*Re:.1f} Re_tau,m {np.sqrt(abs(o['T2'][0]))*Re:.1f} (DNS {Rf}, {Rm}) | "
            f"ratio DNS {rd:+.4f} model {r8:+.4f}/{r:+.4f} err {er:+.1f}% {'ok' if pr else 'FAIL'} | "
            f"zero-stress DNS {y0} model {z:.3f} {'ok' if pz else 'FAIL'} | U max DNS {ym} model {z:.3f} {'ok' if pm else 'FAIL'} | "
            f"caps {R.fcap(o['caps'][0])} {R.fcap(o['caps'][1])} | conv {ok_conv} | {'PASS' if ok else 'FAIL'}")
    ntot += 1
    log(f"{nm}   caps differ R vs B by > 1%: {R.caps_differ(sol['R'], sol['B'])}")
log(f"cases passing all targets: R {npass['R']}/{ntot}, B {npass['B']}/{ntot}")
log("reference (principle, validation/turbmom_cp_kkh.log, local): Re_tau,f -0.1/-0.3/+1.0%, Re_tau,m +0.1/+11.2/-11.6%, zero-stress 1.556/1.771/2.020")
log.save() if NEXP == 2.0 else None
