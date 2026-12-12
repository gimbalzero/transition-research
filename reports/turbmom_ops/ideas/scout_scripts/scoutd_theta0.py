import sys, numpy as np, csv
sys.path.insert(0,'/home/user/transition-research/data/hump_greenblatt2006_2dpiv'); import read_2dpiv as R
d=R.load_region(1)
xs,ys=R.hump_surface()
for i in (0,10,20,30,40,50):
    x=d['x'][:,i]; y=d['y'][:,i]; m=d['mask'][:,i]; U=d['U'][:,i]
    xc=x.mean(); 
    yw=np.interp(xc,xs,ys) if xc>=xs[0] else np.nan
    o=np.argsort(y); y,U=y[o],U[o]
    Ue=U.max(); ke=np.argmax(U)
    yy=y[:ke+1]; uu=U[:ke+1]/Ue
    th=np.trapezoid(uu*(1-uu),yy); ds=np.trapezoid(1-uu,yy)
    print(f"x/c {xc:.3f} y_low {y[0]:.4f} y_wall {yw:.4f} Ue {Ue:.3f} y(Ue) {y[ke]:.4f} theta(from lowest pt) {th:.5f} dstar {ds:.4f} Umin {U.min():+.3f}")
R0='/home/user/transition-research/'
rows=[r for r in csv.DictReader(l for l in open(R0+'data/backstep_driver1985_profiles/profiles_alpha0.csv') if not l.startswith('#'))]
for s in (-1.0,0.0):
    a=np.array([[float(r['y_H']),float(r['U'])] for r in rows if float(r['x_H'])==s]); a=a[np.argsort(a[:,0])]
    y,U=a.T; ke=np.argmax(U); Ue=U[ke]; uu=U[:ke+1]/Ue; yy=y[:ke+1]
    print(f"step x/H {s}: y range {y[0]:.2f}-{y[-1]:.2f}, Ue {Ue:.3f} at y {y[ke]:.2f}, theta(from lowest, wall at 1) {np.trapezoid(uu*(1-uu),yy):.3f}")
for l in open(R0+'data/backstep_driver1985_profiles/pitot_theta_ue.csv'): print(l.strip())
