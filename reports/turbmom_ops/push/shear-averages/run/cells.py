"""Flow, starts, forms and places of reading A (gate, C2 to C6). Label units: waves are whole labels n = d k(0); speeds are divided by d, nu by d^2; S and times unchanged."""
import os, numpy as np
from joined import Box, shear
TAU0=1.605; T=1.5*TAU0; NU=.08; SH={0:0.,2:1.2461,4:2.4922}; AGES={'0.125':TAU0/8,'1':TAU0,'1.5':T}
SEED={('I',1):101,('I',2):102,('II',1):201,('II',2):202}; PAIRS={1:4000,2:2000}; SEED_LOW={('I',1):111,('I',2):112,('II',1):211,('II',2):212}; SEED_C8={('I',0):901,('I',4):902,('II',0):911,('II',4):912}; PAIRS_C8=16000   # addendum
NET={1:4,2:8}; NET_LOW={1:3,2:6}; STEPS=96
FORMS={'candidate':dict(cap=1),'1c':dict(cap=1,sc=0,fade=2),'linear+h':dict(cap=1,sc=0),'round':dict(cap=1,sc=0,round_=1),'memory off, cap':dict(cap=1,sc=0,off=1),'memory off, no cap':dict(sc=0,off=1),'candidate, no cap':dict()}
LOCAL=os.environ.get('TALOCAL','/home/user/ta_local'); os.umask(0o077); os.makedirs(LOCAL,exist_ok=True)
def R0(which,d,n):                                           # R_k(0) = c f P D P in label units; c so that sum of tr R over ALL waves = 3
    n=np.asarray(n,float); D=np.eye(3) if which=='I' else np.diag([.5,1.5,1.])
    def g(n): k=n/d; k2=(k*k).sum(-1); f=np.where(k2<=4.001,k2*np.exp(-k2),0.); P=np.eye(3)-np.einsum('ni,nj->nij',k,k)/k2[:,None,None]; return f[:,None,None]*(P@D@P)
    a=np.arange(-2*d,2*d+1); m=np.stack(np.meshgrid(a,a,a,indexing='ij'),-1).reshape(-1,3).astype(float); m=m[(m*m).sum(1)>0]
    return g(n)*3/np.trace(g(m),axis1=1,axis2=2).sum()/d**2
IU=([0,0,0,1,1,2],[0,1,2,1,2,2]); W6=np.array([1,2,2,1,2,1.])
def six(Y): return Y[...,IU[0],IU[1]]
def tag(*a): return '_'.join(str(x).replace(' ','').replace(',','-').replace('+','p') for x in a)
