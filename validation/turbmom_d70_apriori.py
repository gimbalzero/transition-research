"""D70 a priori (data only, no solver; screen-grade estimates). Family F_s: the edge cap lengthened by the stress,
l = kappa D min(y tau^p, H(y max(tau,1)^s, Y - y)), against the Principle min(y tau^p, H(y, Y - y)), evaluated on the
measured Bobke et al. (2017) state (tau = -uv+ + dU+/dy+, D with local-stress damping as in sigma.length).
s = 1/2 is the l_U-resilient form (l_U = u_tau/(dU/dy) held at its ZPG value <=> l_m multiplied by sqrt(tau)).
Reported: region ratios new/old (s = 1/2), and a frozen-stress estimate of the C_f change,
dU_e+ = int sqrt(tau+) (1/l_new+ - 1/l_old+) dy+ (y+ >= 5), dC_f% = -200 dU_e+/U_e+, for s in {1/8, 1/4, 1/2},
next to the Principle's F8 scored error (R115 log, copied below) whose negative is the change each row needs."""
import numpy as np
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; K,A,P,C=0.401,25.2,0.639,1.118
F8={"b1n":(-15.1,-6.1,-4.6,-4.0,-3.4),"b2n":(-17.6,-4.2,-3.1,-3.1,-2.2),"m13n":(-16.9,-5.2,-5.0,-4.3,-5.1),
    "m16n":(-19.0,-2.1,-2.1,-2.4,-3.6),"m18n":(-18.8,+2.4,+3.4,+3.6,-3.2)}
def Hm(a,b): return a*b/np.maximum(a+b,1e-300)
print("case x | beta | ratios new/old (s=1/2) inner(y+>=30,eta<0.1) mid(0.1-0.3) out(0.3-0.7) | dCf% s=1/8 1/4 1/2 | F8 err | needed")
for case in ("b1n","b2n","m13n","m16n","m18n"):
    d=np.load(ROOT/f"data/apg_bl_dns/bobke2017_{case}.npz"); nu=float(d["nu"][0])
    for k,xs in enumerate((600,1500,1800,2100,2300)):
        j=int(np.argmin(np.abs(d["x"][d["idx"]]-xs))); i=int(d["idx"][j])
        y=d["y"][j]; U=d["U"][j]; uv=d["uv"][j]; ut=float(d["ut"][i]); d99=float(d["delta99"][i]); Ue=float(d["Ue"][i])
        m=(y>0)&(y<=d99); y,U,uv=y[m],U[m],uv[m]
        yp=y*ut/nu; Y=C*d99*ut/nu
        tau=np.maximum(-uv/ut**2+np.gradient(U,y)*nu/ut**2,1e-12)
        D=1-np.exp(-yp*np.sqrt(tau)/A)
        lold=K*D*np.minimum(yp*tau**P, Hm(yp,np.maximum(Y-yp,0)))
        lm=np.sqrt(np.maximum(-uv,0))/ut/np.maximum(np.gradient(U,y)*nu/ut**2,1e-12)
        sel=yp>=5; Uep=Ue/ut; dc=[]
        for s in (0.125,0.25,0.5):
            lnew=K*D*np.minimum(yp*tau**P, Hm(yp*np.maximum(tau,1)**s,np.maximum(Y-yp,0)))
            dU=np.trapezoid(np.sqrt(tau[sel])*(1/np.maximum(lnew[sel],1e-9)-1/np.maximum(lold[sel],1e-9)),yp[sel])
            dc.append(-200*dU/Uep)
        def r(a,b):
            mm=(y/d99>=a)&(y/d99<=b)&(yp>=30)
            return np.mean(lnew[mm]/lm[mm])/np.mean(lold[mm]/lm[mm]) if mm.any() else float("nan")
        print(f"{case} x{xs} | {float(d['beta'][i]):.2f} | {r(0,0.1):.3f} {r(0.1,0.3):.3f} {r(0.3,0.7):.3f} | "
              f"{dc[0]:+.1f} {dc[1]:+.1f} {dc[2]:+.1f} | {F8[case][k]:+.1f} | {-F8[case][k]:+.1f}")
