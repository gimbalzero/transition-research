"""D85 check script (reports/turbmom_derivations.md, D85). Paper checks only: no solver is run.

Part A (exact algebra, sympy; numeric identities of the closure function on given inputs):
  A1  strain invariant sqrt(2 S:S) of a parallel or axial flow equals |dU/dn|
  A2  damping argument: d+ sqrt(tau_hat) = d sqrt|tau_F| / nu (the wall stress cancels)
  A3  area Jacobian J = exp(int lap(d) ds) of the wall-normal map: pipe r/R, convex cylinder r/a, plane 1
  A4  forcing-set traction J tau_F = tau_w + int J f ds on every parallel row (and the pipe's exact balance)
  A5  ownership rule (field form) against the parallel driver's index rule on linear stresses (integer equality)
  A6  chord lengths and H(b-, b+) on each marched layer type
  A7  pipe chord lemma: (1 - eta)^p < 1 - eta/2 on (0, 1] for 1/2 < p < 1, and the float min is bit-identical
  A8  edge anchor: Y = a + c (y1 - a) depends on the anchor a unless c = 1
Part B (named assumption test T85.1, data only): width functionals of measured self-similar states and of the
  zero-pressure-gradient DNS, and the constant c each row needs for its edge.
    python validation/turbmom_d85_tensor_form.py -> .log
"""
import csv
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.optimize import brentq
from scipy.special import erf

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402  (closure function only; no driver is called)

DATA = ROOT / "data"
out = []


def emit(s=""):
    out.append(s)
    print(s, flush=True)


# ------------------------------------------------------------------------------------------------ Part A
emit("PART A: exact reductions of the field form")
x, y, z, r, s, h, R, a_, nu, Y, xi = sp.symbols("x y z r s h R a nu Y xi", real=True)
pos = dict(positive=True)
tw, tF, d, eta, p, c = sp.symbols("tau_w tau_F d eta p c", **pos)
Uf = sp.Function("U")

# A1: strain invariant
def strain2(Uvec, X):
    A = sp.Matrix(3, 3, lambda i, j: sp.diff(Uvec[i], X[j]))
    S = (A + A.T) / 2
    return sp.simplify(2 * sum(S[i, j] ** 2 for i in range(3) for j in range(3)))

X = (x, y, z)
res = sp.simplify(strain2((Uf(y), 0, 0), X) - sp.diff(Uf(y), y) ** 2)
emit(f"A1  parallel planar U(y): 2 S:S - U'^2 = {res}")
rr = sp.sqrt(y**2 + z**2)
e2 = strain2((Uf(rr), 0, 0), X)
res = sp.simplify(e2 - sp.diff(Uf(r), r).subs(r, rr) ** 2)
emit(f"A1  axial U(r), r = sqrt(y^2+z^2): 2 S:S - U'(r)^2 = {res}")
Ag = sp.Matrix([[0, sp.Symbol("G", positive=True), 0], [0, 0, 0], [0, 0, 0]])   # grad U of U(y) e_x, A_ij = dU_i/dx_j
ev = (Ag.T * Ag).eigenvects()
vmax = [v for val, mult, vs in ev if val != 0 for v in vs][0]
emit(f"A1c cross-layer direction (rev 1): right singular vector of grad U for U(y) e_x is e_y: "
     f"{sp.simplify(vmax.normalized() - sp.Matrix([0, 1, 0])) == sp.zeros(3, 1) or sp.simplify(vmax.normalized() + sp.Matrix([0, 1, 0])) == sp.zeros(3, 1)}")

# A2: damping argument
dplus = d * sp.sqrt(tw) / nu
res = sp.simplify(dplus * sp.sqrt(tF / tw) - d * sp.sqrt(tF) / nu)
emit(f"A2  d+ sqrt(tau_F/tau_w) - d sqrt(tau_F)/nu = {res}")

# A3: area Jacobian from the Laplacian of the distance field
Rp, ap = sp.symbols("R_p a_p", positive=True)
lap = lambda f: sp.simplify(sum(sp.diff(f, v, 2) for v in X))
dpipe = Rp - rr
lap_pipe = sp.simplify(lap(dpipe) + 1 / rr)
emit(f"A3  pipe: lap(R - r) + 1/r = {lap_pipe}")
dd = sp.symbols("dd", positive=True)
Jpipe = sp.exp(sp.integrate(-1 / (Rp - s), (s, 0, dd)))
emit(f"A3  pipe: J(d) - (R - d)/R = {sp.simplify(Jpipe - (Rp - dd) / Rp)}")
dcyl = rr - ap
emit(f"A3  convex cylinder: lap(r - a) - 1/r = {sp.simplify(lap(dcyl) - 1 / rr)}")
Jcyl = sp.exp(sp.integrate(1 / (ap + s), (s, 0, dd)))
emit(f"A3  convex cylinder: J(d) - (a + d)/a = {sp.simplify(Jcyl - (ap + dd) / ap)}")
emit(f"A3  plane: lap(y) = {lap(y)}")
dsph = Rp - sp.sqrt(x**2 + y**2 + z**2)
Jsph = sp.exp(sp.integrate(-2 / (Rp - s), (s, 0, dd)))
emit(f"A3  sphere (no row; new prediction): J(d) - ((R - d)/R)^2 = {sp.simplify(Jsph - ((Rp - dd) / Rp) ** 2)}")

# A4: forcing-set traction on the parallel rows
hh = sp.symbols("h_p", positive=True)
fchan = -tw / hh                                    # dp/dx/rho of the channel (and open channel, depth h)
tauF = tw + sp.integrate(fchan, (s, 0, dd))
emit(f"A4  channel/open channel: tau_F - tau_w (1 - d/h) = {sp.simplify(tauF - tw * (1 - dd / hh))}")
emit(f"A4  plane Couette: tau_F - tau_w = {sp.simplify(tw + sp.integrate(0, (s, 0, dd)) - tw)}")
gpx, t0 = sp.symbols("g t0", real=True)
emit(f"A4  Couette-Poiseuille: tau_F - (t0 + g d) = {sp.simplify(t0 + sp.integrate(gpx, (s, 0, dd)) - (t0 + gpx * dd))}"
     "   (code: tau = tf - a y, g = -a)")
fpipe = -2 * tw / Rp
JtF = tw + sp.integrate((Rp - s) / Rp * fpipe, (s, 0, dd))
tauFp = sp.simplify(JtF / ((Rp - dd) / Rp))
emit(f"A4  pipe (flux form): tau_F - tau_w (R - d)/R = {sp.simplify(tauFp - tw * (Rp - dd) / Rp)}")
emit(f"A4  pipe without J (plain ray integral): tau_w + f d - tau_w r/R = "
     f"{sp.simplify(tw + fpipe * dd - tw * (Rp - dd) / Rp)}   (nonzero: the area factor is needed)")
rv = sp.symbols("r_v", positive=True)
taur = tw * rv / Rp
emit(f"A4  pipe exact balance (1/r) d(r tau)/dr - dp/dx = {sp.simplify(sp.diff(rv * taur, rv) / rv - (-fpipe))}"
     "   (stress sign as d/dr; dp/dx = 2 tau_w/R in that sign)")
uu, vv, ux, uy, px = sp.symbols("u v u_x u_y p_x", real=True)
emit("A4  marched layer: d tau_F/dy = u u_x + v u_y + p_x is the thin-layer x-momentum; integrated from tau_w it is"
     " sigma.balance_stress / march.geometry's tb (identity of expressions)")


# A5: ownership (field rule) against the parallel driver's rule
def code_owner(y_, tau):
    """sigma.parallel, upper='wall': index j0 (lower wall owns <= j0), copied from the driver."""
    n = len(y_)
    tw_lo, tw_hi = abs(tau[0]), abs(tau[-1])
    if tw_hi <= 1e-9 * tw_lo:
        return n - 1
    sc = np.where(np.sign(tau[:-1]) * np.sign(tau[1:]) < 0)[0]
    return int(sc[0] + (abs(tau[sc[0] + 1]) < abs(tau[sc[0]]))) if len(sc) else int(np.argmin(np.abs(y_ - 0.5 * y_[-1])))


def field_owner(y_, tau):
    """D85 rule on nodes: wall i is valid at a node if its wall stress is nonzero and the stress keeps the sign it has
    at wall i on every node from the wall to the node; owner = nearest valid wall, else nearest wall with nonzero
    stress; a wall with |tau_w| <= 1e-9 x the other wall's owns nothing. Discrete numerical rules (as the driver): at
    a sign change the node past the crossing joins the lower wall if its |tau| is the smaller; where both walls are
    valid, the node nearest the equidistant surface joins the lower wall."""
    n = len(y_)
    tw_lo, tw_hi = abs(tau[0]), abs(tau[-1])
    if tw_hi <= 1e-9 * tw_lo:
        return n - 1
    s0, s1 = np.sign(tau[0]), np.sign(tau[-1])
    v_lo = np.cumprod(np.sign(tau) == s0).astype(bool)
    v_hi = np.cumprod((np.sign(tau) == s1)[::-1]).astype(bool)[::-1]
    dlo, dhi = y_ - y_[0], y_[-1] - y_
    jm = int(np.argmin(np.abs(dlo - dhi)))               # numerical rule: the node nearest the equidistant surface
    own_lo = np.where(v_lo & ~v_hi, True, np.where(v_hi & ~v_lo, False, np.arange(n) <= jm))
    if not (v_lo & v_hi).any() and (~v_lo).any():
        k = int(np.argmin(v_lo)) - 1                       # last node of the lower valid run
        if k + 1 < n and abs(tau[k + 1]) < abs(tau[k]):
            own_lo[k + 1] = True                           # numerical rule at the crossing
    j = int(np.where(own_lo)[0].max())
    assert own_lo[: j + 1].all(), "ownership must be one run per wall"
    return j


rng = np.random.default_rng(85)
nbad = 0; ntest = 0
for _ in range(400):
    n = int(rng.integers(20, 200))
    sg = np.sort(rng.random(n - 2))
    y_ = np.concatenate([[0.0], sg, [1.0]]) * float(rng.uniform(0.5, 3.0))
    t0_ = float(rng.uniform(0.001, 0.05)); g_ = float(rng.uniform(-0.1, 0.1))
    tau = t0_ + g_ * y_
    ntest += 1; nbad += code_owner(y_, tau) != field_owner(y_, tau)
for t0_ in (0.01, 0.02):                                    # Couette (constant) and a frictionless upper wall
    y_ = np.linspace(0, 2, 101)
    for tau in (np.full(101, t0_), t0_ * (1 - y_ / 2)):
        ntest += 1; nbad += code_owner(y_, tau) != field_owner(y_, tau)
emit(f"A5  ownership, field rule vs parallel driver: {ntest} stress profiles, index mismatches = {nbad}")
emit("A5  marched wall layers (sigma.march): the wall owns every node; field rule: valid below the first sign change,"
     " beyond it no valid wall, so the nearest wall with nonzero stress owns: same set")

# A6: chords
Hs = lambda a, b: a * b / (a + b)
emit(f"A6  symmetric layer, chord through the axis: H(Y+xi, Y-xi) - (Y^2-xi^2)/(2Y) = "
     f"{sp.simplify(Hs(Y + xi, Y - xi) - (Y**2 - xi**2) / (2 * Y))}")
yl, yh_ = sp.symbols("Y_lo Y_hi", real=True)
emit(f"A6  two-stream layer: chord (Y_lo, Y_hi), H(y-Y_lo, Y_hi-y) - (y-Y_lo)(Y_hi-y)/(Y_hi-Y_lo) = "
     f"{sp.simplify(Hs(y - yl, yh_ - y) - (y - yl) * (yh_ - y) / (yh_ - yl))}")
emit(f"A6  wall layer: chord (wall, edge): H(d, Y-d) - d (Y-d)/Y = {sp.simplify(Hs(d, Y - d) - d * (Y - d) / Y)}")
emit(f"A6  no edge (chord ends at a non-owning wall or a free-slip surface): lim H(d, b) as b->oo minus d = "
     f"{sp.limit(Hs(d, s), s, sp.oo) - d}")
emit(f"A6  plane Couette if the far wall were a bound: H(d, 2h-d)/d - (1 - d/(2h)) = "
     f"{sp.simplify(Hs(d, 2 * hh - d) / d - (1 - d / (2 * hh)))}   (< 1: it would change Couette, so a non-owning wall is not a bound)")

# A7: pipe chord lemma
g = sp.log(1 - eta / 2) - p * sp.log(1 - eta)
gp = sp.simplify(sp.diff(g, eta))
num = sp.factor(sp.together(gp))
emit(f"A7  d/deta [ln(1-eta/2) - p ln(1-eta)] = {num}")
emit(f"A7  numerator check: numer - ((2p-1) + eta(1-p)) = {sp.expand(sp.numer(sp.together(gp)) - ((2*p - 1) + eta*(1 - p)))}")
pP, qP = SG.CONST["p"], SG.CONST["q"]
ok = True; worst = 0.0
from turbmom import rans1d  # noqa: E402  (grid function only)
for Re in (496.0, 1132.0, 1972.0, 3027.0, 6008.0, 12055.0):                    # the six pipe rows, drivers' grid
    yp = rans1d.grid(Re)[1:]
    et = np.minimum(yp / Re, 1.0)
    th = 1.0 - et; rw = np.maximum(1.0 - et, 0.0)
    dwp = yp
    l_code = SG.length(yp, th, dwp, yp, np.full_like(yp, np.inf), rw, rw)
    l_field = SG.length(yp, th, dwp, yp, 2.0 * Re - yp, rw, rw)       # chord returns to the owning wall
    ok &= bool(np.array_equal(l_code, l_field))
    first = yp * th ** pP; second = yp * (1 - et / 2)
    m = et > 0
    worst = max(worst, float(np.max((first / second)[m & (et < 1)])))
emit(f"A7  pipe rows (rans1d.grid, Re_tau 496-12055), p = {pP}: sigma.length with chord to the far side of the owning wall bit-identical to the code: {ok}")
emit(f"A7  pipe, max of first/second branch over the grids (must be < 1): {worst:.12f}")

# A8: edge anchor
c_, a1, a2, y1 = sp.symbols("c a1 a2 y1", real=True)
Ye = lambda a: a + c_ * (y1 - a)
emit(f"A8  edge with anchor a: dY/da = {sp.diff(Ye(a_), a_)} ; Y(a1) - Y(a2) = {sp.factor(Ye(a1) - Ye(a2))}")
emit(f"A8  residual dY/da - (1 - c) = {sp.simplify(sp.diff(Ye(a_), a_) - (1 - c_))}")
emit(f"A8  wall jet: anchor at the velocity maximum y_m instead of the wall: Y - Y_code = "
     f"{sp.factor(Ye(sp.Symbol('y_m')) - Ye(0))}; with c = {SG.CONST['c']}: {1 - SG.CONST['c']:.3f} y_m")

# ------------------------------------------------------------------------------------------------ Part A, revision 1
emit()
emit("PART A, revision 1 (judge report D85_derivation.md, findings 1 and 7): computed checks")
# J_b of a round-jet edge cylinder of radius Y, at distance d = Y - r inside it
Yp_ = sp.Symbol("Y_p", positive=True)
Jb = sp.exp(sp.integrate(-1 / (Yp_ - s), (s, 0, dd)))
emit(f"A3d round-jet edge cylinder: J_b(d) - (Y - d)/Y = {sp.simplify(Jb - (Yp_ - dd) / Yp_)}   (= r/Y, the code's rb)")
# A4 marched: field tau_F (trapezoid of f from the wall) against sigma.balance_stress on a synthetic marched state
yv = np.linspace(0.0, 3.0, 301)
u1 = np.tanh(2.0 * yv); u0 = np.tanh(1.9 * yv); vv_ = 0.01 * yv**2; dx_ = 0.05; Ue_, dUe = 1.0, -0.02
f_field = u1 * (u1 - u0) / dx_ + vv_ * np.gradient(u1, yv) + (-Ue_ * dUe)       # p_x = -U_e dU_e/dx (thin layer)
tw_ = 2.0
tauF_field = tw_ + np.concatenate([[0.0], np.cumsum(0.5 * (f_field[1:] + f_field[:-1]) * np.diff(yv))])
tau_code = SG.balance_stress(yv, u1, u0, vv_, dx_, "wall", tw=tw_, dpdx=Ue_ * dUe)
emit(f"A4m marched layer: max |tau_F(field) - sigma.balance_stress| = {float(np.max(np.abs(tauF_field - tau_code))):.3e}")
# A5 marched: one wall, stress changing sign (wall jet): field owner of every node
tauwj = 1.0 - 3.0 * yv + 0.5 * yv**2                       # changes sign inside the layer


def field_owner_nodes(yy, tau_by_wall, wall_pos, tw):
    """D85 item 4 on nodes, any number of walls: wall k is valid at node i if |tw_k| > 0 and the stress carried from
    wall k keeps the sign it has at wall k on every node from the wall to i; owner = nearest valid wall, else the
    nearest wall with |tw| > 0, else -1. tau_by_wall[k] is the stress as carried from wall k (nodes in y order)."""
    n = len(yy); own = np.full(n, -1)
    for i in range(n):
        dist = [abs(yy[i] - wp) for wp in wall_pos]
        valid = []
        for k, wp in enumerate(wall_pos):
            if abs(tw[k]) <= 0:
                continue
            j0 = int(np.argmin(np.abs(yy - wp)))
            seg = tau_by_wall[k][min(i, j0):max(i, j0) + 1]
            if np.all(np.sign(seg) == np.sign(tw[k])):
                valid.append(k)
        if valid:
            own[i] = min(valid, key=lambda k: dist[k])
        else:
            nz = [k for k in range(len(wall_pos)) if abs(tw[k]) > 0]
            own[i] = min(nz, key=lambda k: dist[k]) if nz else -1
    return own


own_field = field_owner_nodes(yv, [tauwj], [yv[0]], [tauwj[0]])
nvalid = int(np.cumprod(np.sign(tauwj) == np.sign(tauwj[0])).sum())
dw_code = yv - yv[0]                                     # sigma.march.geometry, lower='wall': dw = y - y[0] at every node
own_code = np.where(np.isfinite(dw_code), 0, -1)
emit(f"A5m one wall, stress with a sign change: valid nodes {nvalid} of {len(yv)}; field owner == march owner at "
     f"{int((own_field == own_code).sum())} of {len(yv)} nodes")
# two walls through the same general function, against the parallel driver (sample of the A5 profiles)
rng2 = np.random.default_rng(851); nb2 = 0
for _ in range(60):
    n = int(rng2.integers(20, 80)); y2 = np.linspace(0.0, float(rng2.uniform(0.5, 3.0)), n)
    tau2 = float(rng2.uniform(0.001, 0.05)) + float(rng2.uniform(-0.1, 0.1)) * y2
    of = field_owner_nodes(y2, [tau2, tau2], [y2[0], y2[-1]], [tau2[0], tau2[-1]])
    j0 = code_owner(y2, tau2)
    own_c = np.where(np.arange(n) <= j0, 0, 1)
    sc = np.where(np.sign(tau2[:-1]) * np.sign(tau2[1:]) < 0)[0]
    mask = np.ones(n, bool)
    if len(sc):
        mask[sc[0]:sc[0] + 2] = False                 # the two nodes at a crossing follow the numerical tie rule
    else:
        mask[np.argsort(np.abs(y2 - 0.5 * y2[-1]))[:2]] = False   # equidistant tie
    nb2 += int(np.any(of[mask] != own_c[mask]))
emit(f"A5g general field owner (continuum rule, ties excluded) vs sigma.parallel, two walls: 60 profiles, mismatches = {nb2}")


# item 9 and item 7a, transcribed from the derivation text, against sigma.edges and march.geometry's arrays
def pt_one_percent(yc, uc, Us, outward_up):
    dd_ = np.abs(uc - Us); im = int(np.argmax(dd_)); dm = dd_[im]
    idx = range(im, len(yc)) if outward_up else range(im, -1, -1)
    prev = im
    for j in idx:
        if dd_[j] < 0.01 * dm:
            return float(yc[prev] + (0.01 * dm - dd_[prev]) * (yc[j] - yc[prev]) / (dd_[j] - dd_[prev]))
        prev = j
    return float(yc[-1] if outward_up else yc[0])


def pt_layer(yc, uc, kind, Ulo, Uhi, th):
    cc = SG.CONST["c"]
    y1hi = pt_one_percent(yc, uc, Uhi, True)
    if kind == "wall":
        a = yc[0]; Yhi = a + cc * (y1hi - a); Ylo = None
        bm = yc - yc[0]; dw = yc - yc[0]
    elif kind == "symmetry":                 # mirrored chord: the axis is the interior extremum of U
        a = yc[0]; Yhi = a + cc * (y1hi - a); Ylo = None
        bm = np.maximum(Yhi + yc, 0.0); dw = np.full(len(yc), np.inf)
    else:                                    # two streams: anchor where U is halfway between the stream values
        gq = (uc - Ulo) / (Uhi - Ulo); a = float(np.interp(0.5, gq, yc))
        y1lo = pt_one_percent(yc, uc, Ulo, False)
        Yhi = a + cc * (y1hi - a); Ylo = a + cc * (y1lo - a)
        bm = np.maximum(yc - Ylo, 0.0); dw = np.full(len(yc), np.inf)
    bp = np.maximum(Yhi - yc, 0.0)                                       # item 7a: signed distance, clipped at 0
    l_pt = SG.length(dw, th, dw * 30.0 if kind == "wall" else dw, bm, bp, 1.0, 1.0)
    return (Ylo, Yhi), l_pt


def code_layer(yc, uc, kind, Ulo, Uhi, th):
    Ylo, Yhi = SG.edges(yc, uc, kind, Ulo, Uhi, SG.CONST["c"])
    n = len(yc)
    if kind == "wall":
        dw = yc - yc[0]; dwp = dw * 30.0; bm = dw
        bp = np.where(yc < Yhi, Yhi - yc, 0.0)
    else:
        dw = np.full(n, np.inf); dwp = dw
        bm = (Yhi + yc) if kind == "symmetry" else np.where(yc > Ylo, yc - Ylo, 0.0)
        bp = np.where(yc < Yhi, Yhi - yc, 0.0)
    return (Ylo, Yhi), SG.length(dw, th, dwp, bm, bp, 1.0, 1.0)


ywj = np.concatenate([[0.0], np.geomspace(0.2, 4e4, 399)])
xwj = (ywj - 800.0) / (5e3 - 800.0)
uwj = np.where(ywj < 800.0, (ywj / 800.0) ** (1 / 7), np.clip(1 - (np.maximum(xwj, 0) / 2.27) ** 1.5, 0, None) ** 2)
ysym = np.linspace(0.0, 6.0, 601); ymix = np.linspace(-0.6, 0.6, 601)
cases = [("boundary layer", "wall", np.linspace(0, 3, 601), lambda q: np.tanh(3.0 * q), 0.0, 1.0),
         ("wall jet", "wall", ywj, lambda q: uwj, 0.0, 0.0),
         ("wake", "symmetry", ysym, lambda q: 1 - 0.1 * np.clip(1 - (q / 2.27) ** 1.5, 0, None) ** 2, 0.0, 1.0),
         ("jet", "symmetry", ysym, lambda q: 0.2 + np.exp(-np.log(2) * q**2), 0.0, 0.2),
         ("mixing layer r 0.6", "stream", ymix, lambda q: 0.6 + 0.4 * 0.5 * (1 + np.tanh(q / 0.05)), 0.6, 1.0)]
for name, kind, yc, uf, Ulo, Uhi in cases:
    uc = uf(yc); th = np.clip(1.0 - yc / max(yc.max(), 1e-9), 0.0, None) if kind == "wall" else np.ones(len(yc))
    (a1_, b1_), lc = code_layer(yc, uc, kind, Ulo, Uhi, th)
    (a2_, b2_), lp = pt_layer(yc, uc, kind, Ulo, Uhi, th)
    de = max(abs(b1_ - b2_), 0.0 if a1_ is None else abs(a1_ - a2_))
    out_hi = yc >= b1_
    emit(f"A9  {name:18s}: edges |PT - sigma.edges| = {de:.3e}; max |l_PT - l_code| = {float(np.max(np.abs(lp - lc))):.3e};"
         f" l beyond the upper edge: max {float(np.max(lp[out_hi])) if out_hi.any() else 0.0:.1e} ({int(out_hi.sum())} nodes)")
# similarity rows: x_e = c x01, chord through the axis, item 7a
xi_ = np.linspace(0, 5, 1001); fG = np.exp(-np.log(2) * xi_**2) * (xi_ < 2.6)
jj = int(np.argmax(fG < 0.01)); x01 = float(np.interp(0.01, [fG[jj], fG[jj - 1]], [xi_[jj], xi_[jj - 1]]))
xe = SG.CONST["c"] * x01
lc = SG.length(np.full(1001, np.inf), np.ones(1001), np.full(1001, np.inf), xe + xi_, np.maximum(xe - xi_, 0.0), 1.0, 1.0)
lpt = SG.CONST["kappa"] * np.where(xi_ < xe, (xe + xi_) * (xe - xi_) / (2 * xe), 0.0)
emit(f"A9  similarity (plane)  : max |l_PT - l_code| = {float(np.max(np.abs(lpt - lc))):.3e}; l beyond x_e: "
     f"max {float(np.max(lc[xi_ >= xe])):.1e}")

# ------------------------------------------------------------------------------------------------ Part B
emit()
emit("PART B: T85.1, width functionals on measured states (data only, no solver)")
xg = np.linspace(0.0, 4.0, 4001)
cum = lambda gg, xx: np.concatenate([[0.0], np.cumsum(0.5 * (gg[1:] + gg[:-1]) * np.diff(xx))])


def blocks(path):
    b, cur = {}, None
    for line in open(path):
        if line.startswith("# eta"):
            cur = line.split()[-1]; b[cur] = []
        elif not line.startswith("#") and line.strip() and cur:
            b[cur].append([float(v) for v in line.split()])
    return {k: np.array(v) for k, v in b.items()}


def rfit(name, e):
    for line in open(DATA / "free_shear_agard" / "SHL30_roundjet.dat"):
        t = line.split()
        if t and t[0] == name and len(t) == 10:
            cc = [float(v) for v in t[1:9]]; A = float(t[9])
            return sum(ci * e**i for i, ci in enumerate(cc)) * np.exp(-A * e**2)
    raise KeyError(name)


pd = blocks(DATA / "free_shear_agard" / "SHL31_planejet.dat")
Upj = pd["U"]
f_pj = np.clip(np.interp(xg, Upj[:, 1], Upj[:, 2], right=0.0), 0.0, None)
eh = brentq(lambda e: rfit("U", e) - 0.5, 0.01, 0.2)
f_rj = np.clip(rfit("U", xg * eh), 0.0, None)
rows = list(csv.DictReader(open(DATA / "plane_wake_moser1998" / "fig4_mean_deficit.csv")))


def wake(case):
    wx = np.array([float(q["y_over_yhalf"]) for q in rows if q["case"] == case])
    wf = np.array([float(q["deficit_over_Us"]) for q in rows if q["case"] == case])
    o = np.argsort(wx)
    return np.clip(np.interp(xg, wx[o], wf[o] / wf[o][0], right=0.0), 0.0, None)


f_wk = wake("unforced"); f_wm = wake("weygandt_mehta")
f_ga = np.exp(-np.log(2.0) * xg**2)


def sim_stress(kind, f):
    """Exact similarity stress shape from the mean profile (thin-layer momentum, no closure)."""
    if kind == "plane_jet":
        return 0.5 * f * cum(f, xg)
    if kind == "round_jet":
        return np.where(xg > 0, f * cum(f * xg, xg) / np.maximum(xg, 1e-12), 0.0)
    return xg * f


def slope_max(f):
    m = (xg > 0.1) & (f > 0.02)
    cc = np.polyfit(xg[m], f[m], 8)
    return float(np.max(np.abs(np.polyval(np.polyder(cc), xg[m]))))


def widths(kind, f, axi):
    t = sim_stress(kind, f)
    W = np.sqrt(2 * np.trapezoid(t * xg, xg) / t.max()) if axi else np.trapezoid(t, xg) / t.max()
    th = np.sqrt(2 * np.trapezoid(f * (1 - f) * xg, xg)) if axi else np.trapezoid(f * (1 - f), xg)
    return dict(W=float(W), theta=float(th), d_om=1.0 / slope_max(f), y_half=1.0)


emit("B1  widths of one side, units y_1/2 (W: stress width int|tau|/max|tau|, r-weighted equivalent radius for the"
     " round jet; theta: int g(1-g), g the normalised velocity; d_om: Delta U / max|dU/dn|)")
WID = {}
for key, kind, f, axi, src in (("plane_jet", "plane_jet", f_pj, False, "SHL31 Gutmark & Wygnanski"),
                               ("round_jet", "round_jet", f_rj, True, "SHL30 Hussein, Capp & George fit"),
                               ("wake", "wake", f_wk, False, "Moser et al. unforced (fig 4)"),
                               ("wake_wm", "wake", f_wm, False, "Weygandt & Mehta (fig 4)"),
                               ("gauss_plane", "plane_jet", f_ga, False, "Gaussian, plane jet stress"),
                               ("gauss_round", "round_jet", f_ga, True, "Gaussian, round jet stress"),
                               ("gauss_wake", "wake", f_ga, False, "Gaussian, wake stress")):
    w = widths(kind, f, axi); WID[key] = w
    emit(f"B1  {key:12s} W {w['W']:.3f}  theta {w['theta']:.3f}  d_om {w['d_om']:.3f}   ({src})")
# mixing layer: erf profile (Mehta's erf column), temporal similarity stress ~ dU/dy; units delta_omega
sx = np.linspace(-4, 4, 8001); gml = 0.5 * (1 + erf(np.sqrt(np.pi) * sx)); gpml = np.gradient(gml, sx)
WML = dict(W=float(np.trapezoid(gpml, sx) / gpml.max()), theta=float(np.trapezoid(gml * (1 - gml), sx)),
           d_om=float(1 / gpml.max()))
emit(f"B1  mixing layer (erf, units delta_omega, whole layer = one stress lobe) W {WML['W']:.3f}  theta "
     f"{WML['theta']:.3f}  d_om {WML['d_om']:.3f}")
mh = []
for ln in open(DATA / "mixing_layer_mehta1991" / "SHL02_C02.dat"):
    t = ln.split()
    try:
        if len(t) == 9:
            mh.append([float(t[0]), float(t[1]), float(t[5])])
    except ValueError:
        pass
mh = np.array(mh)
o = np.argsort(mh[:, 0]); zt, Um, uvm = mh[o, 0], mh[o, 1], np.abs(mh[o, 2])
zz = np.linspace(zt.min(), zt.max(), 2001)
uvi = np.interp(zz, zt, uvm); Wmeas = np.trapezoid(uvi, zz) / uvi.max()      # units zeta; delta_omega = sqrt(pi) zeta
WML_meas = float(Wmeas / np.sqrt(np.pi))
emit(f"B1  mixing layer r 0.6 (Mehta SHL02 C02, measured u'v', stations pooled): W/delta_omega {WML_meas:.3f}")

# boundary layer: Schlatter & Orlu ZPG DNS, total stress tau+ = dU+/dy+ - uv+
emit("B2  ZPG boundary layer (data/bl_dns), units delta_99: W of the total stress (wall to delta_99), theta")
WBL = []
for pth in sorted((DATA / "bl_dns").glob("vel_*_dns.prof")):
    A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
    et, Up, uv_, dU = A[:, 0], A[:, 2], A[:, 6], A[:, 12]
    tau = dU - uv_; m = et <= 1.0
    W = float(np.trapezoid(tau[m], et[m]) / tau[m].max())
    Ue = float(np.interp(1.0, et, Up)); th = float(np.trapezoid((Up / Ue * (1 - Up / Ue))[m], et[m]))
    WBL.append((pth.stem.split("_")[1], W, th))
    emit(f"B2  Re_theta {pth.stem.split('_')[1]}: W {W:.3f}  theta {th:.4f}  tau/tau_w at 0.72 delta_99 "
         f"{float(np.interp(0.72, et, tau)):.3f}")

# needed edges: D64 (A80, first order), in units of y_1/2 (jets, wake) and delta_omega from the centre (mixing layer)
NEED = dict(plane_jet=(1.38, 1.45), round_jet=(2.04, 2.22), wake=(1.56, 2.75), mixing=(1.06, 1.43))
cP = SG.CONST["c"]
emit(f"B3  needed edges (D64, A80): {NEED}; boundary layer: today's Y = c delta_99, c = {cP}, taken with a +-10% "
     "tolerance (A85.B3)")


def iv(lo, hi, w):
    return (lo / w, hi / w)


def span(lohi, ws):
    """Most permissive interval of c = Y/w over the width estimates ws (measured shapes and their Gaussian/erf forms)."""
    return (lohi[0] / max(ws), lohi[1] / min(ws))


def report(name, wkey):
    ivs = {}
    ivs["plane_jet"] = span(NEED["plane_jet"], [WID["plane_jet"][wkey], WID["gauss_plane"][wkey]])
    ivs["round_jet"] = span(NEED["round_jet"], [WID["round_jet"][wkey], WID["gauss_round"][wkey]])
    ivs["wake"] = span(NEED["wake"], [WID["wake"][wkey], WID["wake_wm"][wkey], WID["gauss_wake"][wkey]])
    ivs["mixing"] = span(NEED["mixing"], [WML[wkey]] + ([WML_meas] if wkey == "W" else []))
    if wkey in ("W", "theta"):
        bl = [q[1] if wkey == "W" else q[2] for q in WBL]
        ivs["boundary_layer"] = (0.9 * cP / max(bl), 1.1 * cP / min(bl))
    free = [ivs[k] for k in ("plane_jet", "round_jet", "wake", "mixing")]
    lo_f, hi_f = max(q[0] for q in free), min(q[1] for q in free)
    emit(f"B4  {name}: " + "  ".join(f"{k} {v[0]:.3f}-{v[1]:.3f}" for k, v in ivs.items()))
    emit(f"B4  {name}: free-shear common interval {'EMPTY' if lo_f > hi_f else f'{lo_f:.3f}-{hi_f:.3f}'}"
         f" (gap ratio {lo_f / hi_f:.3f})")
    if "boundary_layer" in ivs:
        allv = free + [ivs["boundary_layer"]]
        lo_a, hi_a = max(q[0] for q in allv), min(q[1] for q in allv)
        emit(f"B4  {name}: with the boundary layer, common interval {'EMPTY' if lo_a > hi_a else f'{lo_a:.3f}-{hi_a:.3f}'}"
             f" (gap ratio {lo_a / hi_a:.3f})")
    return ivs


report("stress width W", "W")
report("momentum width theta", "theta")
report("vorticity thickness d_om", "d_om")
emit(f"B4  half-width y_1/2: plane_jet {NEED['plane_jet'][0]:.3f}-{NEED['plane_jet'][1]:.3f}  round_jet "
     f"{NEED['round_jet'][0]:.3f}-{NEED['round_jet'][1]:.3f}: free-shear common interval EMPTY (prior art: two constants)")
emit("B4  vorticity thickness of a wall layer: Delta U / (tau_w/nu) = Re_tau^-1 delta x U_e+ (viscous): no finite c")

# measured-length alternative for the jet pair (spread of the first-order mapping)
kap, q_ = SG.CONST["kappa"], SG.CONST["q"]


def ypoint(xx, ll, axi):
    f = lambda Yv: kap * (Yv**2 - xx**2) / (2 * Yv) * ((xx / Yv) ** q_ if axi else 1.0) - ll
    return brentq(f, xx + 1e-6, 50.0)


uvp = pd["u'v'"]
cpl = np.polyfit(Upj[:, 1][(Upj[:, 1] > 0.1) & (Upj[:, 1] < 1.8)], Upj[:, 2][(Upj[:, 1] > 0.1) & (Upj[:, 1] < 1.8)], 5)
fine = np.linspace(0, 3, 30001)
dUr = np.interp(np.linspace(0.3, 1.3, 6), fine, np.gradient(rfit("U", fine * eh), fine))
emit("B5  needed edge from the measured length l = sqrt(-uv)/|dU/dy| at single points (units y_1/2):")
for k, xx in enumerate(np.linspace(0.3, 1.3, 6)):
    lpj = np.sqrt(abs(np.interp(xx, uvp[:, 1], uvp[:, 2]))) / abs(np.polyval(np.polyder(cpl), xx))
    lrj = np.sqrt(abs(rfit("uv", xx * eh))) / abs(dUr[k])
    Yp, Yr, Yr0 = ypoint(xx, lpj, False), ypoint(xx, lrj, True), ypoint(xx, lrj, False)
    emit(f"B5  xi {xx:.1f}: plane Y {Yp:.3f}; round Y {Yr:.3f} (with (r/Y)^q), {Yr0:.3f} (without); "
         f"ratio round/plane {Yr / Yp:.3f} / {Yr0 / Yp:.3f}; stress-width ratio {WID['round_jet']['W'] / WID['plane_jet']['W']:.3f}")

# B6: the boundary-layer edge a free-shear-compatible c would give, and the measured stress there (closure-free)
Ycore = [ypoint(xx, np.sqrt(abs(np.interp(xx, uvp[:, 1], uvp[:, 2]))) / abs(np.polyval(np.polyder(cpl), xx)), False)
         for xx in (0.5, 0.7, 0.9)]
cmax_a80 = NEED["plane_jet"][1] / min(WID["plane_jet"]["W"], WID["gauss_plane"]["W"])
cmax_b5 = max(Ycore) / min(WID["plane_jet"]["W"], WID["gauss_plane"]["W"])
emit(f"B6  largest c the plane jet admits (stress width): {cmax_a80:.3f} (A80 mapping), {cmax_b5:.3f} (B5, core xi 0.5-0.9)")
for cm, lab in ((cmax_a80, "A80"), (cmax_b5, "B5")):
    vals = []
    for pth in sorted((DATA / "bl_dns").glob("vel_*_dns.prof")):
        A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
        et, uv_, dU = A[:, 0], A[:, 6], A[:, 12]
        tau = dU - uv_; m = et <= 1.0
        Wb = float(np.trapezoid(tau[m], et[m]) / tau[m].max())
        vals.append((cm * Wb, float(np.interp(cm * Wb, et, tau))))
    emit(f"B6  ZPG DNS, c = {cm:.3f} ({lab}): edge Y/delta_99 {min(v[0] for v in vals):.3f}-{max(v[0] for v in vals):.3f};"
         f" measured tau/tau_w at that edge {min(v[1] for v in vals):.3f}-{max(v[1] for v in vals):.3f} (today's edge 1.118)")

# ---------------------------------------------------------------- Part B, revision 1 (judge findings 8, 9)
emit()
emit("PART B, revision 1: B6 over the whole B5 range, further conventions (judge findings 8, 9)")
Yall = [ypoint(xx, np.sqrt(abs(np.interp(xx, uvp[:, 1], uvp[:, 2]))) / abs(np.polyval(np.polyder(cpl), xx)), False)
        for xx in np.linspace(0.3, 1.3, 6)]
cmax_all = max(Yall) / min(WID["plane_jet"]["W"], WID["gauss_plane"]["W"])
vals = []
for pth in sorted((DATA / "bl_dns").glob("vel_*_dns.prof")):
    A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
    et, uv_, dU = A[:, 0], A[:, 6], A[:, 12]
    tau = dU - uv_; m = et <= 1.0
    Wb = float(np.trapezoid(tau[m], et[m]) / tau[m].max())
    vals.append((cmax_all * Wb, float(np.interp(cmax_all * Wb, et, tau))))
emit(f"B6r largest c the plane jet admits over B5's whole range (xi 0.3-1.3): {cmax_all:.3f}; ZPG edge Y/delta_99 "
     f"{min(v[0] for v in vals):.3f}-{max(v[0] for v in vals):.3f}; DNS tau/tau_w there {min(v[1] for v in vals):.3f}-"
     f"{max(v[1] for v in vals):.3f}; ratio to the boundary layer's lower c bound (A85.B3) "
     f"{0.9 * cP / max(q[1] for q in WBL) / cmax_all:.3f}")
# B7 conventions
WBLr = []
for pth in sorted((DATA / "bl_dns").glob("vel_*_dns.prof")):
    A = np.array([[float(v) for v in ln.split()] for ln in open(pth) if ln.strip() and not ln.startswith("%")])
    et, uv_ = A[:, 0], -A[:, 6]; m = et <= 1.0
    WBLr.append(float(np.trapezoid(uv_[m], et[m]) / uv_[m].max()))
emit(f"B7  BL Reynolds-stress-only width: {min(WBLr):.3f}-{max(WBLr):.3f} delta_99 -> c {0.9 * cP / max(WBLr):.3f}-"
     f"{1.1 * cP / min(WBLr):.3f} (plane jet {NEED['plane_jet'][0] / max(WID['plane_jet']['W'], WID['gauss_plane']['W']):.3f}-"
     f"{NEED['plane_jet'][1] / min(WID['plane_jet']['W'], WID['gauss_plane']['W']):.3f})")
trj = sim_stress("round_jet", f_rj); Wrp = float(np.trapezoid(trj, xg) / trj.max())
emit(f"B7  round jet, planar (not r-weighted) stress width {Wrp:.3f}: c {NEED['round_jet'][0] / Wrp:.3f}-{NEED['round_jet'][1] / Wrp:.3f}")
Wh = [0.5 * WML["W"], 0.5 * WML_meas]
emit(f"B7  mixing layer, one-sided lobe (half the layer) width {min(Wh):.3f}-{max(Wh):.3f} delta_om: c "
     f"{NEED['mixing'][0] / max(Wh):.3f}-{NEED['mixing'][1] / min(Wh):.3f}")
tpj = sim_stress("plane_jet", f_pj); xm = float(xg[np.argmax(tpj)])
emit(f"B7  anchor at the lobe's stress maximum: plane jet (max at xi {xm:.3f}) c "
     f"{(NEED['plane_jet'][0] - xm) / WID['plane_jet']['W']:.3f}-{(NEED['plane_jet'][1] - xm) / WID['plane_jet']['W']:.3f};"
     f" mixing layer (max at the centre) c {NEED['mixing'][0] / max(WML['W'], WML_meas):.3f}-{NEED['mixing'][1] / min(WML['W'], WML_meas):.3f};"
     f" ZPG (max at the wall) c {0.9 * cP / max(q[1] for q in WBL):.3f}-{1.1 * cP / min(q[1] for q in WBL):.3f}")

# T85.2 (rev 1): backward-facing step, measured length at the stress peak against PT's two readings (data only)
emit()
emit("T85.2 backward-facing step (Driver & Seegmiller 1985, alpha 0): measured l = sqrt(-uv)/|dU/dy| at the -uv peak,"
     " against kappa d (reading B) and kappa H(d, Y - d) (reading A), Y = c x item 9's 1% point of max|U - U_e|;"
     " rev 2: d = distance to the connected lower wall (floor, step face, upstream wall)")
rowsb = [r for r in csv.DictReader(ln for ln in open(DATA / "backstep_driver1985_profiles" / "profiles_alpha0.csv")
                                   if not ln.startswith("#"))]
for stn in sorted(set(int(r["station"]) for r in rowsb)):
    rr_ = [r for r in rowsb if int(r["station"]) == stn]
    xH = float(rr_[0]["x_H"]); Ue = float(rr_[0]["Ue_Uref"])
    if xH < 0.5 or xH > 12:
        continue
    yb = np.array([float(r["y_H"]) for r in rr_]); Ub = np.array([float(r["U"]) for r in rr_])
    uvb = np.array([float(r["uv"]) for r in rr_]); o = np.argsort(yb); yb, Ub, uvb = yb[o], Ub[o], uvb[o]
    dUb = np.gradient(Ub, yb); i = int(np.argmax(-uvb))
    lm = float(np.sqrt(max(-uvb[i], 0.0)) / abs(dUb[i]))
    dfc = np.abs(Ub - Ue); im = int(np.argmax(dfc))            # item 9: 1% of max |U - U_s| outward from its maximum
    js = [k for k in range(im, len(yb)) if dfc[k] < 0.01 * dfc[im]]
    j = js[0] if js else len(yb) - 1
    db = yb[i]
    if xH > 0:                                                 # rev 2: distance to the connected lower wall
        db = min(yb[i], xH if yb[i] <= 1.0 else float(np.hypot(xH, yb[i] - 1.0)))
    Yb = cP * yb[j]; Hb = db * (Yb - db) / Yb if Yb > db else 0.0
    emit(f"T85.2 x/H {xH:4.1f}: peak y/H {db:.2f}; l/H measured {lm:.3f}; reading B kappa d {kap * db:.3f} "
         f"(ratio {lm / (kap * db):.2f}); reading A kappa H {kap * Hb:.3f} (ratio {lm / (kap * Hb):.2f})")

# T85.3 (rev 2 amendment, referee addition): tau_hat = |tau_F|/|tau_w| at the step's -uv peak, tau_F the A85.2 ray traction
emit()
emit("T85.3 step: A85.2 traction tau_F = tau_w + int (U U_x + V U_y + p_x) dy from the floor (U_x: central differences"
     " between LDV stations; p_x from the step-side wall C_p; tau_w = C_f/2; units U_ref^2), at the -uv peak")
rdb = lambda f: [r for r in csv.DictReader(ln for ln in open(DATA / "backstep_driver1985_profiles" / f) if not ln.startswith("#"))]
cfr = [r for r in rdb("cf_table3.csv") if r["roof_angle_deg"] == "0"]
cpr = [r for r in rdb("cp_table2.csv") if r["roof_angle_deg"] == "0" and r["wall"] == "step_side"]
xcf = np.array([float(r["x_H"]) for r in cfr]); vcf = np.array([float(r["Cf"]) for r in cfr]); o = np.argsort(xcf)
xcf, vcf = xcf[o], vcf[o]
xcp = np.array([float(r["x_H"]) for r in cpr]); vcp = np.array([float(r["Cp"]) for r in cpr]); o = np.argsort(xcp)
xcp, vcp = xcp[o], vcp[o]
stb = {}
for r in rowsb:
    stb.setdefault(float(r["x_H"]), []).append(r)
xsb = sorted(stb); yg = np.linspace(0.02, 3.0, 300); PB = {}
for xq in xsb:
    rr_ = stb[xq]; yy_ = np.array([float(r["y_H"]) for r in rr_]); o = np.argsort(yy_)
    PB[xq] = {k: np.interp(yg, yy_[o], np.array([float(r[k]) for r in rr_])[o]) for k in ("U", "V", "uv")}
for k, xq in enumerate(xsb):
    if xq < 1 or xq > 4.5:
        continue
    xm_, xp_ = xsb[k - 1], xsb[k + 1]
    Uq, Vq = PB[xq]["U"], PB[xq]["V"]
    Ux = (PB[xp_]["U"] - PB[xm_]["U"]) / (xp_ - xm_); Uy = np.gradient(Uq, yg)
    px = 0.5 * float(np.interp(xq, xcp, np.gradient(vcp, xcp)))
    fq = Uq * Ux + Vq * Uy + px
    twq = 0.5 * float(np.interp(xq, xcf, vcf))
    tF = twq + fq[0] * yg[0] + np.concatenate([[0.0], np.cumsum(0.5 * (fq[1:] + fq[:-1]) * np.diff(yg))])
    i = int(np.argmax(-PB[xq]["uv"]))
    emit(f"T85.3 x/H {xq:3.1f}: tau_w {twq:+.5f}; peak y/H {yg[i]:.2f}; tau_F {tF[i]:+.5f}; measured -uv {-PB[xq]['uv'][i]:.5f};"
         f" tau_hat {abs(tF[i]) / max(abs(twq), 1e-12):.1f}")

(Path(__file__).with_suffix(".log")).write_text("\n".join(out) + "\n")
