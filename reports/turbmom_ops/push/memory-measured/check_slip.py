"""The run of check_carry.py for the single curves only, E's sizes (5 to 12.7): the average's leg as there (V left in) and with V(X) taken out; per draw."""
import numpy as np
from box import Box
from run import Path, low
N,DT=64,.006; b=Box(N,0.,np.float64); g=np.arange(N)*2*np.pi/N; z,y,x=np.meshgrid(g,g,g,indexing="ij")
V=b.proj(b.spec(np.stack([np.sin(z)+np.cos(y),np.sin(x)+np.cos(z),np.sin(y)+np.cos(x)]))); V=V*np.sqrt(1/b.energy(V)); kk=np.sqrt(b.k2); A=[]
for m in range(6):
    r=np.random.default_rng([5,m]); s=b.random(r,lambda k:k**(-5/3))*(kk>=5)*1e-5; d=b.random(r,lambda k:k**(-5/3))*(kk>=5)*1e-5; u=V+s; pt=Path(b); n=pt.n; pk=np.sqrt((pt.kk**2).sum(0)); pw=np.where(pt.kk[0]==0,1.,2.); o=(pk>=5)&(pk<12.7); sl,dl=low(b,s,n),low(b,d,n); t=[d]; rec=[]
    if m==0: print("weak field: energy %.1e of V's"%(b.energy(s)/b.energy(V)))
    for i in range(61):
        if i%2==0:
            pt.advance(u,t[0],0 if i==60 else 2*DT)
            if i%60==0:
                R,D,_=(pt.spec(q) for q in pt.vel); W=pt.spec(pt.at(V)); c=lambda a,v:(pw*(np.conj(a)*v).real.sum(0))[o].sum(); rec.append([c(dl,D),c(sl,R),c(sl,R-W)])
        if i<60: u,t=b.step(u,t,DT,None)
    A.append(rec)
A=np.array(A); f=A.mean(0); print("at lag 0.36: answer %.3f, average V in %.3f, V(X) out %.3f; theory's single %.3f"%(*(f[1]/f[0]),.902**(1/3))); print("average with V in, draw by draw:",np.round(A[:,1,1]/A[:,0,1],3)); print("product answer x average^2, V in: %.3f"%(f[1,0]/f[0,0]*(f[1,1]/f[0,1])**2))
