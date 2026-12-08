# Damping in local-stress wall units: D = 1 - exp(-y+ tau^s / A). Scan s (kappa, A, p refit on channel
# Re_tau>=550), then fit s on all channel cases; score Couette, open channel, ZPG and APG BL (a-priori).
import os; os.chdir(os.path.join(os.path.dirname(__file__), '..'))
import sys; sys.path.insert(0,'src'); import numpy as np
from scipy.optimize import minimize
from turbmom.data import load_all
from turbmom import rans1d
P=load_all(True); CAP=1.118
def lfun(yp,eta,tau,k,A,p,s,cap=None):
    t=np.maximum(tau,1e-12); F=t**p
    if cap: F=np.minimum(F,np.maximum(1-eta/cap,0))
    return k*yp*F*(1-np.exp(-yp*t**s/A))
def mk(k,A,p,s):
    def f(yp,eta,S,ctx): l=lfun(yp,eta,ctx["tau"],k,A,p,s); return l**2*np.abs(S)
    return f
geom=lambda q:"channel" if q.geometry=="open_channel" else q.geometry
ch=[q for q in P if q.geometry=="channel" and q.Re_tau>500]
def apri(yp,eta,tau,U,k,A,p,s,cap):
    l=lfun(yp,eta,tau,k,A,p,s,cap); t=np.maximum(tau,0); S=2*t/(1+np.sqrt(1+4*l**2*t))
    Um=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(yp))]); return (U[-1]/Um[-1])**2-1
BL=[(q.meta["Re_theta"],q.yp[q.eta<=1],q.eta[q.eta<=1],q.tau[q.eta<=1],q.U[q.eta<=1]) for q in P if q.geometry=="bl" and q.Re_tau>300]
AP=[]
for case in ("b1n","b2n","m13n","m16n","m18n"):
    d=np.load(f"data/apg_bl_dns/bobke2017_{case}.npz"); nu=float(d["nu"][0])
    for j in (40,70,100,130):
        i=d["idx"][j]; y=d["y"][j].astype(float); U=d["U"][j].astype(float); uv=d["uv"][j].astype(float); ut=d["ut"][i]
        yp=y*ut/nu; eta=y/d["delta99"][i]; S=np.gradient(U,y)*nu/ut**2; tau=S-uv/ut**2; m=eta<=1
        AP.append((case,d["Ret"][i],d["beta"][i],yp[m],eta[m],tau[m],U[m]/ut))
for s in (0.0, 0.5, 1.0):
    loss=lambda x: np.mean([rans1d.compare(q,rans1d.solve(mk(x[0],x[1],x[2],s),q.geometry,q.Re_tau))["U_rms"]**2 for q in ch])
    k,A,p=minimize(loss,[0.41,26,0.66],method="Nelder-Mead",options=dict(xatol=1e-3,fatol=1e-6)).x
    f=mk(k,A,p,s); res={}
    for q in P:
        if q.geometry=="bl": continue
        if q.geometry=="pipe": continue
        res.setdefault(q.geometry+("_lo" if q.Re_tau<300 else ""),[]).append(100*rans1d.compare(q,rans1d.solve(f,geom(q),q.Re_tau))["Cf_err"])
    bl=[100*apri(*b[1:],k,A,p,s,CAP) for b in BL]; ap=[100*apri(*a[3:],k,A,p,s,CAP) for a in AP]
    print(f"s={s}: kappa {k:.3f} A {A:.1f} p {p:.3f}")
    print("   "+" | ".join(f"{g} {min(v):+.1f}..{max(v):+.1f}%" for g,v in sorted(res.items())))
    print(f"   ZPG a-priori {min(bl):+.1f}..{max(bl):+.1f}%   APG a-priori {min(ap):+.1f}..{max(ap):+.1f}% (mean {np.mean(ap):+.1f})", flush=True)
print("--- fit kappa, A, p, s on ALL channel cases (180-4179), score the rest")
ch_all=[q for q in P if q.geometry=="channel"]
loss=lambda x: np.mean([rans1d.compare(q,rans1d.solve(mk(*x),q.geometry,q.Re_tau))["U_rms"]**2 for q in ch_all])
k,A,p,s=minimize(loss,[0.40,25,0.62,0.8],method="Nelder-Mead",options=dict(xatol=1e-3,fatol=1e-6,maxiter=2000)).x
f=mk(k,A,p,s); res={}
for q in P:
    if q.geometry in ("bl","pipe"): continue
    res.setdefault(q.geometry,[]).append((q.name,100*rans1d.compare(q,rans1d.solve(f,geom(q),q.Re_tau))["Cf_err"]))
bl=[100*apri(*b[1:],k,A,p,s,CAP) for b in BL]; ap=[100*apri(*a[3:],k,A,p,s,CAP) for a in AP]
print(f"kappa {k:.3f} A {A:.1f} p {p:.3f} s {s:.3f}")
for g,v in res.items(): print("  ",g," ".join(f"{n}:{e:+.1f}%" for n,e in v))
print(f"   ZPG a-priori "+" ".join(f"{b[0]:.0f}:{e:+.1f}%" for b,e in zip(BL,bl)))
print(f"   APG a-priori {min(ap):+.1f}..{max(ap):+.1f}% (mean {np.mean(ap):+.1f})")
