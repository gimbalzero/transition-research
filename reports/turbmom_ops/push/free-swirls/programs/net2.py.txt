"""Same equations as net.py, faster: real matrix products, one disturbance at a time (cache), truth transforms shared, only stored waves transformed."""
import numpy as np, scipy.fft as sf
from net import Net as N0,b
def rm(M,g):   # real matrix on the first of the last three axes of a complex array (...,n,rest)
    sh=g.shape;r=np.ascontiguousarray(g).view(float).reshape(sh[:-3]+(sh[-3],-1))
    return np.matmul(M,r).view(complex).reshape(sh[:-3]+(M.shape[0],)+sh[-2:])
class Net(N0):
    def tophys(s,a,par):
        g=rm(s.C if par else s.S,a);x=np.zeros(g.shape[:-2]+(s.Nx,s.mz+1),complex)
        x[...,:s.mx+1,:]=g[...,:s.mx+1,:];x[...,-s.mx:,:]=g[...,-s.mx:,:]
        x=sf.ifft(x,axis=-2,norm='forward',overwrite_x=True)
        return sf.irfft(x,n=s.Nz,axis=-1,norm='forward')
    def tospec(s,p,par):
        f=sf.fft(sf.rfft(p,axis=-1,norm='forward')[...,:s.mz+1],axis=-2,norm='forward',overwrite_x=True)
        return rm(s.Ci if par else s.Si,np.concatenate([f[...,:s.mx+1,:],f[...,-s.mx:,:]],-2))
    def rhs2(s,a,da,rest):
        P=s.phys(a);c=s.cross(P,P);o=np.empty_like(da)
        for q in range(len(da)):
            D=s.phys(da[q]);A=s.cross(P,D);B=s.cross(D,P)
            for i in range(3):A[i].__iadd__(B[i])
            t=s.back(A);t-=s.nu*s.k2*da[q];t*=rest[q];o[q]=t
        return s.back(c)-s.nu*s.k2*a+s.F,o
