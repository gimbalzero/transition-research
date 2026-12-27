"""Known-answer test: Gaussian field with set 4's mean spectrum, no viscosity, no stirring: Kaneda's curve is exact to order t^2.
Reading, classes and theory are the author's (trio.py, theory.py). gauss.py SEED NDRAW"""
import sys, numpy as np
P='/tmp/claude-0/s/114099247258/scratchpad/mirela/reports/turbmom_ops/push/memory-measured'; sys.path.insert(0,P)
from trio import Trios
from box import Box
seed,nd=int(sys.argv[1]),int(sys.argv[2]); N=96; dt=.006; nst=40; b=Box(N,0.0)
z=np.load(P+'/set4.npz'); K2=int((N/3)**2); iw=np.rint(b.k2).astype(int); cnt=np.bincount(iw[b.keep],b.w[b.keep],K2+1)[:K2+1]
U=z['spec'].astype(float).mean(0)/np.maximum(cnt,1); U[0]=0; amp=np.where(b.keep,np.sqrt(np.where(b.keep,U[np.minimum(iw,K2)],0)*N**3),0)
for m in range(nd):
    r=np.random.default_rng([seed,m]); u=(b.proj(b.spec(r.standard_normal((3,N,N,N)).astype(np.float32)))*amp).astype(b.ct)
    sp=np.bincount(iw.ravel(),(b.w*b.keep*.5*(np.abs(u)**2).sum(0)).ravel(),K2+1)[:K2+1]
    C='LMES'; sg=[b.signs(r) for _ in C]; tang=[b.signed(c,u,q) for c,q in zip(C,sg)]; p=Trios(b,4); rec=[]
    for i in range(nst+1):
        if i%2==0:
            p.advance(u,tang,0 if i==nst else 2*dt); rec.append(p.read(C,sg))
        if i<nst: u,tang=b.step(u,tang,dt,None)
    np.savez(sys.argv[3]+'/g_%d_%03d.npz'%(seed,m),dF=np.array(rec),spec=sp); print(m,flush=True)
