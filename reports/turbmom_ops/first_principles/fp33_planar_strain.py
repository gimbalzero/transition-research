"""fp33 (algebra check, seconds): in isotropic turbulence with E(k) = k^(-5/3), compare the strain of eddies larger
than 1/K counted (a) in 3D shells |k| < K (what the isotropic EDQNM damping uses) and (b) with a wall-parallel cut
k_h < K and all wall-normal wavenumbers (the only cut defined at one height next to a wall).  Exact, symbolic."""
import sympy as sp

K, kh, t, p = sp.symbols("K k_h t p", positive=True)
E = lambda k: k ** sp.Rational(-5, 3)
S3 = sp.integrate(p**2 * E(p), (p, 0, K))
# isotropic: sum over modes of k^2 Phi_ii = E(k)/(2 pi) per unit volume of k-space; cylinder k_h < K, all k_y
inner = sp.integrate((kh**2 + t**2) ** sp.Rational(-5, 6), (t, -sp.oo, sp.oo))
Sp = sp.integrate(kh * sp.simplify(inner), (kh, 0, K))
F = sp.simplify(Sp / S3)
print("fp33: 3D shell strain        :", sp.simplify(S3))
print("      wall-parallel-cut strain:", sp.simplify(Sp))
print("      ratio (exact)           :", F, "=", sp.N(F, 6))
# share of the planar-cut strain that comes from |k| > K (eddies smaller than 1/K wrongly counted as larger)
print("      share from |k| > K      :", sp.N(1 - 1 / F, 4))
