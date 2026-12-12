import sys; sys.path.insert(0,'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump2')
import numpy as np
from scipy.interpolate import LinearNDInterpolator
from field import *
ns=1
F={n:load(n,ns) for n in (2,3,4)}
win={2:(0.742,0.958),3:(0.958,1.1605),4:(1.1605,1.39)}
keys=('U_s','V_s','uv_s','S','R_S','A','P12','d','Uy')
pts=[];vals=[]
for n,o in F.items():
    lo,hi=win[n]; m=(o['x']>=lo)&(o['x']<hi)&np.isfinite(o['A'])&np.isfinite(o['R_S'])
    pts.append(np.c_[o['x'][m],o['y'][m]]); vals.append(np.c_[[o[k][m] for k in keys]].T)
I=LinearNDInterpolator(np.vstack(pts),np.vstack(vals))
def trace(x0,y0,ds=0.002,n=400):
    p=np.array([x0,y0]); out=[]
    for _ in range(n):
        v=I(p[None,:])[0]
        if not np.all(np.isfinite(v)): break
        out.append([p[0],p[1],*v])
        u=v[:2]/np.hypot(*v[:2]); p=p+ds*u
    return np.array(out)
# seeds: points in the lower flank at x/c 0.90 (d 0.045-0.07) and 1.0
for x0,y0 in ((0.90,0.0048+0.050),(0.90,0.0048+0.060),(0.90,0.0048+0.070),(0.90,0.0048+0.080),(1.0,0.035),(1.0,0.045),(1.05,0.035)):
    # wall y at 0.90 from TMR wall
    t=trace(x0,y0)
    if len(t)==0: print('no trace',x0,y0); continue
    print(f'\nstreamline from x {x0} y {y0:.4f}')
    print('   x      y      d      U     -uv*1e3   S     nu_t*1e4  R_S   A/P')
    last=-1
    for r in t:
        if r[0]-last<0.02: continue
        last=r[0]; x,y,U,V,uv,S,RS,A,P,d,Uy=r
        print(f'  {x:.3f} {y:.4f} {d:.4f} {U:+.3f} {-1e3*uv:6.2f} {S:6.2f} {-1e4*uv/S:6.2f} {RS:5.2f} {A/P:+.2f}')
