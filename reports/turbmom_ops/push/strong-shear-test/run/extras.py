"""Printouts of the plan that verdict.py left out; exact side only. Bars against the number of pairs (fat tails); the exact answer read at fixed places."""
from verdict import *
for nm in ('S0','MAIN'):
    g,t=load(nm); P=g.real.mean(1); pk=st(P.mean(0)).max(); n=len(P); rng=np.random.default_rng(5); print("##",nm); ix=np.arange(len(t))[::5 if nm=='S0' else 2]; print("ages",r3(t[ix]/1.1261))
    for m in (n//8,n//4,n//2,n):
        o=[]
        for b in range(n//m):
            X=P[b*m:(b+1)*m][:,ix].reshape(m,-1); z=(rng.multinomial(m,np.full(m,1/m),1000)@X/m-X.mean(0)).reshape(1000,-1,3,3); o.append(np.percentile(st(z),95,axis=0))
        print("pairs %3d: 95%% bar of the mean over the peak, times sqrt(pairs/%d)"%(m,n),r3(np.mean(o,0)/pk*np.sqrt(m/n)))
    F=load(nm,'fixed')[0].real.mean((0,1)); print("read at fixed places, stretch",r3(st(F)[ix]),"half trace",r3(F.trace(axis1=1,axis2=2)[ix]/2))
