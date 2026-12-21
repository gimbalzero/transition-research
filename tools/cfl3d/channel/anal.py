#!/usr/bin/env python3
"""anal.py rundir kdim jdim force mach reue_mil [couette_U]
Compare converged cell-centre profile with exact laminar solution (constant mu = mach/reue)."""
import sys, numpy as np; sys.path.insert(0,'/tmp/claude-0/s/755704392552/scratchpad/cfl3d_bf/tools')
from readq import read_restart
d=sys.argv[1]; nk=int(sys.argv[2]); nj=int(sys.argv[3]); f=float(sys.argv[4]); M=float(sys.argv[5]); re=float(sys.argv[6])*1e6
Uw=float(sys.argv[7]) if len(sys.argv)>7 else None
mu=M/re; H=1.0
q=read_restart(d+'/restart.bin',nj,nk)
rho,u,w,p=q[0,0],q[1,0],q[3,0],q[4,0]       # shape (k,j)
# grid z (uniform or stretched): read from grid file
import struct
from readq import records
g=records(d+'/chan.p3dbin'); dd=np.frombuffer(g[2],'<f8'); n=2*nj*nk
z=dd[2*n:3*n].reshape(nk,nj,2)[:,0,0]
zc=0.5*(z[1:]+z[:-1]); dz=np.diff(z)
rh=rho.mean(axis=1); ux=u.mean(axis=1); spread=np.abs(u-u[:,[0]]).max()
if Uw is None:
    ue=f*zc*(2*H-zc)/(2*mu)
    Ub_ex=f*H*H/(3*mu); tau_ex=f*H
else:  # Couette with body force: u = Uw z/2H + f z (2H-z)/(2 mu)
    ue=Uw*zc/(2*H)+f*zc*(2*H-zc)/(2*mu)
    Ub_ex=Uw/2+f*H*H/(3*mu); tau_ex=None
mflux=(rh*ux*dz).sum()/(2*H); rhom=(rh*dz).sum()/(2*H)
Ub=mflux/rhom
Ub_vol=(ux*dz).sum()/(2*H)
print('rho_mean %.9f  U_b(mass-wtd) %.10e  U_b(exact) %.10e  rel.err %.3e  (volume-avg U %.10e)'%(rhom,Ub,Ub_ex,Ub/Ub_ex-1,Ub_vol))
print('u profile: max|u-ue|/Ub %.3e ; max j-spread %.2e ; max|w| %.2e'%(np.abs(ux-ue).max()/Ub_ex,spread,np.abs(w).max()))
# wall shear: CFL3D one-sided (u_c / half-cell) and 2nd-order extrapolated (3-point, Neumann-consistent quadratic fit)
mub=mu  # T~1 at walls
def wall_shear(zc_,uc,z0):
    # quadratic through first three cell centres, evaluate derivative at wall z0
    A=np.vander(zc_[:3],3); c=np.linalg.solve(A,uc[:3]); return mub*(2*c[0]*z0+c[1])
tb1=mub*ux[0]/zc[0]; tt1=mub*ux[-1]/(2*H-zc[-1])
tb2=wall_shear(zc,ux,0.0); 
tt2=-wall_shear(zc[::-1],ux[::-1],2*H)
if Uw is None:
    print('tau_w one-sided (CFL3D-style): bottom %.8e top %.8e ; quadratic-extrap: bottom %.8e top %.8e ; exact f*H = %.8e'%(tb1,tt1,tb2,tt2,tau_ex))
    print('momentum balance: (tau_b+tau_t)/(f*2H) one-sided: %.8f  extrap: %.8f'%((tb1+tt1)/(f*2*H),(tb2+tt2)/(f*2*H)))
    print('rel err tau_w (extrap) %.3e  one-sided %.3e'%(tb2/tau_ex-1,tb1/tau_ex-1))
else:
    eb=mu*Uw/(2*H)+f*H; et=f*H-mu*Uw/(2*H)
    print('tau_w bottom %.8e (exact %.8e, rel %.2e)  top(=-mu u_z) %.8e (exact %.8e, rel %.2e)  sum/(f 2H)=%s'%(tb2,eb,tb2/eb-1,tt2,et,tt2/et-1,('%.8f'%((tb2+tt2)/(2*f*H))) if f else 'n/a'))
