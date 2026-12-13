"""D54 exact part: algebra of the local (S, Omega, k, eps, nu) stress-anisotropy class in plane parallel shear.

Paper check only (sympy); reads no data and runs no solver. Every printed residual is an exact symbolic result.
  E1  dimensional analysis: the arguments (|S|, |Omega|, k, eps, nu) give exactly three groups.
  E2  in fully developed plane parallel shear U = U(y) e_x: |S| = |Omega| = |dU/dy|, so Omega k/eps = S k/eps.
  E3  hemitropy (rotation by pi about z) forces b13 = b23 = 0 for a 2-D mean flow.
  E4  2-D integrity basis: w^2 - tr(w^2)/3 I is proportional to s^2 - tr(s^2)/3 I; {s, sw - ws, s^2 - tr/3 I} spans
      every symmetric traceless tensor with b13 = b23 = 0 whenever s != 0 and w != 0 (determinant printed).
  E5  parallel shear: the basis tensors in components; N/k = 2(b11 - b22) = -2 sigma^2 G2; -uv/k = -2 b12.
  E6  identity: P/eps = -2 b12 sigma, hence -uv/k = (P/eps)/sigma exactly (matched sigma and P/eps fix -uv/k).
  E7  reflection y -> -y (rotation by pi about x): normal components even in dU/dy, b12 odd.
  E8  worked member: weak-equilibrium ARSM with the LRR-IP pressure-strain; its N/k is a function of sigma alone.
Run: python3 validation/turbmom_d54_class_algebra.py > validation/turbmom_d54_class_algebra.log
"""
import sys
import sympy as sp

print(f"python {sys.version.split()[0]}, sympy {sp.__version__}")
I3 = sp.eye(3)


def tr(m):
    return sp.simplify(m.trace())


def dev(m):
    return m - tr(m) / 3 * I3


def zero(m):
    return all(sp.simplify(x) == 0 for x in m)


# ---------------------------------------------------------------- E1 dimensional analysis
# dimensions [L, T] of |S|, |Omega|, k, eps, nu
D = sp.Matrix([[0, 0, 2, 2, 2], [-1, -1, -2, -3, -1]])
ns = D.nullspace()
print(f"E1 rank of dimension matrix {D.rank()}, number of groups {len(ns)} (expected 3)")
for v in ns:
    print("E1 group exponents (S, Omega, k, eps, nu):", list(v.T))
# the three named groups are in the null space
for name, e in (("S k/eps", [1, 0, 1, -1, 0]), ("Omega k/eps", [0, 1, 1, -1, 0]), ("k^2/(nu eps)", [0, 0, 2, -1, -1])):
    print(f"E1 residual D*e for {name}: {list((D * sp.Matrix(e)).T)}")

# ---------------------------------------------------------------- E2 parallel shear magnitudes
g = sp.symbols("g", real=True)          # dU/dy
k, eps, nu = sp.symbols("k epsilon nu", positive=True)
G = sp.zeros(3); G[0, 1] = g            # velocity gradient dU_i/dx_j
S = (G + G.T) / 2; W = (G - G.T) / 2
Smag = sp.sqrt(2 * sum(S[i, j] ** 2 for i in range(3) for j in range(3)))
Wmag = sp.sqrt(2 * sum(W[i, j] ** 2 for i in range(3) for j in range(3)))
print(f"E2 |S| - |dU/dy| = {sp.simplify(Smag - sp.Abs(g))}; |Omega| - |dU/dy| = {sp.simplify(Wmag - sp.Abs(g))}")
print(f"E2 Omega k/eps - S k/eps = {sp.simplify((Wmag - Smag) * k / eps)}")

# ---------------------------------------------------------------- E3 hemitropy: b13 = b23 = 0 in a 2-D mean flow
a, b, c = sp.symbols("a b c", real=True)   # general 2-D traceless strain [[a,b],[b,-a]] and rotation c
s2 = sp.Matrix([[a, b, 0], [b, -a, 0], [0, 0, 0]]); w2 = sp.Matrix([[0, c, 0], [-c, 0, 0], [0, 0, 0]])
Rz = sp.diag(-1, -1, 1)
print(f"E3 Rz s Rz^T - s zero: {zero(Rz * s2 * Rz.T - s2)}; Rz w Rz^T - w zero: {zero(Rz * w2 * Rz.T - w2)}")
B = sp.Matrix(3, 3, lambda i, j: sp.Symbol(f"b{min(i, j) + 1}{max(i, j) + 1}"))
diff = Rz * B * Rz.T - B
print(f"E3 F(s,w) = Rz F(s,w) Rz^T requires: {[sp.Eq(diff[0, 2], 0), sp.Eq(diff[1, 2], 0)]} -> b13 = b23 = 0; "
      f"other components unconstrained: {zero(sp.Matrix([diff[0, 0], diff[0, 1], diff[1, 1], diff[2, 2]]))}")

# ---------------------------------------------------------------- E4 integrity basis in 2-D
T1 = s2; T2 = s2 * w2 - w2 * s2; T3 = dev(s2 * s2); T4 = dev(w2 * w2)
ratio = sp.simplify(T4 + (c ** 2 / (a ** 2 + b ** 2)) * T3)
print(f"E4 w^2-dev + c^2/(a^2+b^2) * s^2-dev zero: {zero(ratio)}")
print(f"E4 s w + w s zero in 2-D: {zero(s2 * w2 + w2 * s2)}")
vec = lambda m: [m[0, 0], m[1, 1], m[0, 1]]   # b33 = -(b11 + b22); b13 = b23 = 0
M = sp.Matrix([vec(T1), vec(T2), vec(T3)]).T
print(f"E4 det[T1 T2 T3] (components b11, b22, b12) = {sp.factor(M.det())}  (nonzero iff s != 0 and c != 0)")

# ---------------------------------------------------------------- E5 parallel shear components
sig = sp.symbols("sigma", positive=True)                 # sigma = |dU/dy| k / eps, dU/dy > 0
sP = S.subs(g, 1) * sig; wP = W.subs(g, 1) * sig
P1, P2, P3 = sP, sP * wP - wP * sP, dev(sP * sP)
print(f"E5 T1 = {P1.tolist()}")
print(f"E5 T2 = {P2.tolist()}")
print(f"E5 T3 = {P3.tolist()}")
G1, G2, G3 = sp.symbols("G1 G2 G3")
bP = G1 * P1 + G2 * P2 + G3 * P3
print(f"E5 trace b = {sp.simplify(bP.trace())}; b13 = {bP[0, 2]}; b23 = {bP[1, 2]}")
print(f"E5 N/k = 2(b11-b22) = {sp.simplify(2 * (bP[0, 0] - bP[1, 1]))}; -uv/k = -2 b12 = {sp.simplify(-2 * bP[0, 1])}; "
      f"(ww-vv)/k = 2(b33-b22) = {sp.simplify(2 * (bP[2, 2] - bP[1, 1]))}")

# ---------------------------------------------------------------- E6 production identity
# uu_ij = 2k (b_ij + delta_ij/3); P = -uv dU/dy; P/eps = -2 b12 sigma; so -uv/k = (P/eps)/sigma
b12 = sp.symbols("b12", real=True)
uv = 2 * k * b12; P = -uv * g; sigma_g = g * k / eps
print(f"E6 P/eps + 2 b12 sigma = {sp.simplify(P / eps + 2 * b12 * sigma_g)}")
print(f"E6 (-uv/k) - (P/eps)/sigma = {sp.simplify(-uv / k - (P / eps) / sigma_g)}")

# ---------------------------------------------------------------- E7 reflection y -> -y
Rx = sp.diag(1, -1, -1)
Sm = S.subs(g, -g); Wm = W.subs(g, -g)
print(f"E7 Rx S(g) Rx^T - S(-g) zero: {zero(Rx * S * Rx.T - Sm)}; Rx W(g) Rx^T - W(-g) zero: {zero(Rx * W * Rx.T - Wm)}")
d7 = Rx * B * Rx.T
print(f"E7 b(-g) = Rx b(g) Rx^T: b11 {d7[0, 0] - B[0, 0]}, b22 {d7[1, 1] - B[1, 1]}, b33 {d7[2, 2] - B[2, 2]} (even); "
      f"b12 -> {d7[0, 1]} (odd)")

# ---------------------------------------------------------------- E8 worked member (weak-equilibrium ARSM, LRR-IP)
# (P/eps - 1 + C1) a_ij = (1 - C2)(P_ij/eps - (2/3)(P/eps) delta_ij), a = 2b; parallel shear with dU/dy > 0:
# P11/eps = -2 a12 sigma, P12/eps = -(a22 + 2/3) sigma, P22 = P33 = 0, P/eps = -a12 sigma.
C1, C2, pe = sp.symbols("C1 C2 pi", positive=True)
gam = (1 - C2) / (pe - 1 + C1)
a22 = -sp.Rational(2, 3) * pe * gam; a11 = sp.Rational(4, 3) * pe * gam; a12 = -gam * (a22 + sp.Rational(2, 3)) * sig
cons = sp.simplify(pe - (-a12 * sig))                    # self-consistency P/eps = -a12 sigma
sig2_expr = sp.simplify(pe / (gam * (a22 + sp.Rational(2, 3))))
print(f"E8 consistency residual with sigma^2 = pi/(gamma (a22+2/3)): {sp.simplify(cons.subs(sig, sp.sqrt(sig2_expr)))}")
Nk = sp.simplify(a11 - a22)
print(f"E8 N/k = a11 - a22 = {Nk}; -uv/k = -a12 = {sp.simplify(-a12)}")
vals = {C1: sp.Rational(18, 10), C2: sp.Rational(6, 10)}
for pv in (sp.Rational(1, 2), 1, sp.Rational(3, 2)):
    sg = sp.sqrt(sig2_expr.subs(vals).subs(pe, pv)); nk = Nk.subs(vals).subs(pe, pv)
    tk = sp.simplify((-a12).subs(vals).subs(pe, pv).subs(sig, sg))
    print(f"E8 C1 1.8, C2 0.6, P/eps {float(pv):.2f}: sigma {float(sg):.4f}, N/k {float(nk):.4f}, -uv/k {float(tk):.4f}, "
          f"(-uv/k)*sigma - P/eps = {sp.simplify(tk * sg - pv)}")
# monotone one-to-one map pi <-> sigma: d(sigma^2)/d(pi) sign at the constants above
dsig = sp.simplify(sp.diff(sig2_expr.subs(vals), pe))
print(f"E8 d(sigma^2)/d(P/eps) = {sp.factor(dsig)} (> 0 for P/eps > 0: one sigma per P/eps, so N/k = f(sigma))")
print("E-ALL exact consequences E1-E8 printed above; no data read.")
