"""Result 92 (after the decisive number): pure plane Couette with the region length (one layer of constant stress,
T = 2 h, L_o = T/sqrt(2) = 1.414 h) against Result 89's caps A (l_s: no cap) and B (W = h per half).
Centreline-velocity error % against the DNS (Pirozzoli 2014; Hoyas & Oberlack 2024), grids 800/1600; E_ch from the
R89 table. Rule: reports/turbmom_results/R92.md.   python validation/turbmom_r92_couette.py -> .log"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import turbmom_r89_common as R
from turbmom import cpflow as CP, data as DT

CAPS = (("R", "region"), ("A", "ls"), ("B", "W"))
log = R.Log(__file__)
log("Pure Couette: centreline velocity error %, grids 800 / 1600 (R: region L_o; A: no cap; B: W = h)")
log("case | R 800 1600 | A 800 1600 | B 800 1600 | E_ch | R - E_ch | A - E_ch | B - E_ch | L_o (R)")
prof = DT.by_name(DT.load_all())
for nm, p in prof.items():
    if p.geometry != "couette":
        continue
    ref = float(np.interp(1.0, p.eta, p.U)); e = {}
    for lab, cap in CAPS:
        e[lab] = []
        for n in R.GRIDS:
            o = CP.solve(p.Re_tau, mode="tau", T1=1.0, G=0.0, U0=0, cap=cap, n=n, ret=p.Re_tau)
            e[lab].append(100 * (float(np.interp(1.0, o["s"], o["U"][:, 0])) / ref - 1))
            assert R.solved(o)
        assert R.conv(1 + e[lab][0] / 100, 1 + e[lab][1] / 100)
        if lab == "R":
            Lo = o["caps"][0]
    ec = R.E_ch(p.Re_tau)
    log(f"{nm:12s} | {e['R'][0]:+.2f} {e['R'][1]:+.2f} | {e['A'][0]:+.2f} {e['A'][1]:+.2f} | {e['B'][0]:+.2f} {e['B'][1]:+.2f} | "
        f"{ec:+.2f} | {e['R'][1]-ec:+.2f} | {e['A'][1]-ec:+.2f} | {e['B'][1]-ec:+.2f} | {Lo:.4f}")
log.save()
