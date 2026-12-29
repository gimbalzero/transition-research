"""Step fixed in carry_lines.md for the word "indirect": the terms one by one, per unit of S, full less restricted, in parts of the gap.
Written AFTER the values were seen; the groupings are mine and are description, no verdict. python carry_kept.py FULL1,FULL2 BASE1,BASE2"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from carry_read import load, TERMS
P = {"production": [0], "pressure answering b's shear": [2], "carried by b": [1], "r with r, both": [3, 4], "r with w, both": [5, 6], "w with w into the mean over x, both": [7, 8],
     "dropped: w with w into waves, both": [9, 10], "viscosity": [11]}
def f(F, B):
    r, q = F[1:]/F[0], B[1:]/B[0].copy(); q = q.copy(); q[[9, 10]] = 0; gap = r[0] - q[0]
    a = np.array([[r[i].sum(), q[i].sum()] for i in P.values()]); d = a[:, 0] - a[:, 1]
    x = np.array([d[0] + d[1], -r[2]/r[0], -q[2]/q[0], r[2]/r[0] - q[2]/q[0]])
    return np.r_[a[:, 0], a[:, 1], d, d/gap, x]
def jack(F, B):
    s = 0
    for X, g in ((F, lambda x: f(x, B.mean(0))), (B, lambda x: f(F.mean(0), x))):
        n = len(X); j = np.array([g(np.delete(X, i, 0).mean(0)) for i in range(n)]); s = s + (n-1)/n*((j - j.mean(0))**2).sum(0)
    return f(F.mean(0), B.mean(0)), 2*np.sqrt(s)
v, e = jack(load(sys.argv[1], 100), load(sys.argv[2], 100)); n = len(P)
print("per unit of S; bars are two standard errors\n%-36s %-18s %-18s %-18s %s" % ("", "full", "restricted", "difference", "part of the gap"))
for i, k in enumerate(P): print("%-36s " % k + "  ".join("%+.3f +- %.3f " % (v[i+j*n], e[i+j*n]) for j in range(4)))
for k, i in zip(("production with the pressure that answers it, difference", "part of production that pressure takes back, full", "same, restricted", "(minus) their difference"), range(4*n, 4*n+4)): print("%-58s %+.3f +- %.3f" % (k, v[i], e[i]))
