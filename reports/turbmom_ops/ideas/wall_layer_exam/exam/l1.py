import numpy as np
from scipy.optimize import brentq
from solver import l5186, H, RE5
nu=1e-3; y=0.1; S=1.0; al=1.0; c=.62; k=.39; A=24.
for tw in [1e-2,1e-4,1e-6,1e-8,1e-10,1e-12]:
    u=np.sqrt(tw); yp=y*u/nu; tp=lambda z: 1+al*z*nu/u**3   # z in wall units
    ya=max(yp,H)
    out=[]
    for conv in ('raw','norm'):
        l0=float(l5186(np.array(yp)))/(np.sqrt(1-ya/RE5) if conv=='norm' else 1)
        out.append((l0*np.sqrt(tp(ya))*nu/u*S)**2)
    M=yp*(y*0+nu*S/u**2)/(1-c*c)     # uniform S: M = y+ S+/(1-c^2)
    D=1-np.exp(-yp*np.sqrt(tp(yp))/A); q=(k*D*M)**2*tp(yp)*tw
    z=brentq(lambda z: z*np.sqrt(tw+al*z)/nu-24.9,0,1e3)   # physical y_e
    ys=max(y,z); D=1-np.exp(-y*np.sqrt(tw+al*ys)/nu/24.9); r=(.401*y*D*S)**2
    print('tau_w %.0e  P raw %.3e  P norm %.3e  Q %.3e  R %.6e'%(tw,out[0],out[1],q,r))
print('L4 cylinder r_w=22')
tau=lambda z:22/(22+z); ye=brentq(lambda z:z*np.sqrt(tau(z))-24.9,1,1e4); print(' R y_e %.2f'%ye)
for z in (10,20,40):
    ys=max(z,ye); G=(.352-.639)*np.log(1+ys/22)+np.log((1-np.exp(-z*np.sqrt(tau(ys))/24.9))/(1-np.exp(-z/24.9)))
    print(' y=%d  P G=%.3f  R G=%.3f'%(z,.5*np.log(tau(max(z,H))),G))
