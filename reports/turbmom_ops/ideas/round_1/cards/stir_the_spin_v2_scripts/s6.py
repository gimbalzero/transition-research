import numpy as np, sys, time
sys.path.insert(0,'/home/user/transition-research/tools')
from b1d_row_guard import RowGuard
S_=np.linspace(-1,1,61); W_=1-S_**2; W_/=W_.sum()
A1,CT,A=0.268,0.312/0.268,56.8
PE=1.55
def grid(N,Re):
    b=np.arcsinh(Re/8.0); s=np.linspace(0,1,N); return np.sinh(b*s)/np.sinh(b)
class Chan:
    def __init__(s,Re,N,a1=A1,ct=CT,A_=A,NR=48,sig=1.0):
        s.Re=Re;s.nu=1/Re;s.y=grid(N,Re);y=s.y;s.a1=a1;s.ct=ct;s.A=A_;s.sig=sig;s.N=N
        s.Ce=a1*ct**2/PE
        s.ye=np.concatenate([y,2-y[::-1][1:]]); s.y0=s.ye[1:-1]; s.d0=np.minimum(s.y0,2-s.y0)
        s.w=np.gradient(s.ye)[1:-1]
        fr=np.geomspace(2e-2,1.0,NR); s.r=fr[None,:]*s.d0[:,None]
        X=s.y0[:,None,None]+s.r[:,:,None]*S_[None,None,:]
        s.I=np.clip(np.searchsorted(s.ye,X)-1,0,len(s.ye)-2); s.T=(X-s.ye[s.I])/(s.ye[s.I+1]-s.ye[s.I])
        s.tau_tot=1-y
    def ball(s,S,K):
        Se=np.concatenate([S,-S[::-1][1:]]); Ke=np.concatenate([K,K[::-1][1:]])[1:-1]
        V=Se[s.I]*(1-s.T)+Se[s.I+1]*s.T
        M2=(V**2)@W_; Sm=V@W_; k0=np.maximum(Ke,1e-14)
        r=s.r; g=1/s.d0[:,None]**2+M2/(s.ct**2*k0[:,None])-1/r**2
        pos=g>0; j=np.argmax(pos,axis=1); none=~pos.any(axis=1); j[none]=r.shape[1]-1
        n=len(s.y0); i=np.arange(n); jm=np.maximum(j-1,0)
        dg=g[i,j]-g[i,jm]; wt=np.where((j>0)&(~none),-g[i,jm]/np.where(dg==0,1,dg),1.0)
        wt=np.clip(wt,0,1)
        rad=r[i,jm]+wt*(r[i,j]-r[i,jm]); Smr=Sm[i,jm]+wt*(Sm[i,j]-Sm[i,jm])
        sk=np.sqrt(k0); f=1-np.exp(-sk*s.d0/s.nu/s.A)
        nt=s.a1*rad*sk*f
        return rad,nt,Smr,k0
    def stress(s,rad,F):
        z=(s.y[:,None]-s.y0[None,:])/rad[None,:]
        G=np.where(np.abs(z)<1,(1-z**2),0.0)
        # normalise every ball to unit weight over the full gap (conservative)
        ze=(s.ye[1:-1,None]-s.y0[None,:])/rad[None,:]
        Ge=np.where(np.abs(ze)<1,(1-ze**2),0.0)
        norm=(s.w[:,None]*Ge).sum(axis=0); norm=np.where(norm<=0,1,norm)
        return (G/norm[None,:])@(F*s.w)
    def unpack(s,x):
        N=s.N
        S=np.concatenate([[s.Re],x[:N-2],[0.0]]); K=np.concatenate([[0.0],x[N-2:]**2])
        return S,K
    def res(s,x):
        N=s.N;y=s.y;nu=s.nu
        S,K=s.unpack(x); rad,nt,Sm,k0=s.ball(S,K); tau=s.stress(rad,nt*Sm)
        r1=(nu*S+tau-s.tau_tot)[1:N-1]
        half=N-1
        rn=np.concatenate([rad[:N-1],[rad[N-2]]]) if False else None
        ntn=np.concatenate([[0.0],nt[:N-1]]); radn=np.concatenate([[1.0],rad[:N-1]])
        P=np.maximum(tau,0)*S if False else tau*S
        hm=np.diff(y)
        up=np.zeros(N); flux=(nu+s.sig*0.5*(ntn[1:]+ntn[:-1]))*np.diff(K)/hm
        dif=np.zeros(N-1); dif[:-1]=(flux[1:]-flux[:-1])/(0.5*(hm[1:]+hm[:-1])); dif[-1]=(0-flux[-1])/(0.5*hm[-1])
        sink=s.Ce*K[1:]**1.5/radn[1:]+2*nu*K[1:]/np.minimum(y[1:],1)**2
        r2=(P[1:]-sink+dif)/(1+np.abs(P[1:])+sink)
        return np.concatenate([r1,r2])
    def guess(s):
        y=s.y; S=np.minimum(s.Re,1/(0.41*np.maximum(y,1e-9)))*(1-y)
        K=3.5*np.minimum(1,(y*s.Re/15)**2)*(1-0.7*y)
        return np.concatenate([S[1:-1],np.sqrt(K[1:])])
    def summary(s,x):
        S,K=s.unpack(x); U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(s.y))])
        return np.trapezoid(U,s.y),U[-1],S,K
def newton(res,x,tol=1e-8,maxit=80,verbose=False):
    lam=1e-3; r=res(x); n=len(x)
    for it in range(maxit):
        if np.max(np.abs(r))<tol: break
        J=np.empty((len(r),n))
        for j in range(n):
            h=1e-7*max(1,abs(x[j])); xp=x.copy(); xp[j]+=h; J[:,j]=(res(xp)-r)/h
        sc=np.linalg.norm(J,axis=0)+1e-12; Js=J/sc
        while True:
            dx=np.linalg.solve(Js.T@Js+lam*np.eye(n),-Js.T@r)/sc
            rn=res(x+dx)
            if np.linalg.norm(rn)<np.linalg.norm(r): x=x+dx; r=rn; lam=max(lam/8,1e-12); break
            lam*=8
            if lam>1e9: return x,np.max(np.abs(r)),it
        if verbose: print(it,np.max(np.abs(r)),lam,flush=True)
    return x,np.max(np.abs(r)),it
def solve_chan(Re,Ns=(61,91,121),guard=None,**kw):
    prev=None;out=[]
    for N in Ns:
        c=Chan(Re,N,**kw)
        if prev is None: x=c.guess()
        else:
            yp,S,K=prev; x=np.concatenate([np.interp(c.y,yp,S)[1:-1],np.sqrt(np.interp(c.y,yp,K)[1:])])
        with guard.solve("plane",Re_tau=Re) as s:
            t=time.time(); x,e,it=newton(c.res,x); ub,uc,S,K=c.summary(x); s.result(Re_tau=Re,Re_b=ub*Re)
        d=np.diff(S)
        print(f'F5 chan Re{Re} N{N} resid {e:.1e} it {it} Ub_int {ub:.4f} Kmax {K.max():.3f} K(h) {K[-1]:.3f} largest rise of S {d.max():.3g} at y/h {c.y[np.argmax(d)]:.3f} t={time.time()-t:.0f}s',flush=True)
        prev=(c.y,S,K);out.append((c,x,ub))
    return out
if __name__=='__main__':
    g=RowGuard("freya-F5")
    solve_chan(750,(61,91),guard=g)
    g.close()
