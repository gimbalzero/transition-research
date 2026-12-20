"""principle-pt2: the Principle's mixing length as one field operator (derivation D87, rule version `principle-pt2`).

Implementation, no new physics, nothing fitted. The rule is D87 section 4 as amended by sections 12-15 of
`reports/turbmom_derivations.md`: constants of the frozen set `principle-c1` (`sigma.CONST`), g* = 2/3, the 1% levels,
the numerical rules of `reports/turbmom_ops/constants/drafts/d87_principle_pt2.json`. The functions below are the logic
of the committed check script `validation/turbmom_d87_field_operator.py` (the script stays as it was frozen at the
judge's pass; `tests/test_pt2_field_operator.py` checks that this module reproduces its `.log` values), with two
additions that only change how a field is sampled and where it comes from:

  * `Field(..., sampler="mesh")` samples chords and wall rays at the grid-line crossings plus the midpoint of each
    traversed piece (D87 section 12.6: "at every element-face crossing plus the element midpoint of each traversed
    piece", Q1 on a tensor grid) instead of at a fixed step (`sampler="uniform"`, the script's realisation, which
    costs ~10^6 samples per chord on a boundary-layer mesh with y1+ = 0.5);
  * `gg_gradient` reproduces SU2's `GREEN_GAUSS` nodal gradient on a tensor-product (structured quad or hex) mesh,
    which is the A of record (D87 section 12.6; `wls_gradient` does the same for `WEIGHTED_LEAST_SQUARES`, used only for
    the sensitivity runs of reports/turbmom_ops/pt2_su2/wls_variant), and `field_from_nodes` assembles a `Field` from
    nodal arrays (SU2 restart, rans2d cell centres).

What the evaluator takes: nodal velocity, its gradient A = grad U, the momentum forcing f = (U.grad)U + grad P / rho
(minus a body force where the solver applies one), the kinematic viscosity, the wall components as continuum polylines
or circles, and the boundary type of each side ("wall", "stream", "periodic"; symmetry planes are not used by the
rows it is run on). It returns the mixing length l >= 0 at the requested nodes; the eddy viscosity is nu_t = l^2 |S|
with |S| = sqrt(2 S:S) from the same gradient.

Scope (D87 section 14.2, 10): defined and checked in 2-D. In 3-D only `g_sv` (the 3x3 conditioning, E87.2) and
`extruded_section` (a z-extruded field, whose A has a zero third row and column, reduces to its 2-D section) are
implemented; a general 3-D chord/foot evaluation is not.
"""
from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree

from . import sigma as SG

INF = np.inf
C = SG.CONST
GSTAR = 2.0 / 3.0                      # root threshold (chosen inside the derived admissible interval (1/3, 1))
SIGMA_FLOOR = 1e-9                     # numerical: sigma1 <= 1e-9 x the domain maximum counts as zero
TIE_RTOL = 1e-12                       # numerical: nearest-root ties


# ------------------------------------------------------------------------------------------------ chord rule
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
        root &= sig > SIGMA_FLOOR * (np.max(sig) if sigref is None else sigref)   # max (sigref; a 1-D chord is its domain)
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
    ss = sc[j0:j1 + 1]; uu = uc[j0:j1 + 1]; sx = sc[k0]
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


def g_sv(A):
    """The same for a 2x2 or 3x3 gradient (E87.2: g <= 1/3 for an irrotational incompressible 3-D strain)."""
    return g_of(np.asarray(A, float))


def g_1d(uy):
    return np.array([g_of(np.array([[0.0, q], [0.0, 0.0]])) for q in uy])


# ------------------------------------------------------------------------------------------------ 2-D field
class Field:
    """Structured 2-D field on nodes (xs, ys) (a tensor grid; Q1 reconstruction); fluid mask; boundary side types;
    wall components as polylines or circles. U, V, Ux, Uy, Vx, Vy, fx, fy are arrays (nx, ny).
    sampler 'uniform': chords and wall rays at the step h = 1/4 of the smallest spacing (the check script);
    sampler 'mesh': at the grid-line crossings plus the midpoint of each traversed piece (D87 section 12.6)."""

    def __init__(self, xs, ys, U, V, Ux, Uy, Vx, Vy, fx, fy, nu, sides, walls, solid=None, sampler="uniform"):
        self.xs, self.ys = xs, ys
        self.U, self.V, self.Ux, self.Uy, self.Vx, self.Vy, self.fx, self.fy = U, V, Ux, Uy, Vx, Vy, fx, fy
        self.nu, self.sides, self.walls = nu, sides, walls
        self.solid = solid if solid is not None else (lambda x, y: np.zeros(np.shape(x), bool))
        self.h = 0.25 * min(np.min(np.diff(xs)), np.min(np.diff(ys)))
        self.sampler = sampler
        self._stack = np.stack([U, V, Ux, Uy, Vx, Vy, fx, fy])

    def _cell(self, px, py):
        xs, ys = self.xs, self.ys
        i = np.clip(np.searchsorted(xs, px) - 1, 0, len(xs) - 2)
        j = np.clip(np.searchsorted(ys, py) - 1, 0, len(ys) - 2)
        tx = (px - xs[i]) / (xs[i + 1] - xs[i]); ty = (py - ys[j]) / (ys[j + 1] - ys[j])
        return i, j, tx, ty

    def interp(self, F, px, py):
        i, j, tx, ty = self._cell(px, py)
        return ((1 - tx) * (1 - ty) * F[i, j] + tx * (1 - ty) * F[i + 1, j]
                + (1 - tx) * ty * F[i, j + 1] + tx * ty * F[i + 1, j + 1])

    def interp_all(self, px, py):
        """All eight fields (U, V, Ux, Uy, Vx, Vy, fx, fy) at the points: the same expression as interp()."""
        i, j, tx, ty = self._cell(px, py)
        S = self._stack
        return ((1 - tx) * (1 - ty) * S[:, i, j] + tx * (1 - ty) * S[:, i + 1, j]
                + (1 - tx) * ty * S[:, i, j + 1] + tx * ty * S[:, i + 1, j + 1])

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

    # ---- sampling positions along a straight line
    def line_params(self, P, d, s_end):
        """Sorted parameters 0 < s <= s_end at which P + s d crosses a grid line, with the midpoint of every piece
        and s_end itself (sampler 'mesh'); x-lines repeat with the period where the x sides are periodic."""
        xs, ys = self.xs, self.ys
        pts = [np.array([s_end])]
        if abs(d[1]) > 1e-14:
            s = (ys - P[1]) / d[1]
            pts.append(s[(s > 0) & (s < s_end)])
        if abs(d[0]) > 1e-14:
            if self.sides["left"] == "periodic":
                Lx = xs[-1] - xs[0]
                xend = P[0] + d[0] * s_end
                m0 = int(np.floor((min(P[0], xend) - xs[0]) / Lx)); m1 = int(np.ceil((max(P[0], xend) - xs[0]) / Lx))
                lines = np.concatenate([xs[:-1] + m * Lx for m in range(m0, m1 + 1)])
            else:
                lines = xs
            s = (lines - P[0]) / d[0]
            pts.append(s[(s > 0) & (s < s_end)])
        s = np.unique(np.concatenate(pts))
        s = s[np.concatenate([[True], np.diff(s) > 1e-13 * max(s_end, 1e-300)])]
        mids = 0.5 * (s + np.concatenate([[0.0], s[:-1]]))
        return np.unique(np.concatenate([s, mids]))

    def exit_param(self, P, d, smax):
        s_end = smax
        if abs(d[1]) > 1e-14:
            s_end = min(s_end, ((self.ys[-1] if d[1] > 0 else self.ys[0]) - P[1]) / d[1])
        if self.sides["left"] != "periodic" and abs(d[0]) > 1e-14:
            s_end = min(s_end, ((self.xs[-1] if d[0] > 0 else self.xs[0]) - P[0]) / d[0])
        return s_end

    def ray_params(self, q, er, dd):
        """Parameters 0 = s_0 < ... < s_m = dd along a wall ray."""
        if self.sampler == "uniform":
            m = max(8, int(np.ceil(dd / self.h)))
            return np.linspace(0.0, dd, m + 1)
        s = self.line_params(q, er, dd)
        return np.unique(np.concatenate([[0.0], s, [dd]]))


def seg_foot(p, a0, a1):
    d = a1 - a0; t = float(np.dot(p - a0, d) / np.dot(d, d))
    tc = min(max(t, 0.0), 1.0)
    return a0 + tc * d, tc


def wall_data(F, P, comp):
    """Nearest point of one wall component (polyline) to P: (distance, foot, segments that meet there)."""
    best = None
    for k in range(len(comp) - 1):
        a0, a1 = np.array(comp[k], float), np.array(comp[k + 1], float)
        q, tc = seg_foot(P, a0, a1)
        dd = float(np.hypot(*(P - q)))
        key = (dd, q[0], q[1])
        if best is None or key < best[0]:
            best = (key, q, k, tc)
    (dd, _, _), q, k, tc = best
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
            ss = F.ray_params(q, er, dd)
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
        ss = F.ray_params(q, er, dd)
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
        d = sgn * np.asarray(n_dir, float)
        if F.sampler == "uniform":
            k = np.arange(1, int(smax / h) + 2)
            s_abs = k * h
        else:                                                  # grid-line crossings, midpoints, the exit, one past it
            s_end = F.exit_param(P, d, smax)
            s_abs = F.line_params(P, d, s_end)
            s_abs = np.concatenate([s_abs, [s_end * (1.0 + 1e-9) + 1e-12 * max(smax, 1.0)]]) if s_end < smax else s_abs
        px = P[0] + s_abs * d[0]; py = P[1] + s_abs * d[1]
        if F.sides["left"] == "periodic":                     # periodic sides: the chord continues (wraps)
            Lx = F.xs[-1] - F.xs[0]
            px = F.xs[0] + np.mod(px - F.xs[0], Lx)
        ins = F.inside(px, py)
        kk = int(np.argmin(ins)) if not ins.all() else len(s_abs)
        etype = F.exit_type(px[kk], py[kk]) if kk < len(s_abs) else "periodic"
        res[sgn] = (sgn * s_abs[:kk], px[:kk], py[:kk], etype)
    s_all = np.concatenate([res[-1.0][0][::-1], [0.0], res[1.0][0]])
    px = np.concatenate([res[-1.0][1][::-1], [P[0]], res[1.0][1]])
    py = np.concatenate([res[-1.0][2][::-1], [P[1]], res[1.0][2]])
    q = F.interp_all(px, py)
    uc = q[0] * t_dir[0] + q[1] * t_dir[1]
    s1, s2 = sv2(q[2], q[3], q[4], q[5])
    with np.errstate(invalid="ignore", divide="ignore"):
        gc = np.where(s1 > 0, (s1 - s2) / np.where(s1 > 0, s1 + s2, 1.0), 0.0)
    sg = s1
    fcs = q[6] * t_dir[0] + q[7] * t_dir[1]
    return s_all, uc, gc, sg, fcs, res[-1.0][3], res[1.0][3], len(res[-1.0][0])


def pick_root(tree, rp, dirs, P, tie_rule=True, ntie=None):
    """Nearest root; ties (equal distance to 1e-12 relative, numerical) go to the lexicographically smallest root
    (x, y). tie_rule=False is the control: the search structure's own first answer."""
    kq = 16; nr = len(rp)
    while True:
        dq, iq = tree.query(P, k=min(kq, nr))
        dq = np.atleast_1d(dq); iq = np.atleast_1d(iq)
        tied = dq <= dq[0] * (1 + TIE_RTOL) + 1e-300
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


def roots_of(F, gstar=GSTAR):
    """Roots (g >= g*, sigma1 above the floor) with their chord direction n (right singular vector, oriented by the
    sign of its first non-zero component in (y, x) order) and t = A n / sigma1; the domain maximum of sigma1."""
    xs, ys = F.xs, F.ys
    fl = ~F.solid(xs[:, None] + 0 * ys[None, :], ys[None, :] + 0 * xs[:, None])
    A = np.empty(fl.shape + (2, 2))
    A[..., 0, 0], A[..., 0, 1], A[..., 1, 0], A[..., 1, 1] = F.Ux, F.Uy, F.Vx, F.Vy
    ii, jj = np.nonzero(fl)
    Ab = A[ii, jj]
    Uu, sv, Vt = np.linalg.svd(Ab)
    smax_dom = float(sv[:, 0].max())
    with np.errstate(invalid="ignore", divide="ignore"):
        g = np.where(sv[:, 0] == 0.0, 0.0, (sv[:, 0] - sv[:, 1]) / (sv[:, 0] + sv[:, 1]))
    sel = (g >= gstar) & (sv[:, 0] > SIGMA_FLOOR * smax_dom)
    allp, dirs = [], []
    for k in np.nonzero(sel)[0]:
        nvec = Vt[k, 0].copy()
        if nvec[1] < 0 or (nvec[1] == 0 and nvec[0] < 0):
            nvec = -nvec
        tvec = Ab[k] @ nvec / sv[k, 0]
        allp.append((xs[ii[k]], ys[jj[k]])); dirs.append((nvec, tvec))
    return allp, dirs, smax_dom


def evaluate(F, nodes, kinematic=True, order=None, gstar=GSTAR, tree_perm=None, tie_rule=True):
    """PT2 on the given fluid nodes (list of (i, j)). Returns l and per-node diagnostics."""
    xs, ys = F.xs, F.ys
    pts = np.array([[xs[i], ys[j]] for i, j in nodes])
    allp, dirs, smax_dom = roots_of(F, gstar)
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


# ------------------------------------------------------------------------------------------------ sources of a field
def wls_gradient(xs, ys, Q, periodic_x=False):
    """SU2's NUM_METHOD_GRAD = WEIGHTED_LEAST_SQUARES on a tensor-product quad mesh (nodal data Q[i, j] on xs, ys).
    SU2 solves, at every node, the inverse-distance-squared weighted least-squares problem over its edge neighbours;
    on a tensor grid the neighbours are the (up to) four axis neighbours, the normal matrix is diagonal and each
    derivative is the mean of the one-sided difference quotients over the available neighbours in that direction.
    With periodic_x the first and last x columns are the two images of the periodic pair: each sees the other
    side's neighbour through the period. Returns (dQ/dx, dQ/dy)."""
    nx, ny = Q.shape
    gx = np.zeros_like(Q); gy = np.zeros_like(Q)
    cx = np.zeros(nx); cy = np.zeros(ny)
    for i in range(nx):
        nb = []
        if i > 0:
            nb.append((i - 1, xs[i - 1] - xs[i]))
        if i < nx - 1:
            nb.append((i + 1, xs[i + 1] - xs[i]))
        if periodic_x and i == 0:
            nb.append((nx - 2, xs[nx - 2] - xs[nx - 1]))
        if periodic_x and i == nx - 1:
            nb.append((1, xs[1] - xs[0]))
        for (k, dx) in nb:
            gx[i, :] += (Q[k, :] - Q[i, :]) / dx
        cx[i] = len(nb)
    gx /= cx[:, None]
    for j in range(ny):
        nb = []
        if j > 0:
            nb.append((j - 1, ys[j - 1] - ys[j]))
        if j < ny - 1:
            nb.append((j + 1, ys[j + 1] - ys[j]))
        for (k, dy) in nb:
            gy[:, j] += (Q[:, k] - Q[:, j]) / dy
        cy[j] = len(nb)
    gy /= cy[None, :]
    return gx, gy


def gg_gradient(xs, ys, Q, periodic_x=False):
    """SU2's NUM_METHOD_GRAD = GREEN_GAUSS (the A of record, D87 section 12.6) on a tensor-product quad mesh: the
    median-dual cell of an interior node gives the central difference (Q[i+1] - Q[i-1]) / (x[i+1] - x[i-1]) on any
    spacing; a node on a non-periodic boundary closes its dual cell with the boundary face (value Q[i]) and gets the
    one-sided difference; the two images of a periodic pair get the central difference across the period."""
    nx, ny = Q.shape
    gx = np.empty_like(Q); gy = np.empty_like(Q)
    gx[1:-1] = (Q[2:] - Q[:-2]) / (xs[2:] - xs[:-2])[:, None]
    if periodic_x:
        Lx = xs[-1] - xs[0]
        gx[0] = gx[-1] = (Q[1] - Q[-2]) / (xs[1] - (xs[-2] - Lx))
    else:
        gx[0] = (Q[1] - Q[0]) / (xs[1] - xs[0]); gx[-1] = (Q[-1] - Q[-2]) / (xs[-1] - xs[-2])
    gy[:, 1:-1] = (Q[:, 2:] - Q[:, :-2]) / (ys[2:] - ys[:-2])[None, :]
    gy[:, 0] = (Q[:, 1] - Q[:, 0]) / (ys[1] - ys[0]); gy[:, -1] = (Q[:, -1] - Q[:, -2]) / (ys[-1] - ys[-2])
    return gx, gy


def field_from_nodes(xs, ys, U, V, P, nu, sides, walls, body=(0.0, 0.0), periodic_x=False, solid=None,
                     sampler="mesh", grad=None, gradient="gg"):
    """A Field from nodal U, V, P (arrays (nx, ny)) on a tensor grid. A = WLS gradient (SU2's), f = (U.grad)U +
    grad P (rho = 1) - body, with `body` the constant body force per unit mass the solver applies (the streamwise-
    periodic pressure drop of SU2: its -(Delta p / L) is the body acceleration). grad: optional precomputed
    (Ux, Uy, Vx, Vy, Px, Py)."""
    if grad is None:
        gf = gg_gradient if gradient == "gg" else wls_gradient       # D87 12.6: SU2's Green-Gauss gradient is the A of record
        Ux, Uy = gf(xs, ys, U, periodic_x)
        Vx, Vy = gf(xs, ys, V, periodic_x)
        Px, Py = gf(xs, ys, P, periodic_x)
    else:
        Ux, Uy, Vx, Vy, Px, Py = grad
    fx = U * Ux + V * Uy + Px - body[0]
    fy = U * Vx + V * Vy + Py - body[1]
    return Field(xs, ys, U, V, Ux, Uy, Vx, Vy, fx, fy, nu, sides, walls, solid=solid, sampler=sampler)


def extruded_section(U3, V3, W3, grads3, tol=1e-6):
    """A z-extruded 3-D state (array axis 2 = z, periodic or symmetric in z) reduces to its 2-D section when w = 0
    and every z-derivative vanishes (then the 3x3 A has a zero third row and column and the same (sigma1, sigma2) and
    chord direction as its 2x2 block; D87 section 10 and E87.2). Returns the z-averaged section and the largest
    departure from that, relative to the largest speed, for the caller to assert."""
    scale = max(float(np.max(np.abs(U3))), float(np.max(np.abs(V3))), 1e-300)
    dev = max(float(np.max(np.abs(W3))) / scale,
              max(float(np.max(np.abs(a - a.mean(axis=2, keepdims=True)))) for a in (U3, V3)) / scale,
              float(np.max(np.abs(grads3))) / scale if np.size(grads3) else 0.0)
    return U3.mean(axis=2), V3.mean(axis=2), dev
