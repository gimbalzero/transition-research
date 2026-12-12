import numpy as np
from numpy.polynomial import legendre as L
S=1.0; zq,wq=L.leggauss(200); a,b=0.2,0.8
z=a+(b-a)*(zq+1)/2; w=wq*(b-a)/2
def C(t,eps,ell=4):
    P=L.legval(2*(z-a)/(b-a)-1,[0]*ell+[1]); dens=(1+eps*P); dens=dens/np.sum(w*dens)
    tot=0
    for sgn in (1,-1):
        r0=sgn*np.sqrt(1/z-1); r=r0-S*t
        V0=np.sqrt(4/(1+r0**2)); Vt=V0*(1+r0**2)/(1+r**2)
        tot+=np.sum(w*dens*(-r*Vt**2/2))/2
    return tot
h=0.02
for eps in (0.5,-0.5):
    f=[C(k*h,eps) for k in (-2,-1,0,1,2)]
    d1=(f[3]-f[1])/(2*h); d3=(f[4]-2*f[3]+2*f[1]-f[0])/(2*h**3)
    M=[np.sum(w*(1+eps*L.legval(2*(z-a)/(b-a)-1,[0]*4+[1]))/np.sum(w*(1+eps*L.legval(2*(z-a)/(b-a)-1,[0]*4+[1])))*z**j) for j in range(5)]
    print('eps',eps,'C(0)',round(f[2],12),'dC',round(d1,6),'d3C',round(d3,4),'M0..M4',np.round(M,6))
