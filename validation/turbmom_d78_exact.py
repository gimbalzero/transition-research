"""D78 part 1: exact consequences and solver validation (checks of the algebra; no law, no mean-flow solver).

reports/turbmom_derivations.md, D78 section 3. Each block prints a residual (0 = exact identity) or a validation
number against a published value.
  E-b  linearised l^2|S| eddy viscosity: delta tau_ij = 2 nu_t s_ij + 2 nu_t s_xy (dxi dyj + dyi dxj)   (L_ev1)
  E-d  log-layer operator: depends on kappa only; B and the height scale enter as a frequency shift only
  E-f  short-wave (WKB, Kelvin-mode) disturbances of a parallel shear: no exponential growth, any profile
  E-g  energy method: L_ev1 dissipation = L_ev0 dissipation + 4 nu_t |s_xy|^2 >= L_ev0 dissipation
  E-h  unbounded layer with a net velocity jump: production/dissipation unbounded (energy marginality impossible)
  E-s  uniform-nu_T similarity constants used for free shear (plane jet, plane wake, round jet)
  V    solver validation: plane Poiseuille Re_c 5772.22 (Orszag 1971); energy limit 49.6 at beta 2.04
       (Joseph & Carmi 1969, alpha = 0)
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_d78_common as C  # noqa: E402

print("D78 part 1: exact consequences (sympy) and solver validation")

# ---------------------------------------------------------------- E-b
print("\nE-b  linearised nu_t = l^2 |S| about simple shear (fixed l)")
l, Up, eps = sp.symbols("l Uprime epsilon", positive=True)
e = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"e{min(i, j)}{max(i, j)}", real=True))
S0 = sp.Matrix([[0, Up / 2, 0], [Up / 2, 0, 0], [0, 0, 0]])
St = S0 + eps * e
modS = sp.sqrt(2 * sum(St[i, j] ** 2 for i in range(3) for j in range(3)))
tau = 2 * l**2 * modS * St
dtau = sp.diff(tau, eps).subs(eps, 0).applyfunc(sp.simplify)
nut = l**2 * Up
pred = 2 * nut * e + 2 * nut * e[0, 1] * sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
res = (dtau - pred).applyfunc(sp.simplify)
print(f"  residual delta tau - [2 nu_t s + 2 nu_t s_xy (xy + yx)] = {sp.simplify(sum(abs(r) for r in res))}")

# ---------------------------------------------------------------- E-d
print("\nE-d  log-layer eddy-viscosity operator (L_ev0 and L_ev1), v-component of the x-momentum residual")
y, t, x, z, kap, B, lam, ut = sp.symbols("y t x z kappa B lambda u_tau", positive=True)
yt, tt = sp.symbols("ytilde ttilde", positive=True)
a, b = sp.symbols("alpha beta", real=True)
f = sp.Function("f")
U = ut / kap * sp.log(y) + ut * B                   # log law, any B
nuT = kap * ut * y                                  # = tau/U' (exact definition with tau = u_tau^2, nu neglected)
print(f"  tau/U' - kappa u_tau y = {sp.simplify(ut**2 / sp.diff(U, y) - nuT)}  (nu_m exact in a log layer)")
# a generic term-by-term check: x-momentum operator on q = f(y) exp(i(a x + b z)) with dimensional coefficients,
# rescaled y = lam*ytilde, (a,b) = (at,bt)/lam, t = lam ttilde/u_tau; compare with lam = 1, B = 0 plus a shift.
at, bt = sp.symbols("atilde btilde", real=True)
u = sp.Function("u")(y)
v = sp.Function("v")(y)
ops = {}
for name, extra in (("ev0", 0), ("ev1", 1)):
    k2 = a**2 + b**2
    Lx = (-sp.I * a * U * u - sp.diff(U, y) * v + nuT * (sp.diff(u, y, 2) - k2 * u)
          + sp.diff(nuT, y) * (sp.diff(u, y) + sp.I * a * v)
          + extra * sp.diff(nuT * (sp.diff(u, y) + sp.I * a * v), y))
    ops[name] = Lx
for name, Lx in ops.items():
    # substitute y = lam*yt, a = at/lam, b = bt/lam; u(y) = U0(yt), v(y) = V0(yt); time scale lam/u_tau
    U0 = sp.Function("U0")
    V0 = sp.Function("V0")
    expr = Lx.subs({a: at / lam, b: bt / lam})
    expr = expr.subs({sp.Derivative(u, (y, 2)): sp.Derivative(U0(yt), (yt, 2)) / lam**2,
                      sp.Derivative(u, y): sp.Derivative(U0(yt), yt) / lam,
                      sp.Derivative(v, y): sp.Derivative(V0(yt), yt) / lam,
                      sp.Derivative(v, (y, 2)): sp.Derivative(V0(yt), (yt, 2)) / lam**2})
    expr = expr.subs({u: U0(yt), v: V0(yt)}).subs(y, lam * yt)
    expr = sp.expand(expr * lam / ut)                # time in units lam/u_tau
    base = expr.subs({lam: 1, B: 0})
    shift = -sp.I * at * (sp.log(lam) / kap + B) * U0(yt)
    resid = sp.simplify(sp.expand_log(expr - base - shift, force=True))
    print(f"  {name}: L[lam, B] - L[1, 0] - (frequency shift i atilde (ln lam/kappa + B)) = {resid}")
print("  -> every growth rate of a log-layer mode is u_tau/lam times a function of (kappa, atilde, btilde);"
      " B and lam do not enter it")

# ---------------------------------------------------------------- E-f
print("\nE-f  Kelvin mode of uniform shear S (local WKB problem at any height of any parallel profile)")
S_, nu_, kx, ky0, kz = sp.symbols("S nu k_x k_y0 k_z", real=True)
tt_ = sp.symbols("t", nonnegative=True)
ky = ky0 - S_ * kx * tt_
K2 = kx**2 + ky**2 + kz**2
vh = sp.Function("vh")
# continuity + y-momentum with pressure eliminated give d/dt(K2 vh) = -nu K2 (K2 vh)
sol = sp.exp(-nu_ * sp.integrate(K2, (tt_, 0, tt_))) * (kx**2 + ky0**2 + kz**2) / K2
ode = sp.diff(K2 * sol, tt_) + nu_ * K2 * (K2 * sol)
print(f"  residual of d/dt(|k|^2 v) = -nu |k|^4 v for v = v0 |k0|^2/|k|^2 exp(-nu int|k|^2): {sp.simplify(ode)}")
rate_inv = sp.limit(sp.log((kx**2 + ky0**2 + kz**2) / K2) / tt_, tt_, sp.oo)
print(f"  inviscid exponential rate lim ln|v|/t = {rate_inv}")
print(f"  viscous exponent ~ -nu S^2 k_x^2 t^3/3: {sp.simplify(sp.integrate(K2, (tt_, 0, tt_)).coeff(tt_, 3))}"
      " (coefficient of t^3)")
print("  k_x = 0 (streaks): u = u0 - S v t with v decaying: algebraic, rate 0 inviscid, negative viscous")

# ---------------------------------------------------------------- E-g
print("\nE-g  energy method: L_ev1 dissipation minus L_ev0 dissipation = 4 nu_t |s_xy|^2 >= 0")
sxy = sp.Symbol("s_xy")
nut_s = sp.Symbol("nu_t", nonnegative=True)
print(f"  (2 nu_t s_xy)(s_xy) + (2 nu_t s_yx)(s_yx) = {sp.simplify(2 * nut_s * sxy * sxy * 2)}")

# ---------------------------------------------------------------- E-h
print("\nE-h  unbounded parallel layer with velocity jump dU, uniform nu: test fields of width L >> layer width d")
L_, d_, dU, nuu, yy = sp.symbols("L d DeltaU nu y", positive=True)
g = sp.exp(-(yy / L_) ** 2)
beta_ = 1 / L_
uu = -g                    # streamwise velocity
vv = g                     # wall-normal velocity (alpha = 0)
ww = sp.I * sp.diff(vv, yy) / beta_       # continuity: v' + i beta w = 0
# dissipation 2 nu s:s for alpha = 0, real-valued amplitudes (|.|^2), integrated over the line
s_xy = sp.diff(uu, yy) / 2
s_xz = sp.I * beta_ * uu / 2
s_yy = sp.diff(vv, yy)
s_zz = sp.I * beta_ * ww
s_yz = (sp.I * beta_ * vv + sp.diff(ww, yy)) / 2
dens = (abs(s_yy) ** 2 + abs(s_zz) ** 2 + 2 * (abs(s_xy) ** 2 + abs(s_xz) ** 2 + abs(s_yz) ** 2))
Diss = sp.simplify(2 * nuu * sp.integrate(sp.simplify(dens), (yy, -sp.oo, sp.oo)))
# production with U' = dU/d on |y| < d (top-hat shear, net jump dU)
Prod = sp.simplify(-sp.integrate(dU / d_ * uu * vv, (yy, -d_ / 2, d_ / 2)))
print(f"  dissipation D(L) = {Diss}")
print(f"  production P(L) = {Prod}")
print(f"  lim_(L->oo) P = {sp.limit(Prod, L_, sp.oo)};  P/D ~ {sp.simplify(sp.limit(Prod, L_, sp.oo) / Diss)}")
print(f"  P/D -> oo as L -> oo: {sp.limit(Prod / Diss, L_, sp.oo) == sp.oo}")
print("  -> P/D grows like L: no finite viscosity makes such a layer energy-stable")

# ---------------------------------------------------------------- E-s
print("\nE-s  uniform-nu_T similarity relations (spreading S of the half-velocity point)")
eta, RT, Sb = sp.symbols("eta R_T S_b", positive=True)
F = sp.tanh(eta)
print(f"  plane jet: F''' + 2 (F F')' with F = tanh: {sp.simplify(sp.diff(F, eta, 3) + 2 * sp.diff(F * sp.diff(F, eta), eta))}"
      f"  => S_b = 4/R_b; S = 4 arccosh(sqrt2)/R_b = {float(4 * sp.acosh(sp.sqrt(2))):.4f}/R_b")
fw = sp.exp(-sp.log(2) * eta**2)
print(f"  plane wake: (U_inf/U_s) dy_h/dx = 2 ln2 / R: residual {sp.simplify(sp.diff(fw, eta, 2) + 2 * sp.log(2) * (fw + eta * sp.diff(fw, eta)))}"
      f"  (2 ln2 = {float(2 * sp.log(2)):.4f})")
r, xx, s_, R_ = sp.symbols("r x s R", positive=True)
Uj = (1 / xx) * (1 + r**2 / (s_ * xx) ** 2) ** -2          # Schlichting shape, U_c = 1/x, r0 = s x, U_c r0 = s
rp = sp.symbols("rp", positive=True)
Vj = -sp.integrate((rp * sp.diff(Uj, xx)).subs(r, rp), (rp, 0, r)) / r
nuj = s_ / R_                                              # uniform nu_T = U_c r0 / R
resj = sp.simplify((Uj * sp.diff(Uj, xx) + Vj * sp.diff(Uj, r) - nuj / r * sp.diff(r * sp.diff(Uj, r), r)) * xx**3)
sol_s = sp.solve(sp.numer(sp.together(resj)), s_)
print(f"  round jet spreading constant s equals 8/R: {[q for q in sol_s if not q.has(r)] == [8 / R_]}")
print(f"  round jet: axisymmetric thin-layer residual vanishes for r0' = s with s = {[q for q in sol_s if not q.has(r)]}"
      f"  => S = sqrt(sqrt2 - 1) * 8/R = {float(8 * sp.sqrt(sp.sqrt(2) - 1)):.4f}/R")

# ---------------------------------------------------------------- E-j
print("\nE-j  cost of bringing u to zero at the wall (Dirichlet energy with weight nu_T):"
      " inf int_0^Y nu_T u'^2 dy over u(0) = 0, u(Y) = 1 equals 1 / int_0^Y dy/nu_T")
yv, Yv, kk, y0 = sp.symbols("y Y kappa y_0", positive=True)
cost_log = 1 / sp.integrate(1 / (kk * yv), (yv, y0, Yv))
print(f"  pure log layer nu_T = kappa y, ramp starting at y0: cost = {sp.simplify(cost_log)};"
      f" limit y0 -> 0: {sp.limit(cost_log, y0, 0)}")
cost_inner = 1 / sp.integrate(1 / (1 + kk * yv), (yv, 0, Yv))
print(f"  composite inner layer nu_T+ = 1 + kappa y+ (A = 0): cost = {sp.simplify(cost_inner)};"
      f" limit Y+ -> oo: {sp.limit(cost_inner, Yv, sp.oo)}")
print("  -> in a pure log layer no-slip on u (and w) costs nothing: the energy supremum equals the one with only"
      " v(0) = 0; in a channel the approach is like 1/ln(kappa Y+)")

# ---------------------------------------------------------------- E-k
print("\nE-k  additive constant B of the inner family nu_T+ = 1 + kappa y+ (1 - exp(-y+/A)) (exact quadrature)")
Ys = sp.symbols("Y", positive=True)
B0 = sp.limit(sp.integrate(1 / (1 + kk * yv), (yv, 0, Ys)) - sp.log(Ys) / kk, Ys, sp.oo)
print(f"  A -> 0 (no damping): B = {sp.simplify(B0)}")
print(f"  B(A -> 0) equals ln(kappa)/kappa: {sp.simplify(B0 - sp.log(kk) / kk) == 0}")
print("  dB/dA > 0: nu_T+ decreases pointwise as A grows, so U+' = 1/nu_T+ and B increase (monotone, exact)")
print("  NOTE: the form above is not the declared family W1. W1's inner limit at A -> 0 is nu_T+ = 1/2 + sqrt(1 + 4 kappa^2 y+^2)/2")
import mpmath as mp
for kv in (0.5643, 0.6243, 0.9):
    q = mp.quad(lambda yy: 1 / (0.5 + 0.5 * mp.sqrt(1 + 4 * kv**2 * yy**2)) - 1 / (1 / kv + kv * yy), [0, 1, 100, mp.inf])
    Bdirect = q + (mp.log(kv**2)) / kv   # int_0^Y dy/(1/kappa + kappa y) = ln(1 + kappa^2 Y)/kappa
    print(f"  W1, A -> 0, kappa {kv}: B = {float(Bdirect):+.4f}; (ln 4 kappa - 1)/kappa = {float((mp.log(4 * kv) - 1) / kv):+.4f};"
          f" equal: {abs(Bdirect - (mp.log(4 * kv) - 1) / kv) < 1e-8}")

# ---------------------------------------------------------------- V
print("\nV  solver validation")
Rt = np.sqrt(2 * 5772.22)
p = C.laminar_profile(Rt)
for N in (80, 120):
    g = C.growth(p, 1.02056, 0.0, Rt, N=N, op="mol")
    print(f"  plane Poiseuille Re_cl 5772.22, alpha 1.02056, N {N}: largest growth rate {g:+.2e} (0 expected)")
Rt = np.sqrt(2 * 49.6)
p = C.laminar_profile(Rt)
for N in (40, 60):
    mu = [C.energy_ratio(p, 0.0, bb, Rt, N=N, op="mol") for bb in (1.8, 2.04, 2.3)]
    print(f"  plane Poiseuille energy limit Re_cl 49.6, alpha 0, N {N}: P/D at beta 1.8, 2.04, 2.3 = "
          f"{mu[0]:.4f} {mu[1]:.4f} {mu[2]:.4f} (1 at 2.04 expected)")
