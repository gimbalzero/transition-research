"""HUNT of ledger assumption #1 (gradient diffusion of k, sigma_k = 1): data-only reduction, report reports/turbmom_ops/discriminator/hunt_k_diffusion.md."""
from pathlib import Path as _P
_ROOT = str(_P(__file__).resolve().parents[1]) + '/'
import numpy as np,sys
D=_ROOT + 'data/wall_budget_dns/channel_lee_moser/'
def load(f): return np.loadtxt(D+f,comments='%')
for Re in ['1000','5200']:
    m=load(f'LM_Channel_{Re}_mean_prof.dat'); v=load(f'LM_Channel_{Re}_vel_fluc_prof.dat'); b=load(f'LM_Channel_{Re}_RSTE_k_prof.dat')
    yh=m[:,0]; yp=m[:,1]; dU=m[:,3]; k=v[:,8]; uv=v[:,5]
    T=b[:,3]+b[:,6]  # turb+pressure transport, + = gain
    bal=b[:,8]
    nut=np.where(dU>1e-12,-uv/np.maximum(dU,1e-12),np.nan)
    dk=np.gradient(k,yp)
    # flux q = <vk>+<pv> ; T = -dq/dy => q = -int T
    q=-np.concatenate([[0],np.cumsum(0.5*(T[1:]+T[:-1])*np.diff(yp))])
    qbal=np.concatenate([[0],np.cumsum(0.5*(np.abs(bal[1:])+np.abs(bal[:-1]))*np.diff(yp))])
    qgd=-nut*dk
    Tgd=np.gradient(nut*dk,yp)
    Ret=yp[-1]/yh[-1]
    print(f'LM channel Re_tau {Ret:.0f}: flux at centreline q+={q[-1]:.4f} (should be 0), int|balance| {qbal[-1]:.4f}; max|q| {np.nanmax(np.abs(q)):.3f}')
    print(' y/h    yplus   q_meas   q_GD    sigma_eff=qGD/q   T_meas  T_GD  (wall units)')
    for t in [0.002,0.005,0.01,0.02,0.05,0.1,0.15,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.95,0.98]:
        i=np.argmin(abs(yh-t))
        print(f' {yh[i]:.3f} {yp[i]:8.1f} {q[i]:+.3e} {qgd[i]:+.3e} {qgd[i]/q[i]:+7.3f}  {T[i]:+.3e} {Tgd[i]:+.3e}')
    s=np.sign(q)!=np.sign(qgd)
    idx=np.where(s & (yp>0.5))[0]
    if len(idx): print('  counter-gradient (sign q != sign qGD) y+ points:', np.round(yp[idx],1), ' k-peak y+', round(yp[np.argmax(k)],1), ' q zero y+', round(yp[np.where(np.diff(np.sign(q[1:]))!=0)[0][0]+1],1))
