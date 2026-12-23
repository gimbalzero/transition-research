import numpy as np
s=np.linspace(-1,1,121); t=np.linspace(0,1,2001)
def proj(z):
    rho=np.sqrt(z*z+(1-z*z)*t*t); f=np.where(rho<1,(1-np.minimum(rho,1))**4*(4*rho+1),0)
    return (1-z*z)*np.trapezoid(f*t,t)
w=np.array([proj(z) for z in s]); w/=w.sum(); FAC=float(np.sqrt(0.2/np.sum(w*s*s)))
