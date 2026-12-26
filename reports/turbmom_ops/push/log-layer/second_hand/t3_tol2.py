import numpy as np, time, t3_g
from t3_g import *
z = np.load('hd_a_1.0.npz'); S = State(Basis(16))
orig = t3_g.Cap.solve
log = []
def wrapped(s, P, R, scale, tol=2e-8, itmax=20000):
    r = orig(s, P, R, scale, tol, itmax); log.append(r[1:]); (r[1] > 200 or len(log) % 10 == 0) and print(len(log), r[1], "%.1e %.1e" % r[2:], flush=True); return r
t3_g.Cap.solve = wrapped
t3_g.TAUS = [0.2]
t0=time.time(); rows, info = march(S, z['sig'], z['h'][0], 0.1, 1.0, 0.025, True)
it = [l[0] for l in log]; print(time.time()-t0)
print('steps', len(it), 'its total', sum(it), 'max', max(it), [ (i, l[0], '%.1e %.1e' % (l[1], l[2])) for i, l in enumerate(log) if l[0] > 3000][:8])
