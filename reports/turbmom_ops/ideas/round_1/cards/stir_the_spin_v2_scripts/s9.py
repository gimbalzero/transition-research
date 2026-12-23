import numpy as np, sys
import s7, s8
from s7 import picard, RowGuard, Chan
pts=[0.05,0.1,0.3,0.5,0.7,0.9]
class Mean(Chan):
    def ball(s,S,K):
        import s6
        Se=np.concatenate([S,-S[::-1][1:]]); V=Se[s.I]*(1-s.T)+Se[s.I+1]*s.T; Sm=V@s6.W_
        Ke=np.concatenate([K,K[::-1][1:]])[1:-1]; k0=np.maximum(Ke,1e-14)
        r=s.r; g=1/s.d0[:,None]**2+Sm**2/(s.ct**2*k0[:,None])-1/r**2
        pos=g>0;j=np.argmax(pos,axis=1);none=~pos.any(axis=1);j[none]=r.shape[1]-1;i=np.arange(len(s.y0));jm=np.maximum(j-1,0)
        dg=g[i,j]-g[i,jm]; wt=np.clip(np.where((j>0)&(~none),-g[i,jm]/np.where(dg==0,1,dg),1.0),0,1)
        rad=r[i,jm]+wt*(r[i,j]-r[i,jm]); Smr=Sm[i,jm]+wt*(Sm[i,j]-Sm[i,jm])
        sk=np.sqrt(k0); nt=s.a1*rad*sk*(1-np.exp(-sk*s.d0/s.nu/s.A)); return rad,nt,Smr,k0
class RoomOnly(Chan):   # diagnostic: radius frozen to a fixed multiple of d
    def ball(s,S,K):
        rad,nt,Sm,k0=Chan.ball(s,S,K)
        r2=0.4*s.d0; j=np.clip(np.array([np.searchsorted(s.r[i],r2[i]) for i in range(len(r2))]),1,s.r.shape[1]-1)
        Se=np.concatenate([S,-S[::-1][1:]]); V=Se[s.I]*(1-s.T)+Se[s.I+1]*s.T; import s6; M=V@s6.W_
        i=np.arange(len(r2)); wt=(r2-s.r[i,j-1])/(s.r[i,j]-s.r[i,j-1]); Smr=M[i,j-1]+wt*(M[i,j]-M[i,j-1])
        sk=np.sqrt(k0); nt=s.a1*r2*sk*(1-np.exp(-sk*s.d0/s.nu/s.A)); return r2,nt,Smr,k0
g=RowGuard("freya-diag")
for name,cls,kw in [('mean-spin life',Mean,{}),('rms life NR200',Chan,{'NR':200}),('radius fixed 0.4d',RoomOnly,{})]:
    for gn,gat in [('soft',s8.gather_w),('uni',s8.uni)]:
        s7.gather=gat; prev=None; last=None
        for N in [121,181,241]:
            c=cls(750,N,**kw); S=K=None
            if prev is not None: S=np.interp(c.y,prev[0],prev[1]);K=np.interp(c.y,prev[0],prev[2])
            with g.solve("plane",Re_tau=750) as sv:
                S,K,err,it,rad,nt=picard(c,S,K)
                U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(c.y))]); ub=np.trapezoid(U,c.y); sv.result(Re_tau=750,Re_b=ub*750)
            v=np.interp(pts,c.y,S)
            print(f'{name} {gn} N{N} err {err:.0e} Ub {ub:.4f} maxrise {np.diff(S).max():.3g}',('change %.4f'%np.max(np.abs(v/last-1))) if last is not None else '',flush=True)
            last=v; prev=(c.y,S,K)
g.close()
