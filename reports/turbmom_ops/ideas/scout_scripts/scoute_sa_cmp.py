# screen-grade: SA (TMR CFL3D) vs data at hump stations x/c .8,.9,1.0,1.1 and step x/H 1,4,6,10
import re, numpy as np, sys, csv
def zones(f):
    out={}; cur=None
    for l in open(f):
        if l.startswith('ZONE'): cur=l.split('"')[1]; out[cur]=[]
        elif cur and re.match(r'\s*-?\d',l): out[cur].append([float(v) for v in l.split()])
    return {k:np.array(v) for k,v in out.items()}
H='/home/user/transition-research/data/hump_greenblatt2006/sa_cfl3d/'
v=zones(H+'nasahump_cfl3d_vel_noplenum_sa.dat'); u=zones(H+'nasahump_cfl3d_uv_noplenum_sa.dat')
print(open(H+'nasahump_cfl3d_vel_noplenum_sa.dat').readline(), open(H+'nasahump_cfl3d_vel_noplenum_sa.dat').readlines()[1])
for z in ['x/c=0.65','x/c=0.8','x/c=0.9','x/c=1.0','x/c=1.1','x/c=1.2']:
    a=v[z]; b=u[z]; y=a[:,1]; U=a[:,2]
    m=y<0.25; y,U=y[m],U[m]; uv=np.interp(y,b[:,1],b[:,2])
    Uy=np.gradient(U,y); dU=U.max()-U.min(); i=np.argmin(uv); dw=dU/Uy.max()
    print('SA hump %s dU %.3f Umin %+.3f dw %.4f -uvpk %.4f -uv/dU2 %.4f nut/(dU dw) %.4f'%(z,dU,U.min(),dw,-uv[i],-uv[i]/dU**2,-uv[i]/Uy[i]/(dU*dw)))
S='/home/user/transition-research/data/tmr_backstep/'
v=zones(S+'backstep_cfl3d_vel_sa.dat'); u=zones(S+'backstep_cfl3d_uv_sa.dat')
print(list(v.keys()),list(u.keys()))
for zv,zu in [('x/H=1','x/H=1'),('x/H=4','x/H=4'),('x/H=6','x/H=6'),('x/H=10','x/H=10')]:
    a=v[zv]; b=u[zu]; y=a[:,1]; U=a[:,2]; m=y<3; y,U=y[m],U[m]
    o=np.argsort(y); y,U=y[o],U[o]; bb=b[np.argsort(b[:,1])]; uv=np.interp(y,bb[:,1],bb[:,2])
    Uy=np.gradient(U,y); dU=U.max()-U.min(); i=np.argmin(uv); dw=dU/Uy.max()
    print('SA step %s dU %.3f Umin %+.3f dw %.3f -uvpk %.4f -uv/dU2 %.4f nut/(dU dw) %.4f'%(zv,dU,U.min(),dw,-uv[i],-uv[i]/dU**2,-uv[i]/Uy[i]/(dU*dw)))
