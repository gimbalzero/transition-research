"""(1) k_x = 0, round turbulence tilted by a weak shear S = dU/dy: sign of (h_u,phi)(lift-up).  phi: the motion across, along (0, cz, -cy), for a wave (0, cy, cz).
Straining by larger swirls: h_ab ~ < p_a p_b (k.J_p.k) >, J = J0 P + 2 a P E P + b (n.E.n) P, E the strain rate, n = p/|p| (a, b < 0 where the shear made them).
(2) Half space, U = ln y, |k| = 1: most the shear can feed, max of <f, (L + L^H)/2 f>/|f|², and least loss by viscosity y (A = 1)."""
import numpy as np
import sympy as sp
import scipy.linalg as sl
t, f, g, a, b, S = sp.symbols("t f g a b S", real=True)
n = sp.Matrix([sp.sin(t) * sp.cos(f), sp.cos(t), sp.sin(t) * sp.sin(f)])
E = sp.Matrix([[0, S / 2, 0], [S / 2, 0, 0], [0, 0, 0]]); P = sp.eye(3) - n * n.T
k, phi = sp.Matrix([0, sp.cos(g), sp.sin(g)]), sp.Matrix([0, sp.sin(g), -sp.cos(g)])
e = sp.expand(n[0] * (n.T * phi)[0] * (2 * a * (k.T * P * E * P * k)[0] + b * (n.T * E * n)[0] * (k.T * P * k)[0]) * sp.sin(t))
c = sp.integrate(sp.integrate(e, (f, 0, 2 * sp.pi)), (t, 0, sp.pi)) / (4 * sp.pi)
c = sp.factor(sp.simplify(sp.expand_trig(c)))
print("h_u,phi =", c, "\n times lift-up S sin(g):", sp.factor(sp.simplify(c * S * sp.sin(g))))

x, w = np.polynomial.laguerre.laggauss(90); y, w = x / 2, w / 2 * np.exp(x)
def ends(N, th):
    kx, kz = np.cos(th), np.sin(th)
    Lg = np.polynomial.laguerre.Laguerre; F, D = [], []
    ex = np.exp(-y)
    for j in range(N):
        q = Lg.basis(j)(2 * y); q1 = 2 * Lg.basis(j).deriv(1)(2 * y) if j else 0 * y; q2 = 4 * Lg.basis(j).deriv(2)(2 * y) if j > 1 else 0 * y
        z, z1, z2 = q * ex, (q1 - q) * ex, (q2 - 2 * q1 + q) * ex
        v, v1, v2 = y * z, z + y * z1, 2 * z1 + y * z2
        F.append([1j * kx * v1, v, 1j * kz * v1]); D.append([1j * kx * v2, v1, 1j * kz * v2])
        F.append([-1j * kz * z, 0 * y, 1j * kx * z]); D.append([-1j * kz * z1, 0 * y, 1j * kx * z1])
    F, D = np.array(F), np.array(D)
    G = np.einsum("acy,bcy,y->ab", F.conj(), F, w)
    s = -np.einsum("ay,by,y->ab", F[:, 0].conj(), F[:, 1], w / y)
    V = np.einsum("acy,bcy,y->ab", D.conj(), D, w * y) + np.einsum("acy,bcy,y->ab", F.conj(), F, w * y)
    return sl.eigh((s + s.conj().T) / 2, G, eigvals_only=True)[-1], sl.eigh((V + V.conj().T) / 2, G, eigvals_only=True)[0]
print("angle of k from the stream, number of functions: most fed by shear / k, least viscous loss * A / k")
for th in (90, 60, 30, 0):
    print(f"  {th:3d}  ", "   ".join("%d: %.4f %.4f" % ((2 * N,) + ends(N, np.radians(th))) for N in (8, 16, 24)))
