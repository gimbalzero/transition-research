import sys, numpy as np
sys.path.insert(0,'/home/user/transition-research/data/hump_greenblatt2006_2dpiv'); import read_2dpiv as R
xs,ys=R.hump_surface()
def wd(px,py):
    # min distance to surface polyline (aft hump) or floor
    xx=np.concatenate([xs,np.linspace(1.0,1.6,200)]); yy=np.concatenate([ys,np.zeros(200)])
    return np.min(np.hypot(xx-px,yy-py))
for n,st in ((1,0.70),(1,0.72),(2,0.75),(2,0.80),(2,0.85),(2,0.90),(3,0.95),(3,1.0),(3,1.05),(3,1.1)):
    d=R.load_region(n); i=np.argmin(abs(d['x'].mean(0)-st)); m=d['mask'][:,i]
    y=d['y'][:,i][m]; x=d['x'][:,i][m]; U=d['U'][:,i][m]; uv=d['uv'][:,i][m]
    o=np.argsort(y); y,x,U,uv=y[o],x[o],U[o],uv[o]
    dU=np.convolve(np.gradient(U,y),[.25,.5,.25],'same'); kmin=np.argmin(U); sel=np.arange(len(y))>kmin
    ks=np.where(sel)[0][np.argmax(dU[sel])]; dw=(U.max()-U.min())/dU[ks]
    k=np.argmax(-uv); dpk=wd(x[k],y[k]); dms=wd(x[ks],y[ks])
    print(f"hump x/c {st}: d_pk {dpk:.4f} d_maxslope {dms:.4f} dw {dw:.4f} d_pk/dw {dpk/dw:.2f} d_ms/dw {dms/dw:.2f}")
import csv
rows=[r for r in csv.DictReader(l for l in open('/home/user/transition-research/data/backstep_driver1985_profiles/profiles_alpha0.csv') if not l.startswith('#'))]
for s in (1.0,2.0,3.0,4.0,5.0):
    a=np.array([[float(r['y_H']),float(r['U']),float(r['uv'])] for r in rows if float(r['x_H'])==s]); a=a[np.argsort(a[:,0])]; a=a[a[:,0]<3]
    y,U,uv=a.T; dU=np.convolve(np.gradient(U,y),[.25,.5,.25],'same'); kmin=np.argmin(U); sel=np.arange(len(y))>kmin
    ks=np.where(sel)[0][np.argmax(dU[sel])]; dw=(U.max()-U.min())/dU[ks]; k=np.argmax(-uv)
    print(f"step x/H {s}: y_pk {y[k]:.2f} y_ms {y[ks]:.2f} dw {dw:.3f} y_pk/dw {y[k]/dw:.2f} y_ms/dw {y[ks]/dw:.2f}")
