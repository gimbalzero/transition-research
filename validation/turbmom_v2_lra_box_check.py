"""Exploration, screen-grade: is turbmom_v2_lra_box.py right?  Memory by uniform time steps and transfer by midpoint sums, written apart from it, on its own spectrum;
then two guesses why -S is not the published 0.66 (made after the answer was known).   Page: reports/turbmom_ops/ideas/v2_lra_box.md."""
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_v2_lra_box as m  # noqa: E402

c=(0.008,48,8,8,80)
b=m.Lagrangian(*c).solve(); k=b.k; E=b.E; L=np.log(k); lE=CubicSpline(L,np.log(E))
Ef=lambda q: np.where((q>k[0])&(q<k[-1]),np.exp(lE(np.log(np.clip(q,k[0],k[-1])))),0)
# brute force: G on uniform time steps, midpoint sums in p and angle, d3q form of the damping
kk=np.geomspace(k[0],k[-1],140); lw=np.log(kk[1]/kk[0]); Eb=Ef(kk*0.999999)
mu_=(np.arange(400)+.5)/200-1
Jb=np.array([[ (kk[j]/a)/2*np.sum((1-mu_**2)**2/(1+(kk[j]/a)**2-2*kk[j]/a*mu_))/200 for j in range(140)] for a in kk])
M=Jb*kk[:,None]*kk[None,:]*Eb[None,:]*kk[None,:]*lw
dt=0.02; n=6000; Phi=np.zeros(140); I=np.zeros(140); mu=np.zeros(140); G=np.ones(140); H=[np.zeros(140)]
for s in range(n):
    Pn=Phi+dt*(kk**2+mu)
    for _ in range(3):
        Gn=np.exp(-Pn); In=I+dt*0.5*(G+Gn); mn=M@In; Pn=Phi+dt*(kk**2+0.5*(mu+mn))
    Phi,I,mu,G=Pn,In,mn,np.exp(-Pn); H.append(Phi)
H=np.array(H); t=np.arange(n+1)*dt
PhiM=b.memory(E)
for a in (0.05,0.2,0.6):
    for T in (2.,8.):
        ma=np.exp(CubicSpline(L,np.log(np.maximum(PhiM[:,np.searchsorted(b.t,T)],1e-300)))(np.log(a))); tb=b.t[np.searchsorted(b.t,T)]
        br=np.interp(np.log(a),np.log(kk),H[int(round(tb/dt))])
        print("memory k",a,"t %.2f"%tb,"brute %.4f program %.4f"%(br,ma))
# transfer: smaller leg p on a midpoint log grid, larger leg q on a midpoint grid; both orders added point by point
def T(a,np_=600,nq=60):
    lk=np.log(kk); tot=0; wt=np.diff(t[::5]); st=H[::5]
    col=lambda q: np.array([np.interp(np.log(q),lk,h) for h in st])
    le=np.linspace(np.log(k[0]),np.log(k[-1]),np_+1); pp=np.exp((le[1:]+le[:-1])/2); d=le[1]-le[0]
    for chunk in np.array_split(pp,12):
        lo=np.maximum(chunk,abs(a-chunk)); hi=a+chunk
        q=lo[:,None]+(hi-lo)[:,None]*(np.arange(nq)+.5)/nq; p=chunk[:,None]+0*q
        P=col(np.array([[a]]))+col(chunk[:,None])+col(np.clip(q,k[0],k[-1])); g=np.exp(-P); inc=np.diff(P,axis=0); sm=np.abs(inc)<1e-8
        th=(wt[:,None,None]*np.where(sm,g[:-1],(g[:-1]-g[1:])/np.where(sm,1,inc))).sum(0)
        f=0
        for u,v in ((p,q),(q,p)):
            x=(u*u+v*v-a*a)/(2*u*v); y=(a*a+v*v-u*u)/(2*a*v); z=(a*a+u*u-v*v)/(2*a*u)
            f=f+u/a*(x*y+z**3)*Ef(v)*(a*a*Ef(u)-u*u*Ef(np.array([a])))
        tot+=np.sum(th*a/(p*q)*f*(q<k[-1])*((hi-lo)/nq)[:,None]*p)*d
    return tot
b.balance(np.log(E),b.theta(PhiM)); Ts=CubicSpline(L,b.T)
for a in (0.03,0.1,0.2,0.4,0.8): print("transfer k",a,"brute %.4f program %.4f viscous loss %.4f"%(T(a),Ts(np.log(a)),2*a*a*Ef(np.array([a]))[0]))


class Half(m.Lagrangian):
    def __init__(self, *a):
        super().__init__(*a)
        self.J = self.J / 2


class OneRate(m.Lagrangian):
    def theta(self, Phi):
        r = 1 / self.piece(Phi, np.diff(self.t)).sum(1)
        f = CubicSpline(L, np.log(r))
        return 1 / (r[self.i] + np.exp(f(np.log(self.s))) + np.exp(f(np.log(self.g))))


for name, cls in (("half the damping (the old misprint)", Half), ("one rate per size, 1/int G", OneRate)):
    print("%-36s -S %.3f" % (name, cls(*c).solve().numbers()["S"]))
