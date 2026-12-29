"""As kernel.py, now for both gradients of the streak (Tetta's point): K22 answers to d u2/dx3, K21 to d u1/dx3 (../streak_miss_22.md).
What reaches the streak's u2:  drain D = int dage w(age) [ K22 + rho K21 ],  rho = <u1 u2>/<u2 u2> of the streak (the streak's own loss is in w).
Limit of waves much smaller than the streak; linear geometry; forgetting w = exp(-age/m) put in by hand.  No form is run."""
import numpy as np

import kernel as kn

ages = np.arange(0, 4.01, 0.25)


def both(before, eps=1e-3, m=40):
    P0 = np.eye(3) - np.einsum("ni,nj->nij", kn.K0, kn.K0)
    k, M = kn.go(kn.K0, P0, kn.SH, before, m) if before else (kn.K0, P0)
    out = []
    for i in (1, 0):
        C = np.zeros((3, 3))
        C[i, 2] = 1.0
        ends = [kn.go(k, M, s * C, eps, 4) for s in (1, -1)]
        row = []
        for j, a in enumerate(ages):
            if j:
                ends = [kn.go(*e, kn.SH, 0.25, 6) for e in ends]
            row.append(-(kn.flux(ends[0][1]) - kn.flux(ends[1][1])) / (2 * eps))
        out.append(np.array(row))
    return out


mem = (0.15, 0.3, 0.6, 1.0, 1.5)
for b in (0.0, 0.5, 1.0):
    K22, K21 = both(b)
    print(f"sheared {b} beforehand:  age  " + " ".join(f"{a:6.1f}" for a in ages[::2]))
    print("                       K22  " + " ".join(f"{x:6.3f}" for x in K22[::2]))
    print("                       K21  " + " ".join(f"{x:6.3f}" for x in K21[::2]))
    for rho in (0.0, -0.5, -1.0, -1.39):
        f = [np.exp(-ages / m) * (K22 + rho * K21) for m in mem]
        print(f"   rho {rho:5.2f}: drain for memory {mem}: " + " ".join(f"{np.sum(0.5 * (x[1:] + x[:-1]) * 0.25):7.3f}" for x in f))
