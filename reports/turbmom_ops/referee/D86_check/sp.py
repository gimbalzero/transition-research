# Independent spatial similarity solve: shoot from the UPPER front downward; edge consistency by damped fixed point.
import numpy as np, sys
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
K=0.401; C=1.118
def run(r,Ylo,Yhi,Pu):
    lam=lambda e: max(K*max(e-Ylo,0)*max(Yhi-e,0)/(Yhi-Ylo),1e-14)
    f=lambda e,q:[q[1],q[2]/lam(e),-q[0]/(2*lam(e))]
    ev=lambda e,q: q[2] if e<-1e-9 else 1.0
    ev.terminal=True; ev.direction=-1
    return solve_ivp(f,(0.0,Ylo+1e-12),[Pu,1.0,0.0],method='DOP853',events=ev,rtol=1e-10,atol=1e-13,dense_output=True,max_step=(Yhi-Ylo)/800)
def solve(r,Ylo,Yhi):
    g=lambda P: run(r,Ylo,Yhi,P).y[1][-1]-r
    a,b=1e-7,1e-2
    while g(a)*g(b)>0 and b<1e3: b*=2
    return run(r,Ylo,Yhi,brentq(g,a,b,xtol=1e-15))
def pts(r,s):
    F=lambda e,v:(s.sol(e)[1]-r)/(1-r)-v
    e0,e1=s.t[-1],0.0
    return {v:brentq(F,e0,e1,args=(v,),xtol=1e-15) for v in (0.01,0.1,0.5,0.9,0.99)}
def S(r,mode):
    Ylo,Yhi=-0.25,0.03
    for it in range(80):
        p=pts(r,solve(r,Ylo,Yhi)); lo,hi,c5=p[0.01],p[0.99],p[0.5]
        if mode=='today': nl,nh=c5+C*(lo-c5),c5+C*(hi-c5)
        else: nh=lo+C*(hi-lo); nl=hi-C*(hi-lo)
        d=max(abs(nl-Ylo),abs(nh-Yhi)); Ylo,Yhi=0.2*Ylo+0.8*nl,0.2*Yhi+0.8*nh
        print(mode,it,d,flush=True)
        if d<1e-11: break
    return 0.5*(1+r)/(1-r)*(p[0.9]-p[0.1]),d,it,(lo,hi,Ylo,Yhi)
for r in (0.6,0.9):
    a=S(r,'today'); b=S(r,'lea')
    print(f"r {r}: S_today {a[0]:.6f} S_LEA {b[0]:.6f} R {b[0]/a[0]:.5f} resid {a[1]:.1e},{b[1]:.1e} it {a[2]},{b[2]}")
    print("  today lo,hi,Ylo,Yhi",np.round(a[3],5),"  lea",np.round(b[3],5))
