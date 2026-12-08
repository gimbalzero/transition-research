# Stress-scaled mixing length l+ = kappa y+ tau^p D(y+), fitted on channel Re_tau 550-4179 only, scored everywhere.
import os; os.chdir(os.path.join(os.path.dirname(__file__), '..'))
import sys; sys.path.insert(0,'src'); import numpy as np
from scipy.optimize import minimize
from turbmom.data import load_all
from turbmom import rans1d
P=load_all(); ch=[p for p in P if p.geometry=="channel" and p.Re_tau>500]
def mk(k,A,p):
    def f(yp,eta,S,ctx):
        l=k*yp*np.maximum(ctx["tau"],0)**p*(1-np.exp(-yp/A)); return l**2*np.abs(S)
    return f
def loss(x,cases):
    c=mk(*x); return np.mean([rans1d.compare(q,rans1d.solve(c,q.geometry,q.Re_tau))["U_rms"]**2 for q in cases])
r=minimize(loss,[0.41,26,0.5],args=(ch,),method="Nelder-Mead",options=dict(xatol=1e-3,fatol=1e-5))
print("fit on channel 550-4179:",r.x)
c=mk(*r.x)
for q in P:
    e=rans1d.compare(q,rans1d.solve(c,q.geometry,q.Re_tau)); print(f"{q.name:12s} U_rms {e['U_rms']:.2f} Cf {100*e['Cf_err']:+.1f}%")
print("--- frozen constants; pipe uses flux through the cylinder tau*r/R (no refit)")
k,A,p=r.x
def f(yp,eta,S,ctx):
    t=np.maximum(ctx["tau"],0)*((1-eta) if ctx["geometry"]=="pipe" else 1)
    l=k*yp*t**p*(1-np.exp(-yp/A)); return l**2*np.abs(S)
for q in P:
    if q.geometry!="pipe": continue
    e=rans1d.compare(q,rans1d.solve(f,q.geometry,q.Re_tau)); print(f"{q.name:12s} U_rms {e['U_rms']:.2f} Cf {100*e['Cf_err']:+.1f}%")
