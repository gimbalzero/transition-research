"""fp38 (symbolic check, seconds): reply 5, eq (141) -> (142)-(143).
With U = ln(xi) (units u_tau/kappa = 1, k = 1, k_x = cos(th), k_z = sin(th)), apply Delta = d^2 - 1 to the v-row of
(141): -i c ln(xi) v + rapid pressure 2 i c d/dxi int G (1/xi1) v.  Using (d^2 - 1) d/dxi G = d/dxi delta, the rapid
part gives Delta-image 2 i c d/dxi (v/xi).  Check the sum equals the inviscid Orr-Sommerfeld right side
-i c ln(xi) Delta v + i c U'' v, U'' = -1/xi^2; and the Squire combination."""
import sympy as sp

xi, c, s = sp.symbols("xi c s", positive=True)
v = sp.Function("v")(xi)
D2m1 = lambda f: sp.diff(f, xi, 2) - f
lhs = D2m1(-sp.I * c * sp.log(xi) * v) + 2 * sp.I * c * sp.diff(v / xi, xi)
rhs = -sp.I * c * sp.log(xi) * D2m1(v) + sp.I * c * (-1 / xi**2) * v
print("fp38: Orr-Sommerfeld row, lhs - rhs =", sp.simplify(sp.expand(lhs - rhs)))
# Squire: eta = i s u - i c w ; u-row: -i c ln xi u - v/xi + 2 i c (i c) P ; w-row: -i c ln xi w + 2 i c (i s) P
u, w, P = sp.symbols("u w P")
du = -sp.I * c * sp.log(xi) * u - v / xi + 2 * sp.I * c * (sp.I * c) * P
dw = -sp.I * c * sp.log(xi) * w + 2 * sp.I * c * (sp.I * s) * P
deta = sp.I * s * du - sp.I * c * dw
target = -sp.I * c * sp.log(xi) * (sp.I * s * u - sp.I * c * w) - sp.I * s / xi * v
print("      Squire row, d eta - target =", sp.simplify(sp.expand(deta - target)))
