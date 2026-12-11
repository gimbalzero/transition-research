"""D47 (provisional number) check script: the scale-source statement for a parallel constant-stress layer.

  L1  Dimensional lemma: from tau [L^2 T^-2], intensities q_i [L T^-1] and the mean strain S [T^-1], no dimensionless
      group contains S (null space of the dimension matrix). With nu [L^2 T^-1], S enters only as nu S / q^2.
  L2  Degeneracy: for the most general closure built from those quantities (eddy viscosity, dissipation, transport
      diffusivity homogeneous in S as dimensions force), the constant-intensity state satisfies mean momentum and
      every intensity equation for an ARBITRARY S(y) in the nu-free limit (sympy, with an arbitrary function S(y)).
  L3  The log layer is one member of that family: kappa is not determined (any kappa gives a solution).
  L4  Source 2 example (a length from the mean-vorticity gradient, L = (q/|U''|)^(1/2), backlog I7): in a log layer
      U'' = -kappa S^2 / u_tau, so L ~ y and kappa is fixed (sympy), showing the source supplies the missing scale;
      but the same length diverges at zeros of U'' (inflection points), which every free shear layer has inside its
      stress-carrying region.
No solver is run.
"""
import sympy as sp

print("D47 check script (scale source), revision 1 (narrowed after judge DERIVATION report 1)")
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
# most general nu-free forms allowed by L1 (one intensity; several intensities add only more ratios Pi_j):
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
p_, nu = sp.symbols("p nu", positive=True)
Sv = sp.symbols("S", positive=True); qv = sp.symbols("q", positive=True)
Gv = nu * Sv / qv**2
mom_v = sp.Eq((qv**2 / Sv) * Gv**p_ * Sv, ut**2)
q2 = sp.solve(mom_v, qv**2)
print("V  nu_t = (q^2/S) G^p, G = nu S/q^2: momentum gives q^2 =", [sp.simplify(v) for v in q2])
print("   with S = u_tau/(kappa y): q^2 depends on y (and on nu) for p != 0: the intensity drifts across the log layer,")
print("   the physical cost of this escape. The energy step of the judge's construction is not re-checked here.")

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
