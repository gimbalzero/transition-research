# carried ball in a pipe (radius 1, u_tau 1, nu=1/R+). y = 1 - rho. Ball of radius r <= y; chord weighting over the cross section.
import numpy as np, sys, time
from scipy.linalg import solve_banded
sys.path.insert(0,'/home/user/transition-research/tools')
from b1d_row_guard import RowGuard
a,A=0.268,56.8; ct=0.312/a; Ce=a*ct**2/1.55
def grid(N,Re):
    b=np.arcsinh(Re/8.0); s=np.linspace(0,1,N); return np.sinh(b*s)/np.sinh(b)
def quad(nr,nth):
    # points in the unit disk with weight chord*area, normalised
    x,w=np.polynomial.legendre.leggauss(nr); t=0.5*(x+1)*np.pi/2; wt=w*np.pi/4    # rad = sin t removes the edge root
    rad=np.sin(t); wr=wt*np.cos(t)*rad*np.cos(t)
    th=(np.arange(nth)+0.5)*np.pi/nth
    X=(rad[:,None]*np.cos(th[None,:])).ravel(); Yy=(rad[:,None]*np.sin(th[None,:])).ravel(); W=np.repeat(wr[:,None],nth,1).ravel()
    return X,Yy,W/W.sum()
def solve(Re,N,NR=40,nq=(20,24),iters=1500,tol=2e-7,om=0.2,dt=0.5,verbose=False,init=None):
    nu=1/Re; y=grid(N,Re); rho=1-y
    X,Yy,W=quad(*nq)
    c=np.arange(N-1,0,-1)           # centres: every node off the wall, ordered; rho0 = 1-y
    y0=y[1:]; r0=1-y0; d=y0
    r0=np.maximum(r0,1e-9)
    fr=np.geomspace(2e-2,1,NR); rt=fr[None,:]*d[:,None]       # trial radii
    n=N-1
    # gather tables: rows (centre, radius) -> linear weights on nodal S
    px=r0[:,None,None]+rt[:,:,None]*X[None,None,:]; py=rt[:,:,None]*Yy[None,None,:]
    pr=np.sqrt(px**2+py**2); cos=np.where(pr>0,px/np.maximum(pr,1e-300),0)
    ye=np.clip(1-pr,0,1)
    I=np.clip(np.searchsorted(y,ye)-1,0,N-2); T=(ye-y[I])/(y[I+1]-y[I])
    I=I.astype(np.int32)
    # node areas
    h=np.diff(y); q=np.zeros(N); q[:-1]+=h/2; q[1:]+=h/2
    area=q*rho; area[-1]=h[-1]**2/8
    carea=area[1:].copy()
    tau_tot=rho.copy()
    S=np.minimum(Re,1/(0.41*np.maximum(y,1e-9)))*(1-y); S[-1]=0
    K=3.5*np.minimum(1,(y*Re/15)**2)*(1-0.7*y); K[0]=0
    if init is not None:
        S=np.interp(y,init[0],init[1]); K=np.interp(y,init[0],init[2]); S[-1]=0; K[0]=0
    rad_old=None
    for it in range(iters):
        V=S[I]*(1-T)+S[I+1]*T
        M2=(V**2)@W; Sm=(V*cos)@W
        k0=np.maximum(K[1:],1e-14)
        g=1/d[:,None]**2+M2/(ct**2*k0[:,None])-1/rt**2
        pos=g>0; j=np.argmax(pos,1); none=~pos.any(1); j[none]=NR-1; i=np.arange(n); jm=np.maximum(j-1,0)
        dg=g[i,j]-g[i,jm]; wt=np.clip(np.where((j>0)&(~none),-g[i,jm]/np.where(dg==0,1,dg),1.0),0,1)
        rad=rt[i,jm]+wt*(rt[i,j]-rt[i,jm])
        if rad_old is not None: rad=rad_old+0.5*(rad-rad_old)
        rad_old=rad
        # gather matrix at the chosen radius (interpolated between trial radii)
        span=rt[i,j]-rt[i,jm]; w2=np.clip(np.where(span>0,(rad-rt[i,jm])/np.where(span==0,1,span),1.0),0,1)
        Mm=np.zeros((n,N))
        rows=np.repeat(i[:,None],len(W),1)
        for jj,fw in ((jm,1-w2),(j,w2)):
            wq=W[None,:]*cos[i,jj]*fw[:,None]; II=I[i,jj]; TT=T[i,jj]
            np.add.at(Mm,(rows,II),wq*(1-TT)); np.add.at(Mm,(rows,II+1),wq*TT)
        sk=np.sqrt(k0); nt=a*rad*sk*(1-np.exp(-sk*d/nu/A))
        Top=(Mm.T@((carea*nt)[:,None]*Mm))/area[:,None]
        Aop=nu*np.eye(N)+Top; rhs=tau_tot.copy()
        Aop[0,:]=0;Aop[0,0]=1;rhs[0]=Re; Aop[-1,:]=0;Aop[-1,-1]=1;rhs[-1]=0
        Sn=np.linalg.solve(Aop,rhs); tau=Top@Sn; P=tau*Sn
        # K implicit, cylindrical
        ntn=np.r_[0,nt]; radn=np.r_[1,rad]; ab=np.zeros((3,N)); b=np.zeros(N)
        for m in range(1,N):
            hm=y[m]-y[m-1]; hp=y[m+1]-y[m] if m<N-1 else hm
            fm=(nu+0.5*(ntn[m]+ntn[m-1]))*(1-0.5*(y[m]+y[m-1]))/hm
            fp=0 if m==N-1 else (nu+0.5*(ntn[m]+ntn[m+1]))*(1-0.5*(y[m]+y[m+1]))/hp
            am=fm/area[m]; ap=fp/area[m]
            sink=Ce*np.sqrt(K[m])/radn[m]*(1-np.exp(-np.sqrt(K[m])*y[m]/nu/115.1))+2*nu/y[m]**2
            if P[m]<0: sink+=-P[m]/max(K[m],1e-10)
            ab[1,m]=1/dt+am+ap+sink; ab[2,m-1]=-am
            if m<N-1: ab[0,m+1]=-ap
            b[m]=K[m]/dt+max(P[m],0)
        ab[1,0]=1
        Kn=solve_banded((1,1),ab,b)
        err=max(np.max(np.abs(Sn-S)/(1+np.abs(S))),np.max(np.abs(Kn-K)))
        S=S+om*(Sn-S); K=Kn
        if verbose and it%100==0: print(it,err,flush=True)
        if err<tol: break
    U=np.r_[0,np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(y))]
    ub=2*np.trapezoid(U*(1-y),y)
    return y,S,K,U,ub,err,it
if __name__=='__main__':
    g=RowGuard("freya-pipe2"); RP=3327.5; prev=None
    yR=[0.01059,0.02481,0.05713,0.1329,0.3107,0.7274]
    for N,nq,om,dt,it_ in [(101,(14,18),0.1,0.2,3000),(121,(16,20),0.1,0.2,3000),(161,(20,24),0.05,0.1,3000)]:
        with g.solve("pipe",Re_b=1.4458e5) as sv:
            y,S,K,U,ub,err,it=solve(RP,N,nq=nq,om=om,dt=dt,iters=it_,init=prev); sv.result(Re_b=2*ub*RP)
        prev=(y,S,K)
        print(f'N{N} err {err:.0e} it {it} U+ {np.interp(yR,y,U).round(2)} centre {U[-1]:.3f} bulk {ub:.3f} maxrise {np.diff(S).max():.3g}',flush=True)
    g.close()
