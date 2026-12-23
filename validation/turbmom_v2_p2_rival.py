"""Paper comparison for reports/turbmom_ops/ideas/v2_p2_frame.md, section 4c: the ring law against Luchini's (2017) pressure-gradient term.
u+ = ln(y)/kappa + A1 p y + B, with p = -(dP/dx)/tau_w (1/h channel, 2/R pipe, 0 Couette).  First order in y/R, no data, no solver.
Near a wall of an axisymmetric parallel flow, y the distance from it: sigma = slope of the falling stress (tau = 1 - sigma y), and
c = curvature, + where the ring narrows away from the wall (pipe, outer wall of an annulus: 1/r_w), - at an inner wall (-1/r_w)."""
import numpy as np
import sympy as sp

y, h, K, A1, R, ri, ro, G, tw = sp.symbols("y h kappa A1 R r_i r_o G tau_w", positive=True)
p, c, sig, Kf = sp.symbols("p c sigma K")

S = 1 / (K * y) + h * A1 * p
l = sp.sqrt(1 - h * sig * y) / S / (K * y)
first = sp.simplify(sp.diff(l, h).subs(h, 0))
print("Luchini: l/(kappa y) - 1 =", sp.factor(first))
print("  pipe less channel at equal slope:", sp.simplify(first.subs({p: 2 / R, sig: 1 / R}) - first.subs({p: 1 / R, sig: 1 / R})))
x = np.linspace(5, 40, 71) / 181
for name, r in (("exact ratio", (1 + 0.392 * x) / (1 + 0.784 * x) - 1), ("ring law, -y/(2R)", -x / 2)):
    print(f"  mean over y+ 5 to 40 at Re_tau 181, {name}: {100 * r.mean():.1f}%")

# exact balance (1/r) d(r tau)/dr: tau positive towards the wall's drag; G = -dP/dx
r = sp.symbols("r", positive=True)
outer = (tw * ro - G * (ro**2 - r**2) / 2) / r                      # r tau falls by G r dr from the outer wall inwards
inner = (tw * ri - G * (r**2 - ri**2) / 2) / r
so = sp.simplify(sp.diff(outer.subs(r, ro - y), y).subs(y, 0) / tw)
si = sp.simplify(sp.diff(inner.subs(r, ri + y), y).subs(y, 0) / tw)
print("\nexact slope at an outer wall: sigma =", sp.expand(-so), "; at an inner wall:", sp.expand(-si))
print("  so p = sigma + c at both, c = 1/r_o and -1/r_i:", sp.simplify(-so + 1 / ro - G / tw) == 0, sp.simplify(-si - 1 / ri - G / tw) == 0)

print("\nboth are linear in slope and curvature, -(l/(kappa y) - 1)/y:")
print("  Luchini:", sp.collect(sp.expand((-first / y).subs(p, sig + c)), [sig, c]))
print("  this frame: K sigma + c/2, K from its constants (3.0 with standard numbers, forced part only)")
lu = (-first / y).subs(p, sig + c).subs({A1: 1, K: 0.392})
fr = Kf * sig + c / 2
for name, s_, c_ in (("channel", 1, 0), ("pipe", 1, 1), ("plane Couette", 0, 0), ("sliding Couette between cylinders, inner wall", 1, -1),
                     ("the same, outer wall (stress rises)", -1, 1)):
    print(f"  {name:46s} Luchini {float(lu.subs({sig: s_, c: c_})):+.2f}, frame", fr.subs({sig: s_, c: c_}))
