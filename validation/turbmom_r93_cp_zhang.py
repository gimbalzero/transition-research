"""Result 93, held-out set 2 (part): skewed Couette-Poiseuille DNS of Zhang, Pullin, Cheng & Luo 2024, Re 6000
(data/couette_poiseuille_zhang2024, Fig. 2b), D7 against D23 (eps_cap = 1), cap W, R89 criteria as in
turbmom_r92_cp_zhang.py. E_ch own (primary) / D7 table (B). Grids 800/1600. Rule: reports/turbmom_results/R93.md.
    python validation/turbmom_r93_cp_zhang.py -> .log (+ .json)"""
import numpy as np
import turbmom_r93_common as R
from turbmom import cpflow as CP

Re = 6000.0
T = np.loadtxt(R.ROOT / "data/couette_poiseuille_zhang2024/zhang2024_fig2b.dat")
log = R.Log(__file__); rows = R.Rows(__file__)
log("Zhang 2024 skewed Couette-Poiseuille, Re 6000. V = Re/Re_tau,max; per-theta model Re_tau t/b (grid 1600)")
npass = {"D7": [0, 0], "D23": [0, 0]}
for phi_d, Dt, Db in T:
    phi = np.radians(phi_d)
    for var, ec in R.VARIANTS:
        g = []
        for n in R.GRIDS:
            rr = []
            for th_d in range(0, 91, 15):
                th = np.radians(th_d)
                o = CP.solve(Re, mode="bulk", U0=[np.cos(th), 0.0], U2=[-np.cos(th), 0.0],
                             Ub=[np.sin(th) * np.cos(phi), np.sin(th) * np.sin(phi)], cap="W", n=n, ret=450, eps_cap=ec)
                rr.append((th_d, np.sqrt(o["tw1"]) * Re, np.sqrt(o["tw2"]) * Re, R.solved(o)))
            g.append(rr)
        g8, g16 = g
        t8, b8 = max(r[1] for r in g8), max(r[2] for r in g8)
        t16, b16 = max(r[1] for r in g16), max(r[2] for r in g16)
        cv = R.conv(t8, t16) and R.conv(b8, b16) and all(r[3] for r in g8 + g16)
        et, eb = 100 * (Dt / t16 - 1), 100 * (Db / b16 - 1)
        c1t, c1b, c2t, c2b = R.E_ch(Dt, var), R.E_ch(Db, var), R.E_ch(Dt, var, "D7"), R.E_ch(Db, var, "D7")
        ok = abs(et - c1t) <= 2 and abs(eb - c1b) <= 2 and cv
        okB = abs(et - c2t) <= 2 and abs(eb - c2b) <= 2 and cv
        npass[var][0] += ok; npass[var][1] += okB
        rows.add("zhang", f"{phi_d:.0f}", var, ok, okB, [et - c1t, eb - c1b], [et - c2t, eb - c2b], [et, eb])
        it = max(g16, key=lambda r: r[1])[0]; ib = max(g16, key=lambda r: r[2])[0]
        log(f"phi {phi_d:2.0f} {var:3s} | t: DNS {Dt:.1f} model {t8:.1f}/{t16:.1f} V err {et:+.2f}% (E_ch {c1t:+.2f}, diff {et-c1t:+.2f}; B diff {et-c2t:+.2f}) | "
            f"b: DNS {Db:.1f} model {b8:.1f}/{b16:.1f} V err {eb:+.2f}% (E_ch {c1b:+.2f}, diff {eb-c1b:+.2f}; B diff {eb-c2b:+.2f}) | "
            f"theta of max t {it} b {ib} | conv {cv} | {'PASS' if ok else 'FAIL'} (B {'PASS' if okB else 'FAIL'})")
log("phi rows passing (primary / reading B): " + "; ".join(f"{v} {p[0]}/{len(T)} / {p[1]}/{len(T)}" for v, p in npass.items()))
log.save(); rows.save()
