"""Exact side: the flux's powers of t from a Gaussian start, no viscosity.  python taylor.py N q FIRST_SEED DRAWS OUT
u(t) = sum u_n t^n,  (n+1) u_(n+1) = sum_j B(u_j, u_(n-j)).  Energy below k0: e2 t^2 + e4 t^4 (odd powers average to zero and are left out exactly).  Flux = -2 e2 t - 4 e4 t^3."""
import sys

import flowD
import numpy as np
import scipy.fft as sf


def B(f, a, b, half):                      # - P (a.grad b + b.grad a)/2 ... symmetric product; half: a is b
    A, C = f.phys(a), (f.phys(b) if not half else None)
    C = A if half else C
    r = np.zeros_like(a)
    for i in range(3):
        for j in range(3):
            if half and j < i:
                continue
            p = -1j * sf.rfftn(A[i] * C[j] if half else (A[i] * C[j] + A[j] * C[i]) / 2, norm="forward")
            r[i] += f.k[j] * p
            if half and i != j:
                r[j] += f.k[i] * p
    f.cross(r)
    return r * f.m


if __name__ == "__main__":
    N, q, s0, n = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    f = flowD.Flow(N, q, False)
    o = []
    for s in range(s0, s0 + n):
        u = [f.start(s, 0)]
        for m in range(4):
            r = 0
            for j in range(m // 2 + 1):
                x = B(f, u[j], u[m - j], 2 * j == m)
                r = r + (x if 2 * j == m else 2 * x)
            u.append(r / (m + 1))
        d = lambda i, j: f.rings((np.conj(u[i]) * u[j]).real.sum(0))
        o.append([d(0, 0) / 2, d(0, 2) + d(1, 1) / 2, d(0, 4) + d(1, 3) + d(2, 2) / 2])
    np.savez(sys.argv[5], o=np.array(o), q=q)
