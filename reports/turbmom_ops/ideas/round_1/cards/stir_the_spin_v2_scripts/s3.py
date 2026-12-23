import numpy as np, sys
from solve import grid, d_of, D1mat, summary, solve_F1, RowGuard
KAP,A,CR,CE=0.2158,60.71,0.3459,0.066
def make(Re,N,cR=CR):
    nu=1/Re;y=grid(N,Re);d=d_of(y);D=D1mat(y);D[-1,:]=0;h=y[-1]-y[-2];D[-1,-2]=-1/h;D[-1,-1]=1/h;tau=1-y
    def parts(x):
        S=np.append(x[:N-1],0.0); k=np.concatenate([[0],x[N-1:]**2])   # x2 = sqrt k >= 0
        sk=np.sqrt(k+1e-30); S2=D@S
        l=np.ones(N); l[1:]=1/np.sqrt(1/(KAP*d[1:])**2+np.abs(S2[1:])/(cR**2*sk[1:]))
        nt=(1-np.exp(-sk*d*Re/A))*sk*l; nt[0]=0
        return S,k,sk,l,nt
    def res(x):
        S,k,sk,l,nt=parts(x)
        r1=(nu*S+nt*S-tau)[:N-1]
        r2=np.zeros(N-1)
        for i in range(1,N):
            hm=y[i]-y[i-1]; hp=y[i+1]-y[i] if i<N-1 else hm
            up=0 if i==N-1 else (nu+0.5*(nt[i]+nt[i+1]))*(k[i+1]-k[i])/hp
            dif=(up-(nu+0.5*(nt[i]+nt[i-1]))*(k[i]-k[i-1])/hm)/(0.5*(hm+hp))
            sink=CE*sk[i]*k[i]/l[i]+2*nu*k[i]/d[i]**2
            r2[i-1]=(nt[i]*S[i]**2-sink+dif)/(1+nt[i]*S[i]**2+sink)
        return np.concatenate([r1,r2])
    return y,res,parts
def newton(res,x,tol=1e-9,maxit=300):
    lam=1e-2; r=res(x); n=len(x)
    for it in range(maxit):
        J=np.empty((len(r),n))
        for j in range(n):
            h=1e-7*max(1,abs(x[j])); xp=x.copy(); xp[j]+=h; J[:,j]=(res(xp)-r)/h
        sc=np.linalg.norm(J,axis=0)+1e-12
        dx=np.linalg.solve((J/sc).T@(J/sc)+lam*np.eye(n),-(J/sc).T@r)/sc
        rn=res(x+dx)
        if np.linalg.norm(rn)<np.linalg.norm(r): x=x+dx; r=rn; lam=max(lam/5,1e-12)
        else: lam*=10
        if np.max(np.abs(r))<tol or lam>1e8: break
    return x,np.max(np.abs(r)),it
def solve(Re,N,cR=CR,x0=None,y0=None):
    y,res,parts=make(Re,N,cR)
    if x0 is None:
        S=np.minimum(Re,1/(0.41*np.maximum(y,1e-9)))*(1-y); k=3.5*np.minimum(1,(y*Re/15)**2)*(1-0.7*y)
        x0=np.concatenate([S[:-1],np.sqrt(k[1:])])
    x,e,it=newton(res,x0.copy())
    S,k,sk,l,nt=parts(x); return y,S,k,nt,e,it,x
if __name__=='__main__':
    g=RowGuard("freya-F2b")
    for Re in [750]:
        prev=None
        for N in [81,121,181]:
            x0=None
            if prev is not None:
                yp,Sp,kp=prev; yy=grid(N,Re); x0=np.concatenate([np.interp(yy,yp,Sp)[:-1],np.sqrt(np.interp(yy,yp,kp)[1:])])
            with g.solve("plane",Re_tau=Re) as s:
                y,S,k,nt,e,it,x=solve(Re,N,x0=x0);ub,uc,u,um,w=summary(y,S,Re)
                s.result(Re_tau=Re,Re_b=ub*Re)
            i=np.where(np.diff(S)>0)[0]
            print(f'F2 {Re} N{N} resid {e:.1e} it {it} Ub_int {ub:.4f} kmax {k.max():.3f} nu_t centre {nt[-1]:.4f} increases {len(i)} size {np.diff(S)[i].max() if len(i) else 0:.3g}',flush=True)
            prev=(y,S,k)
    g.close()
