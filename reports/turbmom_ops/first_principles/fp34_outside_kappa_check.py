"""fp34 (algebra check, seconds): re-derive the outside review's dimensional kappa estimate.
eps = u^3/(kappa y), K = u^2/(2 a1), eps = C K^(3/2) k0 with C = (2/(3 Ko))^(3/2)  =>  kappa = (3 a1 Ko)^(3/2)/(k0 y)."""
import sympy as sp

a1, Ko, k0y, kap = sp.symbols("a1 K_o k0y kappa", positive=True)
C = (sp.Rational(2, 3) / Ko) ** sp.Rational(3, 2)
sol = sp.solve(sp.Eq(1 / kap, C * (1 / (2 * a1)) ** sp.Rational(3, 2) * k0y), kap)[0]
print("fp34: kappa =", sp.simplify(sol))
vals = {a1: 0.155, Ko: 1.72}
for name, x in [("pi/2", sp.pi / 2), ("pi/sqrt2", sp.pi / sp.sqrt(2))]:
    print(f"      k0 y = {name:8s}: kappa = {float(sol.subs(vals).subs(k0y, x)):.3f}")
print("      k0 y that gives kappa = 0.40:", round(float(sp.solve(sp.Eq(sol.subs(vals), 0.40), k0y)[0]), 3))
