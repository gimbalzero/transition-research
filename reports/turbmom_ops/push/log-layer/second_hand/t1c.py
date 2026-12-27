# roots of e = 1/50 + c sqrt(J(e)): three brackets (both sides) on the base grid, secant on the finer grid
import sys, numpy as np
from scipy.optimize import brentq, newton
from t1 import *
cache = {}
def Jc(g, key, nt, e):
    if (key, e) not in cache:
        o = {}; cache[key, e] = (J(g, e, nt, o), o)
    return cache[key, e][0]
base, fine = Grid(0.2), Grid(0.13)
for c in (0.5, 1.0):
    f = lambda e: e - 0.02 - c*np.sqrt(Jc(base, 'b', 20, e))
    roots = []
    for br in ([(0.1,2.0),(0.2,0.8),(0.22,0.25)] if c == 0.5 else [(0.15,2.5),(0.25,1.0),(0.35,0.5)]):
        if f(br[0])*f(br[1]) > 0: print('c', c, 'no sign change', br, f(br[0]), f(br[1]), flush=True); continue
        roots.append(brentq(f, *br, xtol=1e-10, rtol=1e-12))
    print('base h=0.2 nt=20 c', c, 'roots', ['%.9f' % r for r in roots], 'I %.8f' % Jc(base, 'b', 20, roots[0]), flush=True)
    ff = lambda e: e - 0.02 - c*np.sqrt(Jc(fine, 'f', 28, e))
    r = newton(ff, roots[0], x1=roots[0]*1.001, tol=1e-9)
    I = Jc(fine, 'f', 28, r); o = cache['f', r][1]
    print('fine h=0.13 nt=28 c', c, 'root e %.9f I %.8f' % (r, I), 'residual %.1e' % ff(r), 'res', o['res'], 'maxReEig', o['lam'], flush=True)
