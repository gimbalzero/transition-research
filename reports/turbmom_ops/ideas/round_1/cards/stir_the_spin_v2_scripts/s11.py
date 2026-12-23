import numpy as np
import s7,s8
from s7 import picard,RowGuard,Chan
import s6
class Smooth(Chan):
    def ball(s,S,K):
        rad,nt,Sm,k0=Chan.ball(s,S,K)
        # mean size over the eddy's own ball
        re=np.concatenate([[rad[0]*0],rad,[0]]); ye=s.ye
        V=np.interp(s.y0[:,None]+rad[:,None]*s6.S_[None,:],s.y0,rad); rb=V@s6.W_
        rb=np.minimum(rb,s.d0)
        Se=np.concatenate([S,-S[::-1][1:]]); Vs=Se[s.I]*(1-s.T)+Se[s.I+1]*s.T; M=Vs@s6.W_
        j=np.clip(np.array([np.searchsorted(s.r[i],rb[i]) for i in range(len(rb))]),1,s.r.shape[1]-1); i=np.arange(len(rb))
        wt=np.clip((rb-s.r[i,j-1])/(s.r[i,j]-s.r[i,j-1]),0,1); Smr=M[i,j-1]+wt*(M[i,j]-M[i,j-1])
        sk=np.sqrt(k0); nt=s.a1*rb*sk*(1-np.exp(-sk*s.d0/s.nu/s.A)); return rb,nt,Smr,k0
if __name__=='__main__':
    g=RowGuard("freya-F5s"); pts=[0.05,0.1,0.3,0.5,0.7,0.9]
    for gn,gat in [('soft',s8.gather_w),('uni',s8.uni)]:
        s7.gather=gat; prev=None;last=None
        for N in [121,181,241]:
            c=Smooth(750,N,NR=200); S=K=None
            if prev is not None: S=np.interp(c.y,prev[0],prev[1]);K=np.interp(c.y,prev[0],prev[2])
            with g.solve("plane",Re_tau=750) as sv:
                S,K,err,it,rad,nt=picard(c,S,K)
                U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(c.y))]); ub=np.trapezoid(U,c.y); sv.result(Re_tau=750,Re_b=ub*750)
            v=np.interp(pts,c.y,S)
            print(f'ball-mean size {gn} N{N} err {err:.0e} Ub {ub:.4f} maxrise {np.diff(S).max():.3g}',('change %.4f'%np.max(np.abs(v/last-1))) if last is not None else '',v.round(3),flush=True)
            last=v;prev=(c.y,S,K)
    g.close()
