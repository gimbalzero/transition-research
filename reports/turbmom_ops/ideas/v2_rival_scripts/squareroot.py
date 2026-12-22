"""Does a published model have a square-root layer next to a stress-free wall? tau = d, viscosity left out, no flow data.
Two-equation and stress models share: tau S = P exactly, a k equation with gradient diffusion, a scale equation.
Generic scale variable psi = k^p l^q (Umlauf & Burchard form): psi/k (c1 P - c2 eps) + (1/s_psi) d(nu dpsi).
Stratford: k ~ d, l ~ d, so psi ~ d^r, r = p + q. Y = nu_t k/(eps d^2). Diffusion/eps: 1.5 Y/s_k for k, r(r+1/2) Y/s_psi for psi.
Then c2 - c1 = Y [ r(r+1/2)/s_psi - 1.5 c1/s_k ], and Y must be positive."""
import numpy as np
from scipy.optimize import brentq


def layer(name, p, q, c1, c2, sk, spsi):
    r = p + q
    br = r * (r + .5) / spsi - 1.5 * c1 / sk
    Y = (c2 - c1) / br
    print(f"  {name:34s} r {r:+.1f}  bracket {br:+.3f}  Y {Y:+.3f}  P/eps {1-1.5*Y/sk:+.2f}  {'square-root layer' if Y > 0 and 1-1.5*Y/sk > 0 else 'NONE'}")


print("Q1 square-root layer, constants from memory or from the repository")
bs = .09
layer("k-omega 2006", .5, -1, .52, .0708 / bs, 1 / .6, 1 / .5)
layer("omega equation of SSG/LRR-omega (wall)", .5, -1, .5556, .075 / bs, 1 / .5, 1 / .5)
layer("standard k-eps", 1.5, -1, 1.44, 1.92, 1.0, 1.3)
layer("elliptic stress model (eps)", 1.5, -1, 1.44, 1.83, 1.0, 1.15)
layer("k-kl type (Mellor-Yamada, no wall term)", 1, 1, .9, .5, 2.44, 2.44)
print("Q2 with a k-l variable c2 must also exceed c1 for the log law (c2 - c1 = q^2 Y_log/s_psi): wall term counted in c2")
Ylog = .4**2 / .3
layer("k-kl type, c2 set by the log law", 1, 1, .9, .9 + Ylog / 2.44, 2.44, 2.44)

print("Q3 what is left when supply wins (production negligible near the wall): k ~ d^a, viscosity ~ d^(1+a/2), U ~ d^(1-a/2)")
for name, sw, ss, be in (("k-omega 2006", .5, .6, .0708), ("SSG/LRR-omega, wall constants", .5, .5, .075)):
    a = brentq(lambda a: sw * (1 - a / 2) * (1 - a) / be - 1.5 * a * a * ss / bs, 1e-6, 1)
    print(f"  {name}: a {a:.3f}, velocity exponent {1-a/2:.3f}")
    d = np.geomspace(1, 1.4, 4001)
    g = lambda f: np.gradient(f, d, edge_order=2)
    W2 = 1.5 * a * a * ss / bs
    k, w = d**a, np.sqrt(W2) * d**(a / 2 - 1)
    print(f"     residuals {abs(g(ss*k/w*g(k))/(bs*k*w)-1)[9:-9].max():.1e} {abs(g(sw*k/w*g(w))/(be*w*w)-1)[9:-9].max():.1e}")

print("Q4 S-A: viscosity N d^1.5 needs cb1 (x + 1/kap^2) - cw1 fw(r) + (3 + 2.25 cb2)/sig = 0 with x = S d^.5/N > 0")
cb1, cb2, sig, kap, cw2, cw3 = .1355, .622, 2 / 3, .41, .3, 2.
cw1 = cb1 / kap**2 + (1 + cb2) / sig


def fw(r):
    g = r + cw2 * (r**6 - r)
    return g * ((1 + cw3**6) / (g**6 + cw3**6))**(1 / 6)


x = np.geomspace(1e-6, 1e6, 100001)
f = cb1 * (x + 1 / kap**2) - cw1 * fw(1 / (1 + kap**2 * x)) + (3 + 2.25 * cb2) / sig
print(f"  smallest value over all x > 0: {f.min():.3f} -> {'NONE' if f.min() > 0 else 'exists'}; supply alone: viscosity ~ d^1, velocity ~ d^1")
