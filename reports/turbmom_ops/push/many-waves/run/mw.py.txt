"""Amalswind: cells, couplings and trios, on the frozen build.py (not changed)."""
import os
for v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import numpy as np
from math import sqrt
import build

def cell(name,size,sgn=None):
    """name S,U,G,S+,A,R0,R1; size = mx2 (A: any; R: mx2 of (mx2,16)); returns net,dict"""
    S=1.0;low=None;slow=None
    if name=='S': nu,q,mx2,mz2=.02,.004,size,size
    elif name=='U': nu,q,mx2,mz2=.02,0.,size,size
    elif name=='G': nu,q,mx2,mz2,S,low=.03,.02,size,size,0.,2.5
    elif name=='S+': nu,q,mx2,mz2=.015,.004,size,size
    elif name=='A': nu,q,mx2,mz2=.02,.004,20,5
    elif name in('R0','R1'):
        nu,q,mx2,mz2=.02,.004,size,16;V2=0. if name=='R0' else 16.;slow=(0,1,.1*V2/2)
    elif name=='S6': nu,q,mx2,mz2=.03,.002,1,1
    elif name=='U1': nu,q,mx2,mz2=.015,0.,1,1
    else: raise ValueError(name)
    n=build.make(mx2,mz2,nu,S,q,slow=slow,sgn=sgn)
    if slow: n.L[n.slow][0,0]=-.05
    if low: n.q[n.K2[:,0]>low+1e-9]=0
    return n,dict(nu=nu,q=q,S=S,mx2=mx2,mz2=mz2,slow=n.slow)

class Tri:
    """signed waves 0..2K-1 (w+K = -w); ordered couplings A[(k,p,q)] for every signed k; trios"""
    def __init__(s,n):
        K=s.K=len(n.hv);s.n=n
        sig=list(n.hv)+[(-a,-g) for a,g in n.hv];s.sig=sig
        A={}
        for (i,jp,jq),C in zip(n.P,n.C):
            i,jp,jq=int(i),int(jp),int(jq)
            if jp==jq: A[(i,jp,jq)]=C
            else: A[(i,jp,jq)]=C/2;A[(i,jq,jp)]=C.transpose(0,2,1)/2
        for (i,p,q),C in list(A.items()): A[(s.neg(i),s.neg(p),s.neg(q))]=C.conj()
        s.A=A
        T=set()
        for (k,p,q) in A: T.add(s.canon((s.neg(k),p,q)))
        s.trios=sorted(T)
    def neg(s,w): return (w+s.K)%(2*s.K)
    def canon(s,t): return min(tuple(sorted(t)),tuple(sorted(s.neg(w) for w in t)))
    def legs(s,t):
        """distinct waves of a trio: (position, partner positions, factor)"""
        o=[];seen=set()
        for l in range(3):
            if t[l] in seen: continue
            seen.add(t[l]);m,nn=[x for x in range(3) if x!=l]
            o.append((l,m,nn,1 if t[m]==t[nn] else 2))
        return o
    def HP(s,X):
        """X[t,a,b,c] = <u1 u2 u3>; H[t,3] energy rate of each distinct wave, P[t] rate of <uv>; W[k] = sum of W^t"""
        T=len(s.trios);H=np.zeros((T,3));P=np.zeros(T);Ws=np.zeros((s.K,3,3),complex)
        for e,t in enumerate(s.trios):
            for j,(l,m,nn,f) in enumerate(s.legs(t)):
                A=s.A.get((t[l],s.neg(t[m]),s.neg(t[nn])))
                if A is None: continue
                Y=np.transpose(X[e],(l,m,nn))                       # Y[b,c,d]
                W=f*A.reshape(3,9)@Y.conj().reshape(3,9).T          # W_ab = f A_a,cd X*_bcd
                k=t[l]
                if k>=s.K: k-=s.K;W=W.conj()
                H[e,j]=2*np.trace(W).real
                P[e]+=2*np.real(np.sum(s.n.uv[k]*(W+W.conj().T)))
                Ws[k]+=W
        return H,P,Ws
    def write(s,fn):
        """input of ex.c: linear and unordered couplings as build.write, then the trios"""
        build.write(s.n,fn)
        with open(fn,'ab') as f:
            np.array([len(s.trios)],'i4').tofile(f);np.array(s.trios,'i4').tofile(f)

def uv_of(n,R): return float(2*np.real(np.einsum('kab,kab->',n.uv,R)))
def E_of(R): return 2*np.real(np.einsum('kaa->k',R))
