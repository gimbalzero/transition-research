import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from fit import damp
nu=1/2000.; H=2.0
def profiles(u1,u2):
    k=0.41
    A=lambda y: u1/(k*y+nu/u1)-u2/(k*(H-y)+nu/u2)           # two wall layers
    def B(y):                                               # same with the log parts smoothed by a quadratic wake term
        return A(y)+0.6*(u1*y/H**2-u2*(H-y)/H**2)*(-1)
    def C(y):                                               # outer profile with the core slope flattened by half a wake
        return A(y)*(1+0.3*np.sin(np.pi*y/H)**2)
    return {'two logs':A,'with wake':B,'fuller core':C}
def operator(S,kap,Ad,cr,mode):
    y0=np.linspace(1e-6,H-1e-6,40001)
    d=y0*(H-y0)/H if mode=='harm' else np.minimum(y0,H-y0)
    s=np.linspace(-1,1,81);w=1-s*s;w/=w.sum()
    V=S(y0[:,None]+cr*d[:,None]*s);Om=V@w;Q=np.sqrt(V**2@w)
    F=damp(kap,d,Q,nu,Ad)*Om;r=cr*d;W=np.gradient(y0)
    def tau(y):
        m=np.abs(y-y0)<r
        return np.sum(0.75*(1-((y-y0[m])/r[m])**2)/r[m]*F[m]*W[m])
    return tau
def operator2(S,kap,Ad,cr,mode):     # second code: Gauss quadrature, support found by root finding
    xg,wg=np.polynomial.legendre.leggauss(64)
    d=lambda t: t*(H-t)/H if mode=='harm' else np.minimum(t,H-t)
    s,ws=np.polynomial.legendre.leggauss(48);ws=ws*(1-s*s);ws/=ws.sum()
    def F(y0):
        V=S(y0[:,None]+cr*d(y0)[:,None]*s);Om=V@ws;Q=np.sqrt(V**2@ws)
        return damp(kap,d(y0),Q,nu,Ad)*Om
    def tau(y):
        a=brentq(lambda t:t+cr*d(t)-y,1e-9,y);b=brentq(lambda t:t-cr*d(t)-y,y,H-1e-9)
        tot=0
        for lo,hi in zip(np.linspace(a,b,9)[:-1],np.linspace(a,b,9)[1:]):
            t=0.5*(hi+lo)+0.5*(hi-lo)*xg;r=cr*d(t)
            tot+=0.5*(hi-lo)*np.sum(wg*0.75*np.clip(1-((y-t)/r)**2,0,None)/r*F(t))
        return tot
    return tau
out={}
for ratio in [4,2]:
    u1,u2=1.0,1/np.sqrt(ratio)
    for pn,S in profiles(u1,u2).items():
        ym=brentq(S,0.2,H-0.05)
        for vn,(kap,Ad,cr,mode) in {'F3 harm':(0.317,35.9,0.785,'harm'),'F3 cr.7':(0.326,31.3,0.7,'harm'),'F3 cr.9':(0.302,47.4,0.9,'harm'),'F3 near':(0.218,31.5,0.896,'near')}.items():
            z=[]
            for op in (operator,operator2):
                t=op(S,kap,Ad,cr,mode); z.append(brentq(t,ym-0.4,min(ym+0.4,H-0.03),xtol=1e-7))
            print(f'ratio {ratio} {pn:11s} {vn:8s} ym/H={ym/H:.3f} Delta/H={(z[0]-ym)/H:+.4f} second code {(z[1]-ym)/H:+.4f}',flush=True)
