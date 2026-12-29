"""The bound of ../friction_bound.md: least over delta of nu M/delta + M B delta^2/3, and the powers of nu it gives."""
import sympy as sp

nu, M, B, d, a = sp.symbols("nu M B delta a", positive=True)
f = nu * M / d + M * B * d**2 / 3
best = sp.solve(sp.diff(f, d), d)
print("best height:", best)
val = sp.simplify(f.subs(d, best[0]) / (M * B**sp.Rational(1, 3) * nu**sp.Rational(2, 3)))
print("bound / (M B^(1/3) nu^(2/3)) =", val, "=", float(val))
print("second derivative there positive:", sp.simplify(sp.diff(f, d, 2).subs(d, best[0])).is_positive)
print("B ~ nu^-a gives stress ~ nu^p at most, p =", sp.simplify(sp.Rational(2, 3) - a / 3), "; p = 0 at a =", sp.solve(sp.Rational(2, 3) - a / 3, a))
