"""D55 check script: what the Principle lacks in free shear (paper + committed data only; no solver is run).

Parts
  1  exact: scaling of the Principle's similarity rows with a uniform length factor (S -> a^2 S), and the length
     factors each free-shear row needs (from the committed scorecard log values of the Principle)
  2  exact (sympy): the second invariant Q of the mean velocity gradient
       2a parallel flow: Q = 0
       2b self-similar planar layer with linear growth, U = F(eta), eta = (y - a x)/(s x): Q = 0 for every F
       2c far small-deficit plane wake: Q / U_y^2 = (b/x)^2 R(xi)  (b/x -> 0 at small deficit)
       2d self-similar defect layer with power-law growth (boundary-layer outer region): Q / U_y^2 = O(delta'^2)
       2e plane and round jets: Q / U_y^2 = S^2 R(xi) with R != 0 (S = dy_1/2/dx finite)
       2f an irrotational free stream under a pressure gradient: q -> 1 (pure strain)
  3  numbers on profiles (closed-form shapes; screen-grade): q = (S:S - W:W)/(S:S + W:W) across the jets, and an
     estimate for the boundary-layer outer region (ZPG and APG)
  4  data reading (exact momentum, measured normal stresses): the normal-stress term's worth for the Principle's
     jets, frozen-shape first-order response (screen-grade)
  5  data reading: where the plane jet's measured mixing-length deficit sits (validation/turbmom_jet_profiles.log)
Every number marked [screen] is screen-grade and is not evidence for a law.
"""
import csv
import re
import sys
from pathlib import Path

import numpy as np
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def hdr(t):
    print()
    print("=" * 100)
    print(t)
    print("=" * 100)


# ------------------------------------------------------------------------------------------------
# part 1: scaling and required factors
# ------------------------------------------------------------------------------------------------
hdr("PART 1  exact scaling S -> a^2 S under l -> a l (Principle similarity rows), and required factors")
S, a, w, Lam, fp = sp.symbols("S a w Lambda fp", positive=True)
# mixing-length similarity: N f' = -S w, N = Lambda^2 |f'|  =>  f'^2 = S w / Lambda^2
fp_sol = sp.sqrt(S * w) / Lam
fp_scaled = sp.sqrt(a**2 * S * w) / (a * Lam)
print("E1 |f'|(a Lambda, a^2 S) - |f'|(Lambda, S) =", sp.simplify(fp_scaled - fp_sol))
print("   (the edge x_e = c xi_1% is a functional of the shape only, so the scaled problem has the same solution)")

log = (ROOT / "validation" / "turbmom_scorecard_k.log").read_text()
rows = {
    "plane jet": ("plane jet, self-similar", (0.100, 0.110)),
    "round jet": ("round jet, self-similar", (0.086, 0.102)),
    "plane wake": ("plane wake, self-similar", (0.060, 0.105)),
    "mixing layer r=0": ("mixing layer, r = 0 (marched)", (0.06, 0.11)),
    "mixing layer r=0.6": ("mixing layer, r = 0.6 (marched)", (0.06, 0.11)),
    "mixing layer r=0.9": ("mixing layer, r = 0.9 (marched)", (0.06, 0.11)),
}
SP = {}
print(f"{'row':22s} {'Principle S':>12s} {'band':>14s} {'length factor a needed':>24s}")
for k, (lab, (lo, hi)) in rows.items():
    m = re.search(r"\| " + re.escape(lab) + r" \| spreading rate S \| [^|]+\| [^|]+\| (?P<v>[0-9.]+)", log)
    s = float(m.group("v"))
    SP[k] = s
    print(f"{k:22s} {s:12.4f} {lo:6.3f}-{hi:5.3f}   a in [{np.sqrt(lo / s):.3f}, {np.sqrt(hi / s):.3f}]")
gap = np.sqrt(0.060 / SP["plane wake"]) / np.sqrt(0.110 / SP["plane jet"])
print(f"E1b smallest factor by which the plane jet's length must fall relative to the wake's: {gap:.3f}")
gap_ml = np.sqrt(0.060 / SP["mixing layer r=0.6"]) / np.sqrt(0.110 / SP["plane jet"])
print(f"E1c ... relative to the r = 0.6 mixing layer's: {gap_ml:.3f}")

# ------------------------------------------------------------------------------------------------
# part 2: kinematics of Q
# ------------------------------------------------------------------------------------------------
hdr("PART 2  exact (sympy): second invariant Q = -(1/2) tr(A^2) of the mean velocity gradient A")
x, y = sp.symbols("x y", positive=True)


def Q2(U, V):
    A = sp.Matrix([[sp.diff(U, x), sp.diff(U, y)], [sp.diff(V, x), sp.diff(V, y)]])
    return sp.simplify(-sp.Rational(1, 2) * (A * A).trace()), sp.simplify(sp.diff(U, x) + sp.diff(V, y))


# 2a parallel flow
Uf = sp.Function("U")
Qa, ca = Q2(Uf(y), sp.Integer(0))
print("2a parallel U(y), V = 0: continuity", ca, " Q =", Qa)

# Chain rule in similarity variables: fields are expressions in (x, e) and the shape symbols f0 = f(e), f1 = f'(e),
# f2 = f''(e), G0 (G0' = f0) and H0 (H0' = e f1); e = eta(x, y) with given eta_x(x, e), eta_y(x, e).
e, f0, f1, f2, G0, H0 = sp.symbols("e f0 f1 f2 G0 H0", real=True)


def De(z):
    return (sp.diff(z, e) + sp.diff(z, f0) * f1 + sp.diff(z, f1) * f2 + sp.diff(z, G0) * f0
            + sp.diff(z, H0) * e * f1)


def grad2(Uz, Vz, ex, ey):
    """(U_x, U_y, V_x, V_y) for U, V in (x, e); ex, ey: eta_x, eta_y in (x, e)"""
    return (sp.diff(Uz, x) + De(Uz) * ex, De(Uz) * ey, sp.diff(Vz, x) + De(Vz) * ex, De(Vz) * ey)


def report(tag, Uz, Vz, ex, ey, scale):
    Ux, Uy, Vx, Vy = [sp.simplify(z) for z in grad2(Uz, Vz, ex, ey)]
    cont = sp.simplify(Ux + Vy)
    Q = sp.simplify(-(Ux**2) - Uy * Vx)
    R = sp.simplify(Q / Uy**2 / scale)
    print(f"{tag}: continuity residual {cont};  Q/U_y^2 / ({scale}) = {R};  independent of x: {sp.simplify(sp.diff(R, x)) == 0}")
    return cont, Q, R


# 2b self-similar planar layer with linear growth: eta = (y - a x)/(s x); V = (a + s e) f0 - s G0
aa, ss = sp.symbols("a s", real=True)
yy = (aa + ss * e) * x                     # y in terms of (x, e)
ex_b = -(aa + ss * e) / (ss * x)           # d eta/dx at fixed y
ey_b = 1 / (ss * x)
cont_b, Qb, _ = report("2b mixing-layer kinematics U = f(eta)", f0, (aa + ss * e) * f0 - ss * G0, ex_b, ey_b, 1)
print("2b Q =", Qb)

# 2c far small-deficit plane wake: U = Uinf - us f(xi), xi = y/b, us = A x^-1/2, b = B x^1/2, V = -(us b/(2x)) xi f
A_, B_, Uinf = sp.symbols("A B U_inf", positive=True)
us = A_ / sp.sqrt(x); b = B_ * sp.sqrt(x)
ex_w = -e * sp.diff(b, x) / b; ey_w = 1 / b
report("2c far wake (scale (b/x)^2)", Uinf - us * f0, -(us * b / (2 * x)) * e * f0, ex_w, ey_w, (b / x) ** 2)

# 2d defect layer with power-law growth delta = D x^n (boundary-layer outer region), u_tau constant:
#     U = U_e - u_tau f(eta), V = -u_tau delta' H0(eta), H0' = eta f'
ut, Dn, n_, Ue = sp.symbols("u_tau D n U_e", positive=True)
dlt = Dn * x**n_
ex_d = -e * sp.diff(dlt, x) / dlt; ey_d = 1 / dlt
report("2d defect layer delta = D x^n (scale delta'^2)", Ue - ut * f0, -ut * sp.diff(dlt, x) * H0, ex_d, ey_d,
       sp.diff(dlt, x) ** 2)

# 2e plane jet: u_c = C x^-1/2, xi = y/(S x), V = u_c S (xi f - G0/2)
C_, Sj = sp.symbols("C S", positive=True)
ucp = C_ / sp.sqrt(x)
ex_j = -e / x; ey_j = 1 / (Sj * x)
_, _, Rp = report("2e plane jet (scale S^2)", ucp * f0, ucp * Sj * (e * f0 - G0 / 2), ex_j, ey_j, Sj**2)
# round jet: u_c = C/x, V = u_c S (xi f - I/xi), I' = xi f  (use H0 slot: H0' = e f1 is not I; use G-type symbol)
I0 = sp.symbols("I0", real=True)


def De3(z):
    return De(z) + sp.diff(z, I0) * e * f0


ucr = C_ / x
Ur_ = ucr * f0; Vr_ = ucr * Sj * (e * f0 - I0 / e)
Uxr = sp.diff(Ur_, x) + De3(Ur_) * ex_j; Urr = De3(Ur_) * ey_j
Vxr = sp.diff(Vr_, x) + De3(Vr_) * ex_j; Vrr = De3(Vr_) * ey_j
Vor = Vr_ / (e * Sj * x)
cont_r = sp.simplify(Uxr + Vrr + Vor)
Q3 = -sp.Rational(1, 2) * (Uxr**2 + 2 * Urr * Vxr + Vrr**2 + Vor**2)
Rr = sp.simplify(Q3 / Urr**2 / Sj**2)
print(f"2e round jet: continuity residual {cont_r};  Q/U_r^2 / (S^2) = {Rr};  independent of x: {sp.simplify(sp.diff(Rr, x)) == 0}")
print("2e axis: f'(0) = 0 so U_y = 0 while U_x = -u_c/(2x) (plane), -u_c/x (round), and the vorticity is 0: q = 1")
print("   (with q = (S:S - W:W)/(S:S + W:W) = -2Q/(S:S + W:W); parallel shear q = 0, pure strain q = 1)")

# 2g Lagrangian measure m = (D U_y/Dt) / U_y^2 (material rate of change of the mean shear in shear-time units):
#     zero in parallel flow; plane jet and far wake in similarity form
UyJ = De(ucp * f0) * ey_j
mJ = sp.simplify((ucp * f0 * (sp.diff(UyJ, x) + De(UyJ) * ex_j) + ucp * Sj * (e * f0 - G0 / 2) * De(UyJ) * ey_j)
                 / UyJ**2)
print(f"2g plane jet: m / S = {sp.simplify(mJ / Sj)};  independent of x: {sp.simplify(sp.diff(mJ / Sj, x)) == 0}")
UyW = De(Uinf - us * f0) * ey_w
VW = -(us * b / (2 * x)) * e * f0
mW = (Uinf - us * f0) * (sp.diff(UyW, x) + De(UyW) * ex_w) + VW * De(UyW) * ey_w
mW = sp.simplify(mW / UyW**2)
SW = sp.symbols("S_w", positive=True)      # S_w = (U_inf/u_s) db/dx
# express with S_w: db/dx = B/(2 sqrt x), S_w = (U_inf/u_s) db/dx = U_inf B/(2 A); then u_s/U_inf -> 0 at fixed S_w
mW_Sw = sp.simplify(sp.limit(sp.simplify(mW.subs(B_, 2 * A_ * SW / Uinf)), A_, 0))
print(f"2g far wake (leading order in u_s/U_inf): m / S_w = {sp.simplify(mW_Sw / SW)}")

# 2f free stream under a pressure gradient: irrotational, U_y -> 0, U_x = U_e' != 0
print("2f irrotational stream with U_e' != 0: W:W = 0, S:S = 2 U_e'^2 (planar) > 0  ->  q = 1 exactly")

# ------------------------------------------------------------------------------------------------
# part 3: numbers [screen]
# ------------------------------------------------------------------------------------------------
hdr("PART 3  [screen] q = (S:S - W:W)/(S:S + W:W) on closed-form shapes")


def q_plane(xiv, Sv):
    al = np.arcsinh(1.0)  # sech^2(al) = 1/2 -> al = acosh(sqrt 2) = asinh(1)
    fv = 1 / np.cosh(al * xiv) ** 2
    fpv = -2 * al * np.tanh(al * xiv) * fv
    Fv = np.tanh(al * xiv) / al
    # units u_c/(S x): U_x = -S(f/2 + xi f'), U_y = f', V_x = -S^2 (xi f - F/4 + xi^2 f'), V_y = -U_x
    Ux_ = -Sv * (fv / 2 + xiv * fpv); Uy_ = fpv; Vx_ = -Sv**2 * (xiv * fv - Fv / 4 + xiv**2 * fpv)
    SS = 2 * Ux_**2 + 0.5 * (Uy_ + Vx_) ** 2
    WW = 0.5 * (Uy_ - Vx_) ** 2
    return (SS - WW) / (SS + WW), fv, fpv, Fv


def q_round(xiv, Sv, aa_=0.414):
    fv = (1 + aa_ * xiv**2) ** -2
    fpv = -4 * aa_ * xiv * (1 + aa_ * xiv**2) ** -3
    Iv = (1 - 1 / (1 + aa_ * xiv**2)) / (2 * aa_)
    xs = np.maximum(xiv, 1e-12)
    Ux_ = -Sv * (fv + xiv * fpv); Ur_ = fpv; Vx_ = -Sv**2 * (xiv * fv + xiv**2 * fpv)
    Vr_ = Sv * (xiv * fpv + Iv / xs**2); Vo_ = Sv * (fv - Iv / xs**2)
    SS = Ux_**2 + Vr_**2 + Vo_**2 + 0.5 * (Ur_ + Vx_) ** 2
    WW = 0.5 * (Ur_ - Vx_) ** 2
    return (SS - WW) / (SS + WW), fv, fpv, Iv


xs = np.array([0.0, 0.05, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5])
for name, fun, Svals in (("plane jet (sech^2)", q_plane, (0.105, SP["plane jet"])),
                         ("round jet (1+0.414 xi^2)^-2", q_round, (0.094, SP["round jet"]))):
    for Sv in Svals:
        qv = fun(np.maximum(xs, 1e-9), Sv)[0]
        print(f"[screen] {name:28s} S {Sv:.4f}: " + "  ".join(f"q({xv:.2f})={qq:.2e}" for xv, qq in zip(xs, qv)))
        xx = np.linspace(1e-6, 1.0, 200001)
        qq = fun(xx, Sv)[0]
        xc = xx[np.argmax(qq < 0.5)]
        print(f"[screen]   core width (q = 0.5): xi_c = {xc:.4f};  xi_c / S = {xc / Sv:.3f}")
# stress-weighted mean of q over 0.2 < xi < 1.5 (weight |w| = the scaled stress)
for name, fun, Sv in (("plane jet", q_plane, 0.105), ("round jet", q_round, 0.094)):
    xx = np.linspace(0.2, 1.5, 2601)
    qv, fv, fpv, Fv = fun(xx, Sv)
    wv = fv * Fv / 2 if name == "plane jet" else Fv * fv / xx
    qbar = np.trapezoid(qv * wv, xx) / np.trapezoid(wv, xx)
    print(f"[screen] stress-weighted mean q over 0.2-1.5, {name} at S {Sv}: {qbar:.2e}")
    if name == "plane jet":
        QBAR_PJ = qbar

# [screen] Lagrangian measure m on closed forms: plane jet (sech^2, S 0.105) and wake (Gaussian, S_w 0.075)
al_ = np.arcsinh(1.0)
for xv in (0.25, 0.5, 0.75, 1.0, 1.5):
    fv = 1 / np.cosh(al_ * xv) ** 2; f1v = -2 * al_ * np.tanh(al_ * xv) * fv
    sub = {e: xv, f0: fv, f1: f1v, f2: (2 * al_**2 * fv * (2 - 3 * fv)), G0: np.tanh(al_ * xv) / al_, Sj: 0.105}
    mj = float((mJ).subs(sub).subs(x, 1))
    gw = np.exp(-np.log(2) * xv**2); g1 = -2 * np.log(2) * xv * gw; g2 = (4 * np.log(2) ** 2 * xv**2 - 2 * np.log(2)) * gw
    mw = float(mW_Sw.subs({e: xv, f0: gw, f1: g1, f2: g2, SW: 0.075, x: 1}))
    # rate of change of the shear magnitude, (D|U_y|/Dt)/U_y^2 = sign(U_y) m: U_y < 0 in the jet, > 0 in the wake
    print(f"[screen] (D|U_y|/Dt)/U_y^2 at xi {xv:.2f}: plane jet (S 0.105) {-mj:+.3f}   far wake (S_w 0.075) {mw:+.3f}")

# boundary-layer outer region: Coles profile, ZPG and APG (planar). Leading order: U_x/U_y = -eta delta' (ZPG
# defect growth) and, with a pressure gradient, + U_e' / U_y.  q ~ 2 (U_x/U_y)^2 for small ratios (V_x term of the
# same order, omitted) [screen]
kap = 0.41


def Fprime(etav, Pi):
    return 1 / (kap * etav) + (Pi / kap) * np.pi * np.sin(np.pi * etav)


print("[screen] boundary-layer outer region, q ~ 2 (U_x/U_y)^2:")
for lab, Pi, beta, ut_Ue, dd, dprime in (("ZPG Re_theta~3000", 0.55, 0.0, 0.037, 7.5, 0.014),
                                          ("APG beta 1", 1.0, 1.0, 0.033, 6.0, 0.02),
                                          ("APG beta 2", 1.4, 2.0, 0.030, 5.5, 0.025)):
    out = []
    for etav in (0.3, 0.5, 0.8, 0.95):
        Fp = Fprime(etav, Pi)
        rzpg = etav * dprime
        rapg = beta * ut_Ue * dd / Fp       # U_e' delta / (u_tau F'),  U_e' = -beta u_tau^2/(delta* U_e)
        out.append(f"q({etav})={2 * (rzpg + rapg) ** 2:.1e}")
    print(f"[screen]   {lab:20s} " + "  ".join(out))

# ------------------------------------------------------------------------------------------------
# part 4: normal-stress term, measured anisotropy, frozen-shape response [screen]
# ------------------------------------------------------------------------------------------------
hdr("PART 4  [screen] worth of the exact normal-stress term for the Principle's jets (measured u'^2 - v'^2)")


def read_shl31():
    txt = (ROOT / "data" / "free_shear_agard" / "SHL31_planejet.dat").read_text().splitlines()
    blocks, cur, name = {}, None, None
    for ln in txt:
        if ln.startswith("# eta\ty/y_m/2\t"):
            name = ln.split("\t")[-1].strip()
            cur = blocks.setdefault(name, [])
            continue
        if ln.startswith("#") or not ln.strip():
            if cur is not None and not ln.strip():
                cur = None
            continue
        if cur is not None:
            p = ln.split()
            cur.append((float(p[1]), float(p[2])))
    return {k: np.array(v) for k, v in blocks.items()}


blk = read_shl31()
print("SHL31 blocks:", sorted(blk))
xg = np.linspace(0.0, 1.0, 1001)
fU = np.interp(xg, blk["U"][:, 0], blk["U"][:, 1])
up = np.interp(xg, blk["u'"][:, 0], blk["u'"][:, 1])
vp = np.interp(xg, blk["v'"][:, 0], blk["v'"][:, 1])
nhat_p = up**2 - vp**2
print(f"observation GW76 plane jet: (u'^2 - v'^2)/U_c^2 at xi 0, 0.5, 1: {nhat_p[0]:.4f} {nhat_p[500]:.4f} {nhat_p[-1]:.4f}")
xg2 = np.linspace(0.0, 3.0, 3001)
Fint = np.concatenate([[0], np.cumsum(0.5 * (np.interp(xg2[1:], blk['U'][:, 0], blk['U'][:, 1]) +
                                               np.interp(xg2[:-1], blk['U'][:, 0], blk['U'][:, 1])) * np.diff(xg2))])
Fp_ = np.interp(xg, xg2, Fint)
w_p = fU * Fp_ / 2
Delta_p = xg * nhat_p

# Stanley DNS (v' is ~20% high per the authors): n = u^2 - v^2
st = {}
with open(ROOT / "data" / "plane_jet_spatial_stanley2002" / "fig12_13_dns.csv") as fh:
    rd = csv.reader(l for l in fh if not l.startswith("#"))
    next(rd)
    for qn, yy, v, lo, hi in rd:
        st.setdefault(qn, []).append((float(yy), float(v)))
st = {k: np.array(v) for k, v in st.items()}
uS = np.interp(xg, st["uu"][:, 0], st["uu"][:, 1]); vS = np.interp(xg, st["vv"][:, 0], st["vv"][:, 1])
nhat_s = uS**2 - vS**2
nhat_s08 = uS**2 - (0.8 * vS) ** 2
print(f"observation Stanley DNS: (u'^2 - v'^2)/U_c^2 at xi 0, 0.5, 1: {nhat_s[0]:.4f} {nhat_s[500]:.4f} {nhat_s[-1]:.4f}"
      f"  (v' x 0.8: {nhat_s08[0]:.4f} {nhat_s08[500]:.4f} {nhat_s08[-1]:.4f})")


def ratio_S(wv, Dv, Lv, xv):
    """frozen shape: S ∝ (int_0^1 sqrt(w)/Lambda)^-2 -> S_new/S_old"""
    A0 = np.trapezoid(np.sqrt(np.maximum(wv, 0)) / Lv, xv)
    A1 = np.trapezoid(np.sqrt(np.maximum(wv + Dv, 0)) / Lv, xv)
    return (A0 / A1) ** 2


def Lam_principle(xv, xe, round_=False):
    Hh = (xe + xv) * (xe - xv) / (2 * xe)
    return Hh * (np.clip(xv / xe, 1e-12, 1) ** 0.352 if round_ else 1.0)


res = {}
for lab, Dv in (("GW76", Delta_p), ("Stanley", xg * nhat_s), ("Stanley v'x0.8", xg * nhat_s08)):
    for Llab, Lv in (("uniform", np.ones_like(xg)), ("kH xe 1.86", Lam_principle(xg, 1.118 * 1.66)),
                     ("kH xe 2.58", Lam_principle(xg, 1.118 * 2.31))):
        rS = ratio_S(w_p, Dv, Lv, xg)
        res[(lab, Llab)] = rS
        print(f"[screen] plane jet, n from {lab:15s}, Lambda {Llab:11s}: S_new/S = {rS:.3f}  -> Principle "
              f"{SP['plane jet'] * rS:.4f}")
rp = np.array(list(res.values()))
print(f"[screen] plane jet range: S_new/S {rp.min():.3f}-{rp.max():.3f}; Principle {SP['plane jet'] * rp.min():.4f}-"
      f"{SP['plane jet'] * rp.max():.4f} (band 0.100-0.110)")

# round jet, HCG LDA: n = u^2 - v^2 + int_r^inf (v^2 - w^2)/r' dr'  (R91 implementation note)
rows_l = list(csv.DictReader(open(ROOT / "data" / "round_jet_hcg1994" / "profiles_lda.csv")))
et = np.array([float(rw["eta"]) for rw in rows_l]); Ul = np.array([float(rw["U_Uc"]) for rw in rows_l])
uu = np.array([float(rw["uu_Uc2"]) for rw in rows_l]); vv = np.array([float(rw["vv_Uc2"]) for rw in rows_l])
ww = np.array([float(rw["ww_Uc2"]) for rw in rows_l])
eh = float(np.interp(0.5, Ul[::-1], et[::-1]))
xr = et / eh
# on the axis v^2 = w^2 by symmetry, so the integrand (v^2 - w^2)/r vanishes there (the fits differ by 0.002 at
# eta = 0; that point is set to 0 rather than divided by 0)
integ = np.where(xr > 0, (vv - ww) / np.where(xr > 0, xr, 1.0), 0.0)
tail = np.array([np.trapezoid(integ[i:], xr[i:]) for i in range(len(xr))])
nhat_r = uu - vv + tail
xgr = np.linspace(1e-6, 1.0, 1001)
fr = np.interp(xgr, xr, Ul); nr = np.interp(xgr, xr, nhat_r)
xr2 = np.linspace(0, xr.max(), 4001)
Ir = np.concatenate([[0], np.cumsum(0.5 * (np.interp(xr2[1:], xr, Ul) * xr2[1:] + np.interp(xr2[:-1], xr, Ul) *
                                          xr2[:-1]) * np.diff(xr2))])
w_r = np.interp(xgr, xr2, Ir) * fr / xgr
print(f"observation HCG LDA round jet: half-width eta {eh:.4f}; n/U_c^2 at xi 0, 0.5, 1: "
      f"{np.interp(0, xr, nhat_r):.4f} {np.interp(0.5, xr, nhat_r):.4f} {np.interp(1, xr, nhat_r):.4f}")
rr = []
for Llab, Lv in (("uniform", np.ones_like(xgr)), ("kH xe 2.45 (r/r_b)^q", Lam_principle(xgr, 1.118 * 2.19, True)),
                 ("kH xe 2.62 (r/r_b)^q", Lam_principle(xgr, 1.118 * 2.34, True))):
    rS = ratio_S(w_r, xgr * nr, Lv, xgr)
    rr.append(rS)
    print(f"[screen] round jet, n from HCG LDA, Lambda {Llab:20s}: S_new/S = {rS:.3f} -> Principle "
          f"{SP['round jet'] * rS:.4f}")
rr = np.array(rr)
print(f"[screen] round jet range: Principle {SP['round jet'] * rr.min():.4f}-{SP['round jet'] * rr.max():.4f} "
      f"(band 0.086-0.102)")

# residual length factor of the plane jet after the term, and the gain a local modulation g(q) would need
a_res_hi = np.sqrt(0.110 / (SP["plane jet"] * rp.min()))
a_res_lo = np.sqrt(0.100 / (SP["plane jet"] * rp.max()))
print(f"[screen] plane jet: residual length factor after the term a_res = {a_res_lo:.3f}-{a_res_hi:.3f}")
print(f"[screen] gain M = (1 - a_res)/q_bar needed by l -> l (1 - M q): {(1 - a_res_hi) / QBAR_PJ:.0f}-"
      f"{(1 - a_res_lo) / QBAR_PJ:.0f}")

# ------------------------------------------------------------------------------------------------
# part 5: where the measured deficit sits (committed log)
# ------------------------------------------------------------------------------------------------
hdr("PART 5  observation: measured / Principle mixing length across the plane jet (turbmom_jet_profiles.log)")
jl = (ROOT / "validation" / "turbmom_jet_profiles.log").read_text().split("ROUND JET")[0]
rat = re.findall(r"^\s+(?P<x>[0-9.]+)\s+(?P<m>[0-9.]+)\s+(?P<p>[0-9.]+)\s+(?P<r>[0-9.]+)\s*$", jl, re.M)
for xv, mv, pv, rv in rat:
    xv = float(xv)
    q_here = q_plane(np.array([max(xv, 1e-9)]), 0.105)[0][0]
    print(f"plane jet xi {xv:.2f}: l_meas/l_principle = {float(rv):.2f}   [screen] q at S 0.105: {q_here:.1e}")
inner = [float(r_[3]) for r_ in rat if 0.35 <= float(r_[0]) <= 1.35]
print(f"observation plane jet bulk (0.4 <= xi <= 1.3): l_meas/l_principle {min(inner):.2f}-{max(inner):.2f}")
