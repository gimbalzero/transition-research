import numpy as np
from fractions import Fraction as F
# (c) Kelvin modes: integrate exact solution numerically and finite-difference C(t)
S=1.0
def C_ens(slopes,t):
    tot=0
    for r0 in slopes:
        r=r0-S*t; V=(1+r0**2)/(1+r**2)  # V*(1+r^2) const (2-D Orr), K0 per realization = V0^2(1+r0^2)/4 -> set V0 so K0=1
        V0=np.sqrt(4/(1+r0**2)); Vt=V0*V
        tot+= -r*Vt**2/2    # <uv> = -r V^2/2
    return tot/len(slopes)
h=1e-5
for lab,sl in (('A',(-1,1)),('B',(-3,-1/3,1/3,3))):
    print('shear',lab,'dC/dt/(SK)=',(C_ens(sl,h)-C_ens(sl,-h))/(2*h))
# (d) wake phase: numeric R_s and width-rate difference with A bump, phi=a y^2
y=np.linspace(-3,3,6001); hgt=1.0; k=2.0; a=0.7
A=np.exp(-((np.abs(y)-hgt)/0.15)**2)  # A'(h)=0 at |y|=h
th=np.linspace(0,2*np.pi,400,endpoint=False)
R={}
for s in (1,-1):
    phi=a*y**2; Ay=np.gradient(A,y); phy=np.gradient(phi,y)
    u=Ay[:,None]*np.cos(th)[None,:]-A[:,None]*s*phy[:,None]*np.sin(th)[None,:]
    v=k*A[:,None]*np.sin(th)[None,:]
    R[s]=-(u*v).mean(1)
dUt=np.gradient(R[1]-R[-1],y)
i=np.argmin(abs(y-hgt)); print('wake phase dUt(h)',dUt[i],'formula 2kaA^2',2*k*a*A[i]**2)
# (h) Gamma
g=lambda m: F(-24*m*m*(m*m-3),m**4+2*m*m+9)
d=[F(-7,162),F(28,81),F(-1,2),F(16,81)]
print('Gamma',2*sum(dd*g(m) for dd,m in zip(d,(1,2,3,4))),'claimed',F(24080,8019))
print('sum d, d/m^2, m^2 d', sum(d), sum(dd/m**2 for dd,m in zip(d,(1,2,3,4))), sum(dd*m*m for dd,m in zip(d,(1,2,3,4))))
# (g) probes
print('h(1)',g(1)-F(1,1)*(-24*F(1,4)*(F(1,4)-3)/(F(1,16)+F(1,2)+9)),'claimed',F(116,51))
hfun=lambda t: float(-24*t*t*(t*t-3)/(t**4+2*t*t+9) - (-24*(t/2)**2*((t/2)**2-3)/((t/2)**4+2*(t/2)**2+9)))
ts=np.logspace(-4,4,20001); hv=np.array([hfun(t) for t in ts])
print('max |h|/(6t^2) t<=1',max(abs(hv[ts<=1])/(6*ts[ts<=1]**2)),' max |h| t^2/360 t^2>=2',max(abs(hv[ts**2>=2])*ts[ts**2>=2]**2/360))
# polarization radius sec3 difference 16/11
dd=[F(5,10),F(-8,10),F(3,10)]
print('radius 3-scale diff',2*sum(x*g(m) for x,m in zip(dd,(1,2,3))),'claimed 16/11')
# matched wakes ratios
print('S ratio',0.21/0.12,'peak ratio',0.054/0.029,(0.052/0.031,0.056/0.027),'peak/beta',0.029/0.12,0.054/0.21)
