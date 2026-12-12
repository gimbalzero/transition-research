"""D46 check script: the wake/plane-jet row reduced to a temporal/spatial jet ratio (exact steps only; no solver).

Checks (sympy where possible):
  E1  temporal plane wake -> temporal plane jet under U -> U - U_inf, x -> -x (mean momentum, any stress field).
  E2  temporal plane jet similarity identity: -u'v'/U_s^2 = S_T xi f with S_T = (1/U_s) db/dt (b = y_1/2).
  E3  small-deficit spatial wake: same identity with S = (U_inf/U_s) db/dx; O(U_s/U_inf) remainder shown.
  E4  spatial plane jet identity: |u'v'|/U_s^2 = (S/2) f F.
  E5  numbers: band edges mapped to the required S_T/S_spatial; uniform nu_t = c U_s y_1/2 value of the ratio
      (closed forms, reproduced by shooting); fixed-shape Gaussian value.
"""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

print("D46 check script")
# ---------------- E1 ----------------
t, x, y, Uinf = sp.symbols("t x y U_inf", real=True)
w = sp.Function("w")      # wake velocity deficit field u = U_inf - w(t, y)  (homogeneous in x: temporal)
T = sp.Function("T")      # Reynolds shear stress -u'v'
u_wake = Uinf - w(t, y)
# temporal (x-homogeneous) mean momentum: du/dt = d(-u'v')/dy, with V = 0 by continuity and homogeneity
eq_wake = sp.diff(u_wake, t) - sp.diff(T(t, y), y)
# map: frame moving at U_inf (u -> u - U_inf) then reflect x -> -x (u -> -u, u'v' -> -u'v')
u_jet = -(u_wake - Uinf)                       # = w(t, y): a jet of excess w in fluid at rest
eq_jet = sp.diff(u_jet, t) - sp.diff(-T(t, y), y)
print("E1 wake equation + jet equation (must be 0):", sp.simplify(eq_wake + eq_jet))
print("E1 jet velocity after the map:", u_jet, " (stress maps to -T, the reflected stress)")
print("E1 scope: this checks the mapped MEAN momentum equation only (it is built from the substitution, so it is a")
print("   consistency check, not a proof). The full statement rests on Galilean invariance and x-reflection symmetry of")
print("   the Navier-Stokes equations (R1, R2 for a closure); it gives one equation set, not one attractor.")

# ---------------- E2 ----------------
xi = sp.symbols("xi", real=True)
f = sp.Function("f"); b = sp.Function("b"); Us = sp.Function("U_s")
M = sp.symbols("M", positive=True)
U = Us(t) * f(y / b(t))
# momentum flux conservation of a temporal plane jet: int u dy = U_s b int f = const -> U_s = M / b
dUdt = sp.diff(U, t).subs(Us(t), M / b(t)).doit()
dUdt = sp.simplify(dUdt.subs(sp.Derivative(M / b(t), t), sp.diff(M / b(t), t)))
cand = -(M / b(t)) * sp.diff(b(t), t) * (y / b(t)) * f(y / b(t))   # tau = -U_s b' xi f   (tau = -u'v' * sign)
res = sp.simplify(dUdt - sp.diff(cand, y))
print("E2 dU/dt - d(tau)/dy with tau = -U_s b'(t) xi f (must be 0):", res)
print("E2 hence |u'v'|/U_s^2 = S_T xi f, S_T = (1/U_s) db/dt")

# ---------------- E3 ----------------
# spatial plane wake, deficit w = U_s(x) g(y/b(x)), U_s b = const (drag integral at leading order)
eps = sp.symbols("epsilon", positive=True)  # U_s / U_inf
print("E3 (reasoning, not a computed check) spatial wake: (U_inf - w) dw/dx + V dw/dy = -d tau/dy (U = U_inf - w, tau = -<uv>); with t = x/U_inf the leading order is E2's equation;")
print("   remainder relative to the leading term is O(w/U_inf) = O(epsilon) (u dw/dx and V dw/dy both carry one factor w).")
print("   So S = (U_inf/U_s) db/dx -> S_T of the same closure as epsilon -> 0, provided the closure, written for the")
print("   spatial flow, maps to its temporal form under x = U_inf t at leading order (assumption A1 of D46).")
print("   Scored row: S:plane_wake comes from sigma.similarity with w = xi f, already the linearised temporal")
print("   equation, so for that row S_wake = S_T of the closure's similarity form exactly; O(epsilon) concerns S:wake_march.")

# ---------------- E4 ----------------
# spatial plane jet: u du/dx + v du/dy = d tau/dy, U_s ~ x^-1/2, b = S x  ->  tau/U_s^2 = (S/2) f F (Villermaux eq. 10;
# src/turbmom/freeshear.py header). Numerical check on a Gaussian with the exact v from continuity.
S = 0.1
X = np.linspace(0, 6, 60001)
fg = np.exp(-np.log(2) * X ** 2)
F = np.r_[0, np.cumsum(0.5 * (fg[1:] + fg[:-1]) * np.diff(X))]
# u = x^-1/2 f(y/(Sx)); psi = S x^1/2 F; v = -d psi/dx = -S x^-1/2 (F/2 - xi f)
xx = 2.0; yy = S * xx * X
u = xx ** -0.5 * fg; dudx = -xx ** -1.5 * (0.5 * fg + X * np.gradient(fg, X)); v = -S * xx ** -0.5 * (0.5 * F - X * fg)
dudy = np.gradient(fg, X) / (S * xx) * xx ** -0.5
lhs = u * dudx + v * dudy
tau = -(S / 2) * fg * F * xx ** -1.0          # -u'v' (negative for y > 0, where dU/dy < 0); U_s^2 = 1/x
rhs = np.gradient(tau, yy)
print("E4 max |lhs - d tau/dy| / max|lhs| = %.2e (finite differences)" % (np.abs(lhs - rhs)[5:-5].max() / np.abs(lhs).max()))

# ---------------- E5 ----------------
print("\nE5 numbers")
jet_lo, jet_hi = 0.100, 0.110
wake_lo, wake_hi = 0.060, 0.105
ratio_lo = 0.55
print("   ratio band lower edge %.2f = rounded %.3f = wake-band low / jet-band high (a quotient of band extremes, not a measured ratio)" % (ratio_lo, wake_lo / jet_hi))
print("   R79 temporal jets (momentum-balance S on digitised uv): S_T 0.0715 (vRH 2014), 0.0711 (Cimarelli 2021)")
print("   [validation/turbmom_r79_temporal_jet.log]; vRH from db/dt gives 0.094 or 0.187 by flux normalisation (README)")
print("   against the plane-jet band 0.100-0.110: S_T/S_spatial = %.2f-%.2f" % (0.0711 / jet_hi, 0.0715 / jet_lo))
# uniform nu_t = c U_s y_half
k = np.arctanh(1 / np.sqrt(2))
Sj = 4 * k ** 2; Sw = 2 * np.log(2)
print("   uniform nu_t = c U_s y_1/2, closed forms: S_jet = %.4f c, S_temporal = S_wake = %.4f c, ratio %.4f" % (Sj, Sw, Sw / Sj))


def shoot(kind, c=1.0):
    # plane jet: c f' = -(S/2) f F  (tau = nu f', nu = c in units U_s y_half); temporal: c f' = -S xi f
    def miss(Sx):
        if kind == "jet":
            rhs = lambda e, z: [z[1], -(Sx / 2) * z[0] * z[1] / c]       # z = [F, f]
            sol = solve_ivp(rhs, [0, 1], [0, 1], rtol=1e-11, atol=1e-13)
            return sol.y[1, -1] - 0.5
        rhs = lambda e, z: [-Sx * e * z[0] / c]
        sol = solve_ivp(rhs, [0, 1], [1], rtol=1e-11, atol=1e-13)
        return sol.y[0, -1] - 0.5
    return brentq(miss, 1e-4, 50)


sj, st = shoot("jet"), shoot("temporal")
print("   shooting: S_jet = %.4f c, S_temporal = %.4f c, ratio %.4f" % (sj, st, st / sj))
fF2 = np.trapezoid(0.5 * fg * F, X); xf = np.trapezoid(X * fg, X)
a, c_ = 0.5 * fg * F, X * fg
print("   same stress profile, Gaussian shape: S_T/S_jet by ratio of integrals %.4f, least squares %.4f, ratio of peaks %.4f"
      % (fF2 / xf, np.trapezoid(a * c_, X) / np.trapezoid(c_ * c_, X), a.max() / c_.max()))
