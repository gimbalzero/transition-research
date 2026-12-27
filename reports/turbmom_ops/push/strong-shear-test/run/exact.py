"""One draw, or many, of the exact small answer (exact.c). Reading: G on paths and at fixed places, for a wave n0, two nudges across it."""
import numpy as np, ctypes
from base import *
X=lib("exact"); dp=lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); ip=lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
def cross2(k): k=np.asarray(k,float); u=np.eye(3)[np.argmin(np.abs(k))]; a=u-k*(u@k)/(k@k); a/=np.linalg.norm(a); return np.array([a,np.cross(k,a)/np.linalg.norm(k)])
class Setup:
    """everything a draw needs that doesn't depend on the draw"""
    def __init__(s,n0,qn,A,nu,T,nst,nrec,N,held=True,M=16,fld=False):
        s.n0=np.array(n0,np.int32); s.A=np.ascontiguousarray(A,float); s.nu=nu; s.T=T; s.nst=nst; s.ev=nst//nrec; assert nst%nrec==0
        s.N=N; s.K=N//2-2; s.dt=T/nst; s.qn=np.array(qn,np.int32); tq=np.linspace(0,T,4*nst+1); s.Fi=np.ascontiguousarray(Finv(A,tq)); s.t=np.linspace(0,T,2*nst+1)
        nz=(s.qn**2).sum(1)>0; s.g,s.gd=gain(s.qn[nz],A,nu,s.t,held and nz.any()); s.Y=np.broadcast_to(I,(len(qn),2*nst+1,3,3)).copy(); s.Y[nz]=Y(s.qn[nz],A,nu,s.t); s.Y*=s.g[None,:,None,None]
        s.M=M; s.fld=fld; s.Fm=np.ascontiguousarray([np.linalg.inv(x) for x in s.Fi[::4*s.ev]]); s.E=cross2(n0); s.trec=np.linspace(0,T,nrec+1); s.kt=s.n0@s.Fi[::4*s.ev]
    def draw(s,a,mode=0,evw=None,N=None,K=None,a0=None):
        """a (nq,3) complex start amplitudes, a_(-q) = conj a_q. a0: shift of the label grid. returns path (nrec+1,3,3) complex, fixed, edge share, energy of v"""
        nr=s.nst//s.ev+1; v=np.einsum('qtij,qj->tqi',s.Y,a); vq=np.ascontiguousarray(np.stack([v.real,v.imag],2),float); b0=np.ascontiguousarray(np.stack([s.E,0*s.E],1),float)
        out=np.zeros((nr,2,4,3)); ed=np.zeros(nr); ven=np.zeros(nr); lo=np.zeros((nr,2,2,3)); mode=mode|(0 if s.fld else 2); N=N or s.N; K=K or N//2-2; evw=np.full(s.nst+1,-1.) if evw is None else np.ascontiguousarray(evw,float)
        X.run(N,K,s.nst,s.ev,ctypes.c_double(s.dt),ctypes.c_double(s.nu),dp(s.A),dp(s.Fi),len(s.qn),ip(s.qn),dp(vq),2,ip(s.n0),dp(b0),mode,dp(evw),dp(out),dp(ed),dp(ven),s.M,dp(np.zeros(3) if a0 is None else np.array(a0,float)),dp(s.Fm),dp(lo),1,None,None)
        z=out[:,:,[0,2]]+1j*out[:,:,[1,3]]; P=pj(s.kt); s.byfield=np.einsum('tij,tfj,fk->tik',P,z[:,:,0],s.E); w=lo[:,:,0]+1j*lo[:,:,1] if s.M else z[:,:,0]; return np.einsum('tij,tfj,fk->tik',P,w,s.E),np.einsum('tij,tfj,fk->tik',P,z[:,:,1],s.E),ed,ven
def capfield(s,a,rng,W,ng=2):
    """one more field, random and round on all kept waves (every wave the same start average P), read on paths at all waves |n_i|<=W: returns
    <W W^H>-estimates (ages, half set of waves, 3, 3), real, from products of two label grids with own shifts (no aliasing bias)"""
    N=s.N; K=N//2-2; M=s.M; nr=s.nst//s.ev+1; f=np.fft.fftfreq(N,1/N); n=np.stack(np.meshgrid(f,f,f,indexing='ij'),-1); keep=(abs(n).max(-1)<=K)&(abs(n).max(-1)>0)
    z=(rng.normal(size=(N,N,N,3))+1j*rng.normal(size=(N,N,N,3)))/np.sqrt(2); nn=np.where(keep,(n*n).sum(-1),1); b=(z-n*((z*n).sum(-1)/nn)[...,None])*keep[...,None]
    bf=np.ascontiguousarray(np.stack([b.real,b.imag],-1).transpose(3,4,0,1,2)); a0=rng.random((ng,3))*2*np.pi; v=np.einsum('qtij,qj->tqi',s.Y,a); vq=np.ascontiguousarray(np.stack([v.real,v.imag],2),float)
    L=ng*M**3; raw=np.zeros((nr,2,3,L)); lo=np.zeros((nr,1,2,3)); out=np.zeros((nr,1,4,3)); ed=np.zeros(nr); ven=np.zeros(nr); ev=np.full(s.nst+1,-1.); b0=np.zeros((1,2,3))
    X.run(N,K,s.nst,s.ev,ctypes.c_double(s.dt),ctypes.c_double(s.nu),dp(s.A),dp(s.Fi),len(s.qn),ip(s.qn),dp(vq),1,ip(s.n0),dp(b0),2,dp(ev),dp(out),dp(ed),dp(ven),M,dp(a0),dp(s.Fm),dp(lo),ng,dp(raw),dp(bf))
    w=np.fft.fftn((raw[:,0]+1j*raw[:,1]).reshape(nr,3,ng,M,M,M),axes=(3,4,5))/M**3; r=range(-W,W+1); half=np.array([(x,y,q) for x in r for y in r for q in r if (x,y,q)>(0,0,0)]); o=0
    for m in (half,-half):
        g=w[:,:,:,m[:,0]%M,m[:,1]%M,m[:,2]%M]*np.exp(-1j*np.einsum('gi,mi->gm',a0,m.astype(float))); P=pj(np.einsum('mi,tij->tmj',m.astype(float),s.Fi[::4*s.ev])); g=np.einsum('tmij,tjgm->tmgi',P,g)
        c=np.einsum('tmi,tmj->tmij',g[:,:,0],g[:,:,1].conj()).real; o=o+(c+c.transpose(0,1,3,2))/4
    return o,half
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
