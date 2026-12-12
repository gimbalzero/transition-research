# screen-grade: hump separated-layer state per column
import sys, numpy as np
sys.path.insert(0,'/home/user/transition-research/data/hump_greenblatt2006_2dpiv')
import read_2dpiv as r
cpd=np.array([list(map(float,l.split())) for l in open('/home/user/transition-research/data/hump_greenblatt2006/noflow_cp.exp.dat') if l.strip() and l.strip()[0] in '-0123456789'])
cpd=cpd[np.argsort(cpd[:,0])]; dcp=np.gradient(cpd[:,1],cpd[:,0])
print(' x/c   dU    Umin  dw/c   dpk/dw  lam  -uvpk/dU2 nut/(dUdw) -uv/k  dCp/dx  PG     vv_pk/dU2')
for reg,xt in ((1,[0.66,0.68,0.70,0.72]),(2,[0.75,0.80,0.85,0.90,0.94]),(3,[0.98,1.0,1.03,1.06,1.10,1.15]),(4,[1.2,1.3])):
    d=r.load_region(reg)
    for x0 in xt:
        j=np.argmin(np.abs(d['x'][:,0]-x0)) if reg!=1 else None
        # columns: x varies along axis0 (J) for regions 2-4? check both
        X=d['x'];
        # pick the index line where x is closest along each axis
        if np.ptp(X[:,0])>np.ptp(X[0,:]):  # x varies along J
            j=np.argmin(np.abs(X[:,0]-x0)); sl=(j,slice(None))
        else:
            j=np.argmin(np.abs(X[0,:]-x0)); sl=(slice(None),j)
        m=d['mask'][sl]; y=d['y'][sl][m]; U=d['U'][sl][m]; uv=d['uv'][sl][m]; uu=d['uu'][sl][m]; vv=d['vv'][sl][m]
        o=np.argsort(y); y,U,uv,uu,vv=y[o],U[o],uv[o],uu[o],vv[o]
        xx=d['x'][sl][m].mean()
        yw=r.wall_y(xx); yw=0.0 if np.isnan(yw) else yw
        Umax=U.max();Umin=U.min();dU=Umax-Umin
        dUdy=np.gradient(U,y); dw=dU/np.max(dUdy); i=np.argmin(uv)
        lam=dU/(Umax+Umin); nut=-uv[i]/dUdy[i]; k=0.75*(uu[i]+vv[i])
        dcpx=np.interp(xx,cpd[:,0],dcp); pg=dw/dU**2*0.5*dcpx
        print(f'{xx:5.3f} {dU:.3f} {Umin:+.3f} {dw:.4f} {(y[i]-yw)/dw:5.2f}  {lam:.2f}  {-uv[i]/dU**2:.4f}   {nut/(dU*dw):.4f}  {-uv[i]/k:.2f}  {dcpx:+.3f} {pg:+.4f}  {vv[i]/dU**2:.4f}')
