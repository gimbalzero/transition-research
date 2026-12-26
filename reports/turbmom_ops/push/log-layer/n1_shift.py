"""Check of nogo.md, statement 3: the fading h of form 1c between two walls, on a made-up solenoidal random partner V.
One plan wave K of the pressure, y in (0, pi), v = 0 at the walls.  <f,hf> = 2 sum_n |c_n|^2 / (K^2 + n^2) / norm,
direct (as in E3, no derivative of f or V):  c_n = int [d_i d_j phi_n]^* V_j f_i,  phi_n = exp(iKx) cos(ny)
by parts:                                    c_n = int phi_n^* d_i V_j d_j f_i        (sees grad f only).  f depends on y only."""
import numpy as np
rng = np.random.default_rng(1)
x, w = np.polynomial.legendre.leggauss(160); y, w = (x + 1) * np.pi / 2, w * np.pi / 2
Kx, Kz = 1.3, 0.7; K2 = Kx**2 + Kz**2
q = lambda c: rng.normal(size=c) + 1j * rng.normal(size=c)
m = np.arange(1, 7); vm, om = q(6) / m, q(6) / m
v, dv = np.sin(np.outer(y, m)) @ vm, np.cos(np.outer(y, m)) @ (m * vm)
om = np.sin(np.outer(y, m)) @ om                                             # vertical vorticity
u, wz = 1j * (Kx * dv - Kz * om) / K2, 1j * (Kz * dv + Kx * om) / K2
print("div V", np.abs(1j * Kx * u + dv + 1j * Kz * wz).max())
for name, f, df in (("uniform", 1 + 0 * y, 0 * y), ("y", y, 1 + 0 * y), ("cos y", np.cos(y), -np.sin(y))):
    A = B = scale = 0
    for n in range(60):
        c, s = np.cos(n * y), -n * np.sin(n * y)
        d = np.sum(w * np.conj(1j * Kx) * f * (np.conj(1j * Kx) * c * u + s * v + np.conj(1j * Kz) * c * wz))
        b = np.sum(w * c * 1j * Kx * v * df)
        N = (np.pi if n == 0 else np.pi / 2) * (K2 + n * n)
        A, B, scale = A + 2 * abs(d)**2 / N, B + 2 * abs(b)**2 / N, scale + 2 * abs(np.sum(w * Kx * f * s * v))**2 / N
    print(f"f = {name:8s} <f,hf> direct {A:.6e}   by parts {B:.6e}   size of one single term {scale:.2e}")
