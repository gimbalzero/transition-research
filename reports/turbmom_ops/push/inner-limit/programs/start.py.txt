"""The round start and tau0. f(|n|) = the same for every wave with n2 <= 3, zero beyond; sum of tr R over all waves = 3 (each speed component 1)."""
import numpy as np, json
from joined import *
NU=.05
def start(b): return np.array([(np.eye(3)-np.outer(k,k)/(k@k))*(k@k<=3.01) for k in b.kn])*3/52
def fade(n):                                                # energy-weighted mean (energy at the start) of the largest stretch of G_k(t,0), energised waves
    w=n.mult*np.trace(n.R[:,0],axis1=1,axis2=2); return (w[:,None]*np.linalg.svd(n.G0,compute_uv=False)[...,0]).sum(0)/w.sum()
if __name__=="__main__":
    b=Box(3); T=3.
    for it in range(30):                                    # so that 64 ages span exactly 2 tau0
        n=b.run(start(b),shear(0),NU,T,64); f=fade(n); i=np.argmax(f<=np.exp(-1)); assert f[i]<=np.exp(-1); t0=n.t[i-1]+(f[i-1]-np.exp(-1))/(f[i-1]-f[i])*(n.t[i]-n.t[i-1]); print("span %.6f tau0 %.6f"%(T,t0),flush=True)
        if abs(T-2*t0)<1e-5: break
        T=2*t0
    else: raise SystemExit("tau0 not found")
    json.dump(dict(tau0=round(t0,6),nu=NU),open(f"{HERE}/tau0.json","w"))
