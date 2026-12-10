"""Derivation D12, forward part (reports/turbmom_derivations.md): outer cap = l_s = int(tau |dtau/dy|) dy / int (dtau/dy)^2 dy,
the stress-weighted width with each layer weighted by the momentum it removes (channel h/2, pipe R/3, Couette unbounded,
exactly).  Evaluated on the solution beyond y+ = argv[1] (default 100; evaluating through the near-wall interface is
grid-unstable).  ZPG march with the Result 88 solver, D7 constants."""
import sys; from pathlib import Path; ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'src')); sys.path.insert(0,str(ROOT/'validation'))
import numpy as np
from multiprocessing import Pool
from turbmom import klbl
import turbmom_r88_bl_march as R
MODE=float(sys.argv[1]) if len(sys.argv)>1 else 100.0
def ws(y,u,nut):
    t=np.maximum((1.0+nut)*np.gradient(u,y),0.0)
    tw=max((u[1]-u[0])/(y[1]-y[0]),1e-300); j=int(np.argmax(y*np.sqrt(tw)>=MODE))+3
    t,yy=t[j:],y[j:]; s=np.gradient(t,yy)
    return float(np.trapezoid(t*np.abs(s),yy)/max(np.trapezoid(s*s,yy),1e-300))
def job(a):
    n,dxf,st=a; klbl.width=ws
    y,u,k=R.inflow(st,n); tg=[R.dns(s)[1]["Re_theta"] for s in R.STATIONS]
    r=klbl.march(u,k,y,R.END,a1=None,dx_frac=dxf,kinf=1e-8,record=[tg[-1]])
    return a,dict(Rt=r["Re_theta"],cf=r["cf"],H=r["H"],W=r["W"]/r["d99"])
if __name__=="__main__":
    tgt={s:R.dns(s)[1] for s in R.STATIONS}
    jobs=[(320,0.02,"0670"),(640,0.02,"0670"),(640,0.01,"0670"),(960,0.02,"0670")]
    with Pool(4) as p: res=dict(p.map(job,jobs))
    print("Re_theta              "," ".join(f"{tgt[s]['Re_theta']:6.0f}" for s in R.STATIONS))
    for j in jobs:
        o=res[j]
        for q in ("cf","H"):
            print(f"n{j[0]} dx{j[1]} in{j[2]} {q:2s}  "," ".join(f"{100*(float(np.interp(tgt[s]['Re_theta'],o['Rt'],o[q]))/tgt[s][q]-1):+6.2f}" for s in R.STATIONS))
        print("   cap/d99             "," ".join(f"{float(np.interp(tgt[s]['Re_theta'],o['Rt'],o['W'])):6.3f}" for s in R.STATIONS))
