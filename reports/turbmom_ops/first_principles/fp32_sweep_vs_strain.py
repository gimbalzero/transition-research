"""fp32 (algebra check, seconds): in an attached-eddy log layer, does a damping rate built on swept velocity
(Eulerian DIA) or on strain (EDQNM / LRA type) stay independent of the outer scale h?  Model spectrum at height y
(wall-parallel wavenumber k, units u_tau = 1): E = A/k for 1/h < k < 1/y (attached eddies), E = A y^(-2/3) k^(-5/3)
for k > 1/y (continuous at k = 1/y).  Symbolic, exact."""
import sympy as sp

k, y, h, A, ks = sp.symbols("k y h A k_s", positive=True)
E_att = A / k
# velocity variance carried by eddies larger than size y (sweeps an eddy of size y)
V2 = sp.integrate(E_att, (k, 1 / h, 1 / y))
# strain variance of eddies larger than size y, up to k_s = 1/y
S2 = sp.integrate(k**2 * E_att, (k, 1 / h, 1 / y))
print("fp32: sweeping velocity^2 at height y:", sp.simplify(V2))
print("      strain^2 of larger eddies       :", sp.expand(sp.simplify(S2)))
print("      d(V2)/dh =", sp.simplify(sp.diff(V2, h)), "  (nonzero: depends on outer scale)")
print("      limit S2 * y^2 as h/y -> oo :", sp.limit(sp.simplify(S2 * y**2).subs(h, y * sp.Symbol('R', positive=True)), sp.Symbol('R', positive=True), sp.oo))
# DIA decorrelation rate ~ k_s*sqrt(V2) vs strain rate sqrt(S2), both at k_s = 1/y
ratio = sp.simplify(sp.sqrt(V2) / y / sp.sqrt(S2))
R = sp.Symbol("R", positive=True)
print("      (DIA rate)/(strain rate) =", sp.simplify(ratio.subs(h, R * y)), "  with R = h/y")
