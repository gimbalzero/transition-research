# Independent 2-D checks in primitive variables (velocity + pressure projection), not vorticity form.
import numpy as np
from fractions import Fraction as F
def ops(n):
    k=np.fft.fftfreq(n,1/n); KX,KY=np.meshgrid(k,k,indexing='ij'); K2=KX**2+KY**2; K2i=np.where(K2>0,1/np.where(K2>0,K2,1),0)
    return KX,KY,K2i
def phys(h): return np.fft.ifft2(h,norm='forward').real
def spec(f): return np.fft.fft2(f,norm='forward')
def rhs(u,v,KX,KY,K2i,u2=None,v2=None):
    # -P[(a.grad) b] with a=(u,v), b=(u2,v2) default b=a; returns hats
    if u2 is None: u2,v2=u,v
    U2,V2=spec(u2),spec(v2)
    nx=u*phys(1j*KX*U2)+v*phys(1j*KY*U2); ny=u*phys(1j*KX*V2)+v*phys(1j*KY*V2)
    NX,NY=-spec(nx),-spec(ny); d=(KX*NX+KY*NY)*K2i
    return NX-KX*d, NY-KY*d
def vel_from_psi(psih,KX,KY): return phys(-1j*KY*psih), phys(1j*KX*psih)  # u=-psi_y, v=psi_x (triad note convention)
# (a) equal-radius triad
n=32; KX,KY,K2i=ops(n)
for sgn in (1,-1):
    om=np.zeros((n,n),complex)
    for m in ((2,1),(2,-1),(-4,0)):
        om[m]=sgn; om[(-m[0],-m[1])]=sgn
    psih=-om*K2i; u,v=vel_from_psi(psih,KX,KY)
    UT,VT=rhs(u,v,KX,KY,K2i); ut,vt=phys(UT),phys(VT)
    print('triad sign',sgn,'C',np.mean(u*v),'dC/dt',np.mean(ut*v+u*vt),'expected',float(F(-44,125))*sgn)
# (b) wake packet, full field incl. mean, u=psi_y v=-psi_x? note uses omega coefficients as triad note; build from omega
def wake(N,n=128):
    KX,KY,K2i=ops(n); x=np.arange(n)*2*np.pi/n; X,Y=np.meshgrid(x,x,indexing='ij')
    A=1+np.cos(Y)/4; ps=np.zeros_like(X)
    for (a,b) in ((2,3),(3,-2),(-5,-1)):
        ps+= -2*np.cos(N*(a*X+b*Y))/(a*a+b*b)
    out={}
    for s in (1,-1):
        psi=s*A*ps/N; ph=spec(psi); u,v=vel_from_psi(ph,KX,KY)
        U=-1-np.cos(Y); uf,vf=u+U,v
        UT,VT=rhs(uf,vf,KX,KY,K2i); ut,vt=phys(UT),phys(VT)
        utp=ut-ut.mean(0,keepdims=True); vtp=vt-vt.mean(0,keepdims=True)
        up=uf-uf.mean(0,keepdims=True); vp=vf-vf.mean(0,keepdims=True)
        out[s]=(utp*vp+up*vtp).mean(0)  # C_t(y)
    dCt=out[1]-out[-1]; ky=np.fft.fftfreq(n,1/n); dy=np.fft.ifft(1j*ky*np.fft.fft(dCt)).real
    wtt=dy  # Delta w_tt = d/dy Delta C_t
    hdd=(wtt[0]/2-wtt[n//4])/(-1.0)
    return hdd,dy[0]
for N in (4,8):
    print('wake N',N,'Delta hddot, centre deriv',wake(N))
print('limit 36/169*N: ', [36/169*N for N in (4,8)])
