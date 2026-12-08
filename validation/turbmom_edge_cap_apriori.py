# A-priori test: stress length capped by the distance to the turbulent edge (c*delta99), ZPG + APG BLs.
import os; os.chdir(os.path.join(os.path.dirname(__file__), '..'))
import sys; sys.path.insert(0,'src'); import numpy as np
from scipy.optimize import minimize
from turbmom.data import load_all
K,A,P=0.4066,26.03,2/3
def predict(yp,eta,tau,c,m):
    g=np.maximum(1-eta/c,0)**m
    l=K*yp*(1-np.exp(-yp/A))*np.minimum(np.maximum(tau,0)**P,g)
    t=np.maximum(tau,0); S=2*t/(1+np.sqrt(1+4*l**2*t))
    return np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(yp))])
# ZPG cases
Z=[]
for q in load_all(True):
    if q.geometry!="bl" or q.Re_tau<300: continue
    m=q.eta<=1.0; Z.append((q.meta["Re_theta"],q.yp[m],q.eta[m],q.tau[m],q.U[m]))
# APG cases (a few stations each)
Ap=[]
for case in ("b1n","b2n","m13n","m16n","m18n"):
    d=np.load(f"data/apg_bl_dns/bobke2017_{case}.npz"); nu=float(d["nu"][0])
    for j in (40,70,100,130,150):
        i=d["idx"][j]; y=d["y"][j].astype(float); U=d["U"][j].astype(float); uv=d["uv"][j].astype(float); ut=d["ut"][i]
        yp=y*ut/nu; eta=y/d["delta99"][i]; S=np.gradient(U,y)*nu/ut**2; tau=S-uv/ut**2; m=eta<=1.0
        Ap.append((case,d["x"][i],d["beta"][i],yp[m],eta[m],tau[m],U[m]/ut))
def err(c,m,case):
    _,yp,eta,tau,U=case[-5:] if len(case)==5 else case[-4:]
def cferr(c,m,yp,eta,tau,U):
    Um=predict(yp,eta,tau,c,m); return (U[-1]/Um[-1])**2-1
fit=[z for z in Z if abs(z[0]-2001)<2][0]
r=minimize(lambda x: cferr(x[0],x[1],*fit[1:])**2 + 1e-4*(x[1]-1)**2,[1.2,1.0],method="Nelder-Mead")
c,m=r.x; print(f"edge cap fitted on ZPG Re_theta 2001: c={c:.3f} (edge at c*delta99), m={m:.3f}")
print("ZPG a-priori: "+" ".join(f"{z[0]:.0f}:{100*cferr(c,m,*z[1:]):+.1f}%" for z in Z))
print("APG a-priori (no cap -> with cap):")
for case,x,beta,yp,eta,tau,U in Ap:
    print(f"  {case:5s} x={x:6.0f} beta={beta:5.2f}  no-cap {100*cferr(99,1,yp,eta,tau,U):+6.1f}%   cap {100*cferr(c,m,yp,eta,tau,U):+6.1f}%")
