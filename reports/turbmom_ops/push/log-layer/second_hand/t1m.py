# manufactured field: apply the momentum operator from its x,y,z form (sympy), eliminate p, compare with the discrete A
import numpy as np, sympy as sp, scipy.linalg as sl
from t1 import *
x, z = sp.symbols('x z', real=True); y = sp.symbols('y', positive=True)
t, e = sp.Rational(7, 10), sp.Rational(1, 10)
kx, kz = sp.cos(t), sp.sin(t)
ph = sp.exp(sp.I*(kx*x+kz*z))
V = y*sp.exp(-y)*(1+y/2); Et = (1+sp.I*y)*sp.exp(-y)
us = sp.I*V.diff(y)
U = [(kx*us-kz*Et)*ph, V*ph, (kz*us+kx*Et)*ph]
X = [x, y, z]; nu = e*y
div = sum(U[i].diff(X[i]) for i in range(3))
assert sp.simplify(div) == 0
S = [[(U[i].diff(X[j])+U[j].diff(X[i]))/2 for j in range(3)] for i in range(3)]
F = [-sp.I*kx*sp.log(y)*U[i] - (U[1]/y if i == 0 else 0) + sum((2*nu*S[i][j]).diff(X[j]) for j in range(3)) for i in range(3)]
Fs = (kx*F[0]+kz*F[2])/ph; Fv = F[1]/ph; Fr = (-kz*F[0]+kx*F[2])/ph
qdot = (Fs.diff(y)-sp.I*Fv)/sp.I          # (D^2-1) dv/dt
q_f = sp.lambdify(y, qdot.subs(x, 0).subs(z, 0), 'numpy'); r_f = sp.lambdify(y, Fr.subs(x, 0).subs(z, 0), 'numpy')
Vf, Ef = sp.lambdify(y, V), sp.lambdify(y, Et, 'numpy')
for h in (0.2, 0.15, 0.1):
    g = Grid(h); yy = g.y; c, s = float(kx), float(kz); a = c*np.log(yy); ev = 0.1
    v, et = Vf(yy), Ef(yy)
    q = g.Lap@v
    mine = -1j*a*q - 1j*c*v/yy**2 + ev*(g.Mq@q)
    eta = ev*(g.Aeta@et) - 1j*a*et + s*v/yy
    m = (yy > 1e-3) & (yy < 15)
    print(h, 'q-eq max rel err', np.max(abs(mine-q_f(yy))[m]*yy[m])/np.max(abs(q_f(yy)*yy)[m]), 'eta-eq', np.max(abs(eta-r_f(yy))[m])/np.max(abs(r_f(yy))[m]))
