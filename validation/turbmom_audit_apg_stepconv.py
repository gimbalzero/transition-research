"""Audit 2026-12-10: step convergence of the scorecard's sigma-path adverse-gradient march (principle).
Run: python validation/turbmom_audit_apg_stepconv.py > validation/turbmom_audit_apg_stepconv.log"""
import sys, time, numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'src'))
from turbmom import scorecard as SC, sigma as SG
X=(1500,1800,2100,2300)
m=SC.resolve("principle")
for case in ("b1n","b2n","m13n","m16n","m18n"):
    d, nu, x, x0, ue, ya, ua, sa, la, nut0 = SC._apg_inflow(case)
    for dx in (0.02,0.01,0.005,0.0025,0.00125):
        kw=dict(SC._sig_kw(m), **SC._inflow_kw(m, sa, la))
        h,_=SG.march(ya, ua, (2300-x0)/nu, "wall", ue, dx_frac=dx, **kw)
        xm=x0+np.array([r["x"] for r in h])*nu; cf=np.array([2*r["tw"]/r["ue"]**2 for r in h])
        print(case,dx,[round(100*(float(np.interp(X1,xm,cf))/float(np.interp(X1,x,d["Cf"]))-1),1) for X1 in X], flush=True)
