"""Result 93, reported only (expected to fail, does not count): pure plane Couette, D7 against D23 (eps_cap = 1),
cap W (= h per half, R89 B). Centreline-velocity error % against the DNS (Pirozzoli 2014; Hoyas & Oberlack 2024),
grids 800/1600; E_ch own. Rule: reports/turbmom_results/R93.md.   python validation/turbmom_r93_couette.py -> .log"""
import numpy as np
import turbmom_r93_common as R
from turbmom import cpflow as CP, data as DT

log = R.Log(__file__)
log("Pure Couette: centreline velocity error %, grids 800 / 1600 (cap W = h per half)")
log("case | D7 800 1600 | D23 800 1600 | E_ch D7 | E_ch D23 | D7 - E_ch | D23 - E_ch")
for nm, p in DT.by_name(DT.load_all()).items():
    if p.geometry != "couette":
        continue
    ref = float(np.interp(1.0, p.eta, p.U)); e = {}
    for var, ec in R.VARIANTS:
        e[var] = []
        for n in R.GRIDS:
            o = CP.solve(p.Re_tau, mode="tau", T1=1.0, G=0.0, U0=0, cap="W", n=n, ret=p.Re_tau, eps_cap=ec)
            assert R.solved(o)
            e[var].append(100 * (float(np.interp(1.0, o["s"], o["U"][:, 0])) / ref - 1))
        assert R.conv(1 + e[var][0] / 100, 1 + e[var][1] / 100)
    a, b = R.E_ch(p.Re_tau, "D7"), R.E_ch(p.Re_tau, "D23")
    log(f"{nm:12s} | {e['D7'][0]:+.2f} {e['D7'][1]:+.2f} | {e['D23'][0]:+.2f} {e['D23'][1]:+.2f} | {a:+.2f} | {b:+.2f} | "
        f"{e['D7'][1]-a:+.2f} | {e['D23'][1]-b:+.2f}")
log.save()
