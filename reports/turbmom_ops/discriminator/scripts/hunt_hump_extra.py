import csv,numpy as np
R='/home/user/transition-research/'
rows=[r for r in csv.DictReader(l for l in open(R+'data/hump_greenblatt2006/profiles_piv.csv') if not l.startswith('#'))]
P={}
for r in rows: P.setdefault(float(r['station']),[]).append([float(r[k]) for k in ('y_c','U','V','uu','vv','uv')])
for s,th in ((0.65,-15.1),(0.66,-22.1)):
    a=np.array(P[s]); a=a[np.argsort(a[:,0])]
    y,U,V,uu,vv,uv=a.T; t=np.radians(th)
    i=np.argmax(-uv)
    print(s,'lowest 6 pts y,U,uu,vv,uv:'); print(np.round(a[:6],5))
    wall=uv[i]*np.cos(2*t)+(vv[i]-uu[i])/2*np.sin(2*t)
    print(f'  peak tunnel -uv {-uv[i]:.5f}; uu-vv {uu[i]-vv[i]:.5f}; wall-frame -u_s v_n {-wall:.5f}; flow angle atan(V/U) {np.degrees(np.arctan2(V[i],U[i])):.1f}')
    # max over profile of wall-frame
    w=-(uv*np.cos(2*t)+(vv-uu)/2*np.sin(2*t)); print(f'  max wall-frame stress over profile {w.max():.5f} at y {y[np.argmax(w)]:.4f}')
# U-min location and dU/dy zero vs R>1 lower-flank
for s in (0.8,0.9,1.0,1.1):
    d=np.loadtxt(f'/tmp/claude-0/s/755704392552/scratchpad/hunt_hump/prof_{s:.2f}.txt')
    di,yi,U,st,g1,g2,R1,R2,Rr=d.T
    ipk=np.argmax(st); 
    lo=np.where((R2[:ipk]<=1))[0]
    cross=di[lo.min()] if len(lo) else np.nan
    iu=np.argmin(U)
    print(f'x/c {s}: U_min {U[iu]:.3f} at d {di[iu]:.4f}; R_E2 drops below 1 (going up) at d {cross:.4f}; -uv there/peak {st[lo.min()]/st[ipk]:.2f}; U there {U[lo.min()]:.3f}; d_pk {di[ipk]:.4f}')
