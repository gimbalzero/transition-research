"""M of the candidate again, straight from C7, not through read.py: M^2 = <Y_X-Y_a, Y_X-Y_b>/<Y_a, Y_b>, a and b random halves of the pairs (average of numerator and denominator over 400 splits), nine entries, all waves. Compared with the printed point value.
usage: check_m.py"""
import re, glob, numpy as np
from cells import LOCAL, tag
log=open('logs/cells_I.log').read()+open('logs/cells_II.log').read(); rg=np.random.default_rng(5); worst=0
for w in ('I','II'):
    for sh in (0,2,4):
        fs=sorted(glob.glob(f'{LOCAL}/draws_{w}_2_{sh}_1_1.5/*.npy'),key=lambda f:int(f.split('/')[-1][:-4])); Z=np.concatenate([np.load(f) for f in fs],1).astype(float)
        c=np.load(f"{LOCAL}/{tag('closure',w,2,sh,'candidate',8,72)}.npz"); v=c['mult'][:,None]*np.array([1,2,2,1,2,1.])
        for i,age in ((0,'1'),(1,'1.5')):
            X=c['Y'][i]; z=Z[i+1]; n=len(z); N=D=0
            for _ in range(400): p=rg.permutation(n); a=z[p[:n//2]].mean(0); b=2*z.mean(0)-a; N+=(v*(X-a)*(X-b)).sum(); D+=(v*a*b).sum()
            m=np.sqrt(max(N/D,0)); q=float(re.search(rf'start {w} d 2 S tau0 {sh} age {re.escape(age)} tau0 .*?\n    candidate +\| all (\S+)',log).group(1)); worst=max(worst,abs(m-q)); print('start',w,'d 2 S tau0',sh,'age',age,'pairs',n,'| M again %.3f, printed %.3f'%(m,q),flush=True)
print('largest difference %.4f'%worst)
