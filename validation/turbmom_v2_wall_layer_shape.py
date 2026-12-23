"""Algebra of reports/turbmom_ops/ideas/v2_wall_layer_shape.md: the mixing length in a constant-stress layer.  Paper check only: no
solver, no flow data.  The simulation ratios typed below are copied from b1d/screens/low_re_above30_output.txt (already read there)."""
import math

import sympy as sp

y, S, k, a, s, th, C = sp.symbols("y S kappa a_1 sigma theta C", positive=True)
KAPPA, A = 0.401, 25.2

print("1. production S(1-S) peaks at S =", sp.solve(sp.diff(S * (1 - S), S), S)[0], "where l =", sp.sqrt((1 - S) / S**2).subs(S, sp.Rational(1, 2)))

exact_log = sp.series(sp.sqrt(1 - 1 / (k * y)), y, sp.oo, 2).removeO()
print("2. pure log law, S = 1/(kappa y): l/(kappa y) =", sp.simplify(exact_log), "+ O(1/y^2): never above 1")

R = sp.symbols("R", positive=True)
c = sp.symbols("c", positive=True)
q2 = sp.symbols("q2", positive=True)
# local balance with viscous loss: (S L)^2 = q^2 (1 + c/R); l^2 = L^2 q/(S L)
print("3. local balance: l/L = (1 + c/R)^(-1/4) =", sp.series((1 + c / R) ** sp.Rational(-1, 4), R, sp.oo, 2), ": below 1 for every R")

# energy balance with transport, q^2 = a_1 k, L = kappa y, nu = 1, far from the wall: q^2 = 1 + theta, theta small
b = sp.symbols("b")
theta = b / y
P = 1 / (k * y) * (1 - theta / 2 - 2 / (k * y))
eps = 1 / (k * y) * (1 + 3 * theta / 2) + c / (k * y) ** 2
diffusion = sp.diff(k * y / (a * s) * sp.diff(theta, y), y)
bs = sp.solve(sp.expand((P - eps + diffusion) * y**2), b)[0]
qL = sp.sqrt(1 + 0 * y) * k * y
print("4. forced part of theta: b/y with b =", sp.factor(bs))
m = sp.symbols("m")
hom = sp.expand(sp.simplify((sp.diff(k * y / (a * s) * sp.diff(y**m, y), y) - 2 * y**m / (k * y)) / y ** (m - 1)))
print("   free part y^m with m =", sp.solve(hom, m))
# check of the expansions of P and eps against the full expressions
t = sp.symbols("t", positive=True)
full = {"P": lambda q, L: q * L / (1 + q * L) ** 2, "eps": lambda q, L: q**3 / L + c * q**2 / L**2}
for name, short in (("P", P), ("eps", eps)):
    q = sp.sqrt(1 + bs * t)
    diff = sp.series(full[name](q, k / t) - short.subs(b, bs).subs(y, 1 / t), t, 0, 3).removeO()
    print(f"   expansion of {name} right to second order in 1/y:", sp.simplify(diff) == 0)

a1, sig = 0.30, 1.0
cw = 2 * KAPPA**2 / a1
num = {k: KAPPA, a: a1, s: sig, c: cw}
bn, mn = float(bs.subs(num)), -math.sqrt(2 * a1 * sig) / KAPPA
print(f"   wall limit k ~ y^2, eps = k'': c = 2 kappa^2/a_1 = {cw:.2f};  b = {bn:.2f}, m = {mn:.2f} (a_1 {a1}, sigma {sig})")
print(f"   l/(kappa y) = 1 + (b/2 + 1/(2 kappa))/y + (C/2) y^m = 1 {bn / 2 + 1 / (2 * KAPPA):+.2f}/y + (C/2) y^({mn:.2f})")

print("5. what the simulated layer needs (channel Re_tau 5200, ratios already read): D = version 1's D over that ratio")
need = {}
for yp, ratio in ((30, .93), (40, .87), (60, .86), (80, .90), (100, .94), (150, .99)):
    v1 = 1 - math.exp(-yp / A)
    need[yp] = v1 / ratio
    print(f"   y+ {yp:3d}: van Driest {v1:.3f}, log law {math.sqrt(1 - 1 / (KAPPA * yp)):.3f}, needed {need[yp]:.3f}, "
          f"needed with kappa 0.384 {need[yp] * KAPPA / 0.384:.3f}, eps/P = D^4 {need[yp] ** 4:.2f}")
free = need[60] - 1 - (bn / 2 + 1 / (2 * KAPPA)) / 60
Cn = 2 * free / 60**mn
print(f"6. transport: the free part must be {free:.3f} at y+ 60, so q^2 - 1 = {Cn * 15**mn + bn / 15:.2f} at y+ 15, "
      f"k+ about {(1 + Cn * 15**mn + bn / 15) / a1:.0f} there")

print("7. both errors removed, constant stress: shift of U+ and first-order friction change at equal bulk (outer) Reynolds number")
Ub = 24.1
dB = (0.92 - 1.55) / 100 * Ub
print(f"   shift {dB:+.2f} (from the shares +0.92 and -1.55% of U_b)")
for name, U in (("channel 1000", 20.0), ("channel 5200", 24.1), ("Couette, wall speed over u_tau 25", 25.0), ("boundary layer, U_e+ 27", 27.0)):
    print(f"   {name}: {-200 * dB / U / (1 + 1 / (KAPPA * U)):+.1f}%")
