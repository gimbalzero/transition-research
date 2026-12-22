"""Exponents and coefficients in ../v2_supply.md. No flow data; each statement is a residual that must vanish.
Law: nu_t = l q, dissipation q^3/l, production tau^2/(l q), supply (1/sg) d/dy(l q dq^2/dy). q^2 = tau where all is local."""
import numpy as np

k, y = 0.4, np.geomspace(0.5, 2, 2001)
d = lambda f: np.gradient(f, y, edge_order=2)
mid = slice(20, -20)
rel = lambda a, *b: np.max(np.abs(a[mid])) / max(np.max(np.abs(x[mid])) for x in b)

print("S1 supply against loss alone, l = b y: q = y^m needs sg = 6 m^2 b^2, for either sign of m")
for m, b in ((-1.0, .4), (-1.35, .4), (1.0, .4), (-1.0, .2)):
    q, l, sg = y**m, b * y, 6 * m * m * b * b
    print(f"   m {m} b {b} sg {sg:.3f}: residual {rel(d(l*q*d(q*q))/sg - q**3/l, q**3/l):.1e}")

print("S2 stress growing from a stress-free wall, tau = y: q = a y^(1/2), 1/a^4 = 1 - 1.5 k^2/sg; shear = y^(-1/2)/(k a)")
for sg in (.7, 1.0, 2.0):
    a = (1 - 1.5 * k * k / sg)**-.25
    q, l = a * y**.5, k * y
    print(f"   sg {sg}: a {a:.4f} residual {rel(y*y/(l*q) - q**3/l + d(l*q*d(q*q))/sg, q**3/l):.1e}; shear exponent {np.polyfit(np.log(y), np.log(y/(l*q)), 1)[0]:.4f}")

print("S3 version 1 near the same wall: l set by the far wall and tau^p; shear = tau^(1/2)/l")
for p in (.639, .5, 0.):
    print(f"   p {p}: shear exponent {np.polyfit(np.log(y), np.log(y**.5/y**p), 1)[0]:+.3f}, velocity exponent {1.5-p:.3f} (square-root layer: -0.500, 0.500)")

print("S4 the same at an interior zero of the stress: viscosity = l tau^(1/2) goes as tau^(p+1/2), exponent", .639 + .5)
