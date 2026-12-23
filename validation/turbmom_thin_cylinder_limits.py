"""What the equations fix about the wall layer on a convex cylinder (radius a) and in a pipe, against version 1's near-wall choices.  Algebra only: no solve, no data.
Page: reports/turbmom_ops/b1d/thin_inner_cylinder.md"""
import sympy as sp

y, a, r, nu, ut, F, kap, p, q, A = sp.symbols("y a r nu u_tau F kappa p q A", positive=True)
CONST = {p: sp.Rational(639, 1000), q: sp.Rational(352, 1000)}

print("1. VISCOUS SUBLAYER, wall units (nu dU/dy = tau exactly, l = 0)")
z = sp.symbols("z", positive=True)
convex = sp.integrate(a / (a + z), (z, 0, y))
pipe = sp.integrate(1 - z / a, (z, 0, y))
print("  convex, no pressure gradient, tau = a/r:   U+ less a ln(r/a):", sp.simplify(sp.expand_log(convex - a * sp.log((a + y) / a), force=True)))
print("  pipe, tau = r/a:                           U+ =", sp.expand(pipe))
print("  first terms in 1/a:  convex", sp.series(convex, y, 0, 3).removeO().subs(sp.log(a) - sp.log(a), 0), "| pipe", sp.expand(pipe), "| Rao's variable in a pipe, a ln(a/r):", sp.series(-a * sp.log(1 - y / a), y, 0, 3).removeO())

print("\n2. FIRST ORDER IN CURVATURE.  chi = +1/a convex, -1/a pipe, 0 channel; alpha = slope of tau+ at the wall")
G = sp.symbols("G", positive=True)
tau = lambda sign, g: (sign * a * 1 - g * ((a + sign * y) ** 2 - a**2) / 2 * 1) / (sign * (a + sign * y))
print("  slope of the stress at the wall: d(r tau)/dr = -G r gives alpha = -G - chi.  Convex, G = 0:", sp.diff(a / (a + y), y).subs(y, 0), "; pipe, G = 2/a: ", sp.simplify(-2 / a + 1 / a))
fa, fc, H, R = sp.symbols("f_alpha f_chi h R")
sol = sp.solve([sp.Eq(sp.Symbol("Dch"), -fa / a), sp.Eq(sp.Symbol("Dpipe"), -fa / a - fc / a)], [fa, fc])
print("  deviation from the flat constant-stress wall at equal radius in wall units: convex =", sp.simplify((-fa / a + fc / a).subs(sol)), " (Dch: channel of half width a+; Dpipe: pipe of radius a+)")

print("\n3. WIRE LIMIT UNDER ASSUMPTION W (not exact): r tau constant, F = a u_tau^2, and for a << r << outer scale the shear depends on neither a nor the outer scale")
loc = lambda e: sp.simplify(e.subs(ut, sp.sqrt(F / a)))
far = lambda e: sp.simplify(sp.powsimp(sp.powdenest(e, force=True), force=True))
print("  viscous length: nu^2/F; in wall units", sp.simplify((nu**2 / (a * ut**2)) * ut / nu), "with a the radius (so 1/a+)")
stress = a / r
print("  damping variable, for r >> a (distance -> r):  version 1, d sqrt(tau)/nu ->", far(loc(r * ut * sp.sqrt(stress) / nu)), " free of a;   d u_tau/nu ->", far(loc(r * ut / nu)), " not")
print("  Rao's a u_tau ln(r/a)/nu ->", far(loc(a * ut / nu)), "* ln(r/a), not")
for name, l_ in (("version 1: kappa r (a/r)^p (r/a)^q", kap * r * (a / r) ** p * (r / a) ** q), ("same with p = q", kap * r), ("y sqrt(r/a)", kap * r * sp.sqrt(r / a)), ("mean circumference, y (1 + y/2a)", kap * r * r / (2 * a))):
    print(f"  length, {name:38s} over kappa r: {far(l_ / (kap * r))}")
print("  length, conformal kappa r ln(r/a):              over kappa r: ln(r/a)")
e = (CONST[p] - CONST[q])
print(f"  version 1's exponent p - q = {float(e):.3f}: factor at r/a 2, 4, 10, 100:", ", ".join(f"{float(sp.Integer(k) ** (-e)):.2f}" for k in (2, 4, 10, 100)))
c = sp.symbols("c", positive=True)
print("  with l = c r and no viscosity: dU/dr = sqrt(F/r)/(c r), so U(inf) - U(r) =", sp.integrate(sp.sqrt(F / z) / (c * z), (z, r, sp.oo)))

print("\n4. DOES THE LIMIT PICK A FORM?  length = kappa y (force ratio)^p g(r/r_w), force ratio = r tau/(r_w tau_w).  Version 1: g = rho^(q - p).  Needed: g finite at rho -> infinity; slope at rho = 1 from the pipe")
rho = sp.symbols("rho", positive=True)
s = float(e)
forms = {"version 1": rho ** (-s), "g1 ((1 + 1/rho)/2)^(2s)": ((1 + 1 / rho) / 2) ** (2 * s), "g2 1 + s(1/rho - 1)": 1 + s * (1 / rho - 1), "g3 ((1 + 1/rho^2)/2)^s": ((1 + rho**-2) / 2) ** s}
print("  form                       slope at 1   rho = 0.3   0.5    0.8  |  2      3      4      infinity")
for name, g in forms.items():
    v = [float(g.subs(rho, k)) for k in (0.3, 0.5, 0.8, 2, 3, 4)]
    print(f"  {name:26s} {float(sp.diff(g, rho).subs(rho, 1)):+.3f}       {v[0]:.2f}        {v[1]:.2f}   {v[2]:.2f} |  {v[3]:.2f}   {v[4]:.2f}   {v[5]:.2f}   {float(sp.limit(g, rho, sp.oo)):.2f}")

print("\n5. ADDED AFTER THE RULING: a radius factor passes or fails W only together with its stress factor tau_hat^n = (a/r)^n")
for name, l_, n in (("y sqrt(r/a)", sp.sqrt(r / a), sp.Rational(1, 2)), ("y (1 + y/2a), leading", r / (2 * a), 1)):
    print(f"  {name:24s} with tau_hat^{n}: {far(l_ * (a / r) ** n)}")
print("  r ln(r/a): ln(r/a) (a/r)^n has a finite limit for no n")
base = [float(forms["version 1"].subs(rho, k)) for k in (2, 4)]
for name in list(forms)[1:]:
    print(f"  {name:26s} longer than version 1 by {100 * (float(forms[name].subs(rho, 2)) / base[0] - 1):.1f}% at r/a 2, {100 * (float(forms[name].subs(rho, 4)) / base[1] - 1):.1f}% at 4")
yy = sp.nsolve(z * sp.sqrt(22 / (22 + z)) - 25.2, z, 40)
print(f"  version 1's damping argument reaches 25.2 at y+ {float(yy):.1f} for a+ 22, without pressure gradient")
