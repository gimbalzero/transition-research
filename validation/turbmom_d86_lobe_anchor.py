"""D86 check script (reports/turbmom_derivations.md, D86): the lobe-end edge anchor. Paper checks only: no solver is
run on the new anchor and nothing is fitted. Held-out data (vault, HCG round jet, Moser-Rogers-Ewing wake,
Rogers-Moser mixing layer, Johansson wake, duct, annulus) are not read.

Part E (exact algebra, sympy, and the discrete anchor against sigma.edges on given profiles):
  E1  sign of the model's thin-layer stress = sign of dU/dy (nu + nu_t > 0)
  E2  closure-free stress of self-similar layers: temporal mixing layer G = -int zeta F' (erf: G = exp(-z^2)/(2 sqrt pi));
      spatial mixing layer d tau/d eta = -Phi Phi''; jets and wake (the relations of sigma._shoot_f, D85 section 5)
  E3  edge algebra: mixing-layer edge shift (c - 1)(y_c - y1lo); symmetric layer = today's rule with c' = 2c - 1;
      wall jet shift -(c - 1) y_m
  E4  the discrete anchor (lea_edges, written from the D86 text) against sigma.edges on monotone profiles of each
      layer type (bit equality) and on the moving types (mixing layer, wall jet)
Part D (observations on committed, non-held-out data): sign of dU/dy and of the stress between today's anchor and the
  1% point (ZPG DNS, APG LES, plane jet, plane wake, Mehta mixing layers), and the wall jet's y_m, y_0, y_1%, y_1/2.
Part P (prediction inputs, frozen-shape first-order estimates, assumption A86.2): mixing-layer and wall-jet response.
    python validation/turbmom_d86_lobe_anchor.py -> .log
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.special import erf

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402  (edges and the closure function only; no driver is called)
from turbmom import walljet as WJ  # noqa: E402  (ym_interp only)

DATA = ROOT / "data"
C = SG.CONST["c"]
out = []


def emit(s=""):
    out.append(s)
    print(s, flush=True)


# ================================================================================================ the rule (D86 text)
def one_percent(y, u, Us, from_top):
    """The 1% point of item 9 (unchanged): first point, going outward from the maximum of |u - Us|, where it has
    fallen to 1% of that maximum (the same operations as sigma.edges.one_side)."""
    d = np.abs(u - Us)
    im = int(np.argmax(d)); dmax = d[im]
    if dmax <= 1e-14:
        return None
    if from_top:
        j = im + int(np.argmax(d[im:] < 0.01 * dmax))
        if j == im:
            return y[-1]
        return float(np.interp(0.01 * dmax, [d[j], d[j - 1]], [y[j], y[j - 1]]))
    j = im - int(np.argmax(d[im::-1] < 0.01 * dmax))
    if j == im:
        return y[0]
    return float(np.interp(0.01 * dmax, [d[j], d[j + 1]], [y[j], y[j + 1]]))


EPS = 1e-9          # numerical: a face increment with |du| <= EPS max|du| counts as zero (does not end a lobe)


def lobe_end(y, u, y1, inward_down, stop):
    """Far end a of the connected one-signed strain lobe that reaches the 1% point y1, walking inward (towards
    decreasing y if inward_down) until a face whose increment has the opposite sign (beyond EPS), or the chord end
    y[0] / y[-1], or the stop point (the other side's 1% point). At a sign change a is the interpolated extremum
    (walljet.ym_interp, the scorer's own operator: parabola in ln y through the extremum node and its neighbours;
    it returns the node itself where y <= 0 or the parabola is not concave)."""
    du = np.diff(u); tol = EPS * float(np.max(np.abs(du)))
    sg = np.where(du > tol, 1, np.where(du < -tol, -1, 0))
    if inward_down:
        j0 = int(np.searchsorted(y, y1)) - 1           # face [y_j0, y_j0+1] contains y1
        j0 = min(max(j0, 0), len(du) - 1)
        s0 = 0; k = j0
        while k >= 0:
            if stop is not None and y[k + 1] <= stop:
                return float(stop)
            if sg[k] != 0:
                if s0 == 0:
                    s0 = sg[k]
                elif sg[k] == -s0:
                    return WJ.ym_interp(y, -s0 * u, k + 1)          # node k+1 is a maximum of -s0 u
            k -= 1
        return float(y[0]) if stop is None else max(float(y[0]), float(stop))
    j0 = int(np.searchsorted(y, y1))
    j0 = min(max(j0, 0), len(du) - 1)
    s0 = 0; k = j0
    while k < len(du):
        if stop is not None and y[k] >= stop:
            return float(stop)
        if sg[k] != 0:
            if s0 == 0:
                s0 = sg[k]
            elif sg[k] == -s0:
                return WJ.ym_interp(y, s0 * u, k)               # node k is a maximum of s0 u
        k += 1
    return float(y[-1]) if stop is None else min(float(y[-1]), float(stop))


def lea_edges(y, u, lower, U_lo, U_hi, c=C):
    """D86 anchor. Every stream-facing side: Y = a + c (y1% - a), a = far end of the lobe that reaches y1%.
    lower is the boundary type at y[0] ('wall', 'symmetry' or 'stream'); it says only whether that side faces a
    stream (item 9, unchanged); the anchor itself has no case split."""
    y1hi = one_percent(y, u, U_hi, True)
    y1lo = one_percent(y, u, U_lo, False) if lower == "stream" else None
    if y1hi is None:
        return None, None
    a_hi = lobe_end(y, u, y1hi, True, y1lo)
    Yhi = a_hi + c * (y1hi - a_hi)
    if lower != "stream":
        return None, Yhi
    a_lo = lobe_end(y, u, y1lo, False, y1hi)
    return a_lo + c * (y1lo - a_lo), Yhi


# ------------------------------------------------------------------------------- amendment 1 (D86 §12, 2026-12-18)
DIP = 0.01          # chosen: a reversal of U smaller than 1% of max|U - U_s| does not end a lobe (the edge's own level)


def vertex_y(y, u, i):
    """Extremum location: vertex of the parabola in y (not ln y) through nodes i-1, i, i+1. A parabola in the
    chord coordinate is unchanged by a shift of the origin (judge finding 4); node value at a chord end or where
    the three nodes are collinear."""
    if i < 1 or i + 1 >= len(y):
        return float(y[i])
    t = y[i - 1:i + 2]; f = u[i - 1:i + 2]
    A = np.vstack([t**2, t, np.ones(3)]).T
    a2, a1, _ = np.linalg.solve(A, f)
    if a2 == 0.0:
        return float(y[i])
    v = -a1 / (2.0 * a2)
    return float(min(max(v, t[0]), t[2]))


def lobe_end2(y, u, y1, inward_down, stop, dmax, dip=DIP):
    """Item 9' as amended: walking inward from y1, track the running extremum of U in the lobe's direction (the
    value U moves away from the stream). The lobe ends at that running extremum as soon as U has come back from it
    by more than dip * dmax (dmax = max|U - U_s| of the side), else at the chord end (wall or symmetry plane) or at
    the stop point (the other side's 1% point). dip = 0 is the strict sign-change rule."""
    n = len(y)
    if inward_down:
        idx = range(int(np.searchsorted(y, y1)), -1, -1)
    else:
        idx = range(int(np.searchsorted(y, y1)) - 1, n)
    idx = [k for k in idx if 0 <= k < n]
    if inward_down:
        idx = [k for k in idx if y[k] <= y1]
    else:
        idx = [k for k in idx if y[k] >= y1]
    if not idx:
        return float(y[0] if inward_down else y[-1])
    # direction: U moves away from U at y1 going inward; its sign is fixed by the first clear increment
    sgn = 0; ext_k = idx[0]
    for k in idx:
        if stop is not None and ((inward_down and y[k] <= stop) or (not inward_down and y[k] >= stop)):
            return float(stop)
        if sgn == 0:
            dlt = u[k] - u[idx[0]]
            if abs(dlt) > EPS * dmax:
                sgn = 1 if dlt > 0 else -1
                ext_k = k
            continue
        if sgn * (u[k] - u[ext_k]) > 0:
            ext_k = k
        elif sgn * (u[ext_k] - u[k]) > dip * dmax:
            return vertex_y(y, sgn * u, ext_k)
    return float(y[idx[-1]]) if stop is None else (max if inward_down else min)(float(y[idx[-1]]), float(stop))


def lea_edges2(y, u, lower, U_lo, U_hi, c=C, dip=DIP):
    y1hi = one_percent(y, u, U_hi, True)
    y1lo = one_percent(y, u, U_lo, False) if lower == "stream" else None
    if y1hi is None:
        return None, None
    a_hi = lobe_end2(y, u, y1hi, True, y1lo, float(np.max(np.abs(u - U_hi))), dip)
    Yhi = a_hi + c * (y1hi - a_hi)
    if lower != "stream":
        return None, Yhi
    a_lo = lobe_end2(y, u, y1lo, False, y1hi, float(np.max(np.abs(u - U_lo))), dip)
    return a_lo + c * (y1lo - a_lo), Yhi


# ================================================================================================ Part E
emit("PART E: exact consequences")
yv, nu, lv, Up = sp.symbols("y nu l Uprime", real=True)
T = (nu + lv**2 * sp.Abs(Up)) * Up
emit(f"E1  T/U' - (nu + l^2|U'|) = {sp.simplify(T / Up - (nu + lv**2 * sp.Abs(Up)))}  (nu > 0, l real: sign T = sign U')")

z = sp.symbols("zeta", real=True)
F = (1 + sp.erf(z)) / 2
G = -sp.integrate(sp.Symbol("t") * sp.diff(F, z).subs(z, sp.Symbol("t")), (sp.Symbol("t"), -sp.oo, z))
emit(f"E2a temporal erf layer: G(zeta) - exp(-zeta^2)/(2 sqrt(pi)) = {sp.simplify(G - sp.exp(-z**2) / (2 * sp.sqrt(sp.pi)))}")
emit(f"E2a temporal erf layer: G(+oo) = {sp.limit(G, z, sp.oo)}, G(-oo) = {sp.limit(G, z, -sp.oo)}")

xs, ys = sp.symbols("x y", positive=True)
Phi = sp.Function("Phi")
eta = ys / xs
psi = xs * Phi(eta)
u_ = sp.diff(psi, ys); v_ = -sp.diff(psi, xs)
lhs = u_ * sp.diff(u_, xs) + v_ * sp.diff(u_, ys)
e = sp.Symbol("e")
rhs = (-Phi(e) * sp.diff(Phi(e), e, 2) / xs).subs(e, eta)
emit(f"E2b spatial layer U = Phi'(y/x): (u u_x + v u_y) + Phi Phi''/x = {sp.simplify((lhs - rhs).doit())}")

# plane jet (momentum-conserving, width ~ x, U ~ x^(-1/2)): psi = x^(1/2) Phi(y/x)
psj = sp.sqrt(xs) * Phi(eta)
uj = sp.diff(psj, ys); vj = -sp.diff(psj, xs)
lhj = uj * sp.diff(uj, xs) + vj * sp.diff(uj, ys)
rhj = (-sp.Rational(1, 2) * sp.diff(Phi(e) * sp.diff(Phi(e), e), e) / xs**2).subs(e, eta)
emit(f"E2c plane jet psi = x^(1/2) Phi(y/x): (u u_x + v u_y) + (1/2)(Phi Phi')'/x^2 = {sp.simplify((lhj - rhj).doit())}"
     "  (so tau x = -(1/2) Phi Phi': sign of dU/dy on y > 0, zero on the axis)")
Ui, fw_ = sp.symbols("U_inf", positive=True), sp.Function("f")
uw = Ui - fw_(ys / sp.sqrt(xs)) / sp.sqrt(xs)
lhw = Ui * sp.diff(uw, xs)
rhw = (Ui * sp.Rational(1, 2) * sp.diff(e * fw_(e), e) / xs**sp.Rational(3, 2)).subs(e, ys / sp.sqrt(xs))
emit(f"E2c small-deficit wake u = U_inf - f(y/x^(1/2))/x^(1/2): U_inf u_x - (U_inf/2)(eta f)'/x^(3/2) = "
     f"{sp.simplify((lhw - rhw).doit())}  (so tau x = (U_inf/2) eta f > 0 on y > 0, zero on the axis)")

y1l, y1h, yc, cc, ym_ = sp.symbols("y1lo y1hi y_c c y_m", real=True)
Yt = yc + cc * (y1h - yc); Yl = y1l + cc * (y1h - y1l)
emit(f"E3a upper edge LEA - today - (c-1)(y_c - y1lo) = {sp.simplify(Yl - Yt - (cc - 1) * (yc - y1l))}")
h = sp.symbols("h", positive=True)
sym = {y1l: -h, y1h: h, yc: 0}
emit(f"E3b symmetric layer: LEA edge - today's edge with c' = 2c - 1 = {sp.simplify(Yl.subs(sym) - (2 * cc - 1) * h)}")
emit(f"E3b symmetric layer: LEA/today edge from the centre at c = {C}: {(2 * C - 1) / C:.6f}")
Ywj = ym_ + cc * (y1h - ym_)
emit(f"E3c wall jet: LEA - today - (-(c-1) y_m) = {sp.simplify(Ywj - cc * y1h + (cc - 1) * ym_)}")

# E4: discrete anchor against sigma.edges
emit()
ywj = np.concatenate([[0.0], np.geomspace(0.2, 4e6, 499)])
xwj = (ywj - 800.0) / (5e3 - 800.0)
uwj = np.where(ywj < 800.0, (ywj / 800.0) ** (1 / 7), np.clip(1 - (np.maximum(xwj, 0) / 2.27) ** 1.5, 0, None) ** 2)
ysym = np.linspace(0.0, 6.0, 601)
ymix = np.linspace(-1, 1, 801) * 0.6
cases = [("boundary layer (tanh)", "wall", np.linspace(0, 3, 601), np.tanh(3.0 * np.linspace(0, 3, 601)), 0.0, 1.0),
         ("boundary layer (1/7, flat beyond)", "wall", np.linspace(0, 3, 601), np.minimum(np.linspace(0, 3, 601), 1) ** (1 / 7), 0.0, 1.0),
         ("wake", "symmetry", ysym, 1 - 0.1 * np.clip(1 - (ysym / 2.27) ** 1.5, 0, None) ** 2, 0.0, 1.0),
         ("jet with co-flow", "symmetry", ysym, 0.2 + np.exp(-np.log(2) * ysym**2), 0.0, 0.2),
         ("jet, no co-flow", "symmetry", ysym, np.exp(-np.log(2) * ysym**2), 0.0, 0.0)]
for name, kind, yy, uu, Ulo, Uhi in cases:
    a1, b1 = SG.edges(yy, uu, kind, Ulo, Uhi, C)
    a2, b2 = lea_edges(yy, uu, kind, Ulo, Uhi, C)
    emit(f"E4  {name:34s}: sigma.edges Y_hi {float(b1):.17g}  LEA Y_hi {float(b2):.17g}  bit-equal {b1 == b2 and a1 == a2}")
for r in (0.6, 0.9):
    uu = r + (1 - r) * 0.5 * (1 + np.tanh(ymix / 0.05))          # the scorecard's mixing-layer start profile
    a1, b1 = SG.edges(ymix, uu, "stream", r, 1.0, C)
    a2, b2 = lea_edges(ymix, uu, "stream", r, 1.0, C)
    y1h_ = one_percent(ymix, uu, 1.0, True); y1l_ = one_percent(ymix, uu, r, False)
    g = (uu - r) / (1 - r); yc_ = float(np.interp(0.5, g, ymix))
    emit(f"E4  mixing layer r {r} (scorecard start profile): today ({a1:.6f}, {b1:.6f})  LEA ({a2:.6f}, {b2:.6f});"
         f" LEA - today upper {b2 - b1:.6e}, (c-1)(y_c - y1lo) {(C - 1) * (yc_ - y1l_):.6e}; lower {a2 - a1:.6e},"
         f" -(c-1)(y1hi - y_c) {-(C - 1) * (y1h_ - yc_):.6e}")
a1, b1 = SG.edges(ywj, uwj, "wall", 0.0, 0.0, C)
a2, b2 = lea_edges(ywj, uwj, "wall", 0.0, 0.0, C)
ymi = WJ.ym_interp(ywj, uwj)
emit(f"E4  wall jet (scorecard start profile): today Y {b1:.3f}  LEA Y {b2:.3f}  LEA - today {b2 - b1:.4f}"
     f"  -(c-1) y_m(interp) {-(C - 1) * ymi:.4f}  relative {(b2 - b1) / b1:+.5f}")

# ================================================================================================ Part D
emit()
emit("PART D: sign of dU/dy and of the stress between today's anchor and the 1% point (committed data)")


def sign_report(yy, U, tau, y_from, y_to):
    """Between y_from and y_to: number of faces where dU changes sign against the lobe's sign, the extreme such
    increment relative to max|dU| there, and the minimum of tau/max|tau| (tau taken with the lobe's sign)."""
    m = (yy >= y_from) & (yy <= y_to)
    du = np.diff(U[m]); s = np.sign(np.sum(du))
    bad = (s * du) < 0
    rel = float(np.max(-s * du[bad]) / np.max(np.abs(du))) if bad.any() else 0.0
    tmin = float(np.min(s * tau[m]) / np.max(np.abs(tau[m])))
    return int(bad.sum()), rel, tmin


# D1 ZPG DNS
rows = []
for pth in sorted((DATA / "bl_dns").glob("vel_*_dns.prof")):
    A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
    et, Uq, uv_, dU = A[:, 0], A[:, 2], A[:, 6], A[:, 12]
    y1 = one_percent(et, Uq, Uq[-1], True)
    tau = dU - uv_
    nb, rel, tmin = sign_report(et, Uq, tau, 0.0, y1)
    m = et <= y1
    rows.append((pth.stem.split("_")[1], y1, nb, rel, float(np.min(dU[m])), float(np.min(tau[m]))))
for r_ in rows:
    emit(f"D1  ZPG Re_theta {r_[0]}: y1%/delta99 {r_[1]:.3f}; dU>0 faces violated {r_[2]}; min dU+/dy+ on [0, y1%] "
         f"{r_[4]:.2e}; min tau/tau_w on [0, y1%] {r_[5]:.4f}")
emit(f"D1  ZPG summary: {len(rows)} profiles, sign changes of dU/dy on [0, y1%]: {sum(r_[2] for r_ in rows)}; "
     f"min tau/tau_w {min(r_[5] for r_ in rows):.4f}")

# D2 APG LES
tot = 0; nst = 0; nneg = 0; mins = []; dmin = []; ymax_ratio = []
for case in ("b1n", "b2n", "m13n", "m16n", "m18n"):
    d = np.load(DATA / "apg_bl_dns" / f"bobke2017_{case}.npz")
    nb_case = 0
    for k, i in enumerate(d["idx"]):
        yy, Uq, uv_ = d["y"][k].astype(float), d["U"][k].astype(float), d["uv"][k].astype(float)
        nuq = float(d["nu"][i]); tw = float(d["ut"][i]) ** 2
        y1 = one_percent(yy, Uq, Uq[-1], True)
        ymax_ratio.append(yy[-1] / y1)
        dU = np.gradient(Uq, yy); tau = nuq * dU - uv_
        m = yy <= y1
        nb = int(np.sum(np.diff(Uq[m]) < 0))
        nb_case += nb; nst += 1
        mins.append(float(np.min(tau[m]) / tw)); dmin.append(float(np.min(np.diff(Uq[m]))))
        nneg += int(np.sum(tau[m] < 0))
    tot += nb_case
    emit(f"D2  APG {case}: {len(d['idx'])} profile stations; faces with dU < 0 on [0, y1%]: {nb_case}")
emit(f"D2  APG summary: {nst} stations, faces with dU < 0 on [0, y1%]: {tot}; min tau/tau_w on [0, y1%] {min(mins):.2e} (nodes with tau < 0: {nneg});"
     f" profile top / y1% min {min(ymax_ratio):.3f}")


# D3 plane jet SHL31 (Gutmark & Wygnanski 1976)
def blocks(path):
    b, cur = {}, None
    for line in open(path):
        if line.startswith("# eta"):
            cur = line.split()[-1]; b[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            b[cur].append([float(v) for v in line.split()])
    return {k: np.array(v) for k, v in b.items()}


B31 = blocks(DATA / "free_shear_agard" / "SHL31_planejet.dat")
Uj = B31["U"]; uvj = B31["u'v'"]
nbj = int(np.sum(np.diff(Uj[:, 2]) > 0))
emit(f"D3  plane jet SHL31: U/U_c tabulated to y/y_1/2 {Uj[-1, 1]:.2f} (U/U_c {Uj[-1, 2]:.3f}; the 1% point is beyond the"
     f" table); faces with dU > 0: {nbj}; u'v' on (0, {uvj[-1, 1]:.2f}]: min {uvj[1:, 2].min():.5f}, sign changes "
     f"{int(np.sum(np.diff(np.sign(uvj[1:, 2])) != 0))}")

# D4 plane wake, Wygnanski, Champagne & Marasli 1986 eq. 4.1 (universal deficit shape)
xw = np.linspace(0, 6, 6001); fw = np.exp(-0.637 * xw**2 - 0.056 * xw**4)
x1w = one_percent(xw, 1 - fw, 1.0, True)
emit(f"D4  plane wake WCM86 eq 4.1: f' < 0 on (0, x1%] at all {int(np.sum(xw <= x1w)) - 1} faces: "
     f"{bool(np.all(np.diff(fw[xw <= x1w]) < 0))}; x1%/L0 {x1w:.3f}; closure-free stress xi f > 0 there: "
     f"{bool(np.all((xw * fw)[1:][xw[1:] <= x1w] > 0))}")
emit("D5  round jet: no non-held-out measured profile is committed (HCG 1994 is held out and was not read); the "
     "closure-free stress f int_0^xi f xi' dxi' / xi > 0 for any f > 0 (E2c, paper)")


# D6 Mehta mixing layers (seen by the inventor's screen; not held out)
def mehta(path):
    st, cur = [], None
    for ln in open(path):
        if "LEGEND" in ln:
            cur = [ln.split("'")[1]]; st.append(cur)
            continue
        t = ln.split()
        if cur is not None and len(t) == 9:
            try:
                cur.append([float(v) for v in t])
            except ValueError:
                pass
    return [(s[0], np.array(s[1:])) for s in st]


for ci, r in zip(("C01", "C02", "C03", "C04", "C05"), (0.5, 0.6, 0.7, 0.8, 0.9)):
    worst = 0.0; nbt = 0; uvmin = 1.0; ns = 0; nst_bad = 0
    for lab, A in mehta(DATA / "mixing_layer_mehta1991" / f"SHL02_{ci}.dat"):
        # column 6 is positive where dU*/dzeta > 0: it is the momentum-carrying stress -u'v' in the flow's own sign
        o = np.argsort(A[:, 0]); zq, Us, uvq = A[o, 0], A[o, 1], A[o, 5]
        y1h_ = one_percent(zq, Us, 1.0, True); y1l_ = one_percent(zq, Us, 0.0, False)
        m = (zq >= y1l_) & (zq <= y1h_); du = np.diff(Us[m])
        nb = int(np.sum(du < 0)); big = float(np.max(-du[du < 0])) if nb else 0.0
        worst = max(worst, big); nbt += nb; ns += 1
        uvmin = min(uvmin, float(np.min(uvq[m]) / np.max(np.abs(uvq[m]))))
        nst_bad += int(big > 0.02)
    emit(f"D6  Mehta r {r}: {ns} stations; faces with dU* < 0 between the 1% points: {nbt}, largest drop {worst:.4f} "
         f"(units of U1 - U2), stations with a drop > 0.02: {nst_bad}; min stress/max between them {uvmin:+.3f}")

# D7 wall jet, Eriksson, Karlsson & Persson 1998 (x/b 40-200)
emit("D7  wall jet (ERCOFTAC C055): x/b, y_m/y_1/2, y_0/y_m (total-stress zero), y1%/y_1/2, y_m/y1%, y_0/y1%")
WJS = []
for t in (5, 6, 7, 8, 9):
    txt = (DATA / "wall_jet_ercoftac" / f"table{t}.dat").read_text().splitlines()
    hdr = {ln.split(":")[0].strip("# ").strip(): ln.split("=")[-1].split()[0] for ln in txt if "=" in ln and ln.startswith("#")}
    xb = [ln for ln in txt if "x/b" in ln][0].split("=")[-1].strip()
    nuq = float([ln for ln in txt if "viscosity" in ln][0].split("=")[-1].split()[0])
    rows_ = [[float(v) for v in ln.split()] for ln in txt if ln.strip() and not ln.startswith("#") and len(ln.split()) == 6]
    A = np.array(rows_); yy = A[:, 0] * 1e-3; Uq = A[:, 1]; uv_ = A[:, 5]
    o = np.argsort(yy, kind="stable"); yy, Uq, uv_ = yy[o], Uq[o], uv_[o]
    yu, inv = np.unique(yy, return_inverse=True)                 # repeated heights in the tables: averaged
    Uq = np.bincount(inv, Uq) / np.bincount(inv); uv_ = np.bincount(inv, uv_) / np.bincount(inv); yy = yu
    im = int(np.argmax(Uq)); ymq = WJ.ym_interp(yy, Uq, im); Um = Uq[im]
    tau = nuq * np.gradient(Uq, yy) - uv_
    k = np.where((np.sign(tau[:-1]) > 0) & (np.sign(tau[1:]) < 0) & (yy[1:] <= ymq * 1.5))[0]
    y0 = float(np.interp(0.0, [tau[k[-1] + 1], tau[k[-1]]], [yy[k[-1] + 1], yy[k[-1]]])) if len(k) else float("nan")
    j = im + int(np.argmax(Uq[im:] < 0.5 * Um)); yh = float(np.interp(0.5 * Um, [Uq[j], Uq[j - 1]], [yy[j], yy[j - 1]]))
    y1 = one_percent(yy, Uq, 0.0, True)
    WJS.append(dict(xb=float(xb), ym=ymq / yh, y0=y0 / ymq, y1=y1 / yh, ym1=ymq / y1, y01=y0 / y1, yy=yy, U=Uq, uv=uv_,
                    nu=nuq, ymabs=ymq, yh=yh, y1abs=y1, utau=float(hdr.get("friction velocity", "nan"))))
    emit(f"D7  x/b {xb:>4s}: y_m/y_1/2 {ymq / yh:.3f}  y_0/y_m {y0 / ymq:.3f}  y1%/y_1/2 {y1 / yh:.3f}  "
         f"y_m/y1% {ymq / y1:.4f}  y_0/y1% {y0 / y1:.4f}")

# ================================================================================================ Part P
emit()
emit("PART P: prediction inputs (frozen-shape first-order response, assumption A86.2; no solver)")


def resp(yy, Gs, l_old, l_new, ya, yb):
    """S_new/S_old = [int sqrt(G)/l_old / int sqrt(G)/l_new]^2 over [ya, yb]: from int_ya^yb |dU/dy| dy fixed and
    the mixing-length stress l^2 (dU/dy)^2 = S G at frozen shape G."""
    m = (yy >= ya) & (yy <= yb)
    I0 = np.trapezoid(np.sqrt(Gs[m]) / l_old[m], yy[m]); I1 = np.trapezoid(np.sqrt(Gs[m]) / l_new[m], yy[m])
    return float((I0 / I1) ** 2)


def mix_lengths(yy, uu, r):
    n = len(yy); inf = np.full(n, np.inf)
    out_ = []
    for fn in (SG.edges, lea_edges):
        Ylo, Yhi = fn(yy, uu, "stream", r, 1.0, C)
        bm = np.where(yy > Ylo, yy - Ylo, 0.0); bp = np.where(yy < Yhi, Yhi - yy, 0.0)
        out_.append((Ylo, Yhi, SG.length(inf, np.ones(n), inf, bm, bp, 1.0, 1.0)))
    return out_


zz = np.linspace(-6, 6, 24001)
F = 0.5 * (1 + erf(zz))
for r in (0.6, 0.9):
    uu = r + (1 - r) * F
    (lo0, hi0, l0), (lo1, hi1, l1) = mix_lengths(zz, uu, r)
    z1 = float(np.interp(0.1, F, zz)); z9 = float(np.interp(0.9, F, zz))
    Gt = np.exp(-zz**2)                                              # temporal, E2a
    # spatial closure-free stress (E2b): d tau/d eta = -Phi Phi'', Phi' = U/U_hi, Phi = 0 set by tau(+inf) = 0
    Fp = np.gradient(uu, zz)
    P0 = np.concatenate([[0.0], np.cumsum(0.5 * (uu[1:] + uu[:-1]) * np.diff(zz))])

    def tau_end(off):
        Ph = P0 - off
        return float(np.trapezoid(-Ph * Fp, zz))
    lo_, hi_ = P0[0] - 1.0, P0[-1] + 1.0
    for _ in range(200):
        mid = 0.5 * (lo_ + hi_)
        if tau_end(mid) * tau_end(lo_) <= 0:
            hi_ = mid
        else:
            lo_ = mid
    Ph = P0 - 0.5 * (lo_ + hi_)
    Gs = np.concatenate([[0.0], np.cumsum(0.5 * ((-Ph * Fp)[1:] + (-Ph * Fp)[:-1]) * np.diff(zz))])
    i0 = int(np.argmin(np.abs(zz)))
    emit(f"P1  erf layer r {r}: edges today ({lo0:.4f}, {hi0:.4f})  LEA ({lo1:.4f}, {hi1:.4f})  [units zeta = sqrt(pi) "
         f"delta_omega^-1]; centre length LEA/today {l1[i0] / l0[i0]:.4f}")
    emit(f"P1  erf layer r {r}: spatial closure-free stress min/max between the 1% points "
         f"{float(np.min(Gs[(zz > lo0 / C) & (zz < hi0 / C)]) / Gs.max()):+.4f}")
    emit(f"P1  erf layer r {r}: frozen-shape S_LEA/S_today, 10-90% points: temporal G {resp(zz, Gt, l0, l1, z1, z9):.4f}"
         f"  spatial G {resp(zz, np.maximum(Gs, 0), l0, l1, z1, z9):.4f}; uniform reading (centre ratio)^2 "
         f"{(l1[i0] / l0[i0]) ** 2:.4f}")

# Mehta measured -u'v' as the frozen stress shape, the paper's erf fit for the edges (r 0.5-0.9)
for ci, r in zip(("C01", "C02", "C03", "C04", "C05"), (0.5, 0.6, 0.7, 0.8, 0.9)):
    vals = []
    for lab, A in mehta(DATA / "mixing_layer_mehta1991" / f"SHL02_{ci}.dat"):
        xcm = float(lab.split("=")[1].split()[0])
        if xcm < 70:
            continue
        o = np.argsort(A[:, 0]); zq, ef, uvq = A[o, 0], A[o, 2], np.maximum(A[o, 5], 0.0)
        zf = np.linspace(zq.min(), zq.max(), 8001)
        uu = r + (1 - r) * 0.5 * (1 + erf(zf)); Gq = np.interp(zf, zq, uvq)
        (lo0, hi0, l0), (lo1, hi1, l1) = mix_lengths(zf, uu, r)
        z1 = float(np.interp(0.1, 0.5 * (1 + erf(zf)), zf)); z9 = float(np.interp(0.9, 0.5 * (1 + erf(zf)), zf))
        vals.append(resp(zf, Gq, l0, l1, z1, z9))
    emit(f"P1  Mehta r {r}: measured -u'v' (x >= 73 cm, {len(vals)} stations): frozen-shape S_LEA/S_today "
         f"{min(vals):.4f}-{max(vals):.4f}")

# wall jet: outer lobe y_m..y_1/2 (int |dU/dy| = U_m/2 exactly), measured total stress as the frozen shape
emit("P2  wall jet, frozen-shape S_LEA/S_today over the outer lobe y_m..y_1/2 (measured total stress, x/b 70-200):")
for w in WJS:
    if w["xb"] < 70:
        continue
    yy = np.linspace(w["ymabs"], w["yh"], 4001)
    tau = np.interp(yy, w["yy"], w["nu"] * np.gradient(w["U"], w["yy"]) - w["uv"])
    tw = w["utau"] ** 2; th = np.abs(tau) / tw; dwp = yy * w["utau"] / w["nu"]
    res = []
    for anchor, lab in ((w["ymabs"], "a = y_m (strain sign)"), (w["y01"] * w["y1abs"], "a = y_0 (stress sign)")):
        Y0 = C * w["y1abs"]; Y1 = anchor + C * (w["y1abs"] - anchor)
        L0 = SG.length(yy, th, dwp, yy, np.maximum(Y0 - yy, 0), 1.0, 1.0)
        L1 = SG.length(yy, th, dwp, yy, np.maximum(Y1 - yy, 0), 1.0, 1.0)
        Lh0 = SG.CONST["kappa"] * SG.H(yy, Y0 - yy); Lh1 = SG.CONST["kappa"] * SG.H(yy, Y1 - yy)
        res.append(f"{lab}: edge {Y1 / Y0 - 1:+.4f}, S ratio {resp(yy, np.abs(tau), L0, L1, yy[0], yy[-1]):.4f}"
                   f" (edge bound alone {resp(yy, np.abs(tau), Lh0, Lh1, yy[0], yy[-1]):.4f})")
    emit(f"P2  x/b {w['xb']:.0f}: " + "; ".join(res))
ym_model = 0.117      # the Principle's own y_m/y_1/2 (principle_failure_map.md, scorecard_k.log; not grid-converged)
r1 = [w["y1"] for w in WJS if w["xb"] >= 70]
emit(f"P2  model y_m/y_1/2 {ym_model} with measured y1%/y_1/2 {min(r1):.3f}-{max(r1):.3f}: edge shift "
     f"{-(C - 1) * ym_model / (C * max(r1)):+.4f} to {-(C - 1) * ym_model / (C * min(r1)):+.4f}")

# ================================================================================================ amendment 1 checks
emit()
emit("AMENDMENT 1 (D86 §12): dip tolerance 1% (chosen), origin-independent vertex, P86b' from A67, rivals")
for name, kind, yy, uu, Ulo, Uhi in cases:
    a1, b1 = SG.edges(yy, uu, kind, Ulo, Uhi, C)
    a2, b2 = lea_edges2(yy, uu, kind, Ulo, Uhi, C)
    emit(f"E4' {name:34s}: sigma.edges Y_hi {float(b1):.17g}  item 9' Y_hi {float(b2):.17g}  bit-equal {b1 == b2 and a1 == a2}")
for r in (0.6, 0.9):
    uu = r + (1 - r) * 0.5 * (1 + np.tanh(ymix / 0.05))
    a1, b1 = SG.edges(ymix, uu, "stream", r, 1.0, C); a2, b2 = lea_edges2(ymix, uu, "stream", r, 1.0, C)
    a3, b3 = lea_edges(ymix, uu, "stream", r, 1.0, C)
    emit(f"E4' mixing layer r {r}: item 9' as amended equals the strict rule: {a2 == a3 and b2 == b3}; LEA - today upper {b2 - b1:.6e}")
b1 = SG.edges(ywj, uwj, "wall", 0.0, 0.0, C)[1]; b2 = lea_edges2(ywj, uwj, "wall", 0.0, 0.0, C)[1]
iv = int(np.argmax(uwj)); yv = vertex_y(ywj, uwj, iv)
emit(f"E4' wall jet: LEA - today {b2 - b1:.4f}  -(c-1) y_vertex {-(C - 1) * yv:.4f}  relative {(b2 - b1) / b1:+.5f}"
     f"  (ln-y vertex {WJ.ym_interp(ywj, uwj):.3f}, y vertex {yv:.3f})")
# origin independence: the whole chord shifted by d0 moves the anchor by d0 exactly (wall jet; full-domain jet)
for d0 in (0.0, 7.3, -1234.5):
    e0 = lea_edges2(ywj, uwj, "wall", 0.0, 0.0, C)[1]; e1 = lea_edges2(ywj + d0, uwj, "wall", 0.0, 0.0, C)[1]
    emit(f"E7  origin shift {d0:+8.1f}: wall-jet edge moves by {e1 - e0:+.6f} (expected {d0:+.6f}); |error|/edge "
         f"{abs(e1 - e0 - d0) / e0:.1e}")
yfull = np.linspace(-6.0, 6.0, 1201); ufull = 0.2 + np.exp(-np.log(2) * yfull**2)
half = SG.edges(ysym, 0.2 + np.exp(-np.log(2) * ysym**2), "symmetry", 0.0, 0.2, C)[1]
for d0 in (0.0, 3.1):
    lo_, hi_ = lea_edges2(yfull + d0, ufull, "stream", 0.2, 0.2, C)
    emit(f"E7  full-domain jet with co-flow, origin {d0:+.1f}: item 9' edges ({lo_ - d0:.6f}, {hi_ - d0:.6f}) about the axis;"
         f" half-domain sigma.edges {half:.6f}")
# dip tolerance on Mehta's measured profiles: where does the lobe end?
for ci, r in zip(("C01", "C02", "C03", "C04", "C05"), (0.5, 0.6, 0.7, 0.8, 0.9)):
    n0 = n1 = ns = 0
    for lab, A in mehta(DATA / "mixing_layer_mehta1991" / f"SHL02_{ci}.dat"):
        o = np.argsort(A[:, 0]); zq, Us = A[o, 0], A[o, 1]
        y1h_ = one_percent(zq, Us, 1.0, True); y1l_ = one_percent(zq, Us, 0.0, False)
        ahs = lobe_end2(zq, Us, y1h_, True, y1l_, float(np.max(np.abs(Us - 1.0))), 0.0)
        ahd = lobe_end2(zq, Us, y1h_, True, y1l_, float(np.max(np.abs(Us - 1.0))), DIP)
        n0 += int(ahs != y1l_); n1 += int(ahd != y1l_); ns += 1
    emit(f"D6' Mehta r {r}: stations whose upper lobe ends inside the layer: strict rule {n0}/{ns}, 1% dip tolerance {n1}/{ns}")

# P86b': response from D55 A67, S = S_today R_fs^p, p in [1.88, 3.09]
PLO, PHI = 1.88, 3.09
RFS = (1.2613, 1.2654)
emit(f"P1' A67 map: R = R_fs^p, R_fs {RFS[0]}-{RFS[1]} (P1 lines), p {PLO}-{PHI}: R {RFS[0] ** PLO:.4f}-{RFS[1] ** PHI:.4f}")
for r, s0 in ((0.6, 0.05803137143825671), (0.9, 0.0580013623819043)):
    emit(f"P1' r {r}: S_today {s0:.5f} (turbmom_r113_rescore.json, Principle|mix|{r}|{{}}) -> S {s0 * RFS[0] ** PLO:.4f}-"
         f"{s0 * RFS[1] ** PHI:.4f}; R at the band's upper edge 0.11: {0.11 / s0:.4f}")


# rivals on rows where they differ: similarity jets and wake (Gaussian proxy shape), frozen-shape factor for c -> c'
def sim_factor(kind, c_old, c_new):
    xi = np.linspace(0.0, 6.0, 60001); f = np.exp(-np.log(2) * xi**2)
    I = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(xi))])
    Ir = np.concatenate([[0.0], np.cumsum(0.5 * ((f * xi)[1:] + (f * xi)[:-1]) * np.diff(xi))])
    w = {"plane_jet": 0.5 * f * I, "round_jet": f * np.where(xi > 0, Ir / np.maximum(xi, 1e-300), 0.0),
         "plane_wake": xi * f}[kind]
    x01 = float(np.sqrt(np.log(100.0) / np.log(2.0)))
    res = []
    for cc_ in (c_old, c_new):
        xe = cc_ * x01
        rb = np.clip(xi / xe, 0, 1) if kind == "round_jet" else 1.0
        n = len(xi)
        lam = SG.length(np.full(n, np.inf), np.ones(n), np.full(n, np.inf), xe + xi, np.maximum(xe - xi, 0.0), 1.0, rb)
        m = (xi > 0) & (xi <= 1.0)
        res.append(np.trapezoid(np.sqrt(w[m]) / lam[m], xi[m]))
    return float((res[0] / res[1]) ** 2)


CP = 2 * C - 1
emit(f"R1  rival U (c' = 2c - 1 = {CP:.3f} on every row, today's anchors); rival M (c' on two-stream layers only); L = item 9'")
SNOW = dict(plane_jet=0.18137, round_jet=0.12390, plane_wake=0.06946)
for kind in ("plane_jet", "round_jet", "plane_wake"):
    fs = sim_factor(kind, C, CP)
    emit(f"R1  {kind:10s}: frozen-shape factor (Gaussian proxy) {fs:.4f}; A67 R {fs ** PLO:.4f}-{fs ** PHI:.4f}; rival U S "
         f"{SNOW[kind] * fs ** PLO:.4f}-{SNOW[kind] * fs ** PHI:.4f} (today {SNOW[kind]}); L and M: today's value, bit for bit")
fj = {k: sim_factor(k, C, CP) for k in SNOW}
emit(f"R1  rival U ratios: wake/plane jet {SNOW['plane_wake'] / SNOW['plane_jet'] * min(fj['plane_wake'] ** PLO / fj['plane_jet'] ** PLO, fj['plane_wake'] ** PHI / fj['plane_jet'] ** PHI):.4f}-"
     f"{SNOW['plane_wake'] / SNOW['plane_jet'] * max(fj['plane_wake'] ** PLO / fj['plane_jet'] ** PLO, fj['plane_wake'] ** PHI / fj['plane_jet'] ** PHI):.4f} (same p in both)")
# wall jet under rival U: edge x c'/c about the wall
for w in WJS:
    if w["xb"] < 70:
        continue
    yy = np.linspace(w["ymabs"], w["yh"], 4001)
    tau = np.interp(yy, w["yy"], w["nu"] * np.gradient(w["U"], w["yy"]) - w["uv"])
    th = np.abs(tau) / w["utau"] ** 2; dwp = yy * w["utau"] / w["nu"]
    Y0 = C * w["y1abs"]; Y1 = CP * w["y1abs"]; YL = w["ymabs"] + C * (w["y1abs"] - w["ymabs"])
    L0 = SG.length(yy, th, dwp, yy, np.maximum(Y0 - yy, 0), 1.0, 1.0)
    L1 = SG.length(yy, th, dwp, yy, np.maximum(Y1 - yy, 0), 1.0, 1.0)
    LL = SG.length(yy, th, dwp, yy, np.maximum(YL - yy, 0), 1.0, 1.0)
    fU = resp(yy, np.abs(tau), L0, L1, yy[0], yy[-1]); fL = resp(yy, np.abs(tau), L0, LL, yy[0], yy[-1])
    emit(f"R2  wall jet x/b {w['xb']:.0f}: frozen-shape S factor: rival U {fU:.4f} (A67 {fU ** PLO:.4f}-{fU ** PHI:.4f});"
         f" L {fL:.4f} (A67 {fL ** PHI:.4f}-{fL ** PLO:.4f}); M 1 (bit-identical)")

# ================================================================================================ amendment 2 checks
# The closure's own similarity problem for the mixing layer (referee/D86.md, DISSENT on P86b), solved here
# independently: l = kappa H(y - Y_lo, Y_hi - y), nu_t = l^2 |u'| (sigma.march 'stream' branch); molecular nu neglected.
from scipy.integrate import solve_ivp, cumulative_trapezoid  # noqa: E402
from scipy.optimize import brentq, fsolve  # noqa: E402

emit()
emit("AMENDMENT 2 (D86 §13): the closure's own mixing-layer similarity solution (no data, no fit, no sigma.march run)")
KAP = SG.CONST["kappa"]


def temporal_S(cp, n):
    """Symmetric temporal layer in units of the 1% half-width h: edges at +-cp; -h' z F' = (Lam^2 F'^2)', so
    sqrt(g)' = -h' z/(2 Lam) with g = Lam^2 F'^2 / h'; front zf < cp fixed by F(1) = 0.99. Returns the 10-90%
    growth rate h' (z90 - z10), the scored S in the temporal limit (S = 1/2 (1+r)/(1-r) d(y09 - y01)/dx)."""
    def prof(zf):
        z = np.linspace(0.0, zf, n)
        lam = KAP * (cp + z) * (cp - z) / (2 * cp)
        J = cumulative_trapezoid(z / lam, z, initial=0.0); J = J[-1] - J      # int_z^zf z'/Lam
        phi = 0.5 * J / lam                                                   # F'/h'
        hp = 1.0 / (2.0 * np.trapezoid(phi, z))
        F = 0.5 + cumulative_trapezoid(hp * phi, z, initial=0.0)
        return z, F, hp
    zf = brentq(lambda q: float(np.interp(1.0, *prof(q)[:2])) - 0.99, 1.0 + 1e-9, cp - 1e-9, xtol=1e-13)
    z, F, hp = prof(zf)
    return float(hp * 2.0 * np.interp(0.9, F, z)), zf


for n in (100001, 400001):
    a_ = temporal_S(C, n); b_ = temporal_S(2 * C - 1, n)
    emit(f"T1  temporal, n {n}: S_today {a_[0]:.5f} (front {a_[1]:.4f} h)  S_LEA (c' = 2c - 1) {b_[0]:.5f} (front "
         f"{b_[1]:.4f} h)  R {b_[0] / a_[0]:.4f}")


def spatial(r, mode, lag=0.0, rtol=1e-11, ms=2000, guess=None):
    """Spatial layer U = Phi'(eta), eta = y/x: Phi' = U, U' = s/Lam, s' = -Phi/(2 Lam) (s = sqrt(tau), E2b), from the
    lower front (eta = 0, U = r, s = 0); Phi(0) set by U = 1 where s returns to 0; edges by today's rule or item 9'
    on the solution's own 1% and 50% points, iterated to consistency. lag: edges contracted about their midpoint by
    (1 - lag), the march's one-station edge lag dx/x = mix_dx W/x."""
    def run(Ylo, Yhi, P0, dense=False):
        def lam(e):
            return max(KAP * max(e - Ylo, 0.0) * max(Yhi - e, 0.0) / (Yhi - Ylo), 1e-14)

        def f(e, q):
            L_ = lam(e)
            return [q[1], q[2] / L_, -q[0] / (2 * L_)]
        ev = lambda e, q: q[2]  # noqa: E731
        ev.terminal = True; ev.direction = -1
        return solve_ivp(f, (0.0, Yhi - 1e-12), [P0, r, 0.0], events=ev, rtol=rtol, atol=1e-13, dense_output=dense,
                         max_step=Yhi / ms)

    def inner(Ylo, Yhi):
        g = lambda P0: run(Ylo, Yhi, P0).y[1][-1] - 1.0  # noqa: E731
        a0, b0 = -1e-6, -1.0
        while g(a0) * g(b0) > 0:
            b0 *= 2.0
        return run(Ylo, Yhi, brentq(g, b0, a0, xtol=1e-14), True)

    def pts(sol):
        e = np.linspace(0.0, sol.t[-1], 200001); U = np.minimum(sol.sol(e)[1], 1.0); F_ = (U - r) / (1 - r)
        q = lambda v: float(np.interp(v, F_, e))  # noqa: E731
        return dict(lo=q(0.01), hi=q(0.99), c5=q(0.5), p1=q(0.1), p9=q(0.9), e=e, U=U)

    def rule(p_):
        if mode == "today":
            Yh = p_["c5"] + C * (p_["hi"] - p_["c5"]); Yl = p_["c5"] + C * (p_["lo"] - p_["c5"])
        else:
            Yh = p_["lo"] + C * (p_["hi"] - p_["lo"]); Yl = p_["hi"] - C * (p_["hi"] - p_["lo"])
        m_ = 0.5 * (Yh + Yl)
        return m_ + (Yl - m_) * (1 - lag), m_ + (Yh - m_) * (1 - lag)

    def G(Y):
        Yl, Yh = rule(pts(inner(*Y)))
        return [Yl - Y[0], Yh - Y[1]]
    Y = fsolve(G, guess if guess is not None else [-0.03, 0.25], xtol=1e-12)
    p_ = pts(inner(*Y))
    dd = np.minimum(np.abs(p_["U"] - 1), np.abs(p_["U"] - r)); W = 10 * np.trapezoid(dd, p_["e"]) / dd.max()
    return 0.5 * (1 + r) / (1 - r) * (p_["p9"] - p_["p1"]), Y, 0.01 * W, float(np.max(np.abs(G(Y))))


S_SC = {0.6: 0.05803137143825671, 0.9: 0.0580013623819043}
for r in (0.6, 0.9):
    res = {}
    for tol, ms in ((1e-9, 500), (1e-11, 2000)):
        a_ = spatial(r, "today", rtol=tol, ms=ms); b_ = spatial(r, "lea", rtol=tol, ms=ms, guess=a_[1])
        res[tol] = (a_, b_)
        emit(f"T2  spatial r {r}, rtol {tol:.0e}, steps {ms}: S_today {a_[0]:.5f}  S_LEA {b_[0]:.5f}  R {b_[0] / a_[0]:.4f}"
             f"  (edge residual {max(a_[3], b_[3]):.1e})")
    a_, b_ = res[1e-11]
    al = spatial(r, "today", lag=a_[2], guess=a_[1]); bl = spatial(r, "lea", lag=b_[2], guess=b_[1])
    emit(f"T2  spatial r {r}: scored S_today {S_SC[r]:.5f}, similarity/scored {a_[0] / S_SC[r]:.4f}; u-floor "
         f"umin_rel 1e-2 x 1 < r: inactive; lagged edges (dx/x {a_[2]:.5f} today, {b_[2]:.5f} LEA): S_today {al[0]:.5f} "
         f"S_LEA {bl[0]:.5f} R {bl[0] / al[0]:.4f}")
    emit(f"T2  spatial r {r}: implied A67 exponent ln R/ln 1.2626 = {np.log(b_[0] / a_[0]) / np.log(1.2626):.3f}"
         f" (A67 range 1.88-3.09); S_LEA predicted from the scored value {S_SC[r] * b_[0] / a_[0]:.4f}")

(ROOT / "validation" / "turbmom_d86_lobe_anchor.log").write_text("\n".join(out) + "\n")
