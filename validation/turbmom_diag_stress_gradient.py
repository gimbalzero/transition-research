# Diagnostic: DNS mixing length / (kappa y D) binned by xi = -y (dtau/dy)/tau, all flows at Re_tau > 900.
import os; os.chdir(os.path.join(os.path.dirname(__file__), '..'))
import sys; sys.path.insert(0,'src'); import numpy as np
from turbmom.data import load_all
from scipy.ndimage import gaussian_filter1d
k,A=0.41,26.0
P=[p for p in load_all(True) if p.Re_tau>900 or (p.geometry=="couette" and p.Re_tau>900)]
bins=[0,0.1,0.25,0.5,0.75,1,1.5,2,3,5,10]
print("ratio l_DNS/(kappa y D) binned by xi = -y dtau/dy / tau  (y+>50, eta<0.95)")
print("xi bin      "+" ".join(f"{bins[i]:>4.2g}-{bins[i+1]:<4.2g}" for i in range(len(bins)-1)))
for p in P:
    S=p.meta.get("dUdy", np.gradient(p.U,p.yp)); tau=p.tau
    if p.geometry=="bl": tau=gaussian_filter1d(tau,3)
    dt=np.gradient(tau,p.yp); xi=-p.yp*dt/np.maximum(tau,1e-6)
    l=np.sqrt(np.maximum(-p.uv,0))/np.maximum(S,1e-9); D=1-np.exp(-p.yp/A)
    r=l/(k*p.yp*D); m=(p.yp>50)&(p.eta<0.95)
    row=[]
    for i in range(len(bins)-1):
        mm=m&(xi>=bins[i])&(xi<bins[i+1]); row.append(f"{np.median(r[mm]):9.2f}" if mm.sum()>2 else "        -")
    print(f"{p.name:13s}"+"".join(row))
