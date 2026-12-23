import numpy as np, sys, time
from scipy.linalg import solve_banded
from s6 import Chan, grid, RowGuard, S_, W_
def gather(c,rad):
    n=len(c.y0); N=c.N; ne=len(c.ye)
    X=c.y0[:,None]+rad[:,None]*S_[None,:]
    I=np.clip(np.searchsorted(c.ye,X)-1,0,ne-2); T=(X-c.ye[I])/(c.ye[I+1]-c.ye[I])
    M=np.zeros((n,ne)); rows=np.repeat(np.arange(n)[:,None],len(S_),1)
    np.add.at(M,(rows,I),(1-T)*W_); np.add.at(M,(rows,I+1),T*W_)
    Mh=M[:,:N].copy(); Mh[:,:N-1]-=M[:,::-1][:,:N-1]       # odd mirror of S
    return Mh
def operator(c,rad,nt):
    M=gather(c,rad)
    qf=np.zeros(len(c.ye)); h=np.diff(c.ye); qf[:-1]+=h/2; qf[1:]+=h/2
    q=qf[:c.N].copy(); q[-1]=qf[c.N-1]/2
    T=(M.T@((c.w*nt)[:,None]*M))/(2*q[:,None]); return T,M
REPAIR=True
def kstep(c,K,nt,rad,P,dt):
    N=c.N;y=c.y;nu=c.nu
    ntn=np.concatenate([[0.0],nt[:N-1]]); radn=np.concatenate([[1.0],rad[:N-1]])
    ab=np.zeros((3,N));rhs=np.zeros(N)
    for i in range(1,N):
        hm=y[i]-y[i-1]; hp=y[i+1]-y[i] if i<N-1 else hm
        am=(nu+0.5*(ntn[i]+ntn[i-1]))/hm/(0.5*(hm+hp))
        ap=0 if i==N-1 else (nu+0.5*(ntn[i]+ntn[i+1]))/hp/(0.5*(hm+hp))
        sink=c.Ce*np.sqrt(K[i])/radn[i]*(1-np.exp(-np.sqrt(K[i])*min(y[i],1)/nu/115.1))+2*nu/y[i]**2 if REPAIR else c.Ce*np.sqrt(K[i])/radn[i]+2*nu/y[i]**2
        if P[i]<0: sink+=-P[i]/max(K[i],1e-10)
        ab[1,i]=1/dt+am+ap+sink; ab[2,i-1]=-am
        if i<N-1: ab[0,i+1]=-ap
        rhs[i]=K[i]/dt+max(P[i],0)
    ab[1,0]=1
    return solve_banded((1,1),ab,rhs)
def picard(c,S=None,K=None,iters=4000,om=0.2,dt=0.5,tol=1e-7):
    y=c.y
    if S is None:
        x=c.guess(); S,K=c.unpack(x)
    rad_old=None
    for it in range(iters):
        rad,nt,Sm,k0=c.ball(S,K)
        if rad_old is not None: rad=rad_old+0.5*(rad-rad_old); sk=np.sqrt(k0); nt=c.a1*rad*sk*(1-np.exp(-sk*c.d0/c.nu/c.A))
        rad_old=rad
        T,M=operator(c,rad,nt)
        Aop=c.nu*np.eye(c.N)+T; rhs=c.tau_tot.copy()
        Aop[0,:]=0;Aop[0,0]=1;rhs[0]=c.Re
        Aop[-1,:]=0;Aop[-1,-1]=1;rhs[-1]=0
        Sn=np.linalg.solve(Aop,rhs)
        tau=T@Sn
        Kn=kstep(c,K,nt,rad,tau*Sn,dt)
        err=max(np.max(np.abs(Sn-S)/(1+np.abs(S))),np.max(np.abs(Kn-K)))
        S=S+om*(Sn-S); K=Kn
        if err<tol: break
    return S,K,err,it,rad,nt
def run(c_kw,Re,Ns,g,label='F5',**pk):
    prev=None;res=[]
    for N in Ns:
        c=Chan(Re,N,**c_kw); S=K=None
        if prev is not None: S=np.interp(c.y,prev[0],prev[1]); K=np.interp(c.y,prev[0],prev[2])
        with g.solve("plane",Re_tau=Re) as s:
            t=time.time(); S,K,err,it,rad,nt=picard(c,S,K,**pk)
            U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(c.y))]); ub=np.trapezoid(U,c.y)
            s.result(Re_tau=Re,Re_b=ub*Re)
        d=np.diff(S)
        print(f'{label} Re{Re} N{N} err {err:.1e} it {it} Ub_int {ub:.4f} Kmax {K.max():.3f} K(h) {K[-1]:.3f} S(.5) {np.interp(.5,c.y,S):.3f} rise {d.max():.3g}@{c.y[np.argmax(d)]:.2f} t={time.time()-t:.0f}s',flush=True)
        prev=(c.y,S,K);res.append((c.y,S,K,ub))
    return res
if __name__=='__main__':
    g=RowGuard("freya-F5p")
    run({},750,(61,121),g)
    g.close()
