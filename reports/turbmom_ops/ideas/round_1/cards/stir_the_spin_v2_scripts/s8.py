import numpy as np, sys, time
import s7
from s7 import picard, RowGuard, Chan
from wend import s as SW, w as WW, FAC
def gather_w(c,rad):
    R=np.minimum(FAC*rad,c.d0); n=len(c.y0); N=c.N; ne=len(c.ye)
    X=c.y0[:,None]+R[:,None]*SW[None,:]
    I=np.clip(np.searchsorted(c.ye,X)-1,0,ne-2); T=(X-c.ye[I])/(c.ye[I+1]-c.ye[I])
    M=np.zeros((n,ne)); rows=np.repeat(np.arange(n)[:,None],len(SW),1)
    np.add.at(M,(rows,I),(1-T)*WW); np.add.at(M,(rows,I+1),T*WW)
    Mh=M[:,:N].copy(); Mh[:,:N-1]-=M[:,::-1][:,:N-1]; return Mh
uni=s7.gather
EPSMAX=False
pts=[0.05,0.1,0.3,0.5,0.7,0.9]
if __name__=='__main__':
    g=RowGuard("freya-F5w")
    for name,gat in [('uniform',uni),('soft',gather_w)]:
        s7.gather=gat; prev=None; last=None
        for N in [91,121,181,241]:
            c=Chan(750,N); S=K=None
            if prev is not None: S=np.interp(c.y,prev[0],prev[1]);K=np.interp(c.y,prev[0],prev[2])
            with g.solve("plane",Re_tau=750) as sv:
                S,K,err,it,rad,nt=picard(c,S,K)
                U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(c.y))]); ub=np.trapezoid(U,c.y); sv.result(Re_tau=750,Re_b=ub*750)
            v=np.interp(pts,c.y,S); T,M=s7.operator(c,rad,nt)
            A=c.nu*np.eye(N)+T; sing=np.linalg.svd(A[1:-1,1:-1],compute_uv=False)
            print(f'{name} N{N} err {err:.1e} it {it} Ub {ub:.4f} S at {pts}: {v.round(3)} maxrise {np.diff(S).max():.3g} smallest sing/nu {sing.min()/c.nu:.2f} cond {sing.max()/sing.min():.2e}',flush=True)
            if last is not None: print('   max rel change of S at pts',np.max(np.abs(v/last-1)).round(4))
            last=v; prev=(c.y,S,K)
    g.close()
