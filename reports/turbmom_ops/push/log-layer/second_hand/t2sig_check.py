# sigma of h_terms against the double divergence d_i d_j (conj(a_i) r_j) taken numerically in y
import numpy as np
from t2 import *
g = YGrid(10, 1.0); tk, p = 0.9, np.array([0.7, -0.4]); k = np.array([np.cos(tk), np.sin(tk)]); q = k-p
T = Target(g, tk, [0.5])
y = np.linspace(0.4, 3.0, 26001); h = y[1]-y[0]
ra, _, _, _ = waves(np.array([k[0]]), np.array([k[1]]), y); r, dr, _, _ = waves(np.array([p[0]]), np.array([p[1]]), y)
D = lambda f: np.gradient(f, h)
a, m = ra[0, :, 0], r[1, :, 0]                       # f1 of k, f2 of p
grad = lambda f, w, i: 1j*w[0]*f if i == 0 else 1j*w[1]*f if i == 2 else D(f)
sig = 0
for i in range(3):
    for j in range(3):
        sig = sig+grad(grad(a[i].conj()*m[j], -q, j), -q, i)
def code(order):
    da, dm = ra[0, :, 0], dr[1, :, 0]
    ga = lambda i, j: (1j*k[0]*a[i] if j == 0 else 1j*k[1]*a[i] if j == 2 else D(a[i])).conj()   # d_j conj(a_i)
    gm = lambda j, i: dm[j] if i == 1 else 1j*p[0 if i == 0 else 1]*m[j]                          # d_i r_j
    return sum((ga(i, j) if order == 'trace' else ga(j, i))*gm(j, i) for i in range(3) for j in range(3))
s = slice(20, -20)
for o in ('trace', 'old'):
    print(o, abs(code(o)-sig)[s].max()/abs(sig)[s].max())
