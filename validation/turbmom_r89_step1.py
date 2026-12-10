"""Result 89, step 1 (NOT held-out): solver check against klwidth (channel, D7 form) and pure Couette DNS
(centreline velocity) with cap l_s (= no cap, G = 0) and cap W (= h). Grids 800/1600.
    python validation/turbmom_r89_step1.py -> .log"""
import numpy as np
import turbmom_r89_common as R
from turbmom import klwidth as K, cpflow as CP, data as DT

log = R.Log(__file__)
log("Solver check: channel, fixed walls, G = 1 (Re_tau units); cpflow vs klwidth form 'd7' (bulk velocity U_b+)")
prof = DT.by_name(DT.load_all())
for nm, p in prof.items():
    if p.geometry != "channel":
        continue
    a = K.solve("channel", p.Re_tau, mode="tau", n=800, nexp=2.0, form="d7")["Ub_plus"]
    b = [CP.solve(p.Re_tau, mode="G", U0=0, U2=0, G=1.0, cap=c, n=800, ret=p.Re_tau)["Ub"][0] for c in ("W", "ls")]
    log(f"  {nm:12s} klwidth {a:.6f}  cpflow W {b[0]:.6f}  l_s {b[1]:.6f}  max diff {max(abs(b[0]-a), abs(b[1]-a)):.1e}"
        f"  error vs DNS {100*(a/float(p.bulk())-1):+.2f}%")
log("\nPure Couette (DNS, Pirozzoli 2014; Hoyas & Oberlack 2024): centreline velocity error %, grids 800 / 1600")
log("case | A: l_s (G = 0: no cap) | B: W (= h) | E_ch(Re_tau) | A - E_ch | B - E_ch")
for nm, p in prof.items():
    if p.geometry != "couette":
        continue
    ref = float(np.interp(1.0, p.eta, p.U)); e = {}
    for lab, cap in R.CAPS:
        e[lab] = []
        for n in R.GRIDS:
            o = CP.solve(p.Re_tau, mode="tau", T1=1.0, G=0.0, U0=0, cap=cap, n=n, ret=p.Re_tau)
            e[lab].append(100 * (float(np.interp(1.0, o["s"], o["U"][:, 0])) / ref - 1))
        assert R.conv(1 + e[lab][0] / 100, 1 + e[lab][1] / 100) and R.solved(o)
    ec = R.E_ch(p.Re_tau)
    log(f"{nm:12s} | {e['A'][0]:+.2f} {e['A'][1]:+.2f} | {e['B'][0]:+.2f} {e['B'][1]:+.2f} | {ec:+.2f} | "
        f"{e['A'][1]-ec:+.2f} | {e['B'][1]-ec:+.2f}")
log.save()
