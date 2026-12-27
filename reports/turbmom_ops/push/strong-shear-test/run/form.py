"""Driver of form.c. Choices by name; see plan.md section 2."""
import numpy as np, ctypes, itertools
from base import *
F=lib("form"); F.solve.restype=ctypes.c_long; D=ctypes.c_double
dp=lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_double)); ip=lambda a: a.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
class Form:
    def __init__(s,n0,qn,A,nu,T,J,e,W=5,held=True,nth=4,gfun=None):
        s.gfun=gfun; s.A=np.ascontiguousarray(A,float); s.nu=nu; s.J=J; s.dt=T/J; s.t=np.linspace(0,T,J+1); s.e=e; s.nth=nth; s.qn=np.array(qn,np.int32); s.W=W; n0=np.array(n0,int)
        r=range(-W,W+1); half=lambda n: tuple(n) if tuple(n)>(0,0,0) else tuple(-np.array(n)); net=[half(n0)]+[n for n in itertools.product(r,r,r) if n>(0,0,0) and n!=half(n0)]
        ix={n:i for i,n in enumerate(net)}; s.nk=len(net); sm=np.empty((s.nk,len(qn)),np.int32)
        for k in range(s.nk):
            for j,q in enumerate(s.qn):
                m=tuple(int(x) for x in np.array(net[k])+q)
                if m==(0,0,0): sm[k,j]=-1; continue
                m=half(m)
                if m not in ix: ix[m]=len(net); net.append(m)
                sm[k,j]=ix[m]
        s.sm=sm; s.sq=np.array([ix[half(q)] for q in s.qn],np.int32); s.wn=np.array(net,float); s.ns=len(net)
        s.prep(held)
    def prep(s,held):
        A,nu,T,J,e=s.A,s.nu,s.t[-1],s.J,s.e; J1=J+1
        Fi=Finv(A,s.t); s.Kt=np.ascontiguousarray(Fi.transpose(0,2,1))
        # step motion and linear answers GL[n][i][9][s] = Y(t_i<-t_s) P(s)
        s.Yst=np.empty((s.ns,J,3,3)); s.GL=np.zeros((s.ns,J1,9,J1))
        s.qf=np.array(s.qn,float,order='C'); k=np.einsum('iab,nb->nia',s.Kt,s.wn); P=pj(k); fine=max(2,int(np.ceil(s.dt*(2+4*np.abs(A).max())/.02))); h=s.dt/fine; E=expm(-s.A*h/2)
        for i in range(J):
            y=np.broadcast_to(I,(s.ns,3,3)).copy(); kk=k[:,i]
            for _ in range(fine):
                kh=kk@E;k1=kh@E;f0,f1,f2=(Lop(x,s.A,0) for x in (kk,kh,k1)); s0,s1,s2=((x*x).sum(-1) for x in (kk,kh,k1)); a=f0@y;b=f1@(y+h/2*a);c=f1@(y+h/2*b);d=f2@(y+h*c)
                y=(y+h/6*(a+2*b+2*c+d))*np.exp(-nu*h*(s0+4*s1+s2)/6)[:,None,None]; kk=k1
            s.Yst[:,i]=y
        g=np.zeros((s.ns,J1,3,3))
        for i in range(J1):
            if i: g=np.einsum('nab,nsbc->nsac',s.Yst[:,i-1],g)
            g[:,i]=P[:,i]; s.GL[:,i,:,:i+1]=g[:,:i+1].reshape(s.ns,i+1,9).transpose(0,2,1)
        # partners as given: C_q(t,r) = g(t)g(r) Y(t) e P Y(r)^T; cumulated C K-matrix on a fine grid
        fq=8; tf=np.linspace(0,T,J*fq+1); gf,_=gain(s.qn,A,nu,tf,held); s.gg,s.gd=gain(s.qn,A,nu,s.t,held)
        if s.gfun: gf=s.gfun(tf)[0]; s.gg,s.gd=s.gfun(s.t)
        V=Y(s.qn,A,nu,tf)@pj(s.qn)[:,None]*gf[None,:,None,None]; Vc=V[:,::fq]
        s.C0=np.ascontiguousarray(np.reshape(e,(-1,1,1,1,1))*np.einsum('qtij,qrkj->qtrik',Vc,Vc)); Kf=Finv(A,tf).transpose(0,2,1); w=np.einsum('qrkj,rkl->qrjl',V,Kf); hf=tf[1]
        cum=np.zeros((len(s.qn),J1,3,3))
        for i in range(J): x=w[:,i*fq:(i+1)*fq+1]; cum[:,i+1]=cum[:,i]+hf/3*(x[:,0]+4*x[:,1:-1:2].sum(1)+2*x[:,2:-1:2].sum(1)+x[:,-1])
        s.M0=np.ascontiguousarray(np.reshape(e,(-1,1,1,1,1))*np.einsum('qtij,qxjl->qtxil',Vc,cum)); s.Rq=np.ascontiguousarray(np.einsum('qttij->qtij',s.C0))
    def run(s,Gk=1,GmS=1,Gmj=1,pS=0,ph=0,sc=1,h=1,Rk=None,ev=2,full=False,dead=0):
        G=s.GL.copy(); f=np.array([Gk,GmS,Gmj,pS,ph,sc,h,Rk is not None,ev,dead],np.int32); Rk=np.zeros(1) if Rk is None else np.ascontiguousarray(Rk,float)
        s.ncap=F.solve(s.ns,s.nk,len(s.qn),s.J,D(s.dt),D(s.nu),dp(s.A),dp(s.wn),dp(s.qf),ip(s.sm),ip(s.sq),dp(s.Kt),dp(s.gd),dp(s.gg),dp(s.Yst),dp(s.GL),dp(G),dp(s.C0),dp(s.M0),dp(s.Rq),dp(Rk),ip(f),s.nth)
        return G if full else G[0,:,:,0].reshape(-1,3,3)
class Loose(Form):
    """any partners (not on the box), one solved wave; bent swirls move linearly. For checks at second order"""
    def __init__(s,k0,q,A,nu,T,J,e,held=False,nth=4):
        q=np.array(q,float); s.gfun=None; s.A=np.ascontiguousarray(A,float); s.nu=nu; s.J=J; s.dt=T/J; s.t=np.linspace(0,T,J+1); s.e=np.asarray(e,float); s.nth=nth; s.qn=q; s.nk=1; s.ns=1+2*len(q)
        s.wn=np.concatenate([[k0],k0+q,q]); s.sm=np.arange(1,1+len(q),dtype=np.int32)[None].copy(); s.sq=np.arange(1+len(q),1+2*len(q),dtype=np.int32)
        z=np.abs(k0+q).max(1)<1e-9; s.sm[0,z]=-1; s.wn[1:1+len(q)][z]=1; s.prep(held)
CH={"".join(map(str,c)):dict(Gk=c[0],GmS=c[1],Gmj=c[2],pS=c[3]) for c in itertools.product((1,0),repeat=4)}   # G_k inside, G_m in S, G_m in j, partners in S,Z
