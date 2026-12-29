# Toy (not a wall flow, no closure): streamwise speed U stirred by one prescribed roll cell,
# psi = sin(pi y) sin(pi z)/pi ; U=0 at sheet y=0, U=1 at sheet y=1 ; dU/dz=0 at cell sides.
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
def run(Pe,N):
    h=1.0/N; y=np.linspace(0,1,N+1); z=np.linspace(0,1,N+1)
    idx=lambda j,k: j*(N+1)+k
    J,K=np.meshgrid(np.arange(N+1),np.arange(N+1),indexing='ij')
    psi=np.sin(np.pi*y[J])*np.sin(np.pi*z[K])/np.pi
    v= np.sin(np.pi*y[J])*np.cos(np.pi*z[K])      # dpsi/dz  (wall-normal)
    w=-np.cos(np.pi*y[J])*np.sin(np.pi*z[K])      # -dpsi/dy (span)
    n=(N+1)**2; r=[];c=[];d=[]; b=np.zeros(n)
    for j in range(N+1):
        for k in range(N+1):
            i=idx(j,k)
            if j==0 or j==N: r.append(i);c.append(i);d.append(1);b[i]=float(j==N);continue
            km=k-1 if k>0 else 1; kp=k+1 if k<N else N-1
            for (ii,val) in ((idx(j+1,k), Pe*v[j,k]/(2*h)-1/h**2),(idx(j-1,k),-Pe*v[j,k]/(2*h)-1/h**2),
                             (idx(j,kp), Pe*w[j,k]/(2*h)-1/h**2),(idx(j,km),-Pe*w[j,k]/(2*h)-1/h**2),(i,4/h**2)):
                r.append(i);c.append(ii);d.append(val)
    U=sl.spsolve(sp.csc_matrix((d,(r,c)),shape=(n,n)),b).reshape(N+1,N+1)
    wz=np.ones(N+1); wz[[0,-1]]=.5; wz*=h
    nu=((-3*U[0]+4*U[1]-U[2])/(2*h))@wz                 # flux through sheet, units nu*dU/h
    jm=N//2
    dUdy=(U[jm+1]-U[jm-1])/(2*h)
    roll=-(Pe*v[jm]*U[jm])@wz; vis=dUdy@wz           # flux at mid-height, two parts
    core=U[N//4:3*N//4+1,N//4:3*N//4+1]
    return nu,roll,vis,core.max()-core.min(),U.min(),U.max()
for N in (256,384):
    print("N",N)
    prev=None
    for Pe in (100,400,1600,6400):
        nu,roll,vis,sp_,lo,hi=run(Pe,N)
        s='' if prev is None else f" exponent={np.log(nu/prev)/np.log(4):.3f}"
        print(f"Pe={Pe:5d} flux={nu:8.3f} mid:roll={roll:8.3f} mid:visc={vis:7.3f} core_spread={sp_:.3f} U in[{lo:.3f},{hi:.3f}]"+s); prev=nu
# nested-sheet count: delta+ -> sqrt(delta+) per generation (stated assumption)
for yp in (180,5000,1e5):
    d=yp;n=0
    while d>2: d=np.sqrt(d);n+=1
    print("nested generations for y+",yp,"->",n)
