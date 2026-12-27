import numpy as np, time
from t2 import *
P = np.array([[0.3,0.4],[-0.02,0.01],[2.5,-1.0],[0.9,0.25],[5.,3.],[40.,-7.],[0.002,0.001],[0.97,0.29]])
ref = None
for n, fac in [(12,0.7),(8,1.0),(8,1.3),(10,1.0)]:
    g = YGrid(n, fac); T = Target(g, 0.3, [0.5,2.0]); t0 = time.time()
    r = list(node_terms(T, P[:,0], P[:,1])[:2]) + [h_terms(T, P[:,0], P[:,1])[0]]
    if ref is None: ref = r; continue
    print(n, fac, g.y.size, time.time()-t0, [['%.0e' % (abs(a[...,j]-b[...,j]).max()/abs(a[...,j]).max()) for j in range(len(P))] for a, b in zip(ref, r)])
