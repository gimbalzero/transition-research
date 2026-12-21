#!/usr/bin/env python3
"""Variable-property exact reference for the periodic Poiseuille channel (Sutherland mu(T), Pr=0.72, isothermal walls T=Tw, uniform p):
 mu u' = f (H-z);  (k T')' = -mu u'^2 ; k = mu cp/Pr ; rho = gamma p/T ; mass: mean(rho)=rho_m.  Nondim a_inf=rho_inf=Tinf=1."""
import numpy as np, sys
from scipy.integrate import solve_bvp, quad
f=float(sys.argv[1]); mu0=float(sys.argv[2]); rho_m=float(sys.argv[3]) if len(sys.argv)>3 else 1.0
gam=1.4; Pr=0.72; C=198.6/540.0; H=1.0; cp=1/(gam-1)
mu=lambda T: mu0*T**1.5*(1+C)/(T+C)
def rhs(z,y):   # y0=T, y1=q=k T'
    T,q=y; return np.vstack([q*Pr/(mu(T)*cp), -f**2*(H-z)**2/mu(T)])
def bc(a,b): return np.array([a[0]-1.0,b[0]-1.0])
z=np.linspace(0,2*H,401); y0=np.vstack([np.ones_like(z),0*z])
s=solve_bvp(rhs,bc,z,y0,tol=1e-12,max_nodes=100000)
zz=np.linspace(0,2*H,20001); T=s.sol(zz)[0]
u=np.array([ quad(lambda t: f*(H-t)/mu(s.sol(t)[0]),0,zi)[0] for zi in zz[::200]])
# integrate u on coarse set with trapezoid via cumulative
du=f*(H-zz)/mu(T); U=np.concatenate([[0],np.cumsum(0.5*(du[1:]+du[:-1])*np.diff(zz))])
# mass: p from mean rho = rho_m : rho=gam p/T
p=rho_m/np.trapezoid(gam/T,zz)*2*H
rho=gam*p/T
Ub=np.trapezoid(rho*U,zz)/np.trapezoid(rho,zz)
tw=mu(T[0])*du[0]*0+f*H
print('max(T-1)=%.3e  Ub(var-prop)=%.10e  Ub(const-prop f H^2/3mu0)=%.10e  ratio-1=%.3e  p*gamma=%.8f'%(T.max()-1,Ub,f*H*H/(3*mu0),Ub/(f*H*H/(3*mu0))-1,gam*p))
