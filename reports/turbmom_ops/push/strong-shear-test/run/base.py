"""Shared by the exact program and the form program (Gislind): waves moving with U, partners' linear motion Y_q, the known g(t), strength."""
import numpy as np, ctypes, os, subprocess
from scipy.linalg import expm
I=np.eye(3); HERE=os.path.dirname(os.path.abspath(__file__)); TMP=os.environ.get("SSBUILD","/tmp/claude-0/s/035483195822/scratchpad")
def lib(name):
    so=f"{TMP}/{name}.so"; src=f"{HERE}/{name}.c"
    if not os.path.exists(src): src+=".txt"
    if not os.path.exists(so) or os.path.getmtime(so)<os.path.getmtime(src):
        subprocess.check_call(["gcc","-O3","-march=native","-ffast-math","-fopenmp","-shared","-fPIC","-w","-x","c",src,"-o",so+str(os.getpid()),"-lm"]); os.replace(so+str(os.getpid()),so)
    return ctypes.CDLL(so)
def pj(k): k=np.asarray(k,float); return I-k[...,:,None]*k[...,None,:]/(k*k).sum(-1)[...,None,None]
def shear(S): A=np.zeros((3,3)); A[0,1]=S; return A
def Finv(A,t): return np.array([expm(-A*x) for x in np.atleast_1d(t)])
def waves(n2max): r=range(-3,4); return np.array([(a,b,c) for a in r for b in r for c in r if 0<a*a+b*b+c*c<=n2max])
def Lop(k,A,nu): k2=(k*k).sum(-1)[...,None,None]; return -A+2*k[...,:,None]*(k@A)[...,None,:]/k2-nu*k2*I
def Y(ns,A,nu,t,sub=None):
    """linear motion of waves ns (n,3) on the time grid t: Y[n,i] from t[0] to t[i] (RK4, fine steps, viscosity by exact factor)"""
    ns=np.asarray(ns,float); dt=t[1]-t[0]; sub=sub or max(4,int(np.ceil(dt*(2+4*np.abs(A).max())/.04))); h=dt/sub; out=np.empty((len(ns),len(t),3,3)); y=np.broadcast_to(I,(len(ns),3,3)).copy(); out[:,0]=y
    if A.any():
        E=expm(-A*h/2); F=expm(-A*t[0]); k=ns@F
        for i in range(1,len(t)):
            for _ in range(sub):
                kh=k@E; k1=kh@E; f0,f1,f2=(Lop(x,A,0) for x in (k,kh,k1)); s0,s1,s2=((x*x).sum(-1) for x in (k,kh,k1))
                a=f0@y; b=f1@(y+h/2*a); c=f1@(y+h/2*b); d=f2@(y+h*c); y=(y+h/6*(a+2*b+2*c+d))*np.exp(-nu*h*(s0+4*s1+s2)/6)[:,None,None]; k=k1
            out[:,i]=y
    else:
        for i in range(1,len(t)): out[:,i]=I*np.exp(-nu*(t[i]-t[0])*(ns**2).sum(-1))[:,None,None]
    return out
def gain(qn,A,nu,t,held=True):
    """g(t) holding the partners' total energy (round, equal at birth), and g'/g"""
    if not held: return np.ones(len(t)),np.zeros(len(t))
    Yq=Y(qn,A,nu,t)@pj(qn)[:,None]; E=(Yq**2).sum((0,2,3)); g=np.sqrt(E[0]/E); Fi=Finv(A,t); d=np.zeros(len(t))
    for i in range(len(t)): L=Lop(qn@Fi[i],A,nu); d[i]=-np.einsum('qij,qjk,qik',L,Yq[:,i],Yq[:,i])/E[i]
    return g,d
def strength(k0,qn,loss=2.):
    """energy e per wave (R_q = e P_q) so that half the trace of the first loss, dG/dt = -sigma t G, summed over waves, is `loss`"""
    k0=np.asarray(k0,float); s=0
    for q in qn:
        m=k0+q
        if m@m==0: continue
        p=pj(k0)@q; s+=2*(k0@pj(q)@k0)*(p@p)/(m@m)/2
    return loss/s
