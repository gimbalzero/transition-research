import sys; sys.path.insert(0,'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump2')
import numpy as np
from field import *
ns=1
F={n:load(n,ns) for n in (1,2,3,4)}
def region_for(xs):
    for n,lo,hi in ((1,0.633,0.727),(2,0.742,0.963),(3,0.953,1.158),(4,1.163,1.39)):
        if lo<=xs<=hi: return n
print('per station, columns i0-2..i0+2 averaged on matched rows; R_S^2 = [-uv/vv] * [vv/(S kd)^2]; T*S = -uv/(vv S)')
for xs in (0.70,0.80,0.90,1.00,1.05,1.10,1.15,1.20,1.25,1.30):
    n=region_for(xs); o=F[n]; i0=np.nanargmin(np.abs(np.nanmean(o['x'],axis=0)-xs))
    sl=slice(i0-2,i0+3)
    d=np.nanmean(o['d'][:,sl],1); uv=np.nanmean(o['uv'][:,sl],1); vv=np.nanmean(o['vv'][:,sl],1); uu=np.nanmean(o['uu'][:,sl],1)
    S=np.nanmean(o['S'][:,sl],1); U=np.nanmean(o['U'][:,sl],1)
    st=-uv; ok=np.isfinite(st)&np.isfinite(S); st[~ok]=np.nan; ip=np.nanargmax(st)
    print(f'\nx/c {xs}: peak d {d[ip]:.4f}')
    print('   d      U     -uv/vv  -uv/uu  vv/uu  sqrt(vv)/(|S|kd)  R_S   -uv/(vv|S|)*1e2  -uv/peak')
    for k in range(len(d)):
        if not ok[k] or st[k]<0.3*st[ip] or d[k]>d[ip]*1.3: continue
        if d[k]<d[ip] and k%1: continue
        R=np.sqrt(st[k])/abs(S[k])/(K*d[k])
        print(f'  {d[k]:.4f} {U[k]:+.3f}  {st[k]/vv[k]:.3f}  {st[k]/uu[k]:.3f}  {vv[k]/uu[k]:.3f}   {np.sqrt(vv[k])/abs(S[k])/(K*d[k]):6.2f}        {R:5.2f}   {100*st[k]/vv[k]/abs(S[k]):6.2f}   {st[k]/st[ip]:.2f}{"  <pk" if k==ip else ""}')
