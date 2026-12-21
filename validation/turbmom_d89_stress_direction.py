"""D89 check script (reports/turbmom_derivations.md, D89). Paper checks only: no solver is run.

Exact consequences for any closure whose Reynolds-stress deviator is a tensor function of the local mean velocity
gradient only, R_dev = nu_t [ 2 S + sum_k c_k T_k / |S| ], with T_k the quadratic basis
  T2 = S W - W S,  T3 = S S - (1/3) tr(S S) I,  T4 = W W - (1/3) tr(W W) I
(S = sym grad U, W = skew grad U, |S| = sqrt(2 S:S); coefficients c_k may depend on any scalar):

  E89.1  scalar nu_t (all c_k = 0) in a straight duct, U = U(y, z) e_x, V = W = 0: the cross-plane stresses that
         force the streamwise vorticity, R_yy - R_zz and R_yz, vanish identically, so V = W = 0 stays a solution.
         Any Boussinesq rule (today's Principle, S-A, k-omega) gives no secondary flow of the second kind.
  E89.2  parallel shear U(y) e_x: every quadratic term is diagonal (no xy component), so the shear stress, and with
         it every fully developed wall row (channel, pipe in its local frame, Couette) and every thin-layer row whose
         equations carry only the shear stress, is unchanged bit for bit by any choice of c_k.
  E89.3  thin 3-D layer, grad U = (a e_x + b e_z) (x) e_y: the shear-stress vector (R_xy, R_zy) of every term is
         parallel to (a, b). No local tensor function of grad U can make the stress direction lag the strain
         direction in a skewed boundary layer; that needs memory (history), not anisotropy.
  E89.4  duct with the quadratic terms: R_yy - R_zz and R_yz are nonzero for generic U(y, z) and are carried by
         T2 and T3 only (T4 contributes too, with its own sign); printed in closed form.
  E89.5  in parallel shear the three quadratic terms give the normal-stress pattern quoted in D89 section 3.
    python validation/turbmom_d89_stress_direction.py -> .log
"""
from pathlib import Path

import sympy as sp

out = []


def P(*a):
    s = " ".join(str(x) for x in a)
    out.append(s)
    print(s)


def parts(A):
    S = (A + A.T) / 2
    W = (A - A.T) / 2
    I3 = sp.eye(3)
    T2 = S * W - W * S
    T3 = S * S - sp.Rational(1, 3) * (S * S).trace() * I3
    T4 = W * W - sp.Rational(1, 3) * (W * W).trace() * I3
    return S, W, T2, T3, T4


P("D89 check script: exact consequences for local tensor-function closures (no solver run)")
P()

# A_ij = dU_i/dx_j, coordinates (x, y, z)
Uy, Uz = sp.symbols("U_y U_z", real=True)
A_duct = sp.Matrix([[0, Uy, Uz], [0, 0, 0], [0, 0, 0]])
S, W, T2, T3, T4 = parts(A_duct)

# E89.1
nu = sp.symbols("nu_t", positive=True)
R1 = 2 * nu * S
e1 = [sp.simplify(R1[1, 1] - R1[2, 2]), sp.simplify(R1[1, 2])]
P("E89.1 Boussinesq duct (V = W = 0): R_yy - R_zz =", e1[0], "; R_yz =", e1[1])
assert e1 == [0, 0]
P("  PASS: no cross-plane forcing; secondary flow of the second kind is identically absent")
P()

# E89.2
s = sp.symbols("U_prime", real=True)
A_par = sp.Matrix([[0, s, 0], [0, 0, 0], [0, 0, 0]])
Sp, Wp, T2p, T3p, T4p = parts(A_par)
for name, T in (("T2", T2p), ("T3", T3p), ("T4", T4p)):
    off = [sp.simplify(T[i, j]) for i in range(3) for j in range(3) if i != j]
    P(f"E89.2 parallel shear, {name} off-diagonal components:", off, " diagonal:", [sp.simplify(T[i, i]) for i in range(3)])
    assert all(o == 0 for o in off)
P("  PASS: every quadratic term is diagonal in parallel shear; R_xy = 2 nu_t S_xy is untouched for any c_k")
P()

# E89.3
a, b = sp.symbols("a b", real=True)
A_skew = sp.Matrix([[0, a, 0], [0, 0, 0], [0, b, 0]])
Ss, Ws, T2s, T3s, T4s = parts(A_skew)
for name, T in (("2S", 2 * Ss), ("T2", T2s), ("T3", T3s), ("T4", T4s)):
    cross = sp.simplify(T[0, 1] * b - T[2, 1] * a)
    P(f"E89.3 thin 3-D layer, {name}: (R_xy, R_zy) = ({sp.simplify(T[0, 1])}, {sp.simplify(T[2, 1])}); "
      f"R_xy*b - R_zy*a = {cross}")
    assert cross == 0
# cubic terms too (Pope basis members that are cubic): S^2 W - W S^2 and S W^2 + W^2 S - (2/3) tr(S W^2) I
C1 = Ss * Ss * Ws - Ws * Ss * Ss
C2 = Ss * Ws * Ws + Ws * Ws * Ss - sp.Rational(2, 3) * (Ss * Ws * Ws).trace() * sp.eye(3)
for name, T in (("S2W-WS2", C1), ("SW2+W2S", C2)):
    cross = sp.simplify(T[0, 1] * b - T[2, 1] * a)
    P(f"E89.3 thin 3-D layer, {name}: R_xy*b - R_zy*a = {cross}")
    assert cross == 0
P("  PASS: the shear-stress vector is parallel to the gradient (a, b) for every term checked; a skewed layer's")
P("  measured lag between stress and strain direction cannot come from a local tensor function of grad U")
P()

# E89.4
P("E89.4 duct, quadratic terms at V = W = 0 (cross-plane components that force streamwise vorticity):")
for name, T in (("T2", T2), ("T3", T3), ("T4", T4)):
    P(f"  {name}: R_yy - R_zz = {sp.factor(sp.simplify(T[1, 1] - T[2, 2]))};  R_yz = {sp.factor(sp.simplify(T[1, 2]))}")
d2 = sp.simplify(T2[1, 1] - T2[2, 2])
assert d2 != 0
P("  streamwise vorticity source (R = -<u_i u_j>): d_yz (R_zz - R_yy) + (d_yy - d_zz) R_yz")
P("  PASS: nonzero for generic U(y, z); the size and sign are set by the coefficients c_k")
P()

# E89.5
P("E89.5 parallel shear normal stresses per unit nu_t U'^2/|S| = nu_t |U'| (|S| = |U'|):")
for name, T in (("T2", T2p), ("T3", T3p), ("T4", T4p)):
    P(f"  {name}: (xx, yy, zz) = {[sp.simplify(T[i, i] / s**2) for i in range(3)]} x U'^2")
P()

# E89.6 planar invisibility of Q = S^2 - (1/2) tr(S^2) I, and its duct equivalence to T3
u11, u12, u21 = sp.symbols("u11 u12 u21", real=True)
A_pl = sp.Matrix([[u11, u12, 0], [u21, -u11, 0], [0, 0, 0]])  # general planar, divergence-free gradient
Spl = (A_pl + A_pl.T) / 2
Q = Spl * Spl - sp.Rational(1, 2) * (Spl * Spl).trace() * sp.eye(3)
inplane = [sp.simplify(Q[i, j]) for i in range(2) for j in range(2)] + [sp.simplify(Q[i, 2]) for i in range(2)]
P("E89.6 planar flow, Q in-plane and mixed components:", inplane, "; Q_zz =", sp.factor(sp.simplify(Q[2, 2])))
assert all(v == 0 for v in inplane)
Qd = S * S - sp.Rational(1, 2) * (S * S).trace() * sp.eye(3)
dq = [sp.simplify((Qd - T3)[i, j]) for i in range(3) for j in range(3) if i != j]
P("E89.6 duct, Q - T3 off-diagonal:", dq, "; (Q - T3) diagonal equal:",
  sp.simplify((Qd - T3)[0, 0] - (Qd - T3)[1, 1]) == 0 and sp.simplify((Qd - T3)[1, 1] - (Qd - T3)[2, 2]) == 0)
assert all(v == 0 for v in dq)
Qp = Sp * Sp - sp.Rational(1, 2) * (Sp * Sp).trace() * sp.eye(3)
P("E89.6 parallel shear, Q diagonal / U'^2:", [sp.simplify(Qp[i, i] / s**2) for i in range(3)],
  "-> R_yy - R_zz = c_q nu_t |U'| / 4")
assert sp.simplify(Qp[1, 1] - Qp[2, 2] - s**2 / 4) == 0
P("  PASS: Q vanishes on the plane of every planar flow and forces the duct exactly as T3 does")
P()

# E89.7 bound on the compressible pipe change: relative density change ~ R_thth / p = (c_q/4)|uv| / p,
# |uv| <= u_tau^2, p = rho c^2 / gamma, u_tau/U_b ~ 0.05: (c_q/4) * gamma * M_b^2 * 0.0025
for cq in (1.88, 3.51):
    for M in (0.1, 0.2):
        P(f"E89.7 pipe in a compressible solver: c_q {cq}, M_b {M}, u_tau/U_b <= 0.065: relative density change <= "
          f"{cq / 4 * 1.4 * M**2 * 0.065**2:.1e}")
P()
# Revision 1 (judge report judge/D89_derivation.md): the added tensor is the cofactor C = adj(S),
# C = S^2 - I1 S + I2 I (I1 = tr S, I2 = (I1^2 - tr S^2)/2), eigenvalues (l2 l3, l1 l3, l1 l2).
def adj(S):
    I1 = S.trace()
    I2 = (I1**2 - (S * S).trace()) / 2
    return S * S - I1 * S + I2 * sp.eye(3)


u22 = sp.symbols("u22", real=True)
A_c = sp.Matrix([[u11, u12, 0], [u21, u22, 0], [0, 0, 0]])  # planar, NOT divergence-free
Sc = (A_c + A_c.T) / 2
Cc = adj(Sc)
inpl = [sp.simplify(Cc[i, j]) for i in range(2) for j in range(3)]
P("E89.6r compressible planar flow, adj(S) in-plane and mixed components:", inpl, "; adj_zz =", sp.factor(Cc[2, 2]))
assert all(v == 0 for v in inpl)
Qc = Sc * Sc - sp.Rational(1, 2) * (Sc * Sc).trace() * sp.eye(3)
P("E89.6r same flow, Q_xy =", sp.factor(sp.simplify(Qc[0, 1])), "(nonzero: the judge's finding 1; Q is replaced by adj(S))")
Ad = adj(S)
P("E89.6r duct (incompressible): adj(S) - Q =", [sp.simplify((Ad - Qd)[i, j]) for i in range(3) for j in range(3)])
assert all(sp.simplify((Ad - Qd)[i, j]) == 0 for i in range(3) for j in range(3))
Apar = adj(Sp)
P("E89.6r parallel shear adj(S) diagonal / U'^2:", [sp.simplify(Apar[i, i] / s**2) for i in range(3)],
  "; off-diagonal:", [sp.simplify(Apar[i, j]) for i in range(3) for j in range(3) if i != j])
# axisymmetric with radial velocity: local Cartesian frame (x, r, theta), S_thth = V/r
Ux, Ur, Vx, Vr, Vor = sp.symbols("U_x U_r V_x V_r V_over_r", real=True)
Sax = sp.Matrix([[Ux, (Ur + Vx) / 2, 0], [(Ur + Vx) / 2, Vr, 0], [0, 0, Vor]])
Cax = adj(Sax)
P("E89.7r axisymmetric, V != 0: adj_xr =", sp.factor(Cax[0, 1]), "; adj_xx - adj_rr =", sp.factor(sp.simplify(Cax[0, 0] - Cax[1, 1])))
P("  the round jet's shear stress changes by the factor c_q (V/r)/(2|S|) relative to 2 nu_t S_xr: not invisible")
P()
# QCR (Spalart 2000) implied c_q: in parallel shear its added normal stresses are -/+ 2 c_cr1 nu_t |U'| in xx, yy, 0 in zz
ccr = sp.Rational(3, 10)
P(f"QCR c_cr1 = 0.3: cross-plane |R_yy - R_zz| = 2 c_cr1 nu_t |U'| = {float(2*ccr)} nu_t |U'|; "
  f"implied c_q = 4 x that = {float(8*ccr):.2f}")
P()
P("CHECK E89.6r = True")
P("CHECK E89.1 = True")
P("CHECK E89.2 = True")
P("CHECK E89.3 = True")
P(f"CHECK E89.4 = {sp.simplify(2 * (T2[1, 1] - T2[2, 2]) / 2 - 2 * (T3[1, 1] - T3[2, 2])) == 0 and sp.simplify(T3[1, 2] + T4[1, 2]) == 0}")
P("CHECK E89.6 = True")
P()

# Calibration of c_q by the rule frozen in D89 section 5 (committed at 36248a5 before this block was written)
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
P("c_q = 4 (w_rms^2 - v_rms^2) / |<uv>|, Hoyas-Jimenez channel (data/channel_dns), rule of D89 section 5")
win = {}
for Re in (180, 550, 950, 2000):
    d = np.loadtxt(ROOT / "data/channel_dns" / f"hoyas_jimenez_Re{Re}.prof", comments="%")
    yh, yp, vr, wr, uv = d[:, 0], d[:, 1], d[:, 4], d[:, 5], d[:, 10]
    rho = 4 * (wr**2 - vr**2) / np.maximum(np.abs(uv), 1e-30)
    m = (yh >= 0.2) & (yh <= 0.7)
    win[Re] = rho[m].mean()
    P(f"  Re_tau {Re}: window 0.2 <= y/h <= 0.7 mean {win[Re]:.3f} (points {int(m.sum())})")
    if Re == 550:
        m2 = (yp >= 30) & (yh <= 0.2)
        near = rho[m2].mean()
        P(f"  Re_tau 550: 30 <= y+ <= 0.2h mean {near:.3f} (points {int(m2.sum())})")
lo = min(win[180], win[950], win[2000], near, win[550])
hi = max(win[180], win[950], win[2000], near, win[550])
P(f"c_q central {win[550]:.3f}; interval {lo:.3f} to {hi:.3f}")
P()
P("D89 checks: all PASS")

Path(__file__).with_suffix(".log").write_text("\n".join(out) + "\n")
