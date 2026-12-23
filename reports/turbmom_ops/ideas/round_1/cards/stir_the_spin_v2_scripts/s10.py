import numpy as np
import s7,s8
from s7 import picard,RowGuard,Chan
import s6
class Point(Chan):
    def ball(s,S,K):
        Se=np.concatenate([S,-S[::-1][1:]]); Ke=np.concatenate([K,K[::-1][1:]])[1:-1]; k0=np.maximum(Ke,1e-14); S0=Se[1:-1]
        rad=1/np.sqrt(1/s.d0**2+S0**2/(s.ct**2*k0)); rad=np.maximum(rad,2e-2*s.d0)
        V=Se[s.I]*(1-s.T)+Se[s.I+1]*s.T; M=V@s6.W_
        j=np.clip(np.array([np.searchsorted(s.r[i],rad[i]) for i in range(len(rad))]),1,s.r.shape[1]-1); i=np.arange(len(rad))
        wt=np.clip((rad-s.r[i,j-1])/(s.r[i,j]-s.r[i,j-1]),0,1); Sm=M[i,j-1]+wt*(M[i,j]-M[i,j-1])
        sk=np.sqrt(k0); nt=s.a1*rad*sk*(1-np.exp(-sk*s.d0/s.nu/s.A)); return rad,nt,Sm,k0
if __name__=='__main__':
    g=RowGuard("freya-F5q"); pts=[0.05,0.1,0.3,0.5,0.7,0.9]
    for gn,gat in [('soft',s8.gather_w),('uni',s8.uni)]:
        s7.gather=gat; prev=None;last=None
        for N in [121,181,241]:
            c=Point(750,N); S=K=None
            if prev is not None: S=np.interp(c.y,prev[0],prev[1]);K=np.interp(c.y,prev[0],prev[2])
            with g.solve("plane",Re_tau=750) as sv:
                S,K,err,it,rad,nt=picard(c,S,K)
                U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(c.y))]); ub=np.trapezoid(U,c.y); sv.result(Re_tau=750,Re_b=ub*750)
            v=np.interp(pts,c.y,S)
            print(f'point-size {gn} N{N} err {err:.0e} Ub {ub:.4f} maxrise {np.diff(S).max():.3g}',('change %.4f'%np.max(np.abs(v/last-1))) if last is not None else '',flush=True)
            last=v;prev=(c.y,S,K)
    g.close()
