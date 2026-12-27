"""Exact averages: the Navier-Stokes equations in uniform shear, cut to labels |n_i| <= W that move with the shear; none put back.
du/dt = L_k(t) u - i P_k(t) [k_j(t) (u_j u)_k];  L_k = -S(e1 e2^T) + 2 k k^T A/k^2 - nu k^2 (page (2)). Steps: classical fourth order on the partners' part, L by its own propagator.
Products on N >= 3W+1 points: no aliasing. Pairs (u,-u), one random stream per block of 25 pairs, the same for all shears.
usage: draws.py start d shear stepfactor lastage set ; set: wide | low (addendum 4: labels 3 at d = 1, 6 at d = 2, own seeds) | c8 (addendum 1: 16000 fresh pairs, d = 1, to .125 tau0 only); saves per pair Y = Re(u u^H) - Re(linear motion of the same draw), mean over the x3 mirror images, at the reps of joined.Box(W)."""
import sys, os, time, numpy as np, scipy.fft as sf
from multiprocessing import Pool
from cells import *
NB=25
class Flow:
    def __init__(s,W,A,nu,T,steps,real=np.float32):
        s.W,s.steps,s.h,s.r=W,steps,T/steps,real; s.c=np.complex64 if real==np.float32 else np.complex128; N=sf.next_fast_len(3*W+1,real=True); s.N=N
        a=np.arange(-W,W+1); n=np.stack(np.meshgrid(a,a,np.arange(0,W+1),indexing='ij'),-1).reshape(-1,3); s.n=n[(n!=0).any(1)]; s.at=tuple((s.n%N).T); s.nm=len(s.n)
        s.S=A[0,1]; assert np.abs(A).sum()==abs(s.S); s.A=A; s.nu=nu; n=s.n.astype(float)
        s.k=lambda t:np.stack([n[:,0],n[:,1]-s.S*t*n[:,0],n[:,2]],1)
        def prop(t0,t1,m=8):                                  # propagator of L, fine classical steps in double
            y=np.broadcast_to(np.eye(3),(s.nm,3,3)).copy(); h=(t1-t0)/m
            def L(t): k=s.k(t); k2=(k*k).sum(1)[:,None,None]; return -A+2*k[:,:,None]*(k@A)[:,None,:]/k2
            for i in range(m):
                t=t0+i*h; L0,L1,L2=L(t),L(t+h/2),L(t+h); a=L0@y; b=L1@(y+h/2*a); c=L1@(y+h/2*b); d=L2@(y+h*c); y=y+h/6*(a+2*b+2*c+d)
            q=lambda t:(s.k(t)**2).sum(1); return y*np.exp(-nu*(t1-t0)/6*(q(t0)+4*q((t0+t1)/2)+q(t1)))[:,None,None]
        s.kk=[]; s.P=[]; s.E=[]
        for i in range(2*steps+1):
            k=s.k(i*s.h/2); s.kk.append(k.astype(real)); s.P.append((np.eye(3)-k[:,:,None]*k[:,None,:]/(k*k).sum(1)[:,None,None]).astype(real))
            if i<2*steps: s.E.append(prop(i*s.h/2,(i+1)*s.h/2))
        s.Phi=[np.broadcast_to(np.eye(3),(s.nm,3,3))]
        for i in range(steps): s.Phi.append(s.E[2*i+1]@s.E[2*i]@s.Phi[-1])
        s.EE=[(s.E[2*i+1]@s.E[2*i]).astype(real) for i in range(steps)]; s.E=[e.astype(real) for e in s.E]
    def mul(s,M,u): return np.einsum('nab,bmn->amn',M,u)       # u[component, draw, wave]
    def part(s,u,i):                                          # partners' part at half step i
        N,m=s.N,u.shape[1]; g=np.zeros((3,m,N,N,N//2+1),s.c); g[(slice(None),slice(None))+s.at]=u; v=sf.irfftn(g,s=(N,)*3,axes=(-3,-2,-1),overwrite_x=True)*s.r(N**3)
        k=s.kk[i]; o=np.zeros_like(u)
        for a in range(3):
            for b in range(a,3):
                t=sf.rfftn(v[a]*v[b],axes=(-3,-2,-1))[(slice(None),)+s.at]*s.r(1/N**3); o[a]+=k[:,b]*t
                if a!=b: o[b]+=k[:,a]*t
        return s.mul(s.P[i],-1j*o).astype(s.c)
    def step(s,u,j,on=1):
        h=s.r(s.h); E1,E2,EE=s.E[2*j],s.E[2*j+1],s.EE[j]
        if not on: return s.mul(EE,u)
        a=s.part(u,2*j); v=s.mul(E1,u); b=s.part(v+h/2*s.mul(E1,a),2*j+1); c=s.part(v+h/2*b,2*j+1); d=s.part(s.mul(E2,v+h*c),2*j+2)
        return s.mul(EE,u+h/6*a)+h/6*(2*s.mul(E2,b+c)+d)
    def start(s,rootR,rg,m):                                  # Gaussian, <u u^H> = R0; reality on n3 = 0 through the real field
        x=rg.normal(size=(m,3,s.N,s.N,s.N)); z=sf.rfftn(x,axes=(-3,-2,-1))[(slice(None),slice(None))+s.at]/s.N**1.5; return np.einsum('nab,mbn->amn',rootR,z).astype(s.c)
def reps(fl,kn):                                             # rep -> its wave with n3 >= 0, that wave's x3 mirror image, and the sign of the entries 13, 23
    ix={tuple(x):i for i,x in enumerate(fl.n)}; a=[];b=[];g=[]
    for k in kn.astype(int):
        q=k if k[2]>=0 else -k; a.append(ix[tuple(q)]); b.append(ix[(-q[0],-q[1],q[2])])
    return np.array(a),np.array(b)
FL=np.array([1,1,-1,1,-1,1.])
def pairs(u,sel):                                            # mean of a pair of R at the reps, six entries
    a,b=sel; f=lambda w:np.stack([(w[i]*w[j].conj()).real for i,j in zip(*IU)],-1); r=.5*(f(u[:,:,a])+FL.astype(np.float32)*f(u[:,:,b])); m=r.shape[0]//2; return .5*(r[:m]+r[m:])
def root(which,d,n): w,v=np.linalg.eigh(R0(which,d,n)); return v*np.sqrt(np.maximum(w,0))[:,None,:]
_f={}
def block(job):
    which,d,sh,fac,last,st,bl,out=job; W=NET_LOW[d] if st=='low' else NET[d]; key=(W,d,sh,fac)
    if key not in _f: _f[key]=Flow(W,shear(SH[sh]),NU/d**2,T,STEPS*fac); _f['sel',W]=reps(_f[key],Box(W).kn)
    fl,sel=_f[key],_f['sel',W]; rg=np.random.default_rng([seed(which,d,sh,st),bl]); u=fl.start(root(which,d,fl.n),rg,NB); u=np.concatenate([u,-u],1); u0=u; Z=[]
    marks={'0.125':fl.steps//12,'1':fl.steps*2//3,'1.5':fl.steps}; t0=time.time()
    for j in range(marks[last]):
        u=fl.step(u,j)
        if j+1 in marks.values(): Z.append(pairs(u,sel)-pairs(fl.mul(fl.Phi[j+1],u0).astype(fl.c),sel))
    Z=np.array(Z,np.float32); ok=bool(np.isfinite(Z).all()); tmp=out+'.tmp.npy'; np.save(tmp,Z); os.replace(tmp,out); return bl,ok,time.time()-t0
def seed(which,d,sh,st): return SEED_C8[which,sh] if st=='c8' else (SEED_LOW if st=='low' else SEED)[which,d]
def blocks(d,fac,st): return (PAIRS_C8 if st=='c8' else PAIRS[d] if fac==1 else 100)//NB
def folder(which,d,sh,fac,last,st='wide'): p=f"{LOCAL}/{tag('draws',which,d,sh,fac,last)}"+('' if st=='wide' else '_'+st); os.makedirs(p,exist_ok=True); return p
def load(which,d,sh,fac,last,st='wide'): return np.concatenate([np.load(f"{folder(which,d,sh,fac,last,st)}/{b}.npy") for b in range(blocks(d,fac,st))],1)     # [age, pair, rep, 6]
if __name__=='__main__':
    which,d,sh,fac,last,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],sys.argv[6]; assert st in ('wide','low') or (st=='c8' and d==1 and last=='0.125' and fac==1); nb=blocks(d,fac,st)
    p=folder(which,d,sh,fac,last,st); todo=[(which,d,sh,fac,last,st,b,f'{p}/{b}.npy') for b in range(nb) if not os.path.exists(f'{p}/{b}.npy')]; t0=time.time()
    print('start',which,'d',d,'S tau0',sh,'steps',STEPS*fac,'to age',last,'tau0 set',st,'labels',NET_LOW[d] if st=='low' else NET[d],'seed',seed(which,d,sh,st),'pairs',nb*NB,flush=True)
    with Pool(int(os.environ.get('NP','4'))) as P:
        for i,(b,ok,t) in enumerate(P.imap_unordered(block,todo)): assert ok,'not finite'
    print('done, finite: yes',flush=True); print('%.0f s'%(time.time()-t0),file=sys.stderr)
