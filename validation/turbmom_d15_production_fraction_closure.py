"""Derivation D15 (reports/turbmom_derivations.md): forward test, in the Result 74 similarity solver, of a closure in which
the eddy-viscosity and dissipation coefficients follow the solution production fraction x = P/eps (integral):
    C_D(x) = C_D0 ((1-x)/(1-x0))^m   (dissipation length ~ (1-x)^-m, the correlation found in the measured budgets)
    C(x)   = a1^2 / (x C_D(x)),  a1^2 = C0 C_D0 x0   (stress = a1 k in integral form)
x0 = the plane wake own value, so the calibration flow is unchanged.  m = 1/2 and 2/3.  Grid 1001 (R74 settings)."""
import sys,time; from pathlib import Path; ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'src')); sys.path.insert(0,str(ROOT/'validation'))
import numpy as np
import turbmom_r74_kwidth as R
C0,CD0=R.C0,R.CD0
def solve(kind,m,x0,n=1001,its=25):
    x=x0; hist=[]
    for i in range(its):
        x=min(max(x,0.02),0.97)
        CD=CD0*((1-x)/(1-x0))**m; C=C0*CD0/CD*(x0/x)          # C = a1^2/(x CD), a1^2 = C0 CD0 x0
        r=R.sim(kind,n,C=C,CD=CD); xn=r["Peps"]; hist.append((x,r["S"]))
        if abs(xn-x)<2e-4: break
        x=0.5*x+0.5*xn
    return dict(S=r["S"],x=xn,q=r["qmax"],it=i+1,conv=abs(xn-x)<1e-3,C=C,CD=CD)
if __name__=="__main__":
    t=time.time(); b=R.sim("plane_wake",1001); x0=b["Peps"]; print("plane wake baseline S",b["S"],"P/eps",x0,"q",b["qmax"])
    print("a1 implied",np.sqrt(C0*CD0*x0))
    for m in (0.5,2/3):
        for kind,tg in (("plane_wake","0.085, q 0.38"),("plane_jet","0.100-0.110, q 0.29, P/eps 0.79"),("round_jet","0.086-0.102, q 0.30, P/eps 0.74"),("round_wake","0.27 (DNS q 0.67, P/eps 0.29) / 0.68 (disk q 1.26, 0.11)")):
            o=solve(kind,m,x0); print(f"m {m:.2f} {kind:11s} S {o['S']:.4f} P/eps {o['x']:.3f} q {o['q']:.3f} it {o['it']} conv {o['conv']}   target {tg}",flush=True)
