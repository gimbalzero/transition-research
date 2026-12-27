"""Why the exchange sum misses 1e-12 in capped runs at S = 4. Prints sums and sizes of answers only, never an average or L."""
import json, numpy as np, glob, os
from joined import *; from start import start, NU
for f in sorted(glob.glob(f"{HERE}/saved/S[124]*_cap.npz")): print(os.path.basename(f)[:-4],"largest sum %.1e"%float(np.load(f)["drift"]))
tau0=json.load(open(f"{HERE}/tau0.json"))["tau0"]
for W in (3,4):
    for cap in (0,1):
        b=Box(W).run(start(Box(W)),shear(4.),NU,2*tau0,64,cap=cap); w=np.trace(b.X,axis1=2,axis2=3)*b.mult; s=np.abs(w.sum(1)); g=np.abs(w).sum(1); g[0]=1; r=s/g; e=np.linalg.svd(b.G0,compute_uv=False)[...,0]; em=np.trace(b.R[:,0],axis1=1,axis2=2)<1e-12
        print("W %d cap %d: sum over net size, at steps 8..64"%(W,cap),*("%.0e"%r[i] for i in range(8,65,8)),"| largest stretch of G(t,0): waves empty at the start",*("%.0e"%e[em][:,i].max() for i in range(8,65,8)),"| energised",*("%.0e"%e[~em][:,i].max() for i in range(8,65,8)),flush=True)
