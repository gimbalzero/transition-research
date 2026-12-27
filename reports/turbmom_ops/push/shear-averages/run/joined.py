"""Driver of joined.c: nets, frames, linear steps. Box(W) = all box waves |n_i| <= W with the mirror x3 -> -x3; Net(waves) = any list (one of k,-k)."""
import numpy as np, ctypes, itertools, os, subprocess
from scipy.linalg import expm
HERE=os.path.dirname(os.path.abspath(__file__)); TMP=os.environ.get("RSBUILD","/tmp"); D=ctypes.c_double
def lib():
    so=f"{TMP}/joined.so"; src=f"{HERE}/joined.c"
    if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(src):
        subprocess.check_call(["gcc","-O3","-march=native","-ffast-math","-fopenmp","-shared","-fPIC","-w",src,"-o",so,"-lm"])
    return ctypes.CDLL(so)
F=lib(); dp=lambda a:a.ctypes.data_as(ctypes.POINTER(D)); ip=lambda a:a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
def frames(k):
    h=k/np.linalg.norm(k,axis=-1,keepdims=True); u=np.eye(3)[np.abs(h).argmin(-1)]; a=np.cross(h,u); a/=np.linalg.norm(a,axis=-1,keepdims=True); return np.stack([a,np.cross(h,a)],-2)
class Net:
    mirror=False
    def __init__(s,waves):
        s.reps=[tuple(map(float,w)) for w in waves]; s.setup()
    def key(s,n): return tuple(np.round(n,9)+0.)
    def canon(s,n):                                          # representative and flip; -k shares the frame
        best=None
        for f in ((0,1) if s.mirror else (0,)):
            for sg in (1,-1):
                c=(tuple(np.round(sg*np.array([n[0],n[1],-n[2] if f else n[2]]),9)+0.),-f)
                if best is None or c>best: best=c
        return best[0],-best[1]
    def setup(s):
        ix={}; reps=[]
        for w in s.reps:
            c,f=s.canon(w)
            if c not in ix: ix[c]=len(reps); reps.append(c)
        s.nk=len(reps); q=set()
        for c in reps:
            for z in ((1,-1) if s.mirror else (1,)):
                for sg in (1,-1): q.add(tuple(sg*np.array([c[0],c[1],z*c[2]])+0.))
        s.qn=np.array(sorted(q)); s.nw=len(s.qn); qi={s.key(x):i for i,x in enumerate(s.qn)}; cf=[s.canon(x) for x in s.qn]
        s.qr=np.array([ix[c] for c,_ in cf],np.int32); s.qf=np.array([f for _,f in cf],np.int32); s.mult=np.bincount(s.qr,minlength=s.nk)/2.
        s.kn=np.array(reps); s.sm=np.empty((s.nk,s.nw),np.int32); s.sf=np.zeros_like(s.sm); s.xq=np.empty_like(s.sm); memo={}
        for k in range(s.nk):
            for j in range(s.nw):
                m=s.key(s.kn[k]+s.qn[j]); s.xq[k,j]=qi.get(s.key(s.kn[k]-s.qn[j]),-1)
                if max(map(abs,m))<1e-9: s.sm[k,j]=-1; continue
                if m not in memo:
                    c,f=s.canon(m)
                    if c not in ix: ix[c]=len(reps); reps.append(c)
                    memo[m]=(ix[c],f)
                s.sm[k,j],s.sf[k,j]=memo[m]
        s.wn=np.array(reps); s.nr=len(reps)
    def run(s,R0,A,nu,T,J,cap=0,dead=1,sc=1,ev=2,fade=1,nth=4,round_=0,off=0):
        nr=s.nk if dead==2 else s.nr
        A=np.ascontiguousarray(A,float); J1=J+1; dt=T/J; t=np.arange(J1)*dt; Kt=np.ascontiguousarray(np.array([expm(-A.T*x) for x in t])); k=np.einsum('iab,nb->nia',Kt,s.wn[:nr])
        E=np.ascontiguousarray(frames(k)); fine=max(2,int(np.ceil(dt*(2+4*np.abs(A).max())/.02))); h=dt/fine; Eh=expm(-A*h/2); Y=np.empty((nr,J,2,2)); I=np.eye(3)
        L=lambda k:-A+2*k[:,:,None]*(k@A)[:,None,:]/(k*k).sum(-1)[:,None,None]
        for i in range(J):
            y=np.broadcast_to(I,(nr,3,3)); kk=k[:,i]
            for _ in range(fine):
                kh=kk@Eh; k1=kh@Eh; f0,f1,f2=L(kk),L(kh),L(k1); s0,s1,s2=((x*x).sum(-1) for x in (kk,kh,k1)); a=f0@y; b=f1@(y+h/2*a); c=f1@(y+h/2*b); d=f2@(y+h*c)
                y=(y+h/6*(a+2*b+2*c+d))*np.exp(-nu*h*(s0+4*s1+s2)/6)[:,None,None]; kk=k1
            Y[:,i]=np.einsum('nxa,nab,nyb->nxy',E[:,i+1],y,E[:,i])
        Yg=Y.copy()
        if round_:                                   # memory without shear: G only kept perpendicular to k(t), and viscosity
            L0=lambda k:k[:,:,None]*(k@A)[:,None,:]/(k*k).sum(-1)[:,None,None]
            for i in range(J):
                y=np.broadcast_to(I,(nr,3,3)); kk=k[:,i]
                for _ in range(fine):
                    kh=kk@Eh; k1=kh@Eh; f0,f1,f2=L0(kk),L0(kh),L0(k1); s0,s1,s2=((x*x).sum(-1) for x in (kk,kh,k1)); a=f0@y; b=f1@(y+h/2*a); c=f1@(y+h/2*b); d=f2@(y+h*c)
                    y=(y+h/6*(a+2*b+2*c+d))*np.exp(-nu*h*(s0+4*s1+s2)/6)[:,None,None]; kk=k1
                Yg[:,i]=np.einsum('nxa,nab,nyb->nxy',E[:,i+1],y,E[:,i])
        s.E=E; s.t=t; R=np.zeros((s.nk,J1,2,2)); R[:,0]=np.einsum('nxa,nab,nyb->nxy',E[:s.nk,0],np.asarray(R0,float),E[:s.nk,0]); X=np.zeros((J1,s.nk,2,2)); G0=np.zeros((s.nk,J1,2,2)); act=np.zeros((s.nk,J1),np.int32)
        opt=np.array([cap,dead,sc,ev,fade,off],np.int32); s.Ylin=Y; Kt=Kt.copy(); Y=Y.copy(); kn,qn=s.kn.copy(),s.qn.copy()
        F.solve(s.nk,nr,s.nw,J,D(dt),D(nu),dp(A),dp(kn),dp(qn),ip(s.qr),ip(s.qf),ip(s.sm),ip(s.sf),ip(s.xq),dp(Kt),dp(E),dp(Y),dp(Yg),dp(R),dp(X),dp(G0),ip(act),ip(opt),nth)
        s.R=R; s.X=X; s.G0=G0; s.act=act; s.total=(s.mult*np.trace(R[:,0],axis1=1,axis2=2)).sum()     # one of k,-k each, as in the judge's programs
        a,b,c=R[...,0,0],R[...,0,1],R[...,1,1]; s.low=((a+c)/2-np.sqrt((a-c)**2/4+b*b)).T/s.total         # [time, wave]
        return s
    def R3(s): return np.einsum('nixa,nixy,niyb->niab',s.E[:s.nk],s.R,s.E[:s.nk])
class Box(Net):
    mirror=True
    def __init__(s,W): r=range(-W,W+1); s.reps=[n for n in itertools.product(r,r,r) if any(n)]; s.setup()
def shear(S): A=np.zeros((3,3)); A[0,1]=S; return A
