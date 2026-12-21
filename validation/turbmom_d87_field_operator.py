"""D87 check script (reports/turbmom_derivations.md, D87): the Principle as one complete 2-D/3-D field operator (PT2).
Paper checks only. No solver is run on the rule; the operator is evaluated on given (prescribed) states.

Part E (exact algebra; sympy and float identities):
  E1  2-D incompressible: sigma1 + sigma2 = max(|S|, |omega|), sigma1 - sigma2 = min(|S|, |omega|) for A = grad U
  E2  3-D incompressible irrotational strain: g = (sigma1 - sigma2)/(sigma1 + sigma2) <= 1/3
  E3  thin-layer tilt: with v_x = 0, the right singular vector makes the angle theta with the cross-layer normal,
      cos(2 theta) = g
  E4  float: sqrt(2 S:S) == |dU/dy| and g == 1.0 bit for bit for A = (dU/dy) e_x e_y
  E5  sharp convex corner as the fillet limit: the wall term of the area-weighted traction drops out
  E6  adding a bound never lengthens: H(a, b, c) <= H(a, b)
Part R (reductions on 1-D chords, bit for bit):
  R1  the 26 parallel rows (23 PAR on rans1d.grid + 3 KKH): PT2 assembled on the chord against the driver's inputs
  R2  one marched profile per layer type: PT2 against sigma.edges(anchor='lobe') and march.geometry's arrays, with a
      model-stress forcing f so the momentum-quiet test is exercised (rev 1)
  R2f the three W2 columns at eps 0.04 with the physical thin-layer f, against the lobe march (rev 1)
  W4  nearest-root tie rule (root tree built in other orders, tie count, no-rule control) and sensitivity to g*
  W4b the selection rule on a lattice of roots with exact ties, against the no-rule control (rev 2)
  C1  corners from the continuum geometry against mesh vertices as corners on a faceted cylinder (rev 2)
Part W (2-D evaluator on prescribed fields):
  W1  2-D extrusions of a two-wall channel and of a Couette-Poiseuille flow: every column against the 1-D PT2
  W2  thin layers (wake in co-flow, flat-plate layer, mixing layer r 0.6), eps = dDelta/dx at three values:
      2-D column against the 1-D chord evaluation at the same station
  (streams: not shear-dominated, g < g*, and momentum-quiet, |t.f| <= 1% of the chord maximum, over >= 2 samples)
  W3  a synthetic step (sharp lip, two wall components, reversed flow, vortex core, irrotational core):
      well-posedness (finite, >= 0, order-independent), counts per rule, and the ordering l_PT2 <= l_B
    python validation/turbmom_d87_field_operator.py -> .log
"""
import sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.spatial import cKDTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import sigma as SG  # noqa: E402  (closure function, edges and lobe anchor only; no driver is called)
from turbmom import rans1d  # noqa: E402  (grid function only)

out = []
INF = np.inf
C = SG.CONST
GSTAR = 2.0 / 3.0                      # root threshold (chosen inside the derived admissible interval (1/3, 1))


def emit(s=""):
    out.append(s)
    print(s, flush=True)


# ================================================================================================ Part E
emit("PART E: exact consequences")
a, s_, r_ = sp.symbols("a s r", real=True)
A2 = sp.Matrix([[a, s_ + r_], [s_ - r_, -a]])              # traceless 2-D gradient: strain (a, s), rotation r
S2 = (A2 + A2.T) / 2
Snorm2 = sp.expand(2 * sum(S2[i, j] ** 2 for i in range(2) for j in range(2)))   # |S|^2 = 2 S:S
om2 = sp.expand((A2[1, 0] - A2[0, 1]) ** 2)                                          # |omega|^2
trAtA = sp.expand((A2.T * A2).trace())
detA = sp.expand(A2.det())
emit(f"E1  |S|^2 = {Snorm2}, |omega|^2 = {om2}")
emit(f"E1  sigma1^2 + sigma2^2 - (|S|^2 + |omega|^2)/2 = {sp.simplify(trAtA - (Snorm2 + om2) / 2)}")
emit(f"E1  (sigma1 sigma2)^2 - ((|S|^2 - |omega|^2)/4)^2 = {sp.simplify(detA**2 - ((Snorm2 - om2) / 4) ** 2)}")
emit("E1  hence (sigma1 +- sigma2)^2 = (|S|^2 + |omega|^2)/2 +- ||S|^2 - |omega|^2|/2 = max^2 / min^2")
rng = np.random.default_rng(871)
worst = 0.0
for _ in range(100000):
    aa, ss, rr = rng.normal(size=3) * 10.0 ** rng.uniform(-3, 3, size=3)
    M = np.array([[aa, ss + rr], [ss - rr, -aa]])
    sv = np.linalg.svd(M, compute_uv=False)
    Sn = np.sqrt(4 * (aa**2 + ss**2)); On = 2 * abs(rr)
    worst = max(worst, abs(sv[0] + sv[1] - max(Sn, On)) / sv[0], abs(sv[0] - sv[1] - min(Sn, On)) / sv[0])
emit(f"E1  numeric, 1e5 random traceless 2x2: max relative residual of both identities = {worst:.2e}")

# E2: 3-D irrotational incompressible strain
lam1, lam2 = sp.symbols("lambda1 lambda2", real=True)
gfam = sp.Rational(2 - 1, 2 + 1)
emit(f"E2  family diag(2, -1, -1): g = {gfam}; diag(1, -1, 0): g = 0")
gmax = 0.0
for _ in range(200000):
    Mq = rng.normal(size=(3, 3)); Mq = 0.5 * (Mq + Mq.T); Mq -= np.trace(Mq) / 3 * np.eye(3)
    sv = np.linalg.svd(Mq, compute_uv=False)
    gmax = max(gmax, (sv[0] - sv[1]) / (sv[0] + sv[1]))
emit(f"E2  numeric, 2e5 random symmetric traceless 3x3: max g = {gmax:.12f} (bound 1/3 = {1/3:.12f})")
Msh = np.array([[0.0, 1.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
_, svs, Vt = np.linalg.svd(Msh)
emit(f"E2  pure shear 3x3: g = {(svs[0] - svs[1]) / (svs[0] + svs[1]):.1f}; right singular vector = {np.abs(Vt[0]).tolist()}")

# E3: thin-layer tilt (v_x = 0)
worst = 0.0
for _ in range(20000):
    ux, uy = rng.normal(size=2)
    M = np.array([[ux, uy], [0.0, -ux]])
    _, sv, Vt = np.linalg.svd(M)
    th = np.arccos(min(abs(Vt[0][1]), 1.0))
    g = (sv[0] - sv[1]) / (sv[0] + sv[1])
    worst = max(worst, abs(np.cos(2 * th) - g))
emit(f"E3  A = [[u_x, u_y], [0, -u_x]]: max |cos 2theta - g| over 2e4 samples = {worst:.2e}")
emit(f"E3  largest tilt of a root (g >= g* = {GSTAR:.4f}): theta* = arccos(g*)/2 = {np.degrees(np.arccos(GSTAR) / 2):.2f} deg, "
     f"1/cos theta* - 1 = {1 / np.cos(np.arccos(GSTAR) / 2) - 1:.4f}")

# E4: float identity on parallel gradients. It holds bit for bit only for 2*sqrt(DBL_MIN) <= |dU/dy| <= sqrt(DBL_MAX)
# (about 2.98e-154 to 1.34e154): below that range (b/2)**2 is subnormal and the identity fails in plain IEEE arithmetic
# (judge/machine_verdicts_d87_d70_r86.md, 2026-12-21). The draw is restricted to that range, so the count does not depend
# on which samples a CPU class happens to draw. Below the range one fixed value is shown.
LO, HI = 2.0 * np.sqrt(np.finfo(float).tiny), np.sqrt(np.finfo(float).max)


def e4_parts(b):
    Ag = np.array([[0.0, b], [0.0, 0.0]])
    Sg = 0.5 * (Ag + Ag.T)
    Sn = np.sqrt(2.0 * np.sum(Sg * Sg)); On = abs(Ag[1, 0] - Ag[0, 1])
    gg = 0.0 if max(Sn, On) == 0.0 else min(Sn, On) / max(Sn, On)
    return Sn, gg


bad_s = bad_g = 0
draw = rng.normal(size=500000) * 10.0 ** rng.uniform(-150, 150, size=500000)
draw = draw[(np.abs(draw) >= LO) & (np.abs(draw) <= HI)]
for b in np.concatenate([draw, [0.0, -0.0, 1.0, -3.0, LO, -LO, HI]]):
    Sn, gg = e4_parts(b)
    bad_s += int(Sn != abs(b))
    bad_g += int(gg != (1.0 if b != 0.0 else 0.0))
emit(f"E4  random dU/dy with 2 sqrt(DBL_MIN) <= |dU/dy| <= sqrt(DBL_MAX), plus the two ends: sqrt(2 S:S) != |dU/dy| in {bad_s}; "
     f"g != 1 (0 at dU/dy = 0) in {bad_g}")
Sn_lo, g_lo = e4_parts(2.8248311357003794e-154)
_, g_4 = e4_parts(4e-162)
emit(f"E4  below the range (subnormal (b/2)^2): dU/dy = 2.8248e-154 gives sqrt(2 S:S)/|dU/dy| - 1 = {Sn_lo / 2.8248311357003794e-154 - 1:.1e}; "
     f"g at 4e-162 = {g_4:.2f} (still >= g* = 2/3)")

# E5: fillet limit
eps, d_, tw_, f0, f1 = sp.symbols("epsilon d tau_w f0 f1", positive=True)
sv_ = sp.symbols("s", positive=True)
fs = f0 + f1 * sv_
tauF = (eps * tw_ + sp.integrate((eps + sv_) * fs, (sv_, 0, d_))) / (eps + d_)
lim = sp.simplify(sp.limit(tauF, eps, 0))
emit(f"E5  fillet radius eps, area weight a(s) = (eps + s)/eps: lim tau_F = {lim}; "
     f"minus (1/d) int_0^d s f ds = {sp.simplify(lim - sp.integrate(sv_ * fs, (sv_, 0, d_)) / d_)}")
emit(f"E5  flat wall (a = 1): tau_F = tau_w + int f ds = {sp.simplify(tw_ + sp.integrate(fs, (sv_, 0, d_)))}")

# E6: adding a bound
b1, b2, b3 = sp.symbols("b1 b2 b3", positive=True)
Hab = 1 / (1 / b1 + 1 / b2); Habc = 1 / (1 / b1 + 1 / b2 + 1 / b3)
emit(f"E6  H(b1, b2) - H(b1, b2, b3) = {sp.factor(sp.simplify(Hab - Habc))} (> 0)")

# ================================================================================================ chord rule (D87 items 5', 7a', 9'')


def runs_of(mask, min_len):
    """Maximal runs of True of at least min_len samples, as inclusive (i0, i1)."""
    rr = []; i = 0; n = len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j + 1 < n and mask[j + 1]:
                j += 1
            if j - i + 1 >= min_len:
                rr.append((i, j))
            i = j + 1
        else:
            i += 1
    return rr


def chord_bounds(sc, uc, gc, end_lo, end_hi, k0, kinematic=True, sig=None, fc=None, gstar=GSTAR, sigref=None):
    """One sampled chord (positions sc increasing, uc = U.t, gc = g), the point at index k0.
    end types: 'wall' | 'stream' | 'mirror' | 'periodic'. kinematic=False is reading B (streams only by end type).
    Returns (bm, bp, info): distances to the chord bounds below and above x (inf: none; 0: x beyond an edge), or
    (None, None, info) when the chord carries no layer (l = 0)."""
    n = len(sc)
    root = gc >= gstar
    if sig is not None:                                         # noise floor (numerical): sigma1 <= 1e-9 x the domain
        root &= sig > 1e-9 * (np.max(sig) if sigref is None else sigref)   # max (sigref; a 1-D chord is its domain)
    stream = np.zeros(n, bool)
    if kinematic:
        # a stream: not shear-dominated (g < g*) and momentum-quiet (|t.f| <= 1% of its chord maximum), over a
        # stretch of positive length (>= 2 samples, numerical)
        fa = np.zeros(n) if fc is None else np.abs(np.asarray(fc, float))
        quiet = fa <= 0.01 * np.max(fa) if np.max(fa) > 0 else np.ones(n, bool)
        for i0, i1 in runs_of(~root & quiet, 2):
            stream[i0:i1 + 1] = True
        # a layer whose velocity variation is at most 1% of the chord's largest layer variation is part of the stream,
        # unless it touches a wall or mirror end of the chord (a layer on a wall is never a stream; D87 section 12)
        Ls = runs_of(~stream, 1)
        dv = [float(np.max(uc[L[0]:L[1] + 1]) - np.min(uc[L[0]:L[1] + 1])) for L in Ls]
        if Ls and max(dv) > 0:
            for L, v_ in zip(Ls, dv):
                if v_ <= 0.01 * max(dv) and not (L[0] == 0 and end_lo in ("wall", "mirror")) \
                        and not (L[1] == n - 1 and end_hi in ("wall", "mirror")):
                    stream[L[0]:L[1] + 1] = True
    layers = [L for L in runs_of(~stream, 1) if root[L[0]:L[1] + 1].any()]
    if not layers:
        return None, None, "no layer"

    def dist(L):
        return 0 if L[0] <= k0 <= L[1] else min(abs(k0 - L[0]), abs(k0 - L[1]))
    i0, i1 = min(layers, key=lambda L: (dist(L), L[0]))
    # each side of the layer: (faces a stream?, far index of the stream, end type)
    if i0 > 0:
        lo = ("stream", min(j for j in range(i0) if all(stream[j:i0])))
    else:
        lo = (end_lo, 0)
    if i1 < n - 1:
        hi = ("stream", max(j for j in range(i1 + 1, n) if all(stream[i1 + 1:j + 1])))
    else:
        hi = (end_hi, n - 1)
    # a mirror end takes the type of the image of the opposite side (exact for a chord normal to the mirror)
    lo_t, hi_t = lo[0], hi[0]
    if lo_t == "mirror":
        lo_t = "mirror_" + hi_t
    if hi_t == "mirror":
        hi_t = "mirror_" + lo_t
    j0, j1 = lo[1], hi[1]
    ss = sc[j0:j1 + 1]; uu = uc[j0:j1 + 1]; kx = k0 - j0; sx = sc[k0]
    lo_s = lo_t == "stream"; hi_s = hi_t == "stream"
    if hi_s and lo_s:
        Ylo, Yhi = SG.edges(ss, uu, "stream", uu[0], uu[-1], C["c"], anchor="lobe")
        bm = sx - Ylo if sx > Ylo else 0.0
        bp = Yhi - sx if sx < Yhi else 0.0
        return bm, bp, "two streams"
    if hi_s:
        kind = "symmetry" if lo_t == "mirror_stream" else "wall"
        _, Yhi = SG.edges(ss, uu, kind, 0.0, uu[-1], C["c"], anchor="lobe")
        bp = Yhi - sx if sx < Yhi else 0.0
        bm = (Yhi + (sx - ss[0])) if kind == "symmetry" else INF
        return bm, bp, "upper stream" + (" (mirror)" if kind == "symmetry" else "")
    if lo_s:                                                   # flip the chord: the code's upper side faces the stream
        kind = "symmetry" if hi_t == "mirror_stream" else "wall"
        _, Yf = SG.edges(-ss[::-1], uu[::-1], kind, 0.0, uu[0], C["c"], anchor="lobe")
        Ylo = -Yf
        bm = sx - Ylo if sx > Ylo else 0.0
        bp = (-Ylo + (ss[-1] - sx)) if kind == "symmetry" else INF
        return bm, bp, "lower stream" + (" (mirror)" if kind == "symmetry" else "")
    _ = kx
    return INF, INF, "no stream"


def pt2_length(d_o, th, dwp, Jo, bm_ch, bp_ch, Jb=1.0):
    """Item 7 with the bounds of item 5': H over (owner wall d_o, chord bounds); l = 0 where no bound exists."""
    if bm_ch is None:
        return 0.0
    if np.isfinite(d_o) and np.isfinite(bm_ch):
        bm = float(SG.H(d_o, bm_ch))
    else:
        bm = d_o if np.isfinite(d_o) else bm_ch
    bp = bp_ch
    if not (np.isfinite(bm) or np.isfinite(bp) or np.isfinite(d_o)):
        return 0.0
    return float(SG.length(np.array([d_o]), np.array([th]), np.array([dwp]), np.array([bm]), np.array([bp]),
                           Jo, Jb)[0])


def g_of(A):
    """Conditioning g = (sigma1 - sigma2)/(sigma1 + sigma2) of the right singular vector; 0 where A = 0."""
    sv = np.linalg.svd(A, compute_uv=False)
    return 0.0 if sv[0] == 0.0 else (sv[0] - sv[1]) / (sv[0] + sv[1])


def g_1d(uy):
    return np.array([g_of(np.array([[0.0, q], [0.0, 0.0]])) for q in uy])


# ================================================================================================ Part R
emit()
emit("PART R: reductions on 1-D chords")


def field_owner_nodes(yy, tau_by_wall, wall_pos, tw):
    """D85 item 4 (unchanged in D87): valid = |tw| > 0 and the carried stress keeps the wall's sign on the whole
    segment; owner = nearest valid, else nearest with |tw| > 0, else -1. Equidistant: the wall with the smaller
    foot coordinate (D87 tie rule, numerical)."""
    n = len(yy); own = np.full(n, -1)
    twmax = max(abs(t) for t in tw)
    nz = [k for k in range(len(wall_pos)) if abs(tw[k]) > 1e-9 * twmax]
    for i in range(n):
        dist = [abs(yy[i] - wp) for wp in wall_pos]
        valid = []
        for k in nz:
            j0 = int(np.argmin(np.abs(yy - wall_pos[k])))
            seg = tau_by_wall[k][min(i, j0):max(i, j0) + 1]
            if np.all(np.sign(seg) == np.sign(tw[k])):
                valid.append(k)
        pool = valid if valid else nz
        own[i] = min(pool, key=lambda k: (dist[k], wall_pos[k])) if pool else -1
    return own


def code_parallel(y, tau, nu, upper, r):
    """Transcription of sigma.parallel's preamble (sigma.py:534-557, closure 'principle', options off)."""
    n = len(y); m = np.ones(n) if r is None else np.asarray(r, float)
    tw_lo = abs(tau[0])
    if upper == "wall":
        tw_hi = abs(tau[-1])
        if tw_hi <= 1e-9 * tw_lo:
            j0 = n - 1
        else:
            scx = np.where(np.sign(tau[:-1]) * np.sign(tau[1:]) < 0)[0]
            j0 = int(scx[0] + (abs(tau[scx[0] + 1]) < abs(tau[scx[0]]))) if len(scx) else int(np.argmin(np.abs(y - 0.5 * y[-1])))
        lower = np.arange(n) <= j0
        dw = np.where(lower, y - y[0], y[-1] - y); tw = np.where(lower, tw_lo, tw_hi)
    else:
        lower = np.ones(n, bool); j0 = n - 1
        dw = y - y[0]; tw = np.full(n, tw_lo)
    tw = np.maximum(tw, 1e-300)
    dwp = dw * np.sqrt(tw) / nu
    th = np.abs(tau) / tw
    rw = 1.0 if r is None else (np.where(lower, m / m[0], m / m[-1]) if upper == "wall" else m / m[0])
    return SG.length(dw, th, dwp, dw, INF, rw, rw), lower


def pt2_parallel(y, tau, nu, upper, r):
    """PT2 on the 1-D chord of a parallel row, from its field definitions (owner, traction, area Jacobian, chord)."""
    n = len(y)
    walls = [y[0]] + ([y[-1]] if upper == "wall" else [])
    tws = [tau[0]] + ([tau[-1]] if upper == "wall" else [])
    own = field_owner_nodes(y, [tau] * len(walls), walls, tws)
    # numerical tie rules for 1-D nodes (D85 item 4, copied from the driver): the node past a sign change joins
    # the lower wall if its |tau| is the smaller
    if upper == "wall" and abs(tau[-1]) > 1e-9 * abs(tau[0]):
        scx = np.where(np.sign(tau[:-1]) * np.sign(tau[1:]) < 0)[0]
        if len(scx):
            k = scx[0] + 1
            own[k] = 0 if abs(tau[k]) < abs(tau[scx[0]]) else 1
    uy = tau / nu                                                  # sign and zeros of dU/dy are those of tau
    fpar = np.gradient(tau, y)                                     # f = d tau / dy (the pressure gradient)
    gc = g_1d(uy)
    end_hi = "wall" if upper == "wall" else "mirror"
    l = np.empty(n)
    R = None if r is None else np.asarray(r, float)
    for i in range(n):
        o = own[i]
        d_o = (y[i] - y[0]) if o == 0 else (y[-1] - y[i])
        tw_o = max(abs(tws[o]), 1e-300)
        th = abs(tau[i]) / tw_o
        dwp = d_o * np.sqrt(tw_o) / nu
        if R is None:
            Jo = 1.0
        else:                                                      # area Jacobian of the owning wall, capped at 1
            Jo = min(R[i] / (R[0] if o == 0 else R[-1]), 1.0)
        bm, bp, _ = chord_bounds(y, uy, gc, "wall", end_hi, i, sig=np.abs(uy), fc=fpar)
        l[i] = pt2_length(d_o, th, dwp, Jo, bm, bp, Jo)
    return l, own


nbit = 0; rows = 0
for name in ("channel186", "channel550", "channel934", "channel2000", "channel4179",
             "pipe496", "pipe1132", "pipe1972", "pipe3027", "pipe6008", "pipe12055",
             "open_channel181", "open_channel541", "open_channel994", "open_channel1996", "open_channel3009",
             "open_channel6010", "couette170", "couette258", "couette509", "couette989", "couette1033", "couette1975"):
    geo = name.rstrip("0123456789"); Re = float(name[len(geo):])
    if geo == "channel" and Re == 186:
        Re = 186.0
    yp = rans1d.grid(Re); eta = yp / Re
    tau = np.ones_like(eta) if geo == "couette" else 1 - eta
    r = (Re - yp) if geo == "pipe" else None
    lc, _ = code_parallel(yp, tau, 1.0, "symmetry", r)
    lp, _ = pt2_parallel(yp, tau, 1.0, "symmetry", r)
    eq = bool(np.array_equal(lc, lp)); nbit += eq; rows += 1
    if not eq:
        emit(f"R1  {name}: max |l_PT2 - l_code| = {float(np.max(np.abs(lc - lp))):.3e}")
KKH = {"CP1": (1800, 4.34e-3, 1.556), "CP2": (2640, 1.86e-3, 1.813), "CP3": (3000, 1.33e-3, 1.974)}
for name, (Re, aK, y0) in KKH.items():
    for nK in (301, 601):
        sK = np.linspace(0, 1, nK); y = 1 - np.cos(np.pi * sK)
        tau = aK * y0 - aK * y                                     # tau = tf - a y with tf = a y0 (scorecard KKH table)
        lc, lowc = code_parallel(y, tau, 1.0 / Re, "wall", None)
        lp, own = pt2_parallel(y, tau, 1.0 / Re, "wall", None)
        eq = bool(np.array_equal(lc, lp)) and bool(np.array_equal(lowc, own == 0)); nbit += eq; rows += 1
        if not eq:
            emit(f"R1  KKH {name} n {nK}: max |l_PT2 - l_code| = {float(np.max(np.abs(lc - lp))):.3e}, "
                 f"owner mismatches {int(np.sum(lowc != (own == 0)))}")
emit(f"R1  parallel rows (23 PAR on rans1d.grid, 3 KKH on two kkh_n): l_PT2 bit-identical to the driver's l "
     f"(and owners equal) in {nbit} of {rows} row-grids")
# a sign-only owner check: KKH zero-stress split, not mid-gap
y = 1 - np.cos(np.pi * np.linspace(0, 1, 601)); tau = 4.34e-3 * (1.556 - y)
_, own = pt2_parallel(y, tau, 1 / 1800.0, "wall", None)
emit(f"R1  KKH CP1: last node owned by the lower wall at y = {float(y[own == 0].max()):.4f} (stress zero 1.556, mid-gap 1.0)")

# R2: marched layer types (D85 A9 witness profiles), item 9' as coded (anchor='lobe')


def code_layer(yc, uc, kind, Ulo, Uhi, th, anchor):
    Ylo, Yhi = SG.edges(yc, uc, kind, Ulo, Uhi, C["c"], anchor=anchor)
    n = len(yc)
    if kind == "wall":
        dw = yc - yc[0]; dwp = dw * 30.0; bm = dw
        bp = np.where(yc < Yhi, Yhi - yc, 0.0)
    else:
        dw = np.full(n, INF); dwp = dw
        bm = (Yhi + yc) if kind == "symmetry" else np.where(yc > Ylo, yc - Ylo, 0.0)
        bp = np.where(yc < Yhi, Yhi - yc, 0.0)
    return SG.length(dw, th, dwp, bm, bp, 1.0, 1.0)


def pt2_layer(yc, uc, kind, th, fwit=None):
    uyc = np.gradient(uc, yc); gc = g_1d(uyc)
    end_lo = {"wall": "wall", "symmetry": "mirror", "stream": "stream"}[kind]
    l = np.empty(len(yc)); infos = set()
    for i in range(len(yc)):
        bm, bp, info = chord_bounds(yc, uc, gc, end_lo, "stream", i, sig=np.abs(uyc), fc=fwit)
        infos.add(info)
        d_o = yc[i] - yc[0] if kind == "wall" else INF
        l[i] = pt2_length(d_o, th[i], d_o * 30.0 if kind == "wall" else INF, 1.0, bm, bp, 1.0)
    return l, infos


ywj = np.concatenate([[0.0], np.geomspace(0.2, 4e4, 399)])
xwj = (ywj - 800.0) / (5e3 - 800.0)
uwj = np.where(ywj < 800.0, (ywj / 800.0) ** (1 / 7), np.clip(1 - (np.maximum(xwj, 0) / 2.27) ** 1.5, 0, None) ** 2)
ysym = np.linspace(0.0, 6.0, 601); ymix = np.linspace(-0.6, 0.6, 601)


def dirichlet(u, lo, hi, Ulo, Uhi):
    u = np.array(u, float)
    if lo:
        u[0] = Ulo
    if hi:
        u[-1] = Uhi
    return u


cases = [("boundary layer", "wall", np.linspace(0, 3, 601), lambda q: np.tanh(3.0 * q), 0.0, 1.0),
         ("wall jet", "wall", ywj, lambda q: uwj, 0.0, 0.0),
         ("wake", "symmetry", ysym, lambda q: 1 - 0.1 * np.clip(1 - (q / 2.27) ** 1.5, 0, None) ** 2, 0.0, 1.0),
         ("jet, co-flow 0.2", "symmetry", ysym, lambda q: 0.2 + np.exp(-np.log(2) * q**2), 0.0, 0.2),
         ("mixing layer r 0.6", "stream", ymix, lambda q: 0.6 + 0.4 * 0.5 * (1 + np.tanh(q / 0.05)), 0.6, 1.0),
         ("mixing layer r 0.9", "stream", ymix, lambda q: 0.9 + 0.1 * 0.5 * (1 + np.tanh(q / 0.05)), 0.9, 1.0)]
for name, kind, yc, uf, Ulo, Uhi in cases:
    uc = dirichlet(uf(yc), kind == "stream", True, Ulo, Uhi)         # the march imposes the stream values at the ends
    th = np.clip(1.0 - yc / max(yc.max(), 1e-9), 0.0, None) if kind == "wall" else np.ones(len(yc))
    lc = code_layer(yc, uc, kind, Ulo, Uhi, th, "lobe")
    lt = code_layer(yc, uc, kind, Ulo, Uhi, th, None)
    # momentum forcing witness: f = d tau / dy with tau = (nu + l^2 |u_y|) u_y, the closure's own stress on this
    # profile (zero beyond the edge up to the laminar part), so the quiet test is exercised (judge finding 3)
    uyw = np.gradient(uc, yc)
    fwit = np.gradient((1e-6 + lc**2 * np.abs(uyw)) * uyw, yc)
    lp, infos = pt2_layer(yc, uc, kind, th, fwit=fwit)
    nq = int(np.sum(np.abs(fwit) <= 0.01 * np.max(np.abs(fwit))))
    emit(f"R2  {name:20s}: l_PT2 == l_march(anchor lobe) bit for bit: {bool(np.array_equal(lc, lp))}; chord reading "
         f"{sorted(infos)}; quiet samples {nq} of {len(yc)}; max |l_lobe - l_default| / max l = "
         f"{float(np.max(np.abs(lc - lt)) / np.max(lc)):.3e}")

# ================================================================================================ Part W: 2-D evaluator
emit()
emit("PART W: the 2-D evaluator on prescribed fields")


class Field:
    """Structured 2-D field on nodes (xs, ys); fluid mask; boundary side types; wall components as polylines."""

    def __init__(self, xs, ys, U, V, Ux, Uy, Vx, Vy, fx, fy, nu, sides, walls, solid=None):
        self.xs, self.ys = xs, ys
        self.U, self.V, self.Ux, self.Uy, self.Vx, self.Vy, self.fx, self.fy = U, V, Ux, Uy, Vx, Vy, fx, fy
        self.nu, self.sides, self.walls = nu, sides, walls
        self.solid = solid if solid is not None else (lambda x, y: np.zeros(np.shape(x), bool))
        self.h = 0.25 * min(np.min(np.diff(xs)), np.min(np.diff(ys)))

    def interp(self, F, px, py):
        xs, ys = self.xs, self.ys
        i = np.clip(np.searchsorted(xs, px) - 1, 0, len(xs) - 2)
        j = np.clip(np.searchsorted(ys, py) - 1, 0, len(ys) - 2)
        tx = (px - xs[i]) / (xs[i + 1] - xs[i]); ty = (py - ys[j]) / (ys[j + 1] - ys[j])
        return ((1 - tx) * (1 - ty) * F[i, j] + tx * (1 - ty) * F[i + 1, j]
                + (1 - tx) * ty * F[i, j + 1] + tx * ty * F[i + 1, j + 1])

    def A_at(self, px, py):
        return np.array([[self.interp(self.Ux, px, py), self.interp(self.Uy, px, py)],
                         [self.interp(self.Vx, px, py), self.interp(self.Vy, px, py)]])

    def inside(self, px, py):
        return ((px >= self.xs[0]) & (px <= self.xs[-1]) & (py >= self.ys[0]) & (py <= self.ys[-1])
                & ~self.solid(px, py))

    def exit_type(self, px, py):
        if self.solid(px, py):
            return "wall"
        if py < self.ys[0]:
            return self.sides["bottom"]
        if py > self.ys[-1]:
            return self.sides["top"]
        return self.sides["left"] if px < self.xs[0] else self.sides["right"]


def seg_foot(p, a0, a1):
    d = a1 - a0; t = float(np.dot(p - a0, d) / np.dot(d, d))
    tc = min(max(t, 0.0), 1.0)
    return a0 + tc * d, tc


def wall_data(F, P, comp):
    """Nearest point of one wall component (polyline) to P: (distance, foot, kind, tangent, normal-into-fluid list)."""
    best = None
    for k in range(len(comp) - 1):
        a0, a1 = np.array(comp[k], float), np.array(comp[k + 1], float)
        q, tc = seg_foot(P, a0, a1)
        dd = float(np.hypot(*(P - q)))
        key = (dd, q[0], q[1])
        if best is None or key < best[0]:
            best = (key, q, k, tc)
    (dd, _, _), q, k, tc = best
    segs = []
    if 0.0 < tc < 1.0:
        segs = [k]
    else:                                                          # a vertex: the segments that meet there
        vi = k if tc == 0.0 else k + 1
        segs = [s for s in (vi - 1, vi) if 0 <= s < len(comp) - 1]
    return dd, q, segs


def seg_frame(comp, k, P):
    a0, a1 = np.array(comp[k], float), np.array(comp[k + 1], float)
    t = (a1 - a0) / np.hypot(*(a1 - a0)); nrm = np.array([-t[1], t[0]])
    if np.dot(P - a0, nrm) < 0:
        nrm = -nrm
    return t, nrm


def owner_inputs(F, P):
    """Items 2-4 (D85) with D87's corner rule: per wall component the straight segment to its nearest point, the
    area-weighted traction (flat face: a = 1; sharp convex corner, fillet limit: a(s) = s, wall term dropped),
    validity by the sign of the carried traction on the whole segment, owner = nearest valid, else nearest with
    |tau_w| > 0. Returns (d_o, tau_hat, d+, J_eff, kind) or (inf, 1, inf, 1, 'none')."""
    cand = []
    for ci, comp in enumerate(F.walls):
        if isinstance(comp, dict):                              # continuum geometry: a circle (cx, cy, R), fluid outside
            cx, cy, Rc = comp["circle"]
            rr = float(np.hypot(P[0] - cx, P[1] - cy)); dd = rr - Rc
            if dd <= 0.0:
                return 0.0, 1.0, 0.0, 1.0, "on wall"
            er = (P - np.array([cx, cy])) / rr; q = np.array([cx, cy]) + Rc * er
            A = F.A_at(q[0] + 1e-12 * er[0], q[1] + 1e-12 * er[1])
            t = np.array([-er[1], er[0]]); tw = F.nu * float(t @ A @ er)
            m = max(8, int(np.ceil(dd / F.h))); ss = np.linspace(0.0, dd, m + 1)
            px, py = q[0] + ss * er[0], q[1] + ss * er[1]
            ft = F.interp(F.fx, px, py) * t[0] + F.interp(F.fy, px, py) * t[1]
            aw = (Rc + ss) / Rc                                 # smooth convex foot: a(s) = 1 - s kappa, kappa = -1/R
            cum = np.concatenate([[0.0], np.cumsum(0.5 * (aw[1:] * ft[1:] + aw[:-1] * ft[:-1]) * np.diff(ss))])
            tF = (tw + cum) / aw
            valid_sign = bool(np.all(np.sign(tF[1:]) == np.sign(tw))) and tw != 0.0
            cand.append(dict(d=dd, q=q, tw=tw, twa=abs(tw), tF=float(tF[-1]), valid=valid_sign, vis=True, corner=False))
            continue
        dd, q, segs = wall_data(F, P, comp)
        if dd == 0.0:
            return 0.0, 1.0, 0.0, 1.0, "on wall"
        er = (P - q) / dd
        # wall shear of each face at the foot (one-sided), with its tangent oriented by the face
        A = F.A_at(q[0] + 1e-12 * er[0], q[1] + 1e-12 * er[1])
        faces = []
        for k in segs:
            t, nrm = seg_frame(comp, k, P)
            faces.append((abs(F.nu * float(t @ A @ nrm)), F.nu * float(t @ A @ nrm), t, nrm))
        corner = len(segs) == 2 and float(np.dot(seg_frame(comp, segs[0], P)[1], er)) < 1 - 1e-12
        tw_abs, tw, t, nrm = max(faces, key=lambda z: (z[0], z[2][0], z[2][1]))
        tdir = np.array([er[1], -er[0]])                       # tangent of the ray's level surface
        if np.dot(tdir, t) < 0:
            tdir = -tdir
        m = max(8, int(np.ceil(dd / F.h)))
        ss = np.linspace(0.0, dd, m + 1)
        px, py = q[0] + ss * er[0], q[1] + ss * er[1]
        visible = bool(np.all(~F.solid(px[1:], py[1:])))
        ft = F.interp(F.fx, px, py) * tdir[0] + F.interp(F.fy, px, py) * tdir[1]
        aw = ss if corner else np.ones_like(ss)
        cum = np.concatenate([[0.0], np.cumsum(0.5 * (aw[1:] * ft[1:] + aw[:-1] * ft[:-1]) * np.diff(ss))])
        a0w = 0.0 if corner else 1.0
        with np.errstate(divide="ignore", invalid="ignore"):
            tF = (a0w * tw + cum) / np.where(aw > 0, aw, np.nan)
        tF[0] = tw if not corner else (ft[0] * 0.5 if np.isfinite(ft[0]) else 0.0)
        if corner:                                              # D87 section 12: the corner carries no wall sign;
            valid_sign = bool(np.all(np.sign(tF[1:]) == np.sign(tF[-1]))) and tF[-1] != 0.0   # one-signed traction
        else:
            valid_sign = bool(np.all(np.sign(tF[1:]) == np.sign(tw))) and tw != 0.0
        cand.append(dict(d=dd, q=q, tw=tw, twa=tw_abs, tF=float(tF[-1]), valid=valid_sign, vis=visible,
                         corner=corner))
    twmax = max([c["twa"] for c in cand] + [0.0])
    nz = [c for c in cand if c["vis"] and c["twa"] > 1e-9 * twmax]
    val = [c for c in nz if c["valid"]]
    pool = val if val else nz
    if not pool:
        return INF, 1.0, INF, 1.0, "none"
    o = min(pool, key=lambda c: (c["d"], c["q"][0], c["q"][1]))
    if o["corner"]:
        # D87 section 12: at a sharp convex corner tau_hat := 1 and the damping uses the local traction (E85.2),
        # both defined in the continuum (the one-sided wall stress at a sharp corner is singular)
        th = 1.0
        dwp = o["d"] * np.sqrt(abs(o["tF"])) / F.nu
    else:
        th = abs(o["tF"]) / o["twa"]
        dwp = o["d"] * np.sqrt(o["twa"]) / F.nu
    kind = ("valid" if val else "fallback") + (" corner" if o["corner"] else "")
    return o["d"], th, dwp, 1.0, kind                          # planar or corner walls here: J_eff = min(J, 1) = 1


def sv2(a, b, c, d):
    """Singular values of [[a, b], [c, d]] in closed form (vectorised)."""
    p = np.hypot(a + d, c - b); m = np.hypot(a - d, b + c)
    return 0.5 * (p + m), 0.5 * np.abs(p - m)


def sample_chord(F, P, n_dir, t_dir, smax):
    """Straight chord through P along n_dir, both senses, to the first exit; samples of U.t and g."""
    h = F.h
    res = {}
    for sgn in (-1.0, 1.0):
        k = np.arange(1, int(smax / h) + 2)
        px = P[0] + sgn * k * h * n_dir[0]; py = P[1] + sgn * k * h * n_dir[1]
        if F.sides["left"] == "periodic":                     # periodic sides: the chord continues (wraps)
            Lx = F.xs[-1] - F.xs[0]
            px = F.xs[0] + np.mod(px - F.xs[0], Lx)
        ins = F.inside(px, py)
        kk = int(np.argmin(ins)) if not ins.all() else len(k)
        etype = F.exit_type(px[kk], py[kk]) if kk < len(k) else "periodic"
        res[sgn] = (sgn * k[:kk] * h, px[:kk], py[:kk], etype)
    s_all = np.concatenate([res[-1.0][0][::-1], [0.0], res[1.0][0]])
    px = np.concatenate([res[-1.0][1][::-1], [P[0]], res[1.0][1]])
    py = np.concatenate([res[-1.0][2][::-1], [P[1]], res[1.0][2]])
    uc = F.interp(F.U, px, py) * t_dir[0] + F.interp(F.V, px, py) * t_dir[1]
    s1, s2 = sv2(F.interp(F.Ux, px, py), F.interp(F.Uy, px, py), F.interp(F.Vx, px, py), F.interp(F.Vy, px, py))
    with np.errstate(invalid="ignore", divide="ignore"):
        gc = np.where(s1 > 0, (s1 - s2) / np.where(s1 > 0, s1 + s2, 1.0), 0.0)
    sg = s1
    fcs = F.interp(F.fx, px, py) * t_dir[0] + F.interp(F.fy, px, py) * t_dir[1]
    return s_all, uc, gc, sg, fcs, res[-1.0][3], res[1.0][3], len(res[-1.0][0])


def pick_root(tree, rp, dirs, P, tie_rule=True, ntie=None):
    """Nearest root; ties (equal distance to 1e-12 relative, numerical) go to the lexicographically smallest root
    (x, y). tie_rule=False is the control: the search structure's own first answer."""
    kq = 16; nr = len(rp)
    while True:
        dq, iq = tree.query(P, k=min(kq, nr))
        dq = np.atleast_1d(dq); iq = np.atleast_1d(iq)
        tied = dq <= dq[0] * (1 + 1e-12) + 1e-300
        if tied.all() and len(iq) < nr:
            kq *= 4
            continue
        cands = iq[tied]
        if ntie is not None and dirs is not None:
            dset = {tuple(np.round(np.concatenate(dirs[k]), 15)) for k in cands}
            ntie[0] += int(len(dset) > 1)                    # tied roots that carry different (n, t)
        if not tie_rule:
            return int(iq[0])
        return int(min(cands, key=lambda k: (rp[k][0], rp[k][1])))


def evaluate(F, nodes, kinematic=True, order=None, gstar=GSTAR, tree_perm=None, tie_rule=True):
    """PT2 on the given fluid nodes (list of (i, j)). Returns l and per-node diagnostics."""
    xs, ys = F.xs, F.ys
    pts = np.array([[xs[i], ys[j]] for i, j in nodes])
    # step 1: roots and their directions (right singular vector n, left t; n oriented by its first non-zero
    # component in (y, x) order, t then follows from A n = sigma1 t)
    allp = []; dirs = []
    smax_dom = max(np.linalg.svd(np.array([[F.Ux[i, j], F.Uy[i, j]], [F.Vx[i, j], F.Vy[i, j]]]), compute_uv=False)[0]
                   for i in range(len(xs)) for j in range(len(ys)) if not F.solid(xs[i], ys[j]))
    for i in range(len(xs)):
        for j in range(len(ys)):
            if F.solid(xs[i], ys[j]):
                continue
            A = np.array([[F.Ux[i, j], F.Uy[i, j]], [F.Vx[i, j], F.Vy[i, j]]])
            Uu, sv, Vt = np.linalg.svd(A)
            g = 0.0 if sv[0] == 0.0 else (sv[0] - sv[1]) / (sv[0] + sv[1])
            if g >= gstar and sv[0] > 1e-9 * smax_dom:
                nvec = Vt[0].copy()
                if nvec[1] < 0 or (nvec[1] == 0 and nvec[0] < 0):
                    nvec = -nvec
                tvec = A @ nvec / sv[0]
                allp.append((xs[i], ys[j])); dirs.append((nvec, tvec))
    if not allp:
        return np.zeros(len(nodes)), []
    if tree_perm is not None:                                   # build the root tree in another order (tie test)
        pr = np.random.default_rng(tree_perm).permutation(len(allp))
        allp = [allp[k] for k in pr]; dirs = [dirs[k] for k in pr]
    rp = np.array(allp)
    tree = cKDTree(rp)
    rootset = {p: k for k, p in enumerate(allp)}
    ntie = [0]

    def nearest_root(P):
        return pick_root(tree, rp, dirs, P, tie_rule, ntie)
    smax = 2.0 * np.hypot(xs[-1] - xs[0], ys[-1] - ys[0])
    idx = range(len(nodes)) if order is None else order
    l = np.zeros(len(nodes)); diag = [None] * len(nodes)
    for m in idx:
        P = pts[m]
        k = rootset.get((P[0], P[1]))
        borrowed = k is None
        if borrowed:
            k = nearest_root(P)
        nvec, tvec = dirs[k]
        d_o, th, dwp, Jo, okind = owner_inputs(F, P)
        sc, uc, gc, sg, fcs, elo, ehi, k0 = sample_chord(F, P, nvec, tvec, smax)
        bm, bp, info = chord_bounds(sc, uc, gc, elo, ehi, k0, kinematic=kinematic, sig=sg, fc=fcs, gstar=gstar,
                                    sigref=smax_dom)
        l[m] = pt2_length(d_o, th, dwp, Jo, bm, bp, Jo)
        diag[m] = dict(borrowed=borrowed, owner=okind, info=info, ends=(elo, ehi), bm=bm, bp=bp)
    evaluate.ties = ntie[0]
    return l, diag


def column_1d(F, i, d_owner=True):
    """The march-style 1-D chord at station xs[i]: vertical chord on the nodes, g from dU/dy, ends from the sides."""
    ys = F.ys; uc = F.U[i, :].copy()
    gc = g_1d(F.Uy[i, :])
    l = np.empty(len(ys))
    for j in range(len(ys)):
        bm, bp, _ = chord_bounds(ys, uc, gc, F.sides["bottom"], F.sides["top"], j, sig=np.abs(F.Uy[i, :]), fc=F.fx[i, :])
        if d_owner and F.sides["bottom"] == "wall":
            d_o, th, dwp, Jo, _ = owner_inputs(F, np.array([F.xs[i], ys[j]]))
        else:
            d_o, th, dwp, Jo = INF, 1.0, INF, 1.0
        l[j] = pt2_length(d_o, th, dwp, Jo, bm, bp, Jo)
    return l


# ---- W1: extruded parallel rows (two walls)
def extruded(y, uy_prof, tau_prof, nu, nx=5):
    xs = np.linspace(0.0, 1.0, nx)
    Z = np.zeros((nx, len(y)))
    U = np.tile(np.concatenate([[0.0], np.cumsum(0.5 * (uy_prof[1:] + uy_prof[:-1]) * np.diff(y))]), (nx, 1))
    fx = np.tile(np.gradient(tau_prof, y), (nx, 1))           # f = d tau / dy (= dp/dx), uniform in x
    return Field(xs, y, U, Z, Z, np.tile(uy_prof, (nx, 1)), Z, Z, fx, Z, nu,
                 dict(left="periodic", right="periodic", bottom="wall", top="wall"),
                 [[(xs[0] - 10, y[0]), (xs[-1] + 10, y[0])], [(xs[0] - 10, y[-1]), (xs[-1] + 10, y[-1])]])


for label, y, tau, nu in (("channel Re_tau 550 (two walls)", np.linspace(0, 2, 401), 1 - np.linspace(0, 2, 401), 1 / 550.0),
                          ("KKH CP1", 1 - np.cos(np.pi * np.linspace(0, 1, 301)), 4.34e-3 * (1.556 - (1 - np.cos(np.pi * np.linspace(0, 1, 301)))), 1 / 1800.0)):
    F = extruded(y, tau / nu, tau, nu)
    nodes = [(2, j) for j in range(1, len(y) - 1)]
    l2, diag = evaluate(F, nodes)
    lc, _ = code_parallel(y, tau, nu, "wall", None)
    rel = float(np.max(np.abs(l2 - lc[1:-1])) / np.max(lc))
    nb = int(sum(1 for q in diag if q["borrowed"]))
    emit(f"W1  {label}: 2-D column vs driver: max |dl|/max l = {rel:.2e} (traction by ray quadrature, owner by "
         f"distance and validity); chords {sorted(set(q['info'] for q in diag))}; borrowed directions {nb}")

# ---- W2: thin layers
emit("W2  thin layers: 2-D column at x0 against the 1-D chord at x0 (same PT2 functions); eps = dDelta/dx")


def wake_field(eps, nx=41, ny=401, Ud0=0.2, eta0=2.27):
    x0 = 1.0 / eps; xs = np.linspace(x0 - 3.0, x0 + 3.0, nx); ys = np.linspace(-4.0, 4.0, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    dl = np.sqrt(X / x0); Ud = Ud0 / dl; mm = Ud * dl                   # delta = sqrt(x x0) * eps x0 / x0, m const
    et = Y / dl; ae = np.abs(et); inside = ae < eta0
    ph = np.where(inside, (1 - (ae / eta0) ** 1.5) ** 2, 0.0)
    dph = np.where(inside, 2 * (1 - (ae / eta0) ** 1.5) * (-1.5 * ae ** 0.5 / eta0 ** 1.5) * np.sign(et), 0.0)
    xx = X / (eps * x0) * eps                                           # x in units where delta(x0) = 1: x0 = 1/eps
    U = 1.0 - Ud * ph
    uy = -Ud * dph / dl
    ux = (Ud / (2 * xx)) * (ph + et * dph) * eps * 0 + (Ud / (2 * X)) * (ph + et * dph)
    V = -(mm / (2 * X)) * et * ph * 1.0
    detph = ph + et * dph
    vx = (mm / (2 * X**2)) * (et * ph + 0.5 * et * detph)
    vy = -ux
    return Field(xs, ys, U, V, ux, uy, vx, vy, U * ux + V * uy, U * vx + V * vy, 1e-5,
                 dict(left="stream", right="stream", bottom="stream", top="stream"), []), nx // 2


def bl_field(eps, nx=41, ny=301, nexp=4):
    x0 = 1.0 / eps; xs = np.linspace(x0 - 3.0, x0 + 3.0, nx); ys = np.linspace(0.0, 2.5, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    dl = eps * X; et = Y / dl; inside = et < 1
    Fv = np.where(inside, 1 - (1 - et) ** nexp, 1.0); dF = np.where(inside, nexp * (1 - et) ** (nexp - 1), 0.0)
    Gv = np.where(inside, et + ((1 - et) ** (nexp + 1) - 1) / (nexp + 1), et - 1.0 / (nexp + 1))
    U = Fv; uy = dF / dl; ux = -dF * et * eps / dl
    V = -eps * (Gv - et * Fv); vy = -ux; vx = -eps**2 * et**2 * dF / dl
    fx = U * ux + V * uy
    nu = 1e-4
    return Field(xs, ys, U, V, ux, uy, vx, vy, fx, U * vx + V * vy, nu,
                 dict(left="stream", right="stream", bottom="wall", top="stream"),
                 [[(xs[0] - 50, 0.0), (xs[-1] + 50, 0.0)]]), nx // 2


def mix_field(eps, nx=41, ny=401, r=0.6):
    x0 = 1.0 / eps; xs = np.linspace(x0 - 3.0, x0 + 3.0, nx); ys = np.linspace(-6.0, 6.0, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    dl = eps * X; et = Y / dl; dU = 1 - r; Um = 0.5 * (1 + r)
    sech2 = 1 / np.cosh(et) ** 2
    U = Um + 0.5 * dU * np.tanh(et); uy = 0.5 * dU * sech2 / dl; ux = -0.5 * dU * sech2 * et * eps / dl
    V = -0.5 * dU * eps * (np.log(np.cosh(et)) - et * np.tanh(et)); vy = -ux; vx = -0.5 * dU * eps**2 * et**2 * sech2 / dl
    U[:, 0] = r; U[:, -1] = 1.0                                         # stream values at the far boundaries
    return Field(xs, ys, U, V, ux, uy, vx, vy, U * ux + V * uy, U * vx + V * vy, 1e-5,
                 dict(left="stream", right="stream", bottom="stream", top="stream"), []), nx // 2


for label, maker in (("plane wake, co-flow", wake_field), ("flat-plate layer", bl_field), ("mixing layer r 0.6", mix_field)):
    for eps in (0.08, 0.04, 0.02):
        F, i0 = maker(eps)
        if maker is wake_field:
            F.U[i0, 0] = 1.0; F.U[i0, -1] = 1.0
        nodes = [(i0, j) for j in range(len(F.ys)) if not (F.sides["bottom"] == "wall" and j == 0)]
        l2, diag = evaluate(F, nodes)
        l1 = column_1d(F, i0)
        if F.sides["bottom"] == "wall":
            l1 = l1[1:]
        dlv = np.abs(l2 - l1)
        lm = float(np.max(l1))
        dyv = np.diff(F.ys)[0]
        L1 = float(np.sum(dlv) * dyv / (np.sum(np.abs(l1)) * dyv))
        nb = sum(1 for q in diag if q["borrowed"] and l1[diag.index(q)] > 0) if diag else 0
        frac = float(np.mean(dlv > 0.01 * lm))
        emit(f"W2  {label:20s} eps {eps:.2f}: max |dl|/max l = {float(np.max(dlv)) / lm:.4f}; L1 |dl|/L1 l = {L1:.5f}; "
             f"share of nodes off by > 1% of max l = {frac:.4f}; borrowed directions inside the layer = {nb}")

# ---- R2f: march identity with the physical thin-layer forcing f = u u_x + v u_y of the W2 fields (1-D chords)
for label, maker, kind in (("plane wake, co-flow", wake_field, "stream"), ("flat-plate layer", bl_field, "wall"),
                           ("mixing layer r 0.6", mix_field, "stream")):
    F, i0 = maker(0.04)
    yc = F.ys.copy(); uc = F.U[i0, :].copy()
    if kind == "stream":
        uc[0] = uc[0] if label.startswith("mix") else 1.0; uc[-1] = 1.0
    th = np.clip(1.0 - yc / yc.max(), 0.0, None) if kind == "wall" else np.ones(len(yc))
    Ylo, Yhi = SG.edges(yc, uc, kind, uc[0], uc[-1], C["c"], anchor="lobe")
    n = len(yc)
    if kind == "wall":
        dw = yc - yc[0]; bmc = dw; bpc = np.where(yc < Yhi, Yhi - yc, 0.0); dwp = dw * 30.0
    else:
        dw = np.full(n, INF); dwp = dw; bmc = np.where(yc > Ylo, yc - Ylo, 0.0); bpc = np.where(yc < Yhi, Yhi - yc, 0.0)
    lc = SG.length(dw, th, dwp, bmc, bpc, 1.0, 1.0)
    uyc = np.gradient(uc, yc); gc = g_1d(uyc)
    lp = np.empty(n)
    for j in range(n):
        bm, bp, _ = chord_bounds(yc, uc, gc, "wall" if kind == "wall" else "stream", "stream", j, sig=np.abs(uyc),
                                 fc=F.fx[i0, :])
        d_o = yc[j] - yc[0] if kind == "wall" else INF
        lp[j] = pt2_length(d_o, th[j], d_o * 30.0 if kind == "wall" else INF, 1.0, bm, bp, 1.0)
    nq = int(np.sum(np.abs(F.fx[i0, :]) <= 0.01 * np.max(np.abs(F.fx[i0, :]))))
    emit(f"R2f {label:20s} eps 0.04, f = u u_x + v u_y: l_PT2 == l_march(anchor lobe) bit for bit: "
         f"{bool(np.array_equal(lc, lp))}; quiet samples {nq} of {n}")

# ---- W4: tie rule and sensitivity to g*
Fw, iw = wake_field(0.04); Fw.U[iw, 0] = 1.0; Fw.U[iw, -1] = 1.0
nodes_w = [(iw, j) for j in range(len(Fw.ys))]
lw0, _ = evaluate(Fw, nodes_w); nt0 = evaluate.ties
lw1, _ = evaluate(Fw, nodes_w, tree_perm=11)
lw2, _ = evaluate(Fw, nodes_w, tree_perm=12, order=list(np.random.default_rng(5).permutation(len(nodes_w))))
emit(f"W4  wake eps 0.04: borrowed nodes whose nearest roots tie with different (n, t): {nt0}")
emit(f"W4  tie rule on: root tree built in two other orders (and evaluation order permuted): bit-identical "
     f"{bool(np.array_equal(lw0, lw1))}, {bool(np.array_equal(lw0, lw2))}")
ctrl = [evaluate(Fw, nodes_w, tree_perm=sd, tie_rule=False)[0] for sd in (None, 11, 12, 13)]
ndc = max(int(np.sum(c != ctrl[0])) for c in ctrl[1:])
emit(f"W4  control, tie rule off (search structure's first answer), four tree orders: largest number of nodes whose l "
     f"differs between orders = {ndc}")
for gs in (0.5, 0.8):
    lg, _ = evaluate(Fw, nodes_w, gstar=gs)
    emit(f"W4  wake eps 0.04, g* = {gs}: nodes whose l changes {int(np.sum(lg != lw0))} of {len(nodes_w)}; "
         f"max |dl|/max l {float(np.max(np.abs(lg - lw0)) / np.max(lw0)):.4f}")

# ---- W4b: the selection rule itself, on a lattice of roots with exact ties (it can fail)
lat = np.array([(0.1 * i, 0.1 * j) for i in range(-10, 11) for j in range(-10, 11)])
qpts = np.array([(0.1 * i + 0.05, 0.1 * j + 0.05) for i in range(-5, 5) for j in range(-5, 5)])   # 4-way ties
sel_on = []; sel_off = []
for sd in range(8):
    pr = np.random.default_rng(100 + sd).permutation(len(lat)); L_ = lat[pr]; tr = cKDTree(L_)
    sel_on.append([tuple(L_[pick_root(tr, L_, None, q)]) for q in qpts])
    sel_off.append([tuple(L_[pick_root(tr, L_, None, q, tie_rule=False)]) for q in qpts])
nd_on = sum(len({s_[k] for s_ in sel_on}) > 1 for k in range(len(qpts)))
nd_off = sum(len({s_[k] for s_ in sel_off}) > 1 for k in range(len(qpts)))
emit(f"W4b lattice of roots, {len(qpts)} query points with 4-way ties, 8 tree orders: query points whose selected root "
     f"depends on the order: tie rule on {nd_on}, tie rule off (control) {nd_off}")

# ---- C1: corners from the continuum geometry against vertex corners on a faceted convex wall (judge rev 1, item 1)


def cyl_field(n=241, Rc=1.0, wall=None):
    xs = np.linspace(-2.2, 2.2, n); ys = np.linspace(-2.2, 2.2, n)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    rr = np.hypot(X, Y); th_ = np.arctan2(Y, X)
    ur = (1 - Rc**2 / np.maximum(rr, 1e-9) ** 2) * np.cos(th_); ut = -(1 + Rc**2 / np.maximum(rr, 1e-9) ** 2) * np.sin(th_)
    bl = np.tanh(np.maximum(rr - Rc, 0.0) / 0.08)
    U = (ur * np.cos(th_) - ut * np.sin(th_)) * bl; V = (ur * np.sin(th_) + ut * np.cos(th_)) * bl
    Ux = np.gradient(U, xs, axis=0); Uy = np.gradient(U, ys, axis=1); Vx = np.gradient(V, xs, axis=0); Vy = np.gradient(V, ys, axis=1)
    fx = U * Ux + V * Uy; fy = U * Vx + V * Vy
    return Field(xs, ys, U, V, Ux, Uy, Vx, Vy, fx, fy, 1e-4,
                 dict(left="stream", right="stream", bottom="stream", top="stream"), [wall],
                 solid=lambda x, y: np.hypot(np.asarray(x), np.asarray(y)) < Rc - 1e-12)


rng_c = np.random.default_rng(87)
angs = rng_c.uniform(0.6, 2.5, 400); dists = rng_c.uniform(0.02, 0.4, 400)
pts_c = np.stack([(1 + dists) * np.cos(angs), (1 + dists) * np.sin(angs)], axis=1)
Fc = cyl_field(wall={"circle": (0.0, 0.0, 1.0)})
ref = np.array([owner_inputs(Fc, P)[1] for P in pts_c])
for N in (32, 128, 512):
    # circumscribed polygon so that every fluid point stays outside the faceted wall
    Rp = 1.0 / np.cos(np.pi / N); ang = np.linspace(0, 2 * np.pi, N + 1)
    poly = [(Rp * np.cos(a_), Rp * np.sin(a_)) for a_ in ang]
    Fp = cyl_field(wall=poly)
    res = [owner_inputs(Fp, P) for P in pts_c]
    share = float(np.mean(["corner" in r[4] for r in res]))
    thp = np.array([r[1] for r in res])
    dev = float(np.median(np.abs(thp - ref) / np.maximum(np.abs(ref), 1e-300)))
    emit(f"C1  faceted cylinder, N {N:3d} facets, vertices as corners (rejected fork A): share of points in a vertex fan "
         f"{share:.3f}; median |tau_hat - tau_hat(continuum)|/tau_hat {dev:.3f}")
emit("C1  continuum geometry (chosen): the foot, the curvature and corners are those of the circle; no point is a corner; "
     f"tau_hat finite at {int(np.sum(np.isfinite(ref)))} of {len(ref)} points")

# ---- W3: synthetic step
emit("W3  synthetic step (lip at (0, 1), floor y = 0, top wall y = 3): prescribed smooth field, no solver")


def step_field(nx, ny):
    xs = np.linspace(-2.0, 10.0, nx); ys = np.linspace(0.0, 3.0, ny)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    yw = np.where(X < 0, 1.0, 0.0)
    yc = np.where(X < 0, 1.0, 1.0 - 0.08 * np.maximum(X, 0))
    w = 0.06 + 0.06 * np.maximum(X, 0)
    beta = 0.25 * np.maximum(X, 0) * np.exp(-np.maximum(X, 0) / 3.0)
    core = (1 + beta) / 2 * (1 + np.tanh((Y - yc) / w)) - beta
    U = np.tanh((3.0 - Y) / 0.12) * np.tanh(np.maximum(Y - yw, 0) / 0.08) * core
    # recirculation vortex below the shear layer, zero at the floor
    G = 0.6 * np.exp(-((X - 3.0) / 1.4) ** 2 - ((Y - 0.45) / 0.35) ** 2) * np.minimum(Y, 1.0) ** 2
    U = U + np.gradient(G, ys, axis=1) * (X >= 0)
    V = -np.gradient(G, xs, axis=0) * (X >= 0)
    solid = Y < yw - 1e-12
    U[solid] = 0.0; V[solid] = 0.0
    Ux = np.gradient(U, xs, axis=0); Uy = np.gradient(U, ys, axis=1)
    Vx = np.gradient(V, xs, axis=0); Vy = np.gradient(V, ys, axis=1)
    P = -0.5 * (U**2 + V**2) + 0.02 * X
    fx = U * Ux + V * Uy + np.gradient(P, xs, axis=0)
    fy = U * Vx + V * Vy + np.gradient(P, ys, axis=1)
    F = Field(xs, ys, U, V, Ux, Uy, Vx, Vy, fx, fy, 1e-4,
              dict(left="stream", right="stream", bottom="wall", top="wall"),
              [[(-2.0, 1.0), (0.0, 1.0), (0.0, 0.0), (10.0, 0.0)], [(-2.0, 3.0), (10.0, 3.0)]],
              solid=lambda x, y: (np.asarray(x) < 0) & (np.asarray(y) < 1.0 - 1e-12))
    return F


F = step_field(97, 49)
nodes = [(i, j) for i in range(len(F.xs)) for j in range(len(F.ys))
         if not F.solid(F.xs[i], F.ys[j]) and 0 < j < len(F.ys) - 1 and not (F.xs[i] < 0 and F.ys[j] <= 1.0)
         and not (F.xs[i] == 0.0 and F.ys[j] <= 1.0)]
lA, dA = evaluate(F, nodes)
perm = list(np.random.default_rng(3).permutation(len(nodes)))
lA2, _ = evaluate(F, nodes, order=perm)
lB, dB = evaluate(F, nodes, kinematic=False)
lA3, _ = evaluate(F, nodes, tree_perm=7)
fin = bool(np.all(np.isfinite(lA)) and np.all(lA >= 0))
emit(f"W3  {len(nodes)} fluid nodes: l finite and >= 0 everywhere: {fin}; max l = {float(np.max(lA)):.4f}; "
     f"evaluation order permuted: bit-identical {bool(np.array_equal(lA, lA2))}; root tree built in another order: "
     f"bit-identical {bool(np.array_equal(lA, lA3))}")
for gs in (0.5, 0.8):
    lg, _ = evaluate(F, nodes, gstar=gs)
    emit(f"W3  g* = {gs}: nodes whose l changes {int(np.sum(lg != lA))} of {len(nodes)}; share changed by more than 2%: "
         f"{float(np.mean(np.abs(lg - lA) > 0.02 * np.maximum(lA, 1e-300))):.4f}")
cnt = lambda pred: int(sum(1 for q in dA if pred(q)))  # noqa: E731
emit(f"W3  directions: own {cnt(lambda q: not q['borrowed'])}, borrowed {cnt(lambda q: q['borrowed'])}")
emit(f"W3  owner: valid {cnt(lambda q: q['owner'].startswith('valid'))}, fallback {cnt(lambda q: q['owner'].startswith('fallback'))}, "
     f"corner (fillet rule) {cnt(lambda q: 'corner' in q['owner'])}")
for key in sorted(set(q["info"] for q in dA)):
    emit(f"W3  chord reading '{key}': {cnt(lambda q: q['info'] == key)} nodes")
emit(f"W3  l = 0 (beyond an edge or no layer): {int(np.sum(lA == 0))} nodes; reading B: {int(np.sum(lB == 0))}")
both_walls = [m for m, q in enumerate(dB) if q["ends"] == ("wall", "wall")]
viol = [m for m in both_walls if lA[m] > lB[m]]
emit(f"W3  ordering l_PT2 <= l_B on chords with wall ends on both sides ({len(both_walls)} nodes): violations {len(viol)}")
ndiff = int(np.sum(lA != lB))
emit(f"W3  nodes where the kinematic stream test changes l (PT2 vs reading B): {ndiff}")
# two grids: the operator on the same prescribed field sampled at two resolutions (common nodes)
F2 = step_field(193, 97)
common = [(2 * i, 2 * j) for (i, j) in nodes[::7]]
l2c, _ = evaluate(F2, common)
lc_ = lA[::7]
pos = lc_ > 0
rd = np.abs(l2c[pos] - lc_[pos]) / lc_[pos]
emit(f"W3  two samplings of the field (97x49, 193x97), {len(common)} common nodes: share agreeing within 2%: "
     f"{float(np.mean(rd < 0.02)):.3f}; median relative difference {float(np.median(rd)):.2e}; "
     f"l = 0 on one and not the other: {int(np.sum((lc_ == 0) != (l2c == 0)))}")

Path(__file__).with_suffix(".log").write_text("\n".join(out) + "\n")
