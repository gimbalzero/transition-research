"""HUNT of ledger assumption #1 (gradient diffusion of k, sigma_k = 1): data-only reduction, report reports/turbmom_ops/discriminator/hunt_k_diffusion.md."""
from pathlib import Path as _P
_ROOT = str(_P(__file__).resolve().parents[1]) + '/'
import numpy as np
R=_ROOT + 'data/'
def cum(T,y): return np.concatenate([[0],np.cumsum(0.5*(T[1:]+T[:-1])*np.diff(y))])
pts=[0.05,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1.0,1.1,1.2]
def report(name,yd,yp,k,uv,dU,T,qdirect=None):
    nut=-uv/np.where(abs(dU)>1e-14,dU,np.nan)
    dk=np.gradient(k,yp); q=-cum(T,yp); qgd=-nut*dk; Tgd=np.gradient(nut*dk,yp)
    print(name, 'q at last point',f'{q[-1]:+.4f}','max q',f'{np.nanmax(q):.3f}')
    print(' y/d99  q_meas    q_GD   qGD/q  ' + ('q_direct ' if qdirect is not None else '') + ' T_meas   T_GD    -uv  k')
    for t in pts:
        i=np.argmin(abs(yd-t))
        s=f' {yd[i]:.2f} {q[i]:+.3e} {qgd[i]:+.3e} {qgd[i]/q[i]:+6.3f} '
        if qdirect is not None: s+=f'{qdirect[i]:+.3e} '
        s+=f'{T[i]:+.2e} {Tgd[i]:+.2e} {-uv[i]:.2e} {k[i]:.3f}'
        print(s)
for Re in ['1410','4060']:
    v=np.loadtxt(R+f'bl_dns/vel_{Re}_dns.prof',comments='%',skiprows=0) if False else None
    def ld(f):
        rows=[]
        for l in open(f):
            p=l.split()
            try: rows.append([float(x) for x in p])
            except: pass
        n=max(len(r) for r in rows); return np.array([r for r in rows if len(r)==n])
    v=ld(R+f'bl_dns/vel_{Re}_dns.prof'); b=ld(R+f'wall_budget_dns/zpg/bud_{Re}_dns_k.prof')
    assert np.allclose(v[:,1],b[:,1])
    k=0.5*(v[:,3]**2+v[:,4]**2+v[:,5]**2)
    report(f'Schlatter ZPG {Re}',v[:,0],v[:,1],k,v[:,6],v[:,12],b[:,5]+b[:,6],qdirect=None)
for Re in ['4000','6500']:
    p=np.loadtxt(R+f'wall_budget_dns/zpg_sillero/Re_theta.{Re}.prof',comments='%')
    bs=[np.loadtxt(R+f'wall_budget_dns/zpg_sillero/Re_theta.{Re}.bal.{c}',comments='%') for c in ['uu','vv','ww']]
    T=0.5*sum(b[:,4]+b[:,5] for b in bs)
    pv=bs[1][:,10]
    k=0.5*(p[:,2]**2+p[:,3]**2+p[:,4]**2)
    # interpolate budget onto prof grid by y+? check grids
    yb=bs[0][:,1]; yp=p[:,1]
    Ti=np.interp(yp,yb,T); pvi=np.interp(yp,yb,pv)
    qd=0.5*(p[:,13]+p[:,12]+p[:,16])+pvi
    report(f"Sillero ZPG {Re}",p[:,0],yp,k,p[:,5],p[:,17],Ti,qdirect=qd)
    print('  triple-only <vk>:',' '.join(f'{0.5*(p[i,13]+p[i,12]+p[i,16]):+.3e}' for i in [np.argmin(abs(p[:,0]-t)) for t in pts]))
    print('  <pv>:',' '.join(f'{pvi[i]:+.3e}' for i in [np.argmin(abs(p[:,0]-t)) for t in pts]))
