# Exact identity: if u(0) is a Gaussian field with energy U_k per wave, then for ANY functional A of u(0): <A u_k(0)*> = U_k <dA/du_k(0)>.
# So answer (GL) = two-time average (QL), and GE = QE, at every lag, full nonlinear flow, carrying included. Uses run.Path, box.Box as run.py does.
# mode gauss: fresh Gaussian field, set 1's spectrum; mode dev: same code, field developed under stirring (chain), nudge as in run.py
import sys,time,os
D="/tmp/claude-0/s/114099247258/scratchpad/audit_wt/reports/turbmom_ops/push/memory-measured"
sys.path.insert(0,D); sys.dont_write_bytecode=True
import numpy as np
from box import Box
from run import Path,low
mode,N,nd,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
nu,T,dt,nl=0.0169,0.72,0.009,20
b=Box(N,nu); iw=np.rint(b.k2).astype(int); K2=int((N/3)**2)
sp=np.load(D+"/set1.npz")["spec"].astype(float).mean(0); cnt=np.bincount(iw.ravel(),(b.w*b.keep).ravel(),K2+1)[:K2+1]
U=np.where(cnt>0,sp[:K2+1]/np.maximum(cnt,1),0); amp=np.sqrt(U)
kk=np.sqrt(b.k2); ED=[5,8,12.7,16,23.5]
def rnd(r,am):
    z=b.random(r,lambda k:k**2)*b.rt(N**1.5)      # as run.py: energy 1 per wave on average
    return (z*am[np.minimum(iw,K2)]).astype(b.ct)
r0=np.random.default_rng([seed,999]); u=None
if mode=="dev":
    u=rnd(r0,amp)
    for _ in range(int(6/dt)): u,_x=b.step(u,[],dt,r0)
out=[]
for m in range(nd):
    a=time.time(); r=np.random.default_rng([seed,m])
    if mode=="gauss": u=rnd(r,amp); am=amp
    else:
        e=np.bincount(iw.ravel(),(b.w*b.keep*0.5*(np.abs(u)**2).sum(0)).ravel(),K2+1)[:K2+1]; am=np.sqrt(e/np.maximum(cnt,1))
    d=rnd(r,am); u0,d0=u,d; t=[d]; p=Path(b); n=p.n; pk=np.sqrt((p.kk**2).sum(0)); pw=np.where(p.kk[0]==0,1.,2.); ul,dl=low(b,u0,n),low(b,d0,n)
    dot=lambda x,y:(np.conj(x)*y).real.sum(0); cp=lambda q:[(pw*q)[(pk>=lo)&(pk<hi)].sum() for lo,hi in zip(ED[:-1],ED[1:])]; cf=lambda q:[(b.w*q)[b.keep&(kk>=lo)&(kk<hi)].sum() for lo,hi in zip(ED[:-1],ED[1:])]
    ns=int(round(T/dt)); ev=ns//nl; rec=[]
    for i in range(ns+1):
        p.advance(u,t[0],0 if i==ns else dt)
        if i%ev==0:
            V,G,Gf=(p.spec(x) for x in p.vel); rec.append([cp(dot(dl,G)),cp(dot(ul,V)),cf(dot(d0,t[0])),cf(dot(u0,u)),cp(dot(dl,Gf))])
        if i<ns: u,t=b.step(u,t,dt,r)
    out.append(rec); np.save(f"{mode}_{N}_{seed}.npy",np.array(out)); print(m,"%.0f s"%(time.time()-a),flush=True)
