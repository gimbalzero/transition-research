"""HUNT of ledger assumption #1 (gradient diffusion of k, sigma_k = 1): data-only reduction, report reports/turbmom_ops/discriminator/hunt_k_diffusion.md."""
from pathlib import Path as _P
_ROOT = str(_P(__file__).resolve().parents[1]) + '/'
import numpy as np
R0=_ROOT + 'data/wall_budget_dns/pipe_pirozzoli2021/'
for Re in ['1140','2000','6000']:
  for thin in [1,2]:
    d=np.loadtxt(R0+f'Pipe_profiles_Retau{Re}.dat',comments='%')[::thin]
    yp,U,Pp,uz2,ur2,ut2,uzur=d[:,:7].T
    Rp=yp[-1]*1.0  # approx R+ (last cell); estimate R+ from header?
    k=0.5*(uz2+ur2+ut2); dU=np.gradient(U,yp); uv=-abs(uzur)
    P=-uv*dU; nut=-uv/dU; dk=np.gradient(k,yp)
    r=np.loadtxt(R0+f'ratio_{Re}.csv',delimiter=',',skiprows=1)[::thin]
    yR=r[:,0]; rat=r[:,1]
    Rp=yp[-1]/ (1-0.0) 
    # R+ : use mean cell spacing guess: last row omitted near axis; take Rp = yp[-1] + 0.5*(yp[-1]-yp[-2])
    Rp=yp[-1]+0.5*(yp[-1]-yp[-2])
    ye=yR*Rp
    Pi=np.interp(ye,yp,P); T=-Pi*rat/(1+rat)   # turb+press transport (gain)
    rad=Rp-ye   # radius
    # r*q_r(r) = -int_0^r T r' dr'  ; integrate from axis side (largest ye) inward, data start yR<=0.96
    o=np.argsort(rad); ro=rad[o]; To=T[o]
    I=np.concatenate([[0],np.cumsum(0.5*(To[1:]*ro[1:]+To[:-1]*ro[:-1])*np.diff(ro))])
    # add axis piece 0..ro[0] assuming T const = To[0]
    I=I+To[0]*ro[0]**2/2
    qr=-I/ro; qy=-qr
    qy_y=np.empty_like(qy); qy_y[o]=qy
    nuti=np.interp(ye,yp,nut); dki=np.interp(ye,yp,dk); qgd=-nuti*dki
    print(f'pipe Re_tau {Re} thin {thin} R+~{Rp:.0f}  T near axis {To[0]:+.2e}')
    for t in [0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9]:
        i=np.argmin(abs(yR-t)); print(f'  y/R {yR[i]:.2f} q_meas {qy_y[i]:+.3e} q_GD {qgd[i]:+.3e} ratio {qgd[i]/qy_y[i]:+.3f}  T {T[i]:+.2e}')
