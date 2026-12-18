"""D83 exact consequences (symbolic algebra only; no operator is evaluated and no kappa is computed).
reports/turbmom_derivations.md, D83 section 3.

E83.1  componentwise energy neutrality of the advective term: u_i (u.grad) u_i = div(u u_i^2/2) - (u_i^2/2) div u.
E83.2  the full lossless family: for any constant symmetric S, u^T S (u.grad) u = div(u q_S) - q_S div u,
       q_S = u^T S u / 2; a y-dependent weight leaves the non-lossless term -lam'(y) v u_i^2/2.
E83.5  pressure: a diagonal multiplier Lam maps divergence-free fields at wavevector (kx, kz) into divergence-free
       fields only if Lam is scalar (kx kz != 0), lam2 = lam3 (kx = 0), lam1 = lam2 (kz = 0); a symmetric S, only if
       S = s I + t n n^T with n the horizontal unit vector normal to k, and S = s I once two directions are present.
E83.7  at kx = 0 the weighted ratio with Lam = (lam1, 1, 1) is exactly lam1^(1/2) times the lam1 = 1 ratio
       (scale optimisation of the decoupled u component; checked here on the reduced two-number form).
"""
import sympy as sp

x, y, z = sp.symbols("x y z", real=True)
kx, kz = sp.symbols("k_x k_z", real=True, nonzero=True)
U = [sp.Function(n)(x, y, z) for n in ("u", "v", "w")]
X = (x, y, z)


def div(F):
    return sum(sp.diff(F[j], X[j]) for j in range(3))


def adv(F, G):  # (F . grad) G
    return sum(F[j] * sp.diff(G, X[j]) for j in range(3))


print("D83 exact consequences (symbolic)\n")
print("E83.1 componentwise neutrality of the advective term")
for i, nm in enumerate("xyz"):
    lhs = U[i] * adv(U, U[i])
    rhs = div([U[j] * U[i] ** 2 / 2 for j in range(3)]) - U[i] ** 2 / 2 * div(U)
    print(f"  component {nm}: u_i (u.grad)u_i - [div(u u_i^2/2) - (u_i^2/2) div u] = {sp.simplify(sp.expand(lhs - rhs))}")

print("\nE83.2 the lossless family is every constant symmetric matrix S (six numbers, not three)")
s = sp.symbols("s11 s12 s13 s22 s23 s33", real=True)
S = sp.Matrix([[s[0], s[1], s[2]], [s[1], s[3], s[4]], [s[2], s[4], s[5]]])
uv = sp.Matrix(U)
advu = sp.Matrix([adv(U, U[i]) for i in range(3)])
qS = (uv.T * S * uv)[0] / 2
lhs = (uv.T * S * advu)[0]
rhs = div([U[j] * qS for j in range(3)]) - qS * div(U)
print(f"  u^T S (u.grad)u - [div(u q_S) - q_S div u] = {sp.simplify(sp.expand(lhs - rhs))}")
lam = sp.Function("lam")(y)
lhs = lam * U[0] * adv(U, U[0])
rhs = div([lam * U[j] * U[0] ** 2 / 2 for j in range(3)]) - lam * U[0] ** 2 / 2 * div(U)
left = sp.simplify(sp.expand(lhs - rhs))
print(f"  y-dependent weight lam(y), component x: remainder = {left}")
print(f"  remainder + lam'(y) v u^2/2 = {sp.simplify(left + sp.diff(lam, y) * U[1] * U[0] ** 2 / 2)}"
      "  (not lossless unless lam' = 0)")

print("\nE83.5 pressure: which multipliers map divergence-free fields into divergence-free fields")
phi = sp.Function("phi")(y)
psi = sp.Function("psi")(y)
I = sp.I
kh2 = kx**2 + kz**2


def divk(F, a, b):  # divergence of a Fourier mode exp(i(a x + b z)) with y-profiles F
    return I * a * F[0] + sp.diff(F[1], y) + I * b * F[2]


def fields(a, b):  # toroidal A(phi) and poloidal B(psi): together they span the divergence-free modes at (a, b) != 0
    A = [b * phi, sp.Integer(0), -a * phi]
    B = [I * a * sp.diff(psi, y), (a**2 + b**2) * psi, I * b * sp.diff(psi, y)]
    return A, B


A, B = fields(kx, kz)
print(f"  check: div A = {sp.simplify(divk(A, kx, kz))}, div B = {sp.simplify(divk(B, kx, kz))}")
l1, l2, l3 = sp.symbols("lambda1 lambda2 lambda3", real=True)
Lm = sp.diag(l1, l2, l3)


def conditions(M, a, b):
    """Coefficients of phi, phi', psi, psi', psi'' in div(M A) and div(M B); all must vanish."""
    A, B = fields(a, b)
    out = []
    for F in (A, B):
        d = sp.expand(divk(list(M * sp.Matrix(F)), a, b))
        for f in (phi, sp.diff(phi, y), psi, sp.diff(psi, y), sp.diff(psi, y, 2)):
            c = d.coeff(f)
            d = sp.expand(d - c * f)
            out.append(sp.simplify(c))
        assert sp.simplify(d) == 0
    return [c for c in out if c != 0]


for lab, a, b in (("oblique kx kz != 0", kx, kz), ("kx = 0", 0, kz), ("kz = 0", kx, 0)):
    cs = conditions(Lm, a, b)
    sol = sp.solve(cs, [l1, l2, l3], dict=True)
    print(f"  diagonal Lam, {lab}: conditions {cs} -> {sol}")

ok = conditions(sp.eye(3), kx, kz)
print(f"  Lam = I (energy), oblique: conditions left = {len(ok)}")

cs = conditions(S, kx, kz)
sol = sp.solve(cs, list(s), dict=True)
print(f"  symmetric S, one oblique direction (kx, kz): solution {sol}")
Ssol = S.subs(sol[0])
n = sp.Matrix([kz, 0, -kx])
tt = sp.symbols("t", real=True)
ss = Ssol[1, 1]
resid = sp.simplify(Ssol - ss * sp.eye(3) - (Ssol[0, 0] - ss) / kz**2 * n * n.T)
print(f"  S - s I - t n n^T (n = (kz, 0, -kx), t = (S11 - s)/kz^2) = {list(resid)}")
k2x, k2z = sp.symbols("q_x q_z", real=True, nonzero=True)
cs2 = conditions(S, kx, kz) + conditions(S, k2x, k2z)
sol2 = sp.solve(cs2, list(s), dict=True)
print(f"  symmetric S, two directions (kx, kz) and (qx, qz): solution {sol2}")
d2 = sp.simplify(S.subs(sol2[0]) - S.subs(sol2[0])[1, 1] * sp.eye(3))
print(f"  remainder S - s I, generic directions (kx qz != kz qx): {[sp.simplify(sp.factor(e)) for e in d2]}")

print("\nE83.7 kx = 0: decoupled scale optimisation of the u amplitude")
l1p, p, Dv, s_ = sp.symbols("lambda1 p D_vw s", positive=True)
R = l1p * s_ * p / (l1p * s_**2 + Dv)       # weighted P/D with u = s u_hat (D_u(u_hat) = 1), p = max P(u_hat, v)
smax = sp.solve(sp.diff(R, s_), s_)
Rmax = sp.simplify(R.subs(s_, smax[0]))
print(f"  argmax s = {smax}, max ratio = {Rmax}")
print(f"  max ratio / [lam1^(1/2) * (ratio at lam1 = 1)] - 1 = {sp.simplify(Rmax / (sp.sqrt(l1p) * Rmax.subs(l1p, 1)) - 1)}")
