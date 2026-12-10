"""Result 92 (after the decisive number): region length L_o (cap "region", R) against Result 89 cap B (W) on skewed (generalized) Couette-Poiseuille DNS of Zhang, Pullin, Cheng & Luo 2024, Re = 6000
(data/couette_poiseuille_zhang2024, Fig. 2b: per phi, max over theta = 0..90 (15 deg) of the resultant Re_tau on each
wall). Mode 'bulk', two components: wall s = 0 (y = -h) moving +Uc x, wall s = 2 moving -Uc x, Uc = cos theta,
bulk = sin theta (cos phi, sin phi), nu = 1/6000. Table column "t" <-> wall s = 0, "b" <-> wall s = 2 (the mapping of
turbmom_cp_skewed.py). Grids 800/1600. Rule: reports/turbmom_results/R92.md; targets and criteria: R89.md (unchanged).
    python validation/turbmom_r92_cp_zhang.py -> .log"""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import turbmom_r89_common as R
CAPS = (("R", "region"), ("B", "W"))
from turbmom import cpflow as CP

NEXP = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
Re = 6000.0
T = np.loadtxt(R.ROOT / "data/couette_poiseuille_zhang2024/zhang2024_fig2b.dat")
log = R.Log(__file__)
log(f"Zhang 2024 skewed Couette-Poiseuille, Re 6000, blend exponent {NEXP:g}. V = Re/Re_tau,max; per-theta model Re_tau t/b (grid 1600)")
npass = {"R": 0, "B": 0}; ndiff = 0
for phi_d, Dt, Db in T:
    phi = np.radians(phi_d)
    res = {}
    for lab, cap in CAPS:
        g = []
        for n in R.GRIDS:
            rows = []
            for th_d in range(0, 91, 15):
                th = np.radians(th_d)
                o = CP.solve(Re, mode="bulk", U0=[np.cos(th), 0.0], U2=[-np.cos(th), 0.0],
                             Ub=[np.sin(th) * np.cos(phi), np.sin(th) * np.sin(phi)], cap=cap, n=n, ret=450, nexp=NEXP)
                rows.append((th_d, np.sqrt(o["tw1"]) * Re, np.sqrt(o["tw2"]) * Re, R.solved(o), o))
            g.append(rows)
        res[lab] = g
    diff = any(R.caps_differ(a[4], b[4]) for a, b in zip(res["R"][1], res["B"][1]))
    ndiff += diff
    for lab in ("R", "B"):
        g8, g16 = res[lab]
        t8, b8 = max(r[1] for r in g8), max(r[2] for r in g8)
        t16, b16 = max(r[1] for r in g16), max(r[2] for r in g16)
        cv = R.conv(t8, t16) and R.conv(b8, b16) and all(r[3] for r in g8 + g16)
        et, eb = 100 * (Dt / t16 - 1), 100 * (Db / b16 - 1)          # V = Re/Re_tau: error of V
        ect, ecb = R.E_ch(Dt, NEXP), R.E_ch(Db, NEXP)
        ok = abs(et - ect) <= 2 and abs(eb - ecb) <= 2 and cv
        npass[lab] += ok
        it = max(g16, key=lambda r: r[1])[0]; ib = max(g16, key=lambda r: r[2])[0]
        log(f"phi {phi_d:2.0f} {lab} | t: DNS {Dt:.1f} model {t8:.1f}/{t16:.1f} V err {et:+.2f}% (E_ch {ect:+.2f}, diff {et-ect:+.2f}) | "
            f"b: DNS {Db:.1f} model {b8:.1f}/{b16:.1f} V err {eb:+.2f}% (E_ch {ecb:+.2f}, diff {eb-ecb:+.2f}) | theta of max t {it} b {ib} | "
            f"conv {cv} | {'PASS' if ok else 'FAIL'} | " + " ".join(f"{r[0]}:{r[1]:.0f}/{r[2]:.0f}" for r in g16))
    log(f"phi {phi_d:2.0f}   caps differ R vs B by > 1% in some theta: {diff}")
log(f"phi rows passing: R {npass['R']}/{len(T)}, B {npass['B']}/{len(T)}; rows where the caps differ: {ndiff}")
log("reference (principle, turbmom_cp_skewed.log), Re_tau,max errors phi 0..90: t -0.6 -3.0 -3.5 -2.5 -1.2 +0.3 +0.7%; b -1.7 -2.2 -2.8 -2.1 -0.8 +0.3 +0.5%")
log.save() if NEXP == 2.0 else None
