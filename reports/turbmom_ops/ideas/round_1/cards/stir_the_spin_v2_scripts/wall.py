import numpy as np
from fit import damp
Re=1000.;nu=1/Re
def S_sh(y):   # sheared wall (Musker-like), and a zero-stress wall with pressure gradient P
    y=np.abs(y); return Re/(1+0.41*y*Re)
def S_zero(y):
    y=np.abs(y); P=1.0; return (P*y/nu)/(1+0.41*(y/(nu**2/P)**(1/3))**1.5)
def F3c(S,y,cr=0.896,kap=0.218,A=31.5):
    s,w=np.polynomial.legendre.leggauss(64);w=w*(1-s*s);w/=w.sum()
    t,wt=np.polynomial.legendre.leggauss(64)
    a,b=y/(1+cr),y/(1-cr); y0=0.5*(a+b)+0.5*(b-a)*t
    V=S(y0[:,None]*(1+cr*s[None,:]));Om=V@w;Q=np.sqrt(V**2@w)
    F=damp(kap,y0,Q,nu,A,it=400)*Om; z=(y-y0)/(cr*y0)
    return np.sum(0.5*(b-a)*wt*0.75*(1-z*z)/(cr*y0)*F)
def F1(S,y,kap=.3512,A=21.89,c=.6387):
    h=1e-6*y; Sp=(S(y+h)-S(y-h))/(2*h); Q=np.sqrt(S(y)**2+(c*kap*y*Sp)**2)
    return damp(kap,np.array([y]),np.array([Q]),nu,A,it=400)[0]*S(y)
for nm,S in [('sheared wall',S_sh),('zero-stress wall',S_zero)]:
    for fn,f in [('F1',F1),('F3c',F3c)]:
        ys=np.array([2e-5,4e-5,8e-5,1.6e-4]); t=np.array([f(S,y) for y in ys])
        print(nm,fn,'tau exponent',np.round(np.diff(np.log(t))/np.log(2),3))
