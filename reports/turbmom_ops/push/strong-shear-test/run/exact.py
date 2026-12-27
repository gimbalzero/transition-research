"""One draw, or many, of the exact small answer (exact.c). Reading: G on paths and at fixed places, for a wave n0, two nudges across it."""
import numpy as np, ctypes
from base import *
X=lib("exact"); dp=lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); ip=lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
def cross2(k): k=np.asarray(k,float); u=np.eye(3)[np.argmin(np.abs(k))]; a=u-k*(u@k)/(k@k); a/=np.linalg.norm(a); return np.array([a,np.cross(k,a)/np.linalg.norm(k)])
class Setup:
    """everything a draw needs that doesn't depend on the draw"""
    def __init__(s,n0,qn,A,nu,T,nst,nrec,N,held=True,U0=None):
        s.n0=np.array(n0,np.int32); s.A=np.ascontiguousarray(A,float); s.nu=nu; s.T=T; s.nst=nst; s.ev=nst//nrec; assert nst%nrec==0
        s.N=N; s.K=N//2-2; s.dt=T/nst; s.qn=np.array(qn,np.int32); tq=np.linspace(0,T,4*nst+1); s.Fi=np.ascontiguousarray(Finv(A,tq)); s.t=np.linspace(0,T,2*nst+1)
        nz=(s.qn**2).sum(1)>0; s.g,s.gd=gain(s.qn[nz],A,nu,s.t,held and nz.any()); s.Y=np.broadcast_to(I,(len(qn),2*nst+1,3,3)).copy(); s.Y[nz]=Y(s.qn[nz],A,nu,s.t); s.Y*=s.g[None,:,None,None]
        s.E=cross2(n0); s.trec=np.linspace(0,T,nrec+1); s.kt=s.n0@s.Fi[::4*s.ev]
    def draw(s,a,mode=0,evw=None,N=None,K=None):
        """a (nq,3) complex start amplitudes, a_(-q) = conj a_q. returns path (nrec+1,3,3) complex, fixed, edge share, energy of v"""
        nr=s.nst//s.ev+1; v=np.einsum('qtij,qj->tqi',s.Y,a); vq=np.ascontiguousarray(np.stack([v.real,v.imag],2),float); b0=np.ascontiguousarray(np.stack([s.E,0*s.E],1),float)
        out=np.zeros((nr,2,4,3)); ed=np.zeros(nr); ven=np.zeros(nr); N=N or s.N; K=K or N//2-2; evw=np.full(s.nst+1,-1.) if evw is None else np.ascontiguousarray(evw,float)
        X.run(N,K,s.nst,s.ev,ctypes.c_double(s.dt),ctypes.c_double(s.nu),dp(s.A),dp(s.Fi),len(s.qn),ip(s.qn),dp(vq),2,ip(s.n0),dp(b0),mode,dp(evw),dp(out),dp(ed),dp(ven))
        z=out[:,:,[0,2]]+1j*out[:,:,[1,3]]; P=pj(s.kt); return np.einsum('tij,tfj,fk->tik',P,z[:,:,0],s.E),np.einsum('tij,tfj,fk->tik',P,z[:,:,1],s.E),ed,ven
def amps(qn,e,rng,fixed=False):
    """Gaussian round start: <a a^H> = e P_q; fixed: same average, every |a| the same, only phase and direction drawn (linear polarisation)"""
    a=np.zeros((len(qn),3),complex); ix={tuple(q):i for i,q in enumerate(qn)}
    for i,q in enumerate(qn):
        j=ix[tuple(-q)]
        if j<=i: continue
        E=cross2(q)
        if fixed: th,ph=rng.random(2)*2*np.pi; c=np.sqrt(2*e)*np.exp(1j*ph)*np.array([np.cos(th),np.sin(th)])
        else: c=np.sqrt(e/2)*(rng.normal(size=2)+1j*rng.normal(size=2))
        a[i]=c@E; a[j]=a[i].conj()
    return a
