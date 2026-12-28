"""Free-slip sinusoidal shear flow between two walls (y'=0..2), Fourier in x,z, cos/sin in y'.
u,w ~ cos(b n y'), v ~ sin(b n y'), b=pi/2; laminar -sqrt2 cos(b y'); force keeps it. Galerkin on |k|<K, products free of aliasing."""
import numpy as np, scipy.fft as sf
b=np.pi/2
class Net:
    def __init__(s,Re,K,Lx=1.75*np.pi,Lz=1.2*np.pi):
        s.nu=1/Re;s.K=K;s.al=2*np.pi/Lx;s.ga=2*np.pi/Lz
        s.mx=int(K/s.al);s.mz=int(K/s.ga);s.my=int(K/b)
        s.Nx=sf.next_fast_len(3*s.mx+1);s.Nz=sf.next_fast_len(3*s.mz+1,real=True);s.Ny=(3*s.my+1)//2+1
        s.ix=np.r_[0:s.mx+1,-s.mx:0];n=np.arange(s.my+1)
        s.kx=(s.al*s.ix)[None,:,None];s.kz=(s.ga*np.arange(s.mz+1))[None,None,:];s.n=n;s.ky=(b*n)[:,None,None]
        s.k2=s.kx**2+s.ky**2+s.kz**2
        s.mask=(s.k2<=K*K)&(s.k2>0)
        s.ik2=np.where(s.k2>0,1/np.where(s.k2>0,s.k2,1),0)
        y=(np.arange(s.Ny)+.5)*2/s.Ny
        s.C=np.cos(b*np.outer(y,n));s.S=np.sin(b*np.outer(y,n))
        w=np.full(s.my+1,2/s.Ny);w0=w.copy();w0[0]=1/s.Ny
        s.Ci=(s.C*w0).T;s.Si=(s.S*w).T
        s.F=np.zeros((3,)+s.mask.shape,complex);s.F[0,1,0,0]=-np.sqrt(2)*b*b*s.nu
        # weights of |a|^2 in the volume mean of |u|^2 (real field: kz>0 counts twice; cos^2 mean 1/2 but n=0)
        s.wt=np.where(np.arange(s.mz+1)>0,2.,1.)[None,None,:]*np.where(n>0,.5,1.)[:,None,None]
        # real degrees of freedom per stored coefficient set (kz=0: hermitian pairs share)
        h=((s.kx!=0)|(s.kz!=0))
        d=np.where(h,np.where(n[:,None,None]>0,4.,2.),2.)   # complex: 2 amplitudes for n>0, 1 for n=0; k_h=0: u,w real
        s.dof=np.where(s.mask,np.where((s.kz==0)&(s.kx!=0),d/2,d),0)
        s.ndof=int(round(s.dof.sum()))
    def tophys(s,a,par):   # a (...,ny,nx,nz)
        M=s.C if par else s.S
        sh=a.shape[:-3];g=np.matmul(M,a.reshape(sh+(s.my+1,-1)))
        f=np.zeros(sh+(s.Ny,s.Nx,s.Nz//2+1),complex)
        g=g.reshape(sh+(s.Ny,2*s.mx+1,s.mz+1));f[...,:s.mx+1,:s.mz+1]=g[...,:s.mx+1,:];f[...,-s.mx:,:s.mz+1]=g[...,-s.mx:,:]
        return sf.irfft2(f,s=(s.Nx,s.Nz),norm='forward',overwrite_x=True)
    def tospec(s,p,par):
        f=sf.rfft2(p,norm='forward')[...,:s.mz+1];g=np.concatenate([f[...,:s.mx+1,:],f[...,-s.mx:,:]],-2)
        sh=g.shape[:-3]
        return np.matmul(s.Ci if par else s.Si,g.reshape(sh+(s.Ny,-1))).reshape(sh+(s.my+1,2*s.mx+1,s.mz+1))
    def phys(s,a):         # a (...,3,ny,nx,nz) -> u,v,w,ox,oy,oz ; d/dy cos=-b n sin, d/dy sin=b n cos
        u,v,w=a[...,0,:,:,:],a[...,1,:,:,:],a[...,2,:,:,:];ikx,ikz=1j*s.kx,1j*s.kz
        c=s.tophys(np.stack([u,w,ikz*u-ikx*w]),True)
        q=s.tophys(np.stack([v,-s.ky*w-ikz*v,ikx*v+s.ky*u]),False)
        return c[0],q[0],c[1],q[1],c[2],q[2]
    def proj(s,cx,cy,cz):
        d=(1j*s.kx*cx+s.ky*cy+1j*s.kz*cz)*s.ik2      # div -> cos; phi=-div/k2 ; subtract grad phi
        return np.stack([cx+1j*s.kx*d,cy-s.ky*d,cz+1j*s.kz*d],-4)*s.mask
    def cross(s,P,Q):      # u_P x om_Q
        return P[1]*Q[5]-P[2]*Q[4],P[2]*Q[3]-P[0]*Q[5],P[0]*Q[4]-P[1]*Q[3]
    def back(s,c):
        g=s.tospec(np.stack([c[0],c[2]]),True);return s.proj(g[0],s.tospec(c[1],False),g[1])
    def rhs(s,a):
        P=s.phys(a);return s.back(s.cross(P,P))-s.nu*s.k2*a+s.F
    def rhs2(s,a,da,rest): # da (Q,3,...), rest (Q,ny,nx,nz) 0/1: the unfollowed
        P=s.phys(a);D=s.phys(da)
        A=s.cross(P,D);B=s.cross(D,P);c=s.cross(P,P)
        return s.back(c)-s.nu*s.k2*a+s.F,(s.back([A[i]+B[i] for i in range(3)])-s.nu*s.k2*da)*rest[:,None]
    def norm2(s,a):return (s.wt*(abs(a)**2).sum(-4)).sum((-3,-2,-1))
    def step(s,a,h):
        k1=s.rhs(a);k2=s.rhs(a+h/2*k1);k3=s.rhs(a+h/2*k2);k4=s.rhs(a+h*k3);return a+h/6*(k1+2*k2+2*k3+k4)
    def step2(s,a,d,r,h):
        k1,l1=s.rhs2(a,d,r);k2,l2=s.rhs2(a+h/2*k1,d+h/2*l1,r);k3,l3=s.rhs2(a+h/2*k2,d+h/2*l2,r);k4,l4=s.rhs2(a+h*k3,d+h*l3,r)
        return a+h/6*(k1+2*k2+2*k3+k4),d+h/6*(l1+2*l2+2*l3+l4)
    def rand(s,rng,Q=None):
        sh=(3,s.Ny,s.Nx,s.Nz) if Q is None else (Q,3,s.Ny,s.Nx,s.Nz)
        p=rng.standard_normal(sh);g=s.tospec(np.stack([p[...,0,:,:,:],p[...,2,:,:,:]]),True)
        a=s.proj(g[0],s.tospec(p[...,1,:,:,:],False),g[1])*np.exp(-s.k2/8)
        return a/np.sqrt(s.norm2(a))[...,None,None,None,None] if Q is not None else a/np.sqrt(s.norm2(a))
    def lam(s):
        a=np.zeros((3,)+s.mask.shape,complex);a[0,1,0,0]=-np.sqrt(2);return a
