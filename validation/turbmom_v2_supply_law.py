"""Algebra behind reports/turbmom_ops/b1d/v2_supply_law.md, step 1. No flow is solved, no data are read, nothing is fitted.
Law examined: nu_t = l q, dissipation q^3/l, production tau^2/(l q), supply C d/dy(l q dw/dy), w = q^2 (viscosity left out).
'Local' amplitude: w = |tau|. Version 1's length near a zero of stress: l ~ z^p, z the distance to the zero."""
import sympy as sp

y, C, k, g, a, lam, b, q0 = sp.symbols("y C kappa g a lambda beta q0", positive=True)
p, s, n = sp.symbols("p s n", real=True)
P = sp.Rational(639, 1000)                      # version 1's exponent, principle-c1.json
f = lambda e: f"{float(e):.3f}"
sup = lambda l, w: C * sp.diff(l * sp.sqrt(w) * sp.diff(w, y), y)
prod = lambda l, w, t: t**2 / (l * sp.sqrt(w))
loss = lambda l, w: w**sp.Rational(3, 2) / l

print("A1 zero of stress in the interior, tau = g z: exponent of the viscosity l q")
print("   version 1's length, local amplitude  p + 1/2 =", f(P + sp.Rational(1, 2)))
w1 = q0**4 / (C * lam**2 * q0**2 * (1 - p) * (2 - 2 * p)) * y**(2 - 2 * p)   # first correction to w = q0^2
r = C * sp.diff(lam * y**p * q0 * sp.diff(w1, y), y) - q0**3 / (lam * y**p)
print("   version 1's length, carried amplitude: w = q0^2 + O(z^(2-2p)) balances supply and loss, residual",
      sp.simplify(r), "; viscosity exponent p =", f(P), "; needs p < 1")
print("   in the pipe p + q = 0.639 + 0.352 =", f(P + sp.Rational(352, 1000)), "; correction exponent 2 - 2(p + q) =", f(2 - 2 * (P + sp.Rational(352, 1000))))
print("   finite length, local amplitude  1/2 = 0.500 ; finite length, carried amplitude  0.000 (finite viscosity)")

print("A2 stress-free wall, tau = g y: exponent of the velocity (Stratford 0.5)")
print("   version 1's length, local amplitude  3/2 - p =", f(sp.Rational(3, 2) - P))
s1 = (1 - p) / 3
r = sp.simplify(sp.diff(y**p * y**s1 * sp.diff(y**(2 * s1), y), y))
print("   version 1's length, carried amplitude: constant flux to the wall, q = y^((1-p)/3), residual", r,
      "; loss exponent", f((3 * s1 - p).subs(p, P)), "> -1 so smaller; velocity 2 - p - (1-p)/3 =", f((2 - p - s1).subs(p, P)))
print("   l = kappa y, local amplitude  0.500, slope 2/kappa")
w = a**2 * g * y
r = sp.simplify((prod(k * y, w, g * y) - loss(k * y, w) + sup(k * y, w)) / (g**sp.Rational(3, 2) * sp.sqrt(y) / k))
print("   l = kappa y, carried: q^2 = a^2 tau leaves", sp.expand(r), "= 0, so a^-4 = 1 - 1.5 C kappa^2; velocity 0.500, slope (2/kappa)/a")
print("   exists for C below 1/(1.5 kappa^2) =", f(1 / (1.5 * .401**2)))

print("A3 log layer")
w = sp.Integer(1) * g
print("   constant stress, any length: residual of w = tau:", sp.simplify(prod(k * y, w, g) - loss(k * y, w) + sup(k * y, w)))
A = C * k**2 / (2 - C * k**2)
eps = sp.symbols("epsilon")
t, w = 1 + eps * y, 1 + eps * (1 + A) * y
r = prod(k * y, w, t) - loss(k * y, w) + sup(k * y, w)
print("   linear stress tau = 1 + g y, first order: w = 1 + (1 + A) g y, A = C k^2/(2 - C k^2), residual", sp.simplify(sp.diff(r, eps).subs(eps, 0)))
B, G = sp.symbols("B eta")
K = sp.series(k * y * t / (k * y * (1 - B * y) * sp.sqrt(w)), y, 0, 2).removeO().coeff(y, 1)
print("   with l = kappa y (1 - B y): kappa y S = 1 +", sp.simplify(K), "* y : with g < 0 fixed, C and B enter one sum only")
for c in (1, 3.99, 4.74, 5.49):
    x = c * .401**2
    print(f"   C {c}: share of that sum, A/2 = {x/(2-x)/2:.3f} (times |g|); zero-stress wall: " + (f"slope lower than 2/kappa by {100*(1-(1-1.5*x)**.25):.0f}%" if 1.5*x < 1 else "no square-root layer; supply alone gives velocity power 1 - n = %.3f" % (1-1/(6*x)**.5)))
D = sp.symbols("delta")
F = (1 / (1 + D)**sp.Rational(1, 2) - (1 + D)**sp.Rational(3, 2))
print("   a small departure delta in w at constant stress: source", sp.series(F, D, 0, 2).removeO(), "over l: decays as y^-m, m = sqrt(2/C)/kappa")
print("  ", "; ".join(f"C {c}: m = {(2/c)**.5/.401:.2f}" for c in (.1, 1, 3.99, 4.74, 5.49)))

print("A4 shear-free layer, l = beta y, q = y^-n")
w = y**(-2 * n)
r = sp.simplify((sup(b * y, w) - loss(b * y, w)) * b / y**(-3 * n - 1))
print("   residual:", sp.factor(r), "= 0, so C = 1/(6 n^2 beta^2)")
print("  ", "; ".join(f"n {m}, beta {B0}: C = {1/(6*m*m*B0*B0):.2f}" for m in (1, 1.5) for B0 in (.2, .401)))

print("A5 constant stress with a mirror plane, any length l(y) > 0, any C > 0: C (l q w')' = (w^2 - tau^2)/(l q)")
W, T, L = sp.symbols("w tau ell", positive=True)
print("   identity loss - production - (w^2 - tau^2)/(l q) =", sp.simplify(W**sp.Rational(3, 2) / L - T**2 / (L * sp.sqrt(W)) - (W**2 - T**2) / (L * sp.sqrt(W))))
print("   production/loss - (tau/w)^2 =", sp.simplify((T**2 / (L * sp.sqrt(W))) / (W**sp.Rational(3, 2) / L) - (T / W)**2))
print("   w > tau at the plane with zero flux there: the flux grows away from it, w grows away from it, production/loss is largest at the plane")
