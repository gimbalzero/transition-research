"""The drain sums of ../streak_miss_22.md, refined (a judge found those of kernel_both.py too coarse in age step and cut at age 4).
D = int_0^L exp(-age/m) [K22 + rho K21] d(age), printed for two age steps (Simpson) and two last ages.  python kernel_drain.py BEFORE STEP NDIR
S = 1.  Put in by hand: the forgetting exp(-age/m), one lean rho at all past ages, one strength of the streak at all past ages, waves much smaller than the streak."""
import sys

import numpy as np

import kernel as kn

before, h, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
z, wz = np.polynomial.legendre.leggauss(n)
ph = (np.arange(2 * n) + 0.5) * np.pi / n
Z, F = np.meshgrid(z, ph, indexing="ij")
r = np.sqrt(1 - Z**2)
kn.K0 = np.stack([r * np.cos(F), r * np.sin(F), Z], -1).reshape(-1, 3)
kn.W = (wz[:, None] * np.ones(2 * n) / (4 * n)).ravel()
last, eps = 16.0, 1e-3
ages = np.arange(0, last + h / 2, h)
P0 = np.eye(3) - np.einsum("ni,nj->nij", kn.K0, kn.K0)
k, M = kn.go(kn.K0, P0, kn.SH, before, 40) if before else (kn.K0, P0)
K = []
for i in (1, 0):
    C = np.zeros((3, 3))
    C[i, 2] = 1.0
    ends = [kn.go(k, M, s * C, eps, 4) for s in (1, -1)]
    row = []
    for j in range(len(ages)):
        if j:
            ends = [kn.go(*e, kn.SH, h, 1) for e in ends]
        row.append(-(kn.flux(ends[0][1]) - kn.flux(ends[1][1])) / (2 * eps))
    K.append(np.array(row))


def simpson(y, d):
    return d / 3 * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


mem = (0.15, 0.3, 0.6, 1.0, 1.5)
print(f"sheared {before} beforehand, step {h}, {2 * n * n} directions;  K22, K21 at ages 0 1 2 3 4 8 16")
for x in K:
    print("   " + " ".join(f"{x[round(a / h)]:7.4f}" for a in (0, 1, 2, 3, 4, 8, 16)))
for rho in (0.0, -1.39):
    for nm, step, L in (("whole", 1, last), ("double step", 2, last), ("to age 8", 1, 8.0)):
        a = ages[: round(L / h) + 1 : step]
        s = [simpson((np.exp(-ages / m) * (K[0] + rho * K[1]))[: round(L / h) + 1 : step], h * step) for m in mem]
        print(f"   lean {rho:5.2f} {nm:12s}" + " ".join(f"{x:8.4f}" for x in s))
