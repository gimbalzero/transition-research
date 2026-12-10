"""Derivation D11, forward part: outer cap = 0.5 x peak stress / steepest outer stress gradient (equals the D7 width
for a linear stress profile), marched in the ZPG boundary layer with the Result 88 solver.  Outcome: runaway."""
import sys; from pathlib import Path; ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'src')); sys.path.insert(0,str(ROOT/'validation'))
import numpy as np
from multiprocessing import Pool
from turbmom import klbl
import turbmom_r88_bl_march as R
def wg(y,u,nut):
    t=(1.0+nut)*np.gradient(u,y); tw=t[0] if t[0]>0 else float(np.max(t))
    tm=float(np.max(t)); g=np.abs(np.gradient(t,y)); i=int(np.argmax(t<0.95*tm)) if np.any(t<0.95*tm) else 1
    # outer part only: beyond the point where stress has fallen 5% (excludes the viscous/buffer wiggle)
    return 0.5*tm/max(float(np.max(g[max(i,5):])),1e-300)
def job(a):
    n,dxf=a; klbl.width=wg
    y,u,k=R.inflow("0670",n); tg=[R.dns(s)[1]["Re_theta"] for s in R.STATIONS]
    r=klbl.march(u,k,y,R.END,a1=None,dx_frac=dxf,kinf=1e-8,record=[tg[-1]])
    return a,dict(Rt=r["Re_theta"],cf=r["cf"],H=r["H"],W=r["W"]/r["d99"])
if __name__=="__main__":
    tgt={s:R.dns(s)[1] for s in R.STATIONS}
    with Pool(3) as p: res=dict(p.map(job,[(320,0.02),(640,0.02),(640,0.01)]))
    for j,o in res.items():
        for q in ("cf","H"):
            print(j,q," ".join(f"{100*(float(np.interp(tgt[s]['Re_theta'],o['Rt'],o[q]))/tgt[s][q]-1):+6.2f}" for s in R.STATIONS))
        print("  cap/d99"," ".join(f"{float(np.interp(tgt[s]['Re_theta'],o['Rt'],o['W'])):.3f}" for s in R.STATIONS))
