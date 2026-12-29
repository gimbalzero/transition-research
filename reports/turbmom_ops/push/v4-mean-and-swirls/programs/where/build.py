"""Alberada, exact side only. Real waves between free-slip planes y in 0..pi, given gradient U=S(y-pi/2).
waves: k=(a*al,g*ga), 1<=|k|<=2 (plus an optional slow streak). swirls per wave: t0,t1 (flat), p1 (lifting)."""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
import numpy as np,sys
from math import pi,sqrt
x_,w_=np.polynomial.legendre.leggauss(16);Y=(x_+1)*pi/2;WT=w_/2
def shapes(kx,kz):
    """f[mode,comp,y], df/dy"""
    kk=kx*kx+kz*kz;k=sqrt(kk);f=np.zeros((3,3,16),complex);d=f.copy()
    for a,n in ((0,0),(1,1)):
        c,s=np.cos(n*Y),np.sin(n*Y);f[a,0]=kz/k*c;f[a,2]=-kx/k*c;d[a,0]=-n*kz/k*s;d[a,2]=n*kx/k*s
    c,s=np.cos(Y),np.sin(Y);q=1j/kk
    f[2,1]=s;d[2,1]=c;f[2,0]=q*kx*c;f[2,2]=q*kz*c;d[2,0]=-q*kx*s;d[2,2]=-q*kz*s
    nn=np.sqrt(np.einsum('y,acy->a',WT,abs(f)**2))
    return f/nn[:,None,None],d/nn[:,None,None]
def waves(mx2,mz2):
    al,ga=1/sqrt(mx2),1/sqrt(mz2);o=[]
    A=int(2/al)+1;G=int(2/ga)+1
    for a in range(-A,A+1):
        for g in range(-G,G+1):
            kk=a*a/mx2+g*g/mz2
            if 1-1e-9<=kk<=4+1e-9 and (a>0 or (a==0 and g>0)): o.append((a,g))
    return o,al,ga
class Net: pass
def make(mx2,mz2,nu,S,q,slow=None,sgn=None):
    """q: stirring per swirl on the m=1 set; per swirl here q/(mx mz). slow=(a,g,q0): streak wave, only t0 kept. sgn: seed of scrambled signs"""
    n=Net();hv,al,ga=waves(mx2,mz2);n.slow=None
    if slow: hv=hv+[tuple(slow[:2])];n.slow=len(hv)-1
    n.hv=hv;n.al,n.ga=al,ga;K=len(hv);sig=hv+[(-a,-g) for a,g in hv];n.idx={w:i for i,w in enumerate(sig)}
    F=[];D=[]
    for a,g in hv: f,d=shapes(a*al,g*ga);F.append(f);D.append(d)
    F=F+[f.conj() for f in F];D=D+[d.conj() for d in D];n.F=F
    U=S*(Y-pi/2);n.L=np.zeros((K,3,3),complex);n.uv=np.zeros((K,3,3),complex);n.K2=np.zeros((K,3))
    for i,(a,g) in enumerate(hv):
        kx=a*al;kk=kx*kx+(g*ga)**2;n.K2[i]=[kk,kk+1,kk+1]
        adv=1j*kx*U*F[i];adv=adv.copy();adv[:,0]+=S*F[i][:,1]
        n.L[i]=-np.einsum('y,acy,bcy->ab',WT,F[i].conj(),adv)-nu*np.diag(n.K2[i])
        n.uv[i]=np.einsum('y,ay,by->ab',WT,F[i][:,0],F[i][:,1].conj())     # <uv>=sum_k 2Re sum_ab uv_ab R_ab, R_ab=<u_a u_b*>
    rng=np.random.default_rng(sgn) if sgn is not None else None;sg={}
    P=[];C=[]                                  # unordered pairs (k; p,q), coefficient already doubled for p!=q
    for i,k in enumerate(hv):
        for jp in range(2*K):
            p=sig[jp];qv=(k[0]-p[0],k[1]-p[1]);jq=n.idx.get(qv)
            if jq is None or jq<jp: continue
            kp=(p[0]*al,p[1]*ga);kq=(qv[0]*al,qv[1]*ga)
            def half(fp,fq,dq,kq):   # -(u_p.grad)u_q on k
                g_=1j*(kq[0]*fp[:,0]+kq[1]*fp[:,2])
                return -np.einsum('y,acy,by,ecy->abe',WT,F[i].conj(),g_,fq)-np.einsum('y,acy,by,ecy->abe',WT,F[i].conj(),fp[:,1],dq)
            c=half(F[jp],F[jq],D[jq],kq)+half(F[jq],F[jp],D[jp],kp).transpose(0,2,1)
            if jp==jq: c=c/2
            if rng is not None:
                t=tuple(sorted([(-k[0],-k[1]),p,qv]));t2=tuple(sorted((-a,-b) for a,b in t));t=min(t,t2)
                if t not in sg: sg[t]=rng.choice([-1.,1.])
                c=c*sg[t]
            c[abs(c)<1e-12]=0;P.append((i,jp,jq));C.append(c)
    n.P=np.array(P);n.C=np.array(C);n.q=np.full((K,3),q/sqrt(mx2*mz2));n.keep=np.ones((K,3))
    if slow:
        n.keep[-1]=[1,0,0];n.q[-1]=[slow[2],0,0]
        kp=lambda j:n.keep[j%K]
        for e,(i,a,b) in enumerate(P): n.C[e]*=kp(i)[:,None,None]*kp(a)[None,:,None]*kp(b)[None,None,:]
        n.L[-1]*=np.outer(n.keep[-1],n.keep[-1])
    return n
def write(n,fn):
    K=len(n.hv);e=[(P[0]*3+a,P[1]*3+b,P[2]*3+c,C[a,b,c]) for P,C in zip(n.P,n.C) for a,b,c in zip(*np.nonzero(C))]
    l=[(i*3+a,i*3+b,n.L[i,a,b]) for i in range(K) for a,b in zip(*np.nonzero(n.L[i]))]
    with open(fn,'wb') as f:
        np.array([3*K,len(l),len(e)],'i4').tofile(f)
        for z in (l,e):
            m=len(z[0])-1
            np.array([t[:m] for t in z],'i4').tofile(f);np.array([(t[m].real,t[m].imag) for t in z],'f8').tofile(f)
        n.q.ravel().astype('f8').tofile(f)
    return len(e)
