"""One run of the round start: run.py S W J beyond(dead|lin) form(free|cap|1c). Saves to saved/, prints its state only, never L."""
import sys, os, json, time, numpy as np
from joined import *; from start import start, NU
S,W,J,bey,form=float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5]; name="S%g_W%d_J%d_%s_%s"%(S,W,J,bey,form); out=f"{HERE}/saved/{name}.npz"
if os.path.exists(out): print(name,"kept"); raise SystemExit
tau0=json.load(open(f"{HERE}/tau0.json"))["tau0"]; t0=time.time(); b=Box(W)
if S==4 and form=="cap": b.mirror=False; b.setup()           # all waves, without the mirror: with it the exchange sum missed 1e-12 (logs/why_sum3.log)
b.run(start(b),shear(S),NU,2*tau0,J,cap=form=="cap",dead=bey=="dead",sc=form!="1c",fade=2 if form=="1c" else 1,nth=int(os.environ.get("NTH","4")))
w=np.trace(b.X,axis1=2,axis2=3)[1:]; drift=np.max(np.abs((w*b.mult).sum(1))/np.abs(w*b.mult).sum(1)); cube=0.
if S==0:                                                    # a round start stays the same under all turns of the cube; the program uses the mirror only
    c={}
    for i,k in enumerate(b.kn): c.setdefault(tuple(sorted(np.abs(k))),[]).append(i)
    cube=max(np.abs(b.low[:,v]-b.low[:,v[:1]]).max() for v in c.values())
FOLD=Box.__new__(Box); m=2*b.mult; pairs=np.arange(J+1).sum()*m.sum(); j=b.low.argmin(1); os.makedirs(f"{HERE}/saved",exist_ok=True)
np.savez(out,t=b.t,low=b.low.min(1),wave=np.array([Box.canon(FOLD,k)[0] for k in b.kn])[j],drift=drift,cube=cube,finite=bool(np.isfinite(b.R).all() and np.isfinite(b.G0).all()),cap_waves=(m*(b.act.sum(1)>0)).sum()/m.sum(),cap_times=(b.act.sum(0)[1:]>0).mean(),cap_pairs=(m[:,None]*b.act).sum()/pairs,nwaves=int(m.sum()))
print(name,"done, %.0f s"%(time.time()-t0),flush=True)
