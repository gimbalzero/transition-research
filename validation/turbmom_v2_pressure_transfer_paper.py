"""Paper checks of form A of v2_pressure_transfer.md against exact limits. No simulation data."""
import os

import numpy as np
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
src=open(HERE + "/turbmom_v2_pressure_transfer.py").read()
ns={"np":np}; exec(src[src.index("def share("):src.index("def row(")],ns); share=ns["share"]
# 1. exact wall expansion from Navier-Stokes: v=a y^2, no-slip
y,A2,B1,B3,C=sp.symbols("y A2 B1 B3 C",positive=True)   # <a a>, <u_y^2>, <w_y^2> at the wall
vv=A2*y**4; exact=sp.simplify(8*A2*y**2-sp.diff(vv,y,2)); print("1. exact PI_vv at the wall:",exact)
k=(B1+B3)*y**2/2; eps=B1+B3
print("   form, b k gone:",sp.simplify(C*eps/k*(-vv)),"-> C =",sp.solve(C*eps/k*(-vv)-exact,C))
for y1 in (.2,.1,.05,.025):
    f=lambda q: share(q,.1*q*q,.2,(1200,160)); print("   b at y=%g: local power %.2f"%(y1,np.log(f(y1)/f(y1/2))/np.log(2)))
# 2. no wall effect when the eddies are small against y
for r in (1,10,100,1000): print("2. y/L=%d: b=%.4f"%(r,share(r*1e4,1e4**(2/3)*1.,1.,(3000,400))))
for y1 in (1e4,1e6): print("   log layer, k=3.8, y=%g: b=%.3f"%(y1,share(y1,3.8,1/(.4*y1),(3000,400))))
# 3. all three directions, sum zero, isotropic in the wall plane: targets b, (3-b)/2, (3-b)/2 times 2k/3
b=sp.symbols("b"); t=[b,(3-b)/2,(3-b)/2]; print("3. sum of the three transfers:",sp.simplify(2*eps/k*(sum(t)*2*k/3-2*k)))
print("   PI_ww of the form at the wall:",sp.factor(sp.limit((2*eps/k*(t[2]*2*k/3-B3*y**2)).subs(b,0),y,0)),"; exact: -2<w dp/dz> -> 0, since w = 0")
