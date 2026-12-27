"""M of the candidate again, straight from C7, not through read.py: M^2 = <Y_X-Y_a, Y_X-Y_b>/<Y_a, Y_b>, a and b random halves of the n pairs, nine entries, all waves.
Averaged over all splits: a = m + e, b = m - e, mean of |e|^2 = V/n (V: variance over the pairs, n - 1 below), so M^2 = (|Y_X - m|^2 - V/n)/(|m|^2 - V/n). Compared with the printed point value.
usage: check_m.py"""
import re, glob, numpy as np
from cells import LOCAL, tag
log=open('logs/cells_I.log').read()+open('logs/cells_II.log').read(); worst=0
for w in ('I','II'):
    for sh in (0,2,4):
        fs=glob.glob(f'{LOCAL}/draws_{w}_2_{sh}_1_1.5/*.npy'); Z=np.concatenate([np.load(f) for f in fs],1).astype(float)
        c=np.load(f"{LOCAL}/{tag('closure',w,2,sh,'candidate',8,72)}.npz"); v=c['mult'][:,None]*np.array([1,2,2,1,2,1.])
        for i,age in ((0,'1'),(1,'1.5')):
            X=c['Y'][i]; z=Z[i+1]; n=len(z); m=z.mean(0); V=(v*z.var(0,ddof=1)).sum()/n; M=np.sqrt(max((v*(X-m)**2).sum()-V,0)/((v*m*m).sum()-V))
            q=float(re.search(rf'start {w} d 2 S tau0 {sh} age {re.escape(age)} tau0 .*?\n    candidate +\| all (\S+)',log).group(1)); worst=max(worst,abs(M-q)); print('start',w,'d 2 S tau0',sh,'age',age,'pairs',n,'| M again %.3f, printed %.3f'%(M,q),flush=True)
print('largest difference %.4f'%worst)
