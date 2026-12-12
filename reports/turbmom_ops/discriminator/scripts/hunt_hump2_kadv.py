import sys; sys.path.insert(0,'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump2')
import numpy as np
from field import *
def region_for(xs):
    for n,lo,hi in ((1,0.633,0.727),(2,0.742,0.963),(3,0.953,1.158),(4,1.163,1.39)):
        if lo<=xs<=hi: return n
print('k = 0.75(uu+vv) (ww=(uu+vv)/2 assumed); Ak = U dk/dx + V dk/dy; Pk = -uu Ux - vv Vy - uv (Uy+Vx); flank-integrated, mean [min,max] over 5 columns; ns=1')
F={n:load(n,1) for n in (1,2,3,4)}
for n,o in F.items():
    k=0.75*(o['uu_s']+o['vv_s']); kx,ky=grads(o['x'],o['y'],k); o['Ak']=o['U_s']*kx+o['V_s']*ky
    o['Pk']=-o['uu_s']*o['Ux']-o['vv_s']*o['Vy']-o['uv_s']*o['S']
for xs in (0.70,0.72,0.80,0.90,1.00,1.05,1.10,1.15,1.20,1.25,1.30):
    n=region_for(xs); o=F[n]; i0=np.nanargmin(np.abs(np.nanmean(o['x'],axis=0)-xs)); r=[]
    for i in range(i0-2,i0+3):
        st=-o['uv'][:,i]; ok=np.isfinite(o['Ak'][:,i])&np.isfinite(st); st=np.where(ok,st,np.nan); ip=np.nanargmax(st)
        fl=ok&(st>=0.5*st[ip])&(o['d'][:,i]<o['d'][ip,i]); pk=ok&(np.abs(np.arange(len(st))-ip)<=1)
        r.append([np.nansum(o['Ak'][fl,i])/np.nansum(o['Pk'][fl,i]), np.nansum(o['Ak'][pk,i])/np.nansum(o['Pk'][pk,i])])
    r=np.array(r); print(f' x/c {xs}: flank Ak/Pk {r[:,0].mean():+.2f} [{r[:,0].min():+.2f},{r[:,0].max():+.2f}]  peak Ak/Pk {r[:,1].mean():+.2f} [{r[:,1].min():+.2f},{r[:,1].max():+.2f}]')
