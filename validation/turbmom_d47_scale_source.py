"""D47 (provisional number) check script: the scale-source statement for a parallel constant-stress layer.

  L1  Dimensional lemma: from tau [L^2 T^-2], intensities q_i [L T^-1] and the mean strain S [T^-1], no dimensionless
      group contains S (null space of the dimension matrix). With nu [L^2 T^-1], S enters only as nu S / q^2.
  L2  Degeneracy: for a closure in the class K0 of D47 (eddy viscosity, dissipation and divergence-form transport
      diffusivity functions of tau, one intensity q and S only, so homogeneous in S as dimensions force), with the
      molecular stress dropped from the mean momentum equation (hypothesis A0), the constant-intensity state satisfies mean momentum and
      every intensity equation for an ARBITRARY S(y) in the nu-free limit (sympy, with an arbitrary function S(y)).
  L3  The log layer is one member of that family: kappa is not determined (any kappa gives a solution).
  L4  Source 2 example (a length from the mean-vorticity gradient, L = (q/|U''|)^(1/2), backlog I7): in a log layer
      U'' = -kappa S^2 / u_tau, so L ~ y and kappa is fixed for a given q (sympy; the energy equation is not checked);
      the same length diverges at zeros of U''.
  V   momentum step of the power-law viscous construction (judge report 1).
  F1  K0 member with the molecular stress kept (judge report 2): first integral, kappa on C = 0, a two-tolerance
      ODE integration, and the wall condition (judge report 3).
No flow solver is run. (The remark in L4 that free shear layers have U'' = 0 inside the stress-carrying region is
a statement about the profiles, not checked by this script.)
"""
import sympy as sp

print("D47 check script (scale source), revision 3")
# ---------------- L1
M = sp.Matrix([[2, 1, 0], [-2, -1, -1]])   # rows: L, T exponents; columns: tau, q, S
ns = M.nullspace()
print("L1 dimension matrix (L,T) x (tau, q, S):", M.tolist())
print("   null space (exponents of dimensionless groups):", [list(v) for v in ns])
print("   S exponent in every group:", [v[2] for v in ns], "-> S appears in no dimensionless group")
M2 = sp.Matrix([[2, 1, 0, 2], [-2, -1, -1, -1]])  # + nu
ns2 = M2.nullspace()
print("   with nu (tau, q, S, nu):", [list(v) for v in ns2], "-> S enters only together with nu")

# ---------------- L2
y = sp.symbols("y", positive=True)
ut, q = sp.symbols("u_tau q", positive=True)
S = sp.Function("S")(y)
Pi = sp.symbols("Pi", positive=True)            # q/u_tau, the only dimensionless intensity group (one intensity)
m, g, h = sp.Function("m"), sp.Function("g"), sp.Function("h")
# forms allowed by L1 for K0 (one intensity; the multi-intensity case is not covered here):
nut = q**2 / S * m(q / ut)                       # eddy viscosity [L^2/T]
eps = q**2 * S * g(q / ut)                       # dissipation of q^2/2 [L^2/T^3]
Dk = q**2 / S * h(q / ut)                        # transport diffusivity
mom = nut * S - ut**2                            # constant total stress, nu-free
qq = sp.Function("qq")(y)                        # allow q(y) in the energy equation, then test constant q
energy = (qq**2 / S * m(qq / ut)) * S**2 - qq**2 * S * g(qq / ut) + sp.diff(qq**2 / S * h(qq / ut) * sp.diff(qq**2 / 2, y), y)
print("L2 momentum with the general nu_t:", sp.simplify(mom), " (S cancels: fixes q/u_tau only)")
e_const = sp.simplify(energy.subs(qq, q).doit())
print("   energy equation at constant q:", e_const, " = S(y) * [q^2 m - q^2 g]: zero for every S(y) once m(Pi) = g(Pi)")
print("   momentum fixes Pi* = q/u_tau by Pi*^2 m(Pi*) = 1 (unique if Pi^2 m(Pi) is monotone, so q is constant and the")
print("   diffusion term vanishes); energy then needs m(Pi*) = g(Pi*), a condition on the closure, not on S. Either it")
print("   fails (no constant-stress equilibrium at all) or it holds (S(y) entirely free). Neither fixes kappa.")

# ---------------- L3
kap = sp.symbols("kappa", positive=True)
Slog = ut / (kap * y)
print("L3 log layer S = u_tau/(kappa y) for any kappa: momentum", sp.simplify(mom.subs(S, Slog)), "(same as before: no kappa)")

# ---------------- V (viscous counterexample class, judge report 1, item 1): momentum step only
p_ = sp.symbols("p", real=True, nonzero=True); nu = sp.symbols("nu", positive=True)
Sv = sp.symbols("S", positive=True); qv = sp.symbols("q", positive=True)
Gv = nu * Sv / qv**2
mom_v = sp.Eq((qv**2 / Sv) * Gv**p_ * Sv, ut**2)
q2 = sp.solve(mom_v, qv**2)
print("V  nu_t = (q^2/S) G^p, G = nu S/q^2: momentum gives q^2 =", [sp.simplify(v) for v in q2])
print("   with S = u_tau/(kappa y): q^2 depends on y (and on nu) for p != 0: the intensity drifts across the log layer,")
print("   the physical cost of this escape. The energy step of the judge's construction is not re-checked here.")

# ---------------- F1 (judge report 2, item 1): keep the molecular stress nu S in momentum (wall units)
# K0 member m = 1, g = Pi^2, h = 1: momentum S + q^2 = 1; production nu_t S^2 = q^2 S; dissipation q^4 S;
# energy: S^2 (1 - S) = (1/2) ((1 - S) S'/S)'. Exact first integral, w = (1 - S) S'/S:
#   w^2 = 2 S^2 - (8/3) S^3 + S^4 + 2 C.
Ss = sp.symbols("S", positive=True)
wexpr = -sp.sqrt(2 * Ss**2 - sp.Rational(8, 3) * Ss**3 + Ss**4)
lhs_chk = sp.simplify(sp.diff(wexpr**2 / 2, Ss) - 2 * Ss * (1 - Ss)**2)
print("F1 first integral check d(w^2/2)/dS - 2S(1-S)^2 (must be 0):", lhs_chk)
print("   C = 0 branch as S -> 0: |S'|/S^2 = |w|/(S(1-S)) ->", sp.limit(-wexpr / (Ss * (1 - Ss)), Ss, 0), "= kappa (log layer, kappa = sqrt 2)")
import numpy as np
from scipy.integrate import solve_ivp
def _rhs(yy, z):
    return [z[1] * z[0] / (1 - z[0]), 2 * z[0]**2 * (1 - z[0])]
for Cc in (0.0, 1e-8):
    S0 = 0.05; w0 = -np.sqrt(2*S0**2 - 8/3*S0**3 + S0**4 + 2*Cc)
    for rt, at in ((1e-12, 1e-18), (1e-10, 1e-16)):
        sol = solve_ivp(_rhs, [1.0, 1e4], [S0, w0], method="LSODA", rtol=rt, atol=at, dense_output=True)
        vals = [abs(sol.sol(Y)[1]) / (sol.sol(Y)[0] * (1 - sol.sol(Y)[0])) for Y in (1e2, 1e3, 1e4)]
        print("   numerical, C = %.0e, rtol %.0e: kappa_eff at integration distance 1e2, 1e3, 1e4 from S = 0.05: %s"
              % (Cc, rt, " ".join("%.4f" % v for v in vals)))
print("   C = 0 is a separatrix: any C != 0 leaves the log layer (C > 0: S decays exponentially; C < 0: turning point).")
print("   So with the molecular stress kept, kappa is selected (sqrt 2 here) if a log layer exists, and its existence")
print("   depends on the solution from the wall landing on C = 0.")
w2wall = sp.simplify((2 * Ss**2 - sp.Rational(8, 3) * Ss**3 + Ss**4).subs(Ss, 1))
print("F1-wall: S = 1 at the wall (q = 0); w^2(S=1) = %s + 2C; zero-flux wall (w = 0) -> C = %s" % (w2wall, -w2wall / 2))
fS = 2 * Ss**2 - sp.Rational(8, 3) * Ss**3 + Ss**4
print("   f'(S) =", sp.factor(sp.diff(fS, Ss)), ">= 0, so f(S) - 1/3 < 0 for S < 1: only S = 1 (laminar) solves it")
print("   on C = 0 the wall flux is |w| =", sp.sqrt(w2wall), "(non-zero): this example gives no log layer from a zero-flux wall")

# ---------------- L4
C, c = sp.symbols("C c", positive=True)
U2 = sp.diff(Slog, y)                            # U'' in a log layer
L = sp.sqrt(q / (c * sp.Abs(U2)))
nut4 = C * q * L
k_sol = sp.solve(sp.Eq(nut4 * Slog, ut**2), kap)
print("L4 Rhines-type length in a log layer: L =", sp.simplify(L), "; momentum then fixes kappa =", [sp.simplify(v) for v in k_sol])
print("   (for a given q: the energy equation of such a rule is not checked here)")
print("   at an inflection point U'' = 0, L -> infinity (mixing-layer centre, jet and wake inflections): the source is")
print("   tied to the curvature of the mean profile, which is a property of the log shape in a wall layer and of the")
print("   profile shape (not the eddies) in free shear.")
