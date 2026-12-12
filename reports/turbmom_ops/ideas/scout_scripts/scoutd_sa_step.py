import numpy as np
R='/home/user/transition-research/data/tmr_backstep/'
def zones(f):
    Z={};cur=None
    for line in open(f):
        if line.startswith('ZONE'): cur=line.split('=')[-1].strip().strip('"'); Z[cur]=[]
        elif cur is not None and line.strip() and not line.lstrip().startswith(('#','V')): Z[cur].append([float(v) for v in line.split()])
    return {k:np.array(v) for k,v in Z.items()}
UV=zones(R+'backstep_cfl3d_uv_sa.dat'); VE=zones(R+'backstep_cfl3d_vel_sa.dat')
for s in ('1','4','6','10'):
    u=UV[s]; v=VE[s]
    y=v[:,1]; U=v[:,2]; m=y<3; y,U=y[m],U[m]
    yu=u[:,1]; uv=u[:,2]; mu=yu<3; yu,uv=yu[mu],uv[mu]
    o=np.argsort(y); y,U=y[o],U[o]; o=np.argsort(yu); yu,uv=yu[o],uv[o]
    dU=np.gradient(U,y)
    kmin=np.argmin(U); sel=np.arange(len(y))>kmin; ks=np.where(sel)[0][np.argmax(dU[sel])]
    Uhi=U.max(); Ulo=U.min(); dw=(Uhi-Ulo)/dU[ks]
    k=np.argmax(-uv); ypk=yu[k]; S=np.interp(ypk,y,dU); nut=-uv[k]/S
    print(f"SA step x/H {s}: Uhi {Uhi:.3f} Ulo {Ulo:+.3f} dw {dw:.3f} -uvpk {-uv[k]*1e3:.2f}e-3 at y {ypk:.2f} nut {nut*1e3:.2f}e-3 ratio {nut/((Uhi-Ulo)*dw):.4f}")
