# Test: stress averaged over the eddy extent [y,(1+c)y] instead of local tau (fit on channel; a-priori BL).
import os; os.chdir(os.path.join(os.path.dirname(__file__), '..'))
import sys; sys.path.insert(0,'src'); import numpy as np
from scipy.optimize import minimize
from turbmom.data import load_all
from turbmom import rans1d
P=load_all(True)
def tbar(yp,tau,c):
    # mean of tau over [y, (1+c) y], tau beyond the domain end = last value (centre) for parallel flows
    ct=np.concatenate([[0],np.cumsum(0.5*(tau[1:]+tau[:-1])*np.diff(yp))])
    y2=np.minimum((1+c)*yp, yp[-1]); I2=np.interp(y2,yp,ct); I1=ct
    ext=np.maximum((1+c)*yp-yp[-1],0)*tau[-1]
    with np.errstate(invalid="ignore",divide="ignore"):
        t=(I2-I1+ext)/(c*yp)
    t[0]=tau[0]; return np.maximum(t,0)
def mk(k,A,p,c):
    def f(yp,eta,S,ctx):
        tb=tbar(yp,np.maximum(ctx["tau"],0),c)
        if ctx["geometry"]=="channel" and ctx.get("mirror",True):
            pass
        l=k*yp*tb**p*(1-np.exp(-yp/A)); return l**2*np.abs(S)
    return f
geom=lambda p:"channel" if p.geometry=="open_channel" else p.geometry
ch=[p for p in P if p.geometry=="channel" and p.Re_tau>500]
def bl_err(k,A,p,c):
    out=[]
    for q in P:
        if q.geometry!="bl" or q.Re_tau<400: continue
        m=q.eta<=1.5; yp,eta,U=q.yp[m],q.eta[m],q.U[m]; tau=np.maximum(q.tau[m],0)
        tb=tbar(yp,tau,c); l=k*yp*tb**p*(1-np.exp(-yp/A))
        S=2*tau/(1+np.sqrt(1+4*l**2*tau)); Um=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(yp))])
        i=np.searchsorted(eta,1.0); out.append((U[i]/Um[i])**2-1)
    return np.array(out)
for c in (0.5,1.0,2.0):
    loss=lambda x: np.mean([rans1d.compare(q,rans1d.solve(mk(x[0],x[1],x[2],c),q.geometry,q.Re_tau))["U_rms"]**2 for q in ch])
    r=minimize(loss,[0.41,26,0.66],method="Nelder-Mead",options=dict(xatol=1e-3,fatol=1e-6))
    k,A,p=r.x; f=mk(k,A,p,c)
    res={}
    for q in P:
        if q.geometry=="bl" or q.Re_tau<500: continue
        res.setdefault(q.geometry,[]).append(rans1d.compare(q,rans1d.solve(f,geom(q),q.Re_tau))["Cf_err"])
    be=bl_err(k,A,p,c)
    print(f"c={c}: kappa {k:.3f} A {A:.1f} p {p:.3f} | "+" ".join(f"{g} {100*min(v):+.1f}..{100*max(v):+.1f}%" for g,v in res.items())+f" | BL a-priori {100*be.min():+.1f}..{100*be.max():+.1f}%",flush=True)
