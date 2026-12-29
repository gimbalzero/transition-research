import numpy as np, time
from copies import Box
rng = np.random.default_rng(5); s = Box(24, .08); a, b = s.random(rng, 2, 3.)
X = np.array([(a+b)/2, (a-b)/2]); A, B = a[None], b[None]; t0 = time.time()
for n in range(125): X, A, B = s.step(X, .04), s.step(A, .04), s.step(B, .04)
print("check 1: U+c - a, U-c - b, relative:", np.abs(X[0]+X[1]-A[0]).max()/np.abs(A).max(), np.abs(X[0]-X[1]-B[0]).max()/np.abs(B).max(), "%.1f s" % (time.time()-t0))
s = Box(24, 0., 0.); X0 = s.random(rng, 6, 1.); e = lambda X: sum(s.dot(x, x) for x in X)/2
for dt in (.04, .02, .01):
    X = X0.copy()
    for n in range(round(1/dt)): X = s.step(X, dt)
    print("check 2: dt", dt, "relative energy change", e(X)/e(X0)-1)
s = Box(24, .08); X = s.random(rng, 17, 1.); t0 = time.time(); [s.step(X, .04) for _ in range(5)]; print("step M=16: %.3f s" % ((time.time()-t0)/5))
X = s.random(rng, 1, 1.); d = (s.k*X[0]).sum(0); print("divergence", abs(d).max())

# after the judge's report: the baseline model, and the readings that tell several motions from one
s = Box(16, 0., 0., xmean=True); X0 = s.random(rng, 1, 1.); X = X0.copy()
for n in range(100): X = s.step(X, .01)
print("check 5: x-mean baseline, relative energy change", e(X)/e(X0)-1)
s = Box(16, .05); s2 = Box(16, .05, xmean=True); X = s.random(rng, 1, 1.); kx = s.k[0]
f, g = s.rhs(X)[0], s2.rhs(X)[0]; print("check 6: kx=0 part of the two models agrees", abs((f-g)*(kx == 0)).max(), "others differ", abs((f-g)*(kx != 0)).max())
Y = X[0]*(kx != 0) ; N1 = s.rhs(Y[None])[0]; N1 = (N1 - s.F)*(kx != 0); print("check 7: dropped term equals swirls on swirls", abs((f-g)*(kx != 0) - N1).max())

import subprocess, sys, os, tempfile
d = tempfile.mkdtemp(); c = [sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "copies.py"), "--N", "16", "--nu", ".0533", "--M", "3"]
for T, o in (("100", "a"), ("50", "b"), ("100", "b")): subprocess.run(c + ["--T", T, "--out", d + "/" + o], check=True)
a, b = np.load(d + "/a.npz"), np.load(d + "/b.npz"); print("check 8: resumed run equal bit for bit:", all(np.array_equal(a[q], b[q]) for q in ("X", "rows", "t", "n")))
