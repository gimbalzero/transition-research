"""fp37 (quadrature check, seconds): reply 4, eqs (94) and (96).
(94) half-line Neumann Green function G(x, x') = -(exp(-|x-x'|) + exp(-(x+x')))/2 for (D^2 - g^2) with D G = 0 at x = 0
     (checked at g = 1 and through the scaling G^(g)(x, x') = G(g x, g x')/g);
(96) projector (P f)_i = f_i + D_i int D*_j' G f_j dx', with D = (i g1, d/dx, i g3), D* = (-i g1, d/dx, -i g3):
     check that P f is divergence-free, has zero normal component at the wall, and that P is idempotent."""
import numpy as np

g1, g3 = 0.8, 0.6            # |g| = 1
L, N = 40.0, 8001
x = np.linspace(0, L, N); h = x[1] - x[0]
w = np.full(N, h); w[0] = w[-1] = h / 2
X, Xp = np.meshgrid(x, x, indexing="ij")
G = -0.5 * (np.exp(-np.abs(X - Xp)) + np.exp(-(X + Xp)))
d = lambda F: np.gradient(F, h, edge_order=2)

# (94): (D^2 - 1) G = delta, D G = 0 at the wall, checked on a smooth source s: phi = int G s solves phi'' - phi = s, phi'(0) = 0
s = np.exp(-(x - 3) ** 2)
phi = G @ (w * s)
res = d(d(phi)) - phi - s
print(f"fp37 (94): max |phi'' - phi - s| in the interior = {np.max(np.abs(res[50:-50])):.2e};  phi'(0) = {d(phi)[0]:.2e}")

def project(f):
    # psi(x) = int D*_j' G(x, x') f_j(x') dx', with D*_2' = d/dx' acting on G
    dGdxp = np.gradient(G, h, axis=1, edge_order=2)
    psi = (-1j * g1 * G) @ (w * f[0]) + dGdxp @ (w * f[1]) + (-1j * g3 * G) @ (w * f[2])
    return np.array([f[0] + 1j * g1 * psi, f[1] + d(psi), f[2] + 1j * g3 * psi])

f = np.array([np.exp(-x) * (1 + 1j * x), x * np.exp(-2 * x) + 0.3 * np.exp(-x), np.sin(x) * np.exp(-x / 2)])
Pf = project(f)
div = 1j * g1 * Pf[0] + d(Pf[1]) + 1j * g3 * Pf[2]
print(f"     (96): max |div P f| (interior) = {np.max(np.abs(div[50:-200])):.2e}  against |f| ~ 1")
print(f"           (P f)_v at the wall = {abs(Pf[1][0]):.2e} (f_v(0) = {abs(f[1][0]):.2f})")
PPf = project(Pf)
print(f"           idempotence max |P P f - P f| (interior) = {np.max(np.abs(PPf - Pf)[:, 50:-200]):.2e}")

# exact (symbolic) value of (P f)_v at the wall, for f = (0, f2, 0) with f2 = exp(-2x) + 1, to remove doubt about
# the one-sided finite differences at x = 0
import sympy as sp
xs, xp = sp.symbols("x x_p", positive=True)
f2 = sp.exp(-2 * xp) + 1 * sp.exp(-xp)
Glo = -sp.Rational(1, 2) * (sp.exp(-(xs - xp)) + sp.exp(-(xs + xp)))   # x' < x
Ghi = -sp.Rational(1, 2) * (sp.exp(-(xp - xs)) + sp.exp(-(xs + xp)))   # x' > x
psi = sp.integrate(sp.diff(Glo, xp) * f2, (xp, 0, xs)) + sp.integrate(sp.diff(Ghi, xp) * f2, (xp, xs, sp.oo))
Pv0 = sp.simplify((f2.subs(xp, xs) + sp.diff(psi, xs)).subs(xs, 0))
print(f"     exact: f_v(0) = {float(f2.subs(xp, 0)):.3f}, (P f)_v(0) = {sp.nsimplify(Pv0)} = {float(Pv0):.4f}")
