"""Algebra behind sections 8 to 11 of reports/turbmom_ops/b1d/v2_supply_law.md. No flow is solved, no data are read."""
import numpy as np
import sympy as sp
from scipy.special import ellipe

K, C0, P = .401, (3.99, 4.74, 5.49), .639
print("F1 geometric length: l = kappa / (4 <1/s>), <1/s> the mean over all directions of 1/(distance to a wall along that direction)")
rng = np.random.default_rng(0)
v = rng.normal(size=(400000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
for d in (.1, .5, 1.):
    inv = np.where(v[:, 1] < 0, -v[:, 1] / d, v[:, 1] / (2 - d))
    print(f"   gap 2h, y/h {d}: directions {1/(4*inv.mean()):.4f}  d1 d2/(d1+d2) {d*(2-d)/2:.4f}")
cyl = lambda x: (1 - x * x) / (2 * ellipe(x * x))
for x in (0., .5, .9):
    a = np.hypot(v[:, 0], v[:, 1]); c = v[:, 0] / a
    s = (-x * c + np.sqrt(1 - x * x * (1 - c * c))) / a
    print(f"   pipe, r/R {x}: directions {1/(4*(1/s).mean()):.4f}  (R^2 - r^2)/(2 R E(r/R)) {cyl(x):.4f}")
print("   l/(kappa h or R), wall distance   0.02   0.05   0.1    0.2    0.3    0.5    1.0")
e = np.array([.02, .05, .1, .2, .3, .5, 1.])
for n, f in (("gap", e * (1 - e / 2)), ("pipe", cyl(1 - e)), ("pipe/gap", cyl(1 - e) / (e * (1 - e / 2))), ("version 1 pipe/channel", (1 - e)**.352)):
    print(f"   {n:24s}        " + " ".join(f"{x:6.3f}" for x in f))

print("F2 law L with this length against D7, whose length near a wall without friction stays finite")
print("   D7: l finite, constant flux, q = y^(1/3), velocity power 2 - 1/3 =", f"{5/3:.3f}", "; here 0.5 (C < 4.15) or",
      " ".join(f"{1-1/(6*c*K*K)**.5:.3f}" for c in C0[1:]), "(C 4.74, 5.49)")

print("F3 carried intensity inside version 1's length, l = kappa d (w/tau_w)^p")
A = lambda c: c * K * K / (2 - c * K * K)
print("   first-order log slope in the channel (times y/h): p - 1/2 + A (p + 1/2); version 1 has p - 1/2 =", f"{P-.5:.3f}")
for c in C0:
    print(f"   C {c}: with p 0.639 {P-.5+A(c)*(P+.5):.3f}; the p that keeps version 1's slope {(P-.5-A(c)/2+.5)/(1+A(c)):.3f}")
print("   split at zero stress between walls with stresses T1, T2 (linear stress, d1/d2 = T1/T2): lengths there in the ratio (T1/T2)^(1-p)")
print("  ", "; ".join(f"T1/T2 {t}, p {p}: {t**(1-p):.2f}" for t in (2, 5) for p in (.639, .2)))
p = sp.symbols("p", positive=True)
print("   stress-free wall that owns nothing: constant flux gives w = y^(1/(p+3/2)), velocity power 2 - (p+1/2)/(p+3/2) =", f"{2-(P+.5)/(P+1.5):.3f} (p 0.639), {2-.7/1.7:.3f} (p 0.2)")
print("   if that wall counts through its own stress T: l = kappa d (w/T)^p has no limit as T -> 0")

print("F4 extended mixing length: tau = l^2 S sqrt(S^2 + (g l S')^2), l = k0 y (1 - B y) near a wall")
y, B, c, G0, k0, g = sp.symbols("y B c G0 k0 g", positive=True)
S = (1 + c * y) / y
l = k0 * y * (1 - B * y)
t2 = sp.series(l**4 * S**2 * (S**2 + (g * l * sp.diff(S, y))**2), y, 0, 2).removeO()
t0, t1 = sp.simplify(t2.subs(y, 0)), sp.simplify(sp.diff(t2, y))
sol = sp.solve(sp.Eq(t1 / t0, -2), c)[0]
print("   log law: kappa^2 = k0^2 sqrt(1 + g^2 k0^2); first-order slope c =", sp.simplify(sol))
for q in (0., .5, 1., 2.):          # q = g k0
    kk = K / (1 + q * q)**.25
    z = K**2 / (kk**2 * (1 + q * q / 4)**.5)
    print(f"   g k0 = {q}: k0 {kk:.3f}; slope c, gap length (B 1/2) {float(sol.subs({k0: kk, g: q/kk, B: .5})):.3f}; stress-free wall: velocity power 0.5, slope {z**.5:.3f} x 2/kappa")
