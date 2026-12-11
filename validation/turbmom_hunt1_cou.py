"""HUNT of ledger assumption #1 (gradient diffusion of k, sigma_k = 1): data-only reduction, report reports/turbmom_ops/discriminator/hunt_k_diffusion.md."""
from pathlib import Path as _P
_ROOT = str(_P(__file__).resolve().parents[1]) + '/'
import numpy as np
R=_ROOT + 'data/'
def ld(f):
    rows=[]
    for l in open(f):
        p=l.split()
        try: rows.append([float(x) for x in p])
        except: pass
    n=max(len(r) for r in rows); return np.array([r for r in rows if len(r)==n])
for Re,thin in [(986,1),(986,2),(507,1),(260,1)]:
    d=ld(R+f'couette_dns/coue{Re}.dat')[::thin]
    yh,yp,U,ur,vr,wr,uv=d.T
    Ret=yp[-1]/yh[-1]
    k=0.5*(ur**2+vr**2+wr**2); dU=np.gradient(U,yp); nut=-uv/dU; dk=np.gradient(k,yp)
    e=np.loadtxt(R+f'wall_budget_dns/couette_pirozzoli/excess_{Re}.csv',delimiter=',',skiprows=1)[::thin]
    ye,ex=e.T
    # transport (turb+press) T = -(P-eps) - viscous diffusion ; neglect viscous diff in core (check size)
    T=-ex/ye
    d2k=np.gradient(np.gradient(k,yp),yp)
    # integrate from centre (y+=Ret) assuming q(centre)=0; extrapolate T flat beyond last digitized point
    yy=np.concatenate([ye,[Ret]]); TT=np.concatenate([T,[T[-1]]])
    rev=np.concatenate([[0],np.cumsum(0.5*(TT[::-1][1:]+TT[::-1][:-1])*(-np.diff(yy[::-1])))])[::-1]
    q=rev[:-1]   # q(y)=int_y^h T
    print(f'Couette Re_tau {Ret:.0f} thin {thin}; int_0^h T dy+ = {rev[0]:+.3f} (wall-flux mismatch, ideally ~ -visc diff integral)')
    print(' y/h   k+    dk/dy+     nut+    q_meas(from centre)  q_GD=-nut dk/dy   T_meas  T_GD  d2k/dy2')
    Tgd=np.gradient(nut*dk,yp)
    for t in [0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95]:
        i=np.argmin(abs(yh-t)); j=np.argmin(abs(ye-yp[i]))
        print(f' {yh[i]:.2f} {k[i]:.3f} {dk[i]:+.2e} {nut[i]:7.1f}   {q[j]:+.3e}   {-nut[i]*dk[i]:+.3e}   {T[j]:+.2e} {Tgd[i]:+.2e} {d2k[i]:+.1e}')
