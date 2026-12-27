"""Is the half-step check real? For each set of one start: are the first 100 pairs at half step other numbers than at full step, and how large is the change of Y (all waves) in full digits. Errors and yes/no only.
usage: check_half.py START"""
import sys; from read import *
which=sys.argv[1]
for d in (1,2):
    for sh in (0,2,4):
        for st in ('wide',)+(('low',) if sh else ()):
            W=NET_LOW[d] if st=='low' else NET[d]; w=cl.box(W).mult[:,None]*W6; a=dr.load(which,d,sh,1,'1.5',st)[:,:100].astype(float); b=dr.load(which,d,sh,2,'1.5',st).astype(float)
            for i,age in ((1,'1'),(2,'1.5')): print('start',which,'d',d,'S tau0',sh,st,'age',age,'pairs at half step',b.shape[1],'| same numbers:','YES' if np.array_equal(a[i],b[i]) else 'no','| change of the mean %.1e, largest over single pairs %.1e'%(norm(a[i].mean(0)-b[i].mean(0),w)/norm(b[i].mean(0),w),max(norm(x-y,w)/norm(y,w) for x,y in zip(a[i],b[i]))),flush=True)
