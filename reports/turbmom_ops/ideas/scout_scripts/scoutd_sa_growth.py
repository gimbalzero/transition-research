import numpy as np
R='/home/user/transition-research/'
def zones(f):
    Z={};cur=None
    for line in open(f):
        if line.startswith('ZONE'): cur=float(line.split('=')[2].strip().strip('"')); Z[cur]=[]
        elif cur is not None and line.strip() and not line.startswith(('#','V')): Z[cur].append([float(v) for v in line.split()])
    return {k:np.array(v) for k,v in Z.items()}
D=R+'data/hump_greenblatt2006/sa_cfl3d/'
UV=zones(D+'nasahump_cfl3d_uv_noplenum_sa.dat'); VE=zones(D+'nasahump_cfl3d_vel_noplenum_sa.dat')
print(VE[0.8][:2])
for s in (0.65,0.8,0.9,1.0,1.1,1.2):
    u=UV[s]; v=VE[s]
    y=u[:,1]; m=y<0.17; y=y[m]; uv=u[m,2]; U=v[m,2]
    o=np.argsort(y); y,uv,U=y[o],uv[o],U[o]
    dU=np.gradient(U,y)
    # only above the wall region: skip lowest 3 pts near wall where dU huge (wall layer) for separated stations
    k=np.argmax(-uv); 
    # shear-layer max slope: search above the U-min location
    kmin=np.argmin(U)
    sel=np.arange(len(y))>kmin
    ks=np.where(sel)[0][np.argmax(dU[sel])]
    Uhi=U[y<0.17].max(); Ulo=U.min(); dw=(Uhi-Ulo)/dU[ks]
    nut=-uv[k]/dU[k]
    lam=(Uhi-Ulo)/(Uhi+Ulo)
    print(f"SA x/c {s}: Uhi {Uhi:.3f} Ulo {Ulo:+.3f} lam {lam:.2f} dw {dw:.4f} -uvpk {-uv[k]*1e3:.2f}e-3 nut {nut*1e4:.1f}e-4 nut/(dU dw) {nut/((Uhi-Ulo)*dw):.4f}")
