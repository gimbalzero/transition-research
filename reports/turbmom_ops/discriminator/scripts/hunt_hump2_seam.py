import sys; sys.path.insert(0,'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump2')
import numpy as np
from field import *
for ns in (0,1):
    F2,F3=load(2,ns),load(3,ns)
    for xs in (0.955,0.958,0.961):
        i2=np.nanargmin(np.abs(F2['x'][0]-xs)); i3=np.nanargmin(np.abs(F3['x'][0]-xs))
        y2=F2['y'][:,i2]; y3=F3['y'][:,i3]
        print(f'ns{ns} x2 {F2["x"][0,i2]:.4f} (col {i2}) x3 {F3["x"][0,i3]:.4f} (col {i3})')
        for k in ('U','uv','Uy','Vx','uvx','uvy','A','P12','R_S'):
            a=F2[k][:,i2]; b=np.interp(y2,y3[::-1],F3[k][:,i3][::-1])
            st=-F2['uv'][:,i2]; ip=np.nanargmax(st); band=(st>0.5*st[ip])&np.isfinite(a)&np.isfinite(b)
            rms=np.sqrt(np.nanmean((a-b)[band]**2)); scale=np.sqrt(np.nanmean(a[band]**2))
            print(f'   {k:4s} band rms diff {rms:.3g}  rms value {scale:.3g}  rel {rms/scale:.2f}')
        a=F2['A'][:,i2]/F2['P12'][:,i2]; b=np.interp(y2,y3[::-1],(F3['A']/F3['P12'])[:,i3][::-1])
        print('   A/P band-integrated r2 %.3f r3 %.3f'%(np.nansum(F2['A'][:,i2][band])/np.nansum(F2['P12'][:,i2][band]), np.nansum(np.interp(y2,y3[::-1],F3['A'][:,i3][::-1])[band])/np.nansum(np.interp(y2,y3[::-1],F3['P12'][:,i3][::-1])[band])))
