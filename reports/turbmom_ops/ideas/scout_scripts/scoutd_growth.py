import sys, numpy as np
sys.path.insert(0, '/home/user/transition-research/data/hump_greenblatt2006_2dpiv')
import read_2dpiv as R
rows=[]
for n in (1,2,3,4):
    d=R.load_region(n)
    J,I=d['x'].shape
    for i in range(I):
        x=d['x'][:,i]; y=d['y'][:,i]; m=d['mask'][:,i]
        if m.sum()<15: continue
        xs=np.nanmean(x[m]); 
        yy=y[m]; U=d['U'][:,i][m]; uv=d['uv'][:,i][m]; vv=d['vv'][:,i][m]
        o=np.argsort(yy); yy,U,uv,vv=yy[o],U[o],uv[o],vv[o]
        dU=np.gradient(U,yy)
        # smooth 1-2-1
        dUs=np.convolve(dU,[.25,.5,.25],'same')
        k=np.argmax(dUs[2:-2])+2
        Uhi=U.max(); Ulo=U.min()
        dw=(Uhi-Ulo)/dUs[k]
        kp=np.argmax(-uv); nut=-uv[kp]/dUs[kp]
        rows.append((n,xs,Uhi,Ulo,dw,-uv[kp],nut, nut/((Uhi-Ulo)*dw), yy.max()-yy[k]))
rows=np.array(rows)
for st in [0.66,0.68,0.70,0.72,0.75,0.78,0.80,0.85,0.90,0.95,1.0,1.05,1.1,1.15]:
    j=np.argmin(abs(rows[:,1]-st)); r=rows[j]
    lam=(r[2]-r[3])/(r[2]+r[3])
    print(f"reg{int(r[0])} x/c {r[1]:.3f} Uhi {r[2]:.3f} Ulo {r[3]:+.3f} lam {lam:.2f} dw {r[4]:.4f} -uvpk {r[5]*1e3:.2f}e-3 nut {r[6]*1e4:.1f}e-4 nut/(dU dw) {r[7]:.4f} top-ymax {r[8]:.3f}")
# (scratch save removed on commit)
