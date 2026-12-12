"""Audition 5 (screen-grade): k-omega 2006 mixing layers vs free-stream levels. Scorecard set-up (scorecard.py ~419)
at n = 401, dx_frac 0.02 (the scorecard's fast mode). Usage: python a5_fs_scan.py kinf_rel nutinf_rel"""
import sys, time
import numpy as np
from turbmom import sigma as SG

kr, nr = float(sys.argv[1]), float(sys.argv[2])
out = []
for r in (0.0, 0.6, 0.9):
    t0 = time.time()
    y = np.linspace(-1, 1, 401) * 0.6; u0 = r + (1 - r) * 0.5 * (1 + np.tanh(y / 0.05))
    try:
        h, fin = SG.march(y, u0, 1e12, "stream", 1.0, U_lo=r, nu=1e-7, closure="komega", kinf=kr, nutinf_rel=nr,
                          dx_frac=0.02, remesh=True, umin_rel=1e-2,
                          stop=lambda q: q is not None and (q["y09"] - q["y01"]) > 40 * 0.0659)
        x = np.array([q["x"] for q in h]); dd = np.array([q["y09"] - q["y01"] for q in h])
        k = (dd >= 0.5 * dd[-1]) & (dd <= dd[-1])
        S = float(0.5 * (1 + r) / (1 - r) * np.polyfit(x[k], dd[k], 1)[0])
    except Exception as e:
        S = float("nan")
    out.append(S)
    print(f"k_inf/U^2 {kr:.0e} nu_t,inf/nu {nr:.0e} r {r}: S {S:.4f} ({time.time() - t0:.0f} s)", flush=True)
o = np.array(out)
print(f"k_inf/U^2 {kr:.0e} nu_t,inf/nu {nr:.0e}: spread max/min {np.nanmax(o) / np.nanmin(o):.2f}; all in 0.06-0.11: {bool(np.all((o >= 0.06) & (o <= 0.11)))}", flush=True)
