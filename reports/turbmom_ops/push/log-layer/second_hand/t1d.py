# finer grid: two secant steps from the base-grid root
import numpy as np
from t1 import *
g = Grid(0.13)
for c, e0 in ((0.5, 0.233584692), (1.0, None)):
    if e0 is None:
        b = Grid(0.2); f = lambda e: e-0.02-c*np.sqrt(J(b, e, 20))
        from scipy.optimize import brentq
        roots = [brentq(f, *br, xtol=1e-8) for br in ((0.15,2.5),(0.25,1.0),(0.3,0.6))]
        e0 = roots[0]; I0 = J(b, e0, 20)
        print('base h=0.2 nt=20 c', c, 'roots', ['%.8f' % r for r in roots], 'I %.8f' % I0, flush=True)
    pts = []
    for e in (e0, e0*1.0005):
        o = {}; v = J(g, e, 28, o); pts.append((e, e-0.02-c*np.sqrt(v), v))
    (a, fa, va), (b_, fb, vb) = pts
    r = a - fa*(b_-a)/(fb-fa)
    o = {}; v = J(g, r, 28, o)
    print('fine h=0.13 nt=28 c', c, 'root e %.9f I %.8f' % (r, v), 'residual %.1e' % (r-0.02-c*np.sqrt(v)), 'res', o['res'], 'maxReEig', o['lam'], flush=True)
