# F5 operator on prescribed two-wall profiles of S and K (no solve): where is the stress zero against where S is zero
import numpy as np
from scipy.optimize import brentq
nu=1/2000.; H=2.0; a,A=0.268,56.8; ct=0.312/a
s=np.linspace(-1,1,81); W=1-s*s; W/=W.sum()
def profiles(u1,u2):
    k=0.41
    Af=lambda y: u1/(k*y+nu/u1)-u2/(k*(H-y)+nu/u2)
    return {'two logs':Af,'with wake':lambda y: Af(y)-0.6*(u1*y/H**2-u2*(H-y)/H**2),'fuller core':lambda y: Af(y)*(1+0.3*np.sin(np.pi*y/H)**2)}
def Kf(y,u1,u2,cK):
    w=y/H; damp=(1-np.exp(-y*u1/nu/10))**2*(1-np.exp(-(H-y)*u2/nu/10))**2
    return cK*(u1**2*(1-w)+u2**2*w)*damp
def solve_r(y0,d0,S,K0):
    r=np.linspace(2e-3,1,400)[None,:]*d0[:,None]
    V=S(y0[:,None,None]+r[:,:,None]*s[None,None,:]); M2=(V**2)@W; Sm=V@W
    g=1/d0[:,None]**2+M2/(ct**2*K0[:,None])-1/r**2
    pos=g>0; j=np.argmax(pos,1); j[~pos.any(1)]=r.shape[1]-1; i=np.arange(len(y0)); jm=np.maximum(j-1,0)
    dg=g[i,j]-g[i,jm]; wt=np.clip(np.where(j>0,-g[i,jm]/np.where(dg==0,1,dg),1),0,1)
    return r[i,jm]+wt*(r[i,j]-r[i,jm]), Sm[i,jm]+wt*(Sm[i,j]-Sm[i,jm])
def zero(u1,u2,S,cK,n):
    y0=np.linspace(1e-5,H-1e-5,n); d0=np.minimum(y0,H-y0); K0=Kf(y0,u1,u2,cK)
    rad=np.empty(n);Sm=np.empty(n)
    for c in range(0,n,500): rad[c:c+500],Sm[c:c+500]=solve_r(y0[c:c+500],d0[c:c+500],S,K0[c:c+500])
    F=a*rad*np.sqrt(K0)*(1-np.exp(-np.sqrt(K0)*d0/nu/A))*Sm; w=np.gradient(y0)
    def tau(y):
        z=(y-y0)/rad; m=np.abs(z)<1
        return np.sum(0.75*(1-z[m]**2)/rad[m]*F[m]*w[m])
    ym=brentq(S,0.2,H-0.05)
    return ym, brentq(tau,ym-0.45,min(ym+0.45,H-0.02),xtol=1e-7)
for ratio in [4,2]:
    u1,u2=1.0,1/np.sqrt(ratio)
    for pn,S in profiles(u1,u2).items():
        for cK in [2,3.3,5]:
            ym,z=zero(u1,u2,S,cK,3000); _,z2=zero(u1,u2,S,cK,6000) if cK==3.3 else (0,z)
            print(f'ratio {ratio} {pn} cK {cK}: ym/H {ym/H:.3f} Delta/H {(z-ym)/H:+.4f}'+(f' (finer {(z2-ym)/H:+.4f})' if cK==3.3 else ''),flush=True)
