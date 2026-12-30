"""The single swirls' own forgetting, second order in age, exact draws against the closures' formulas (../early_22.md).  python legs.py WORK N q FIRST_SEED DRAWS
Average C(k;t,0) = U (1 - c t^2/2).  Fixed places: c = -2 <u0* u2>/U.  On paths named at the earlier time: d2v/dt2 = d(-grad p)/dt along the path; the part without divergence is - P (u.grad) grad p,
so c = <u* P (u.grad) grad p>/U.  Closures: P (pairs), H (form), from pieces.cpp."""
import subprocess
import sys

import flowD
import numpy as np
import scipy.fft as sf
from taylor import B

work, N, q, s0, n = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
f = flowD.Flow(N, q, False)
o = []
for s in range(s0, s0 + n):
    u = f.start(s, 0)
    u1 = B(f, u, u, True)
    u2 = B(f, u, u1, False)                                        # (2 u2 = 2 B(u0,u1))
    x = f.phys(u)
    r = 0
    for i in range(3):
        for j in range(3):
            r = r + f.k[i] * f.k[j] * sf.rfftn(x[i] * x[j], norm="forward")
    p = -r / f.k2 * f.m                                            # k2 p = - ki kj (ui uj)
    a = np.zeros_like(u)
    for i in range(3):
        gi = sum(x[j] * sf.irfftn(-f.k[i] * f.k[j] * p, (N,) * 3, norm="forward") for j in range(3))
        a[i] = sf.rfftn(gi, norm="forward")                        # (u.grad) d_i p
    f.cross(a)
    d = lambda y: f.rings((np.conj(u) * y).real.sum(0))
    o.append([d(u), -2 * d(u2), d(a * f.m)])
o = np.array(o)
k = np.sqrt(np.arange(o.shape[2])) * q
z = np.array([v.split() for v in subprocess.run([work + "/pieces", "0.05", "240"], capture_output=True, text=True, check=True).stdout.splitlines()], float)
print("k         places: exact, pairs' P       paths: exact, form's H")
for lo, hi in ((1, 1.6), (1.6, 2.4), (2.4, 3.2), (3.2, 4.2), (4.2, 5.2), (5.2, 6.2), (6.2, 7.2)):
    m = (k >= lo) & (k < hi)
    e, pl, pa = (o[:, i][:, m].sum(1) for i in range(3))
    g = lambda v: f"{v.sum() / e.sum():7.3f} +- {np.std(v / e, ddof=1) / n**0.5:.3f}"
    w = (z[:, 0] >= lo) & (z[:, 0] < hi)
    U = z[w, 0] ** 4 * np.exp(-2 * z[w, 0] ** 2 / 9)
    c = lambda j: f"{(U * z[w, j]).sum() / U.sum():7.3f}"
    print(f"{lo}-{hi}:  {g(pl)}  {c(9)}      {g(pa)}  {c(8)}")
