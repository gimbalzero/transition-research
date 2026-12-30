"""Diagonal second-order forgetting on one path: c1(k) = -2 <u0_k* v2_k>/U, v2 with B1 (../one_path.md).   python legs_one.py N q FIRST_SEED DRAWS OUT"""
import sys

import flowD
import numpy as np
from taylor import B

N, q, s0, n = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
f = flowD.Flow(N, q, False)
o = []
for s in range(s0, s0 + n):
    u = f.start(s, 0)
    z = np.random.default_rng(2 * 10**8 + s).random(3) * 2 * np.pi / q
    ph = np.exp(1j * sum(f.k[i] * z[i] for i in range(3))) * f.w * f.m
    a = (u * ph).real.sum((1, 2, 3))
    ka = sum(f.k[i] * a[i] for i in range(3))
    v1 = B(f, u, u, True) + 1j * ka * u * f.m
    b = (v1 * ph).real.sum((1, 2, 3))
    kb = sum(f.k[i] * b[i] for i in range(3))
    v2 = B(f, u, v1, False) + 0.5j * (ka * v1 + kb * u) * f.m          # 2 v2 = 2 B1(v0, v1)
    o.append([f.rings((np.abs(u) ** 2).sum(0)), -2 * f.rings((np.conj(u) * v2).real.sum(0))])
np.savez(sys.argv[5], o=np.array(o).sum(0), n=n, q=q, sq=np.array([(x[1] / np.maximum(x[0], 1e-30)) ** 2 for x in o]).sum(0), si=np.array([x[1] / np.maximum(x[0], 1e-30) for x in o]).sum(0))
