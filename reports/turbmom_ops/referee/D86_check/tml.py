# Temporal mixing layer, mixing length l = kappa*H(y-Ylo, Yhi-y), edges at +-cp*h (symmetric), h = 1% half-width.
# -h' z F' = d/dz(Lam^2 F'^2)  ->  sqrt(g)' = -h' z/(2 Lam), F' = sqrt(g)/Lam, front zf < cp.
import numpy as np
from scipy.integrate import cumulative_trapezoid as ct
from scipy.optimize import brentq
k=0.401
def sol(cp, zf, n=400001):
    z=np.linspace(0,zf,n)
    Lam=k*(cp+z)*(cp-z)/(2*cp)
    I=-ct(z/Lam,z,initial=0); I=I-I[-1]   # = int_z^zf z'/Lam
    phi=0.5*I/Lam          # F'/h'
    tot=2*np.trapezoid(phi,z)  # F' integral over [-zf,zf] = 1/h'
    hp=1/tot
    Fp=hp*phi
    F=0.5+ct(Fp,z,initial=0)
    return z,F,Fp,hp
def f99(zf,cp):
    z,F,Fp,hp=sol(cp,zf)
    return np.interp(1.0,z,F)-0.99
def solve(cp):
    zf=brentq(lambda s:f99(s,cp),1.0+1e-6,cp-1e-9)
    z,F,Fp,hp=sol(cp,zf)
    z90=np.interp(0.9,F,z); w=2*z90
    dw=hp/ Fp.max()  # vorticity thickness growth = h' * (1/(max F' in h units))
    return zf,hp,w,hp*w,1/Fp.max()
c=1.118
for cp in (c,2*c-1):
    print(cp, solve(cp))
a=solve(c); b=solve(2*c-1)
print("R (10-90 growth) =",b[3]/a[3]," R(h growth)=",b[1]/a[1], " R(vort thickness)=",(b[1]*b[4])/(a[1]*a[4]))
