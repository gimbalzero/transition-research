"""Third look: waves that are their own mirror image (n3 = 0) must keep <u1 u3> = <u2 u3> = 0; the program doesn't force it, rounding seeds it. Test: the same run on all waves without the mirror.
Prints sums, that forbidden part over the wave's own start energy scale, and the distance between the two runs. Never an average or L."""
import json, numpy as np
from joined import *; from start import start, NU
class Full(Box): mirror=False
tau0=json.load(open(f"{HERE}/tau0.json"))["tau0"]
for W in (3,4):
    r=[]
    for B in (Box,Full):
        b=B(W); b.run(start(b),shear(4.),NU,2*tau0,64,cap=1); w=np.trace(b.X,axis1=2,axis2=3)[1:]*b.mult; R=b.R3(); z=b.kn[:,2]==0; odd=np.abs(R[z][...,2,:2]).max((0,2))/b.total; r.append((b,R))
        print("W %d %s: largest sum %.1e | forbidden part over total, steps 8..64"%(W,"mirror" if B is Box else "all waves",np.max(np.abs(w.sum(1))/np.abs(w).sum(1))),*("%.0e"%odd[i] for i in range(8,65,8)),flush=True)
    ix={tuple(k):i for i,k in enumerate(r[1][0].kn)}; j=[ix[tuple(k)] for k in r[0][0].kn]; print("   the two runs differ by %.1e of the total"%(np.abs(r[0][1]-r[1][1][j]).max()/r[0][0].total),flush=True)
