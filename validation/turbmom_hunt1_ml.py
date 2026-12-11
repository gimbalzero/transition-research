"""HUNT of ledger assumption #1 (gradient diffusion of k, sigma_k = 1): data-only reduction, report reports/turbmom_ops/discriminator/hunt_k_diffusion.md."""
from pathlib import Path as _P
_ROOT = str(_P(__file__).resolve().parents[1]) + '/'
import numpy as np,re
f=_ROOT + 'data/mixing_layer_mehta1991/SHL02_C01.dat'
blocks=[];cur=None
for l in open(f):
    if 'LEGEND' in l: cur=[l.strip()]; blocks.append(cur); continue
    p=l.split()
    if cur is not None and len(p)==9:
        try: cur.append([float(x) for x in p])
        except: pass
for b in blocks[-3:]:
    a=np.array(b[1:]); a=a[np.argsort(a[:,0])]
    z,U,erf,uu,vv,uv,uuv,uvv,R=a.T
    # smooth gradients via erf fit for U and polyfit-free central differences on uu
    dU=np.exp(-z**2)/np.sqrt(np.pi)   # d/dzeta of 0.5(1+erf)
    nut=-uv/dU; duu=np.gradient(uu,z)
    print(b[0], 'n',len(z))
    print(' zeta  uu      -uv    u2v     nut*duu   ratio=-u2v/(nut duu)  [sign<0 => counter-gradient]')
    for i in range(0,len(z),2):
        print(f' {z[i]:+.2f} {uu[i]:.2e} {-uv[i]:.2e} {uuv[i]:+.2e} {nut[i]*duu[i]:+.2e} {(-uuv[i])/(nut[i]*duu[i]) if abs(nut[i]*duu[i])>0 else np.nan:+7.2f}')
