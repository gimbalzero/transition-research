"""Result 50: one transported stress intensity for walls, jets and wakes (new module; every other
module and every default is unchanged).  Rule fixed before solving: reports/Turbulent momentum
transport plan.md, Result 50.

    u dsigma/dx + v dsigma/dy = l sqrt(sigma) S^2 - sigma^(3/2)/l + (1/m) d/dy( m C l sqrt(sigma) dsigma/dy )
    nu_t = l sqrt(sigma),   S = du/dy,   m = 1 (planar) or r (axisymmetric)

Local equilibrium (no advection, no diffusion): sigma = l^2 S^2, nu_t = l^2 |S| -- the principle.

Length, one formula with and without walls:

    l = D kappa min( d_w tau^p (r/r_w)^q ,  H(b-, b+) (r/r_b)^q ),   H(a, b) = a b/(a + b)

  owning wall: d_w, tau = |tau_balance|/tau_w,own, D = 1 - exp(-d_w+ sqrt(tau)/A); none -> first
  argument infinite, D = 1.  b-, b+: distances to the nearest bound below / above; bounds are the
  owning wall and the turbulent edges only (inf where none).  Edges: Y_e = y_r + c (y_1% - y_r).

Two drivers share every closure function:
  parallel()  fully developed flows (d/dx = 0): pseudo-time on the turbulence equations,
              momentum (nu + nu_t) S = tau (forcing-set stress).
  march()     thin shear layers (boundary layers, jets, wake, mixing layer, wall jet), implicit in x,
              Picard-coupled, with remeshing that follows the layer.
closure = "sigma" (the rule; C = 0 and no advection gives the principle), "principle" (local
equilibrium, nu_t = l^2|S|) or "komega" (Wilcox 2006: cross-diffusion, stress limiter, f_beta).
fe = dict(Ce=...) (Result 57, off by default) replaces l^2|S| in the 'principle' closure by the finite-eddy
law nu_t = C_e l^2 u_e/(2s), s = l/kappa, u_e = 2 sqrt(3) x the r.m.s. of U over [y - s, y + s] (finite_eddy.py).
closure = "carried" (Result 53) carries l with growth constant alpha; engulf=True (Result 54, off by
default) adds engulfment: non-turbulent fluid inside the span l/kappa of a turbulent eddy takes the size
of the largest such eddy at its turnover rate sqrt(sigma)/l (function engulf_terms()).
closure = "region" (Result 56; constant lam = Lambda) is local and has no transported quantity:
    nu_t = min( l_w^2 |S| , Lambda W sqrt(tau_R) )
l_w the principle's uncapped wall length of the owning wall (inf where no wall owns the point), tau_R the
peak |tau| of the turbulent region and W its stress-weighted size (function region_scale()); tau is the
forcing-set / momentum-balance stress. No edge is used.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import solve_banded

from .principle import CONST as _PC
from . import finite_eddy as _FE
from . import numerics as _num
from . import baselines as _BL

CONST = dict(kappa=_PC["kappa"], A=_PC["A"], p=_PC["p"], q=0.352, c=_PC["c"])
INF = np.inf

# Wilcox (2006) k-omega
KW06 = dict(alpha=13 / 25, beta0=0.0708, bstar=0.09, sk=0.6, sw=0.5, sd=0.125, clim=7 / 8)


# ------------------------------------------------------------------------------------------------
# linear algebra and finite-volume operators (metric m, nodes y)
# ------------------------------------------------------------------------------------------------
def tri(lo, di, up, rhs):
    n = len(di)
    ab = np.zeros((3, n)); ab[0, 1:] = up[:-1]; ab[1] = di; ab[2, :-1] = lo[1:]
    return solve_banded((1, 1), ab, rhs)


def fv(y, m):
    """Face metric and node volumes (half cells at both ends)."""
    dy = np.diff(y)
    mf = 0.5 * (m[1:] + m[:-1])
    vol = np.empty(len(y))
    vol[1:-1] = m[1:-1] * 0.5 * (y[2:] - y[:-2])
    vol[0] = 0.5 * dy[0] * max(m[0], 0.5 * mf[0])
    vol[-1] = 0.5 * dy[-1] * max(m[-1], 0.5 * mf[-1])
    return dy, mf, np.maximum(vol, 1e-300)


def face_K(K, mean="harmonic"):
    """Face diffusivity. harmonic (default): zero across a turbulent front (an arithmetic mean leaks
    the diffusivity half a cell into non-turbulent fluid every step); second order where K is smooth.
    arithmetic (Result 53, sigma only): the consistent form for degenerate diffusion, whose front
    moves at a finite speed (a harmonic mean freezes such a front on any grid)."""
    a, b = K[1:], K[:-1]
    if mean == "arithmetic":
        return 0.5 * (a + b)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(a + b > 0, 2 * a * b / np.where(a + b > 0, a + b, 1.0), 0.0)


def diff_coeffs(y, m, K, mean="harmonic"):
    """aw, ae of (1/m) d/dy(m K d./dy): row i is aw*f[i-1] - (aw+ae) f[i] + ae*f[i+1].
    End rows include the face toward the interior (a zero-flux end is then just these rows)."""
    dy, mf, vol = fv(y, m)
    kfa = face_K(K, mean)
    kf = mf * kfa / dy
    aw = np.zeros(len(y)); ae = np.zeros(len(y))
    aw[1:] = kf / vol[1:]; ae[:-1] = kf / vol[:-1]
    return aw, ae


def upwind(v, y):
    """cw, ce of v df/dy (first-order upwind) at interior nodes."""
    cw = np.zeros_like(y); ce = np.zeros_like(y)
    dm = np.ones_like(y); dp = np.ones_like(y)
    dm[1:] = np.diff(y); dp[:-1] = np.diff(y)
    pos = v > 0
    cw[1:-1] = np.where(pos[1:-1], v[1:-1] / dm[1:-1], 0.0)
    ce[1:-1] = np.where(~pos[1:-1], -v[1:-1] / dp[1:-1], 0.0)
    return cw, ce


def H(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    with np.errstate(invalid="ignore", divide="ignore"):
        out = np.where(np.isinf(a), b, np.where(np.isinf(b), a, a * b / np.maximum(a + b, 1e-300)))
    return np.maximum(out, 0.0)


# ------------------------------------------------------------------------------------------------
# the length rule
# ------------------------------------------------------------------------------------------------
def length(dw, tauhat, dwplus, bm, bp, rw=1.0, rb=1.0, const=None, pplus=None, outer=None):
    """l = D kappa min(d_w tau^p rw^q, H(b-, b+) rb^q).  dw = inf where no wall owns the point
    (then D = 1 and the first argument is absent).  rw = r/r_w, rb = r/r_b (1 for planar).
    outer (Result 82 option): replaces H(b-, b+) by the given length / kappa (None: unchanged).
    Baselines of the first test ladder (withdrawn 2026-12-16 after the judge's audit; kept as options, const keys,
    absent = unchanged; the rebuilt ladder uses src/turbmom/baselines.py through the option ladder= of the drivers):
      const["damp"] = False   no wall damping (D = 1);
      const["outer_fac"] = f  the outer (edge) argument multiplied by f.
    With p = q = 0 and damp False this is the 'bare' length kappa min(d_w, H(b-, b+)).
    Sketch option (2026-12-16, reports/turbmom_ops/sketches/stripped_rule.md; absent = unchanged):
      const["damp_s"] = s     damping argument d_w+ tau_hat^s / A instead of d_w+ sqrt(tau_hat) / A
                              (s = 0: the textbook Van Driest form 1 - exp(-d_w+/A))."""
    k = {**CONST, **(const or {})}
    dw = np.asarray(dw, float)
    t = np.maximum(np.asarray(tauhat, float), 1e-30)
    wall = np.isfinite(dw)
    first = np.where(wall, np.where(wall, dw, 0.0) * t ** k["p"] * np.asarray(rw) ** k["q"], INF)
    second = (H(bm, bp) if outer is None else np.asarray(outer, float)) * np.asarray(rb) ** k["q"]
    if k.get("outer_fac") is not None:                           # ladder baseline 'fixed factor' (absent = unchanged)
        second = second * float(k["outer_fac"])
    if k.get("damp", True) is False:                             # ladder baseline 'bare' (absent = unchanged)
        return k["kappa"] * np.minimum(first, second)
    A = k["A"]
    if k.get("Bp_adv") and pplus is not None:
        # Result 73 (option, off by default): adverse-gradient thinning of the viscous layer, Kays & Crawford
        # (1980): A_eff = A / (1 + B_adv p+) where the wall p+ > 0; unchanged where p+ <= 0
        A = A / (1.0 + k["Bp_adv"] * np.maximum(np.asarray(pplus, float), 0.0))
    ts = np.sqrt(t) if k.get("damp_s") is None else t ** float(k["damp_s"])   # sketch option (absent = unchanged)
    D = np.where(wall, 1.0 - np.exp(-np.where(wall, dwplus, 0.0) * ts / A), 1.0)
    return D * k["kappa"] * np.minimum(first, second)


def _vertex_y(y, u, i):
    """D86 item 9' (amendment 1): vertex of the parabola in y through nodes i-1, i, i+1 (origin-independent);
    the node itself at a chord end or where the parabola degenerates."""
    if i < 1 or i + 1 >= len(y):
        return float(y[i])
    t = np.asarray(y[i - 1:i + 2], float); f = np.asarray(u[i - 1:i + 2], float)
    a2, a1, _ = np.linalg.solve(np.vstack([t**2, t, np.ones(3)]).T, f)
    if a2 == 0.0:
        return float(y[i])
    return float(min(max(-a1 / (2.0 * a2), t[0]), t[2]))


def lobe_anchor(y, u, y1, inward_down, stop, dmax, dip=0.01, eps=1e-9):
    """D86 item 9' (option edge_anchor='lobe', off by default): far end of the one-signed strain lobe that reaches
    the 1% point y1. Walking inward from y1, follow the running extremum of u in the direction u moves away from
    the stream; the lobe ends there once u has come back from it by more than dip * dmax (dmax = max|u - U_s| of
    that side), else at the chord end (wall or symmetry plane, y[0] / y[-1]) or at stop (the other side's 1% point).
    eps * dmax: the first increment that fixes the walk's direction."""
    n = len(y)
    if inward_down:
        idx = [k for k in range(min(int(np.searchsorted(y, y1)), n - 1), -1, -1) if y[k] <= y1]
    else:
        idx = [k for k in range(max(int(np.searchsorted(y, y1)) - 1, 0), n) if y[k] >= y1]
    if not idx:
        return float(y[0] if inward_down else y[-1])
    sgn = 0; ext = idx[0]
    for k in idx:
        if stop is not None and ((inward_down and y[k] <= stop) or (not inward_down and y[k] >= stop)):
            return float(stop)
        if sgn == 0:
            dl = u[k] - u[idx[0]]
            if abs(dl) > eps * dmax:
                sgn = 1 if dl > 0 else -1; ext = k
            continue
        if sgn * (u[k] - u[ext]) > 0:
            ext = k
        elif sgn * (u[ext] - u[k]) > dip * dmax:
            return _vertex_y(y, sgn * np.asarray(u, float), ext)
    end = float(y[idx[-1]])
    if stop is None:
        return end
    return max(end, float(stop)) if inward_down else min(end, float(stop))


def edges(y, u, lower, U_lo, U_hi, c=CONST["c"], anchor=None):
    """Turbulent edges (Y_lo, Y_hi), None where the side faces no free stream.
    lower: 'wall' | 'symmetry' | 'stream'.  The upper side always faces a stream (U_hi).
    anchor (D86 item 9', option; None = unchanged): 'lobe' stretches each edge about the far end of the one-signed
    strain lobe that reaches it (lobe_anchor) instead of the wall / axis / halfway point."""
    def one_side(Us, from_top):
        """First point, going outward from the maximum of |u - U_stream|, where it has fallen to 1% of
        that maximum (the convention of bl.delta99 and walljet.edge)."""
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
    y1hi = one_side(U_hi, True)
    if anchor == "lobe":
        if y1hi is None:
            return None, None
        y1lo = one_side(U_lo, False) if lower == "stream" else None
        ah = lobe_anchor(y, u, y1hi, True, y1lo, float(np.max(np.abs(u - U_hi))))
        Yhi = ah + c * (y1hi - ah)
        if lower != "stream":
            return None, Yhi
        al = lobe_anchor(y, u, y1lo, False, y1hi, float(np.max(np.abs(u - U_lo))))
        return al + c * (y1lo - al), Yhi
    if anchor is not None:
        raise ValueError(f"edge_anchor {anchor!r}")
    if lower in ("wall", "symmetry"):
        yr = y[0]
        return None, (None if y1hi is None else yr + c * (y1hi - yr))
    y1lo = one_side(U_lo, False)
    g = (u - U_lo) / (U_hi - U_lo)
    yr = float(np.interp(0.5, g, y)) if g[-1] > g[0] else float(np.interp(0.5, g[::-1], y[::-1]))
    return yr + c * (y1lo - yr), yr + c * (y1hi - yr)


# ------------------------------------------------------------------------------------------------
# turbulence-equation steps (implicit, lagged coefficients); shared by both drivers
# ------------------------------------------------------------------------------------------------
def sigma_step(y, m, sig, l, S, C, adv, bc_lo, bc_hi, floor_rel=1e-10, mean="harmonic"):
    """One implicit update of the sigma equation.  adv = (ux, cw, ce, rhs0): ux sigma - ... with
    ux = 1/dt (parallel) or u/dx (march), rhs0 = ux * sigma_old.  bc: 'zero' (sigma = 0) or 'flux'."""
    ux, cw, ce, rhs0 = adv
    smax = max(float(np.max(sig)), 1e-300)
    rs = np.sqrt(np.maximum(sig, floor_rel * smax))
    lpos = l > 0
    K = C * l * rs
    aw, ae = diff_coeffs(y, m, K, mean) if C > 0 else (np.zeros_like(y), np.zeros_like(y))
    dis = np.where(lpos, rs / np.where(lpos, l, 1.0), 0.0)
    di = ux + aw + ae + cw + ce + dis
    lo = -(aw + cw); up = -(ae + ce)
    rhs = rhs0 + l * rs * S**2
    # l = 0: sigma = 0 (infinite dissipation)
    z = ~lpos
    di = np.where(z, 1.0, di); rhs = np.where(z, 0.0, rhs); lo = np.where(z, 0.0, lo); up = np.where(z, 0.0, up)
    if bc_lo == "zero":
        di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
    if bc_hi == "zero":
        di[-1], lo[-1], rhs[-1] = 1.0, 0.0, 0.0
    return np.maximum(tri(lo, di, up, rhs), 0.0)


# ------------------------------------------------------------------------------------------------
# Result 53: the carried eddy length (option closure="carried"; constant alpha)
#   u dl/dx + (v + v_s) dl/dy = alpha sqrt(sigma) (1 - l/l_w),   v_s = F_sigma/sigma
#   l_w = D kappa d_w tau^p (r/r_w)^q (owning wall; inf where no wall owns the point)
# ------------------------------------------------------------------------------------------------
def wall_length(dw, tauhat, dwplus, rw=1.0, const=None):
    """l_w = D kappa d_w tau_hat^p (r/r_w)^q, uncapped; inf where dw = inf (no owning wall)."""
    k = {**CONST, **(const or {})}
    dw = np.asarray(dw, float)
    t = np.maximum(np.asarray(tauhat, float), 0.0)
    wall = np.isfinite(dw)
    dwz = np.where(wall, dw, 0.0)
    D = 1.0 - np.exp(-np.where(wall, dwplus, 0.0) * np.sqrt(t) / k["A"])
    lw = D * k["kappa"] * dwz * t ** k["p"] * np.asarray(rw, float) ** k["q"]
    return np.where(wall, lw, INF)


# ------------------------------------------------------------------------------------------------
# Result 56: region-size limit (option closure="region"; constant lam = Lambda)
# ------------------------------------------------------------------------------------------------
REGION_MIN = 0.01        # a zero-stress surface counts only if the region beyond it reaches 1% of tau_R


def region_scale(y, tau, mirror=False, r=None):
    """(W, tau_R) of the turbulent region from the stress tau at nodes y (whole domain; zero-stress
    surfaces interior).  Planar: W = int|tau| dy / tau_R, doubled when the domain ends at a mirror plane
    (symmetry plane, axis of a planar layer, free-slip surface).  Axisymmetric (r = radius at the nodes,
    the domain spanning axis to edge or wall): W = sqrt(2 int|tau| r dr / tau_R), the radius of the
    equivalent stress-weighted disc."""
    a = np.abs(np.asarray(tau, float))
    tR = float(a.max())
    if tR <= 0.0:
        return 0.0, 0.0
    if r is None:
        W = float(np.trapezoid(a, y)) / tR * (2.0 if mirror else 1.0)
    else:
        W = float(np.sqrt(2.0 * abs(np.trapezoid(a * np.asarray(r, float), y)) / tR))
    return W, tR


def wall_region_end(tau):
    """Index of the last node owned by the wall at index 0: up to the first sign change of tau beyond which
    the opposite-sign region reaches REGION_MIN of max|tau| (n-1 if none)."""
    a = np.asarray(tau, float); n = len(a)
    tR = float(np.abs(a).max())
    s0 = np.sign(a[0]) if a[0] != 0 else 1.0
    opp = np.where(np.sign(a) == -s0)[0]
    for k in opp:
        # region beyond k: until the sign returns to s0
        back = np.where(np.sign(a[k:]) == s0)[0]
        e = k + (back[0] if len(back) else n - k)
        if np.abs(a[k:e]).max() >= REGION_MIN * tR:
            return k - 1
    return n - 1


def region_nut(y, S, tau, nu, lam, lower, const=None, r=None, mirror=False, scale=None, tau_hat=None):
    """Result 56 for thin layers: nu_t = min(l_w^2|S|, lam W sqrt(tau_R)); lower = 'wall' (wall at y[0],
    owns its stress region), otherwise no wall (l_w = inf).  tau: the momentum-balance stress (ownership,
    and W, tau_R unless scale = (W, tau_R) is given); tau_hat: the wall branch's stress factor (amendment 1:
    the forcing-set stress tau_w + y dp/dx over tau_w in marched layers; default |tau|/tau_w)."""
    W, tR = region_scale(y, tau, mirror=mirror, r=r) if scale is None else scale
    cap = lam * W * np.sqrt(tR)
    n = len(y)
    if lower == "wall":
        tw = max(abs(float(tau[0])), 1e-300)
        j0 = wall_region_end(tau)
        own = np.arange(n) <= j0
        dw = np.where(own, y - y[0], INF)
        th = np.abs(tau) / tw if tau_hat is None else np.maximum(np.asarray(tau_hat, float), 0.0)
        lw = wall_length(dw, th, np.where(own, dw, 0.0) * np.sqrt(tw) / nu, 1.0, const)
        nw = np.where(own, np.where(own, lw, 0.0) ** 2 * np.abs(S), INF)
    else:
        nw = np.full(n, INF)
    return np.minimum(nw, cap), dict(W=W, tR=tR, cap=cap)


# Result 59: region-size length limit inside the sigma front (option closure="region_front"; constant lam)
#   nu_t = l sqrt(sigma),  l = min(l_w, lam W),  l_w = kappa D d_w min(tau_hat, 1)^p (r/r_w)^q
#   W, tau_R over the turbulent region (sigma > 0) from the forcing-set / momentum-balance stress
FRONT_THR = 1e-12


def front_length(y, tau, sig, nu, lam, lower, const=None, r=None, mirror=False, tau_hat=None):
    """l = min(l_w, lam W) for thin layers.  lower='wall': the wall at y[0] owns its stress region
    (Result 56's ownership on tau); tau_hat: the wall branch's forcing-set stress factor (capped at 1 here);
    otherwise no wall (l_w = inf).  W, tau_R from tau over the points with sigma > FRONT_THR max(sigma)."""
    n = len(y)
    sig = np.asarray(sig, float)
    turb = sig > FRONT_THR * max(float(sig.max()), 1e-300)
    W, tR = region_scale(y, np.where(turb, tau, 0.0), mirror=mirror, r=r)
    if lower == "wall":
        tw = max(abs(float(tau[0])), 1e-300)
        j0 = wall_region_end(tau)
        own = np.arange(n) <= j0
        dw = np.where(own, y - y[0], INF)
        th = np.abs(tau) / tw if tau_hat is None else np.asarray(tau_hat, float)
        th = np.clip(th, 0.0, 1.0)
        lw = wall_length(dw, th, np.where(own, dw, 0.0) * np.sqrt(tw) / nu, 1.0, const)
    else:
        lw = np.full(n, INF)
    return np.minimum(lw, lam * W), dict(W=W, tR=tR)


def balance_stress(y, u, uo, v, dx, lower, tw=0.0, dpdx=0.0, m=None):
    """Momentum-balance stress tau = (nu + nu_t) du/dy from the integrated thin-layer equation,
    (1/m) d(m tau)/dy = u u_x + v u_y - U_e U_e': from the wall (tau = tw), the centre plane / axis
    (tau = 0) or the low-speed free stream (tau = 0) at y[0]."""
    conv = u * (u - uo) / dx + v * np.gradient(u, y) - dpdx
    mm = np.ones(len(y)) if m is None else np.asarray(m, float)
    I = np.concatenate([[0.0], np.cumsum(0.5 * (mm[1:] * conv[1:] + mm[:-1] * conv[:-1]) * np.diff(y))])
    if lower == "wall":
        return tw + I
    if m is None:
        return I
    return np.where(mm > 0, I / np.maximum(mm, 1e-300), 0.0)


def balance_stress_discrete(y, u, uo, ux, cw, ce, dpdx, tau0):
    """Momentum-balance stress from the discrete thin-layer operator of march() (planar): with
    conv_i = ux_i (u_i - uo_i) + cw_i (u_i - u_i-1) + ce_i (u_i - u_i+1) - dpdx, the face fluxes obey
    F_i+1/2 = F_i-1/2 + vol_i conv_i exactly when the step has converged; F_1/2 = tau0 (wall stress, or 0
    at a centre plane / low-speed free stream).  Returned at the nodes (mean of the adjacent faces)."""
    n = len(y)
    _, _, vol = fv(y, np.ones(n))
    conv = ux * (u - uo) - dpdx
    conv[1:-1] += cw[1:-1] * (u[1:-1] - u[:-2]) + ce[1:-1] * (u[1:-1] - u[2:])
    F = tau0 + np.concatenate([[0.0], np.cumsum(vol[1:-1] * conv[1:-1])])     # faces 1/2 ... n-3/2
    tau = np.empty(n)
    tau[0] = tau0
    tau[1:-1] = 0.5 * (F[:-1] + F[1:])
    tau[-1] = F[-1]
    return tau


def drift_velocity(y, sig, l, C, mean="arithmetic", lower="flux"):
    """Node drift velocity v_s = F_sigma/sigma of the sigma flux F = -C l sqrt(sigma) dsigma/dy:
    face flux over the donor-node sigma (the conservative donor-cell form of the flux l*F of
    l*sigma), averaged to the nodes.  lower='flux': y[0] is a symmetry plane (mirror face)."""
    n = len(y)
    if C <= 0:
        return np.zeros(n)
    K = C * l * np.sqrt(np.maximum(sig, 0.0))
    Kf = face_K(K, mean)
    dy = np.diff(y)
    F = -Kf * np.diff(sig) / dy
    donor = np.where(F > 0, sig[:-1], sig[1:])
    with np.errstate(invalid="ignore", divide="ignore"):
        vf = np.where(donor > 0, F / np.where(donor > 0, donor, 1.0), 0.0)
    v = np.zeros(n)
    v[1:-1] = 0.5 * (vf[:-1] + vf[1:])
    v[0] = 0.0 if lower == "flux" else vf[0]
    v[-1] = vf[-1]
    return v


def engulf_terms(y, sig, l, lw, kappa=CONST["kappa"], thr=1e-12):
    """Result 54: engulfment rate g and target l_e at non-turbulent points (sigma <= thr * max), where
    l_e = max{ l(y') : sigma(y') > 0, |y - y'| <= l(y')/kappa } (the largest eddy whose span reaches y)
    and g = sqrt(sigma_e)/l_e (that eddy's turnover rate).  g = 0 where no eddy reaches, at turbulent
    points and where l_w = 0 (the wall limit prevails)."""
    n = len(y)
    g = np.zeros(n); le = np.zeros(n)
    smax = float(np.max(sig)) if n else 0.0
    if smax <= 0:
        return g, le
    turb = sig > thr * smax
    lw = np.broadcast_to(np.asarray(lw, float), (n,))
    rec = ~turb & ~(np.isfinite(lw) & (lw <= 0))
    don = np.where(turb & (l > 0))[0]
    if not rec.any() or len(don) == 0:
        return g, le
    reach = l[don] / kappa
    a = np.searchsorted(y, y[don] - reach, "left")
    b = np.searchsorted(y, y[don] + reach, "right")
    crec = np.concatenate([[0], np.cumsum(rec)])
    k = crec[b] - crec[a] > 0
    don, a, b = don[k], a[k], b[k]
    for j, aa, bb in sorted(zip(don, a, b), key=lambda t: l[t[0]]):     # larger eddies overwrite
        m = rec[aa:bb]
        le[aa:bb][m] = l[j]
        g[aa:bb][m] = np.sqrt(sig[j]) / l[j]
    return g, le


def l_step(y, sig, l_old, lw, alpha, ux, lin, rhs0, w, bc_lo, bc_hi, eng=None):
    """One implicit update of the length equation:
        ux l + lin l + w dl/dy (upwind) + (alpha sqrt(sigma)/l_w) l = rhs0 + alpha sqrt(sigma)
    ux, rhs0: time/march terms (rhs0 = ux l_old minus any explicit part); lin: linear similarity term
    (>= 0 here); w: total transverse velocity (v + v_s).  l = 0 where l_w = 0.  bc 'zero' (l = 0) or
    'free' (upwind only)."""
    rs = np.sqrt(np.maximum(sig, 0.0))
    fin = np.isfinite(lw)
    relax = np.where(fin & (lw > 0), alpha * rs / np.where(fin & (lw > 0), lw, 1.0), 0.0)
    cw, ce = upwind(w, y)
    di = ux + lin + cw + ce + relax
    lo = -cw.copy(); up = -ce.copy()
    rhs = rhs0 + alpha * rs
    if eng is not None:                                   # Result 54: engulfment E = g (l_e - l)
        di = di + eng[0]; rhs = rhs + eng[0] * eng[1]
    z = fin & (lw <= 0)
    di = np.where(z, 1.0, di); rhs = np.where(z, 0.0, rhs); lo = np.where(z, 0.0, lo); up = np.where(z, 0.0, up)
    if bc_lo == "zero":
        di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
    if bc_hi == "zero":
        di[-1], lo[-1], rhs[-1] = 1.0, 0.0, 0.0
    ln = np.maximum(tri(lo, di, up, rhs), 0.0)
    return np.where(ln > 1e-12 * max(float(ln.max()), 1e-300), ln, 0.0)   # no denormal lengths


def komega_step(y, m, k, w, S, nu, adv_k, adv_w, bc_lo, bc_hi, kinf=0.0, winf=0.0, wwall=None,
                chi=None):
    """One implicit update of Wilcox (2006) k-omega.  bc: 'wall' (k = 0, omega = wwall at the first
    node off the wall), 'flux', or 'stream' (k = kinf, omega = winf)."""
    c = KW06
    wt = np.maximum(w, c["clim"] * np.abs(S) / np.sqrt(c["bstar"]))
    nut = k / wt
    P = nut * S**2
    beta = c["beta0"] * (np.ones_like(k) if chi is None else (1 + 85 * chi) / (1 + 100 * chi))
    # k
    ux, cw, ce, rhs0 = adv_k
    aw, ae = diff_coeffs(y, m, nu + c["sk"] * k / w)
    di = ux + aw + ae + cw + ce + c["bstar"] * w
    lo = -(aw + cw); up = -(ae + ce); rhs = rhs0 + P
    for side, bc in ((0, bc_lo), (-1, bc_hi)):
        if bc == "wall":
            di[side], rhs[side] = 1.0, 0.0
            (up if side == 0 else lo)[side] = 0.0
        elif bc == "stream":
            di[side], rhs[side] = 1.0, kinf
            (up if side == 0 else lo)[side] = 0.0
    kn = np.maximum(tri(lo, di, up, rhs), 1e-30)
    if bc_lo == "wall":
        kn[0] = 0.0
    if bc_hi == "wall":
        kn[-1] = 0.0
    # omega
    ux, cw, ce, rhs0 = adv_w
    aw, ae = diff_coeffs(y, m, nu + c["sw"] * k / w)
    dk = np.gradient(kn, y); dw_ = np.gradient(w, y)
    cd = c["sd"] / w * np.maximum(dk * dw_, 0.0)
    di = ux + aw + ae + cw + ce + beta * w
    lo = -(aw + cw); up = -(ae + ce)
    rhs = rhs0 + c["alpha"] * (w / wt) * S**2 + cd
    for side, bc in ((0, bc_lo), (-1, bc_hi)):
        if bc == "wall":
            idx = [0, 1] if side == 0 else [-1, -2]
            for i in idx:
                di[i], rhs[i] = 1.0, wwall
                lo[i] = 0.0; up[i] = 0.0
        elif bc == "stream":
            di[side], rhs[side] = 1.0, winf
            (up if side == 0 else lo)[side] = 0.0
    wn = np.maximum(tri(lo, di, up, rhs), 1e-30)
    return kn, wn


def komega_nut(k, w, S):
    return k / np.maximum(w, KW06["clim"] * np.abs(S) / np.sqrt(KW06["bstar"]))


# ------------------------------------------------------------------------------------------------
# parallel (fully developed) flows
# ------------------------------------------------------------------------------------------------
def parallel(y, tau, nu, upper="symmetry", r=None, closure="sigma", C=0.0, iters=200000, tol=1e-11,
             cfl=0.5, split=None, sig0=None, const=None, verbose=False, alpha=None, engulf=False, fe=None, lam=None,
             init=None, ladder=None):
    """Fully developed flow, wall at y[0]; at y[-1] a symmetry plane / axis / free-slip surface
    (upper='symmetry') or a second wall (upper='wall').  tau: forcing-set total stress at the
    nodes (dimensional; sign as dU/dy).  r: radius at the nodes (axisymmetric), None planar.
    Ownership: one wall owns everything; two walls split at the zero-stress node (split=index, or
    detected), at mid-gap if tau keeps its sign, a frictionless wall owns nothing."""
    y = np.asarray(y, float); tau = np.asarray(tau, float); n = len(y)
    m = np.ones(n) if r is None else np.asarray(r, float)
    tw_lo = abs(tau[0])
    if upper == "wall":
        tw_hi = abs(tau[-1])
        if split is not None:
            j0 = int(split)
        elif tw_hi <= 1e-9 * tw_lo:
            j0 = n - 1
        else:
            sc = np.where(np.sign(tau[:-1]) * np.sign(tau[1:]) < 0)[0]
            j0 = int(sc[0] + (abs(tau[sc[0] + 1]) < abs(tau[sc[0]]))) if len(sc) else int(np.argmin(np.abs(y - 0.5 * y[-1])))
        lower = np.arange(n) <= j0
        dw = np.where(lower, y - y[0], y[-1] - y)
        tw = np.where(lower, tw_lo, tw_hi)
    else:
        lower = np.ones(n, bool); j0 = n - 1
        dw = y - y[0]; tw = np.full(n, tw_lo)
    tw = np.maximum(tw, 1e-300)
    dwp = dw * np.sqrt(tw) / nu
    th = np.abs(tau) / tw
    if r is None:
        rw = 1.0
    else:
        rw = np.where(lower, m / m[0], m / m[-1]) if upper == "wall" else m / m[0]
    # no edges in a parallel flow: H(b-, b+) = d_w, r_b = r_w
    pp = None
    if (const or {}).get("Bp_adv"):
        # Result 73: wall p+ = d(tau/tau_w)/dy+ at each wall, from the forcing-set stress (sign: away from that wall)
        p_lo = (th[1] - th[0]) / max(dwp[1] - dwp[0], 1e-300)
        p_hi = (th[-2] - th[-1]) / max(dwp[-2] - dwp[-1], 1e-300) if upper == "wall" else p_lo
        pp = np.where(lower, p_lo, p_hi)
    l = length(dw, th, dwp, dw, INF, rw, rw, const, pplus=pp)
    if ladder is not None:
        # test-ladder baseline (option, absent = unchanged): textbook length of baselines.py, closure 'principle'
        l = _BL.parallel_length(ladder["rule"], dw, dwp, y, upper)
    S = tau / nu
    bc_hi = "zero" if upper == "wall" else "flux"
    if closure == "region_front":
        # Result 59: no front in a parallel flow (sigma > 0 off the walls); l = min(l_w(min(tau_hat,1)), lam W)
        if r is not None and upper == "wall":
            raise ValueError("closure='region_front': annular two-wall regions are not implemented")
        Wr, tRr = region_scale(y, tau, mirror=(upper != "wall"), r=r)
        lw = wall_length(dw, np.minimum(th, 1.0), dwp, rw, const)
        l = np.minimum(lw, lam * Wr)
        S_ = tau / nu
        for _ in range(400):
            S_ = 0.5 * S_ + 0.5 * tau / (nu + l**2 * np.abs(S_))
        sig = (l * S_) ** 2 if sig0 is None else np.asarray(sig0, float).copy()
        zero = np.zeros(n)
        for it in range(iters):
            nut = l * np.sqrt(sig)
            S = tau / (nu + nut)
            rs = np.sqrt(np.maximum(sig, 1e-30))
            rate = np.where(l > 0, rs / np.where(l > 0, l, 1.0) + np.abs(S), 1.0)
            dt = cfl / np.maximum(rate, 1e-300)
            ux = 1.0 / dt
            sn = sigma_step(y, m, sig, l, S, C, (ux, zero, zero, ux * sig), "zero", bc_hi, mean="arithmetic")
            ch = np.max(np.abs(sn - sig)) / max(np.max(sig), 1e-300)
            sig = sn
            if ch < tol:
                break
        nut = l * np.sqrt(sig); S = tau / (nu + nut)
        U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
        return dict(y=y, U=U, S=S, nut=nut, sigma=sig, l=l, lw=lw, j0=j0, iters=it + 1, W=Wr, tau_R=tRr,
                    frac_capped=float(np.mean(lw > lam * Wr)))
    if closure == "region":
        # Result 56: the domain is the whole turbulent region (upper 'wall'), or half of it mirrored at a
        # symmetry plane / free-slip surface; axisymmetric: the disc (equivalent radius)
        if r is not None and upper == "wall":
            raise ValueError("closure='region': annular two-wall regions are not implemented")
        Wr, tRr = region_scale(y, tau, mirror=(upper != "wall"), r=r)
        cap = lam * Wr * np.sqrt(tRr)
        for it in range(iters):
            nut = np.minimum(l**2 * np.abs(S), cap)
            Sn = tau / (nu + nut)
            if np.max(np.abs(Sn - S)) < tol * np.max(np.abs(tau / nu)):
                S = Sn; break
            S = 0.5 * S + 0.5 * Sn
        nut = np.minimum(l**2 * np.abs(S), cap); sig = nut * np.abs(S)
        U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
        return dict(y=y, U=U, S=S, nut=nut, sigma=sig, l=l, j0=j0, iters=it + 1, sig_eq=(l * S) ** 2,
                    W=Wr, tau_R=tRr, cap=cap, frac_capped=float(np.mean(l**2 * np.abs(S) > cap)))
    if closure == "principle":
        kap = {**CONST, **(const or {})}["kappa"]
        fe_hi = "wall" if upper == "wall" else "mirror"

        def _nut(S):
            if fe is None:
                return l**2 * np.abs(S)
            U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
            return _FE.nut_fe(y, U, l, kap, fe, "wall", fe_hi)
        # R106 options (defaults unchanged): cap multiplier, loop record, warm start init = dict(y, S)
        init = _num.take_init("sigma.parallel") if init is None else init
        if init is not None:
            S = _num.interp(y, init["y"], init["S"])
        iters = _num.cap("sigma.parallel", iters)
        lr = _num.loop("sigma.parallel", iters, tol, n_y=n, y1=float(y[1] - y[0]), warm=init is not None)
        hit = True
        for it in range(iters):
            nut = _nut(S)
            Sn = tau / (nu + nut)
            if lr is not None:
                lr.value(np.sum(0.5 * (Sn[1:] + Sn[:-1]) * np.diff(y)))
            if np.max(np.abs(Sn - S)) < tol * np.max(np.abs(tau / nu)):
                S = Sn; hit = False; break
            S = 0.5 * S + 0.5 * Sn
        if lr is not None:
            lr.end(it + 1, hit); lr.done()
        _num.save("sigma.parallel", y=y, S=S)
        nut = _nut(S); sig = nut * np.abs(S)
    elif closure == "sigma":
        # start from the local equilibrium (the principle)
        S_ = tau / nu
        for _ in range(400):
            S_ = 0.5 * S_ + 0.5 * tau / (nu + l**2 * np.abs(S_))
        sig = (l * S_) ** 2 if sig0 is None else np.asarray(sig0, float).copy()
        zero = np.zeros(n)
        for it in range(iters):
            nut = l * np.sqrt(sig)
            S = tau / (nu + nut)
            rs = np.sqrt(np.maximum(sig, 1e-30))
            # local pseudo-time step: cfl turnover times (and diffusion-limited where relevant)
            rate = np.where(l > 0, rs / np.where(l > 0, l, 1.0) + np.abs(S), 1.0)
            dt = cfl / np.maximum(rate, 1e-300)
            ux = 1.0 / dt
            sn = sigma_step(y, m, sig, l, S, C, (ux, zero, zero, ux * sig), "zero", bc_hi)
            ch = np.max(np.abs(sn - sig)) / max(np.max(sig), 1e-300)
            sig = sn
            if verbose and it % 2000 == 0:
                print(it, ch)
            if ch < tol:
                break
        nut = l * np.sqrt(sig); S = tau / (nu + nut)
    elif closure == "carried":
        # Result 53: l carried, local equilibrium l = l_w (the principle's wall length)
        lw = wall_length(dw, th, dwp, rw, const)
        kk = {**CONST, **(const or {})}["kappa"]
        l = lw.copy()
        S_ = tau / nu
        for _ in range(400):
            S_ = 0.5 * S_ + 0.5 * tau / (nu + l**2 * np.abs(S_))
        sig = (l * S_) ** 2 if sig0 is None else np.asarray(sig0, float).copy()
        zero = np.zeros(n)
        bc_l_hi = "zero" if upper == "wall" else "free"
        for it in range(iters):
            nut = l * np.sqrt(sig)
            S = tau / (nu + nut)
            rs = np.sqrt(np.maximum(sig, 1e-30))
            rate = np.where(l > 0, rs / np.where(l > 0, l, 1.0) + np.abs(S), 1.0)
            dt = cfl / np.maximum(rate, 1e-300)
            ux = 1.0 / dt
            sn = sigma_step(y, m, sig, l, S, C, (ux, zero, zero, ux * sig), "zero", bc_hi, mean="arithmetic")
            wv = drift_velocity(y, sn, l, C, "arithmetic", lower="wall")
            eng = engulf_terms(y, sn, l, lw, kk) if engulf else None
            ln = l_step(y, sn, l, lw, alpha, ux, zero, ux * l, wv, "zero", bc_l_hi, eng)
            ch = max(np.max(np.abs(sn - sig)) / max(np.max(sig), 1e-300),
                     np.max(np.abs(ln - l)) / max(np.max(l), 1e-300))
            sig, l = sn, ln
            if verbose and it % 2000 == 0:
                print(it, ch)
            if ch < tol:
                break
        nut = l * np.sqrt(sig); S = tau / (nu + nut)
        U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
        return dict(y=y, U=U, S=S, nut=nut, sigma=sig, l=l, lw=lw, j0=j0, iters=it + 1, sig_eq=(l * S) ** 2)
    else:
        raise ValueError(closure)
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    return dict(y=y, U=U, S=S, nut=nut, sigma=sig, l=l, j0=j0, iters=it + 1,
                sig_eq=(l * S) ** 2)


def parallel_komega(y, tau, nu, upper="symmetry", r=None, iters=60000, tol=1e-10, cfl=0.5, init=None):
    """Wilcox (2006) k-omega for the same parallel problems (used for the two-wall KKH rows; the
    single-wall rows use src/turbmom/komega.py, model '2006')."""
    y = np.asarray(y, float); tau = np.asarray(tau, float); n = len(y)
    m = np.ones(n) if r is None else np.asarray(r, float)
    c = KW06
    d = np.minimum(y - y[0], y[-1] - y) if upper == "wall" else y - y[0]
    tl = np.maximum(np.abs(tau), 0.02 * np.abs(tau).max())
    l0 = 0.41 * d * (1 - np.exp(-d * np.sqrt(np.abs(tau[0])) / nu / 26)) * 0.5
    S = tau / (nu + l0**2 * np.abs(tau) / nu)
    k = np.maximum(l0**2 * S**2 / np.sqrt(c["bstar"]), 1e-12)
    w = np.maximum(np.sqrt(k) / (c["bstar"] ** 0.25 * np.maximum(l0, 1e-6 * y[-1])), 1e-6)
    dy1 = y[1] - y[0]
    wwall = 6.0 * nu / (c["beta0"] * dy1**2)
    zero = np.zeros(n)
    bc_hi = "wall" if upper == "wall" else "flux"
    # R106 options (defaults unchanged): cap multiplier, loop record, warm start init = dict(y, k, w, S)
    init = _num.take_init("sigma.parallel_komega") if init is None else init
    if init is not None:
        k = _num.interp(y, init["y"], init["k"]); w = _num.interp(y, init["y"], init["w"])
        S = _num.interp(y, init["y"], init["S"])
    iters = _num.cap("sigma.parallel_komega", iters)
    lr = _num.loop("sigma.parallel_komega", iters, tol, n_y=n, y1=float(y[1] - y[0]), warm=init is not None)
    hit = True
    for it in range(iters):
        nut = komega_nut(k, w, S)
        S = tau / (nu + nut)
        dt = cfl / (c["bstar"] * w + np.abs(S) + 1e-300)
        ux = 1 / dt
        kn, wn = komega_step(y, m, k, w, S, nu, (ux, zero, zero, ux * k), (ux, zero, zero, ux * w),
                             "wall", bc_hi, wwall=wwall)
        ch = max(np.max(np.abs(kn - k)) / (np.max(k) + 1e-300), np.max(np.abs(wn - w) / w))
        k, w = kn, wn
        if lr is not None:
            lr.value(np.sum(0.5 * (S[1:] + S[:-1]) * np.diff(y)))
        if ch < tol:
            hit = False
            break
    if lr is not None:
        lr.end(it + 1, hit); lr.done()
    _num.save("sigma.parallel_komega", y=y, k=k, w=w, S=S)
    nut = komega_nut(k, w, S); S = tau / (nu + nut)
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(y))])
    return dict(y=y, U=U, S=S, nut=nut, k=k, w=w, iters=it + 1)


# ------------------------------------------------------------------------------------------------
# marching (thin shear layers)
# ------------------------------------------------------------------------------------------------
def _scales(y, u, lower, U_lo, U_hi):
    """Half-difference scales used only for recording: (U_s, y_half [, y_0.1, y_0.9])."""
    if lower == "stream":
        g = (u - U_lo) / (U_hi - U_lo)
        return dict(Us=U_hi - U_lo, y01=float(np.interp(0.1, g, y)), y09=float(np.interp(0.9, g, y)),
                    yh=float(np.interp(0.5, g, y)))
    d = u - U_hi
    if lower == "wall":
        im = int(np.argmax(np.abs(d) * (y > 0)))     # velocity maximum (wall jet) or the wall (BL)
    else:
        im = 0
    dm = d[im]
    g = d / dm if dm != 0 else d
    j = im + int(np.argmax(g[im:] < 0.5))
    yh = float(np.interp(0.5, [g[j], g[j - 1]], [y[j], y[j - 1]])) if j > im else float(y[im])
    return dict(Us=float(dm), yh=yh, ym=float(y[im]), um=float(u[im]))


def march(y, u0, x_end, lower, U_hi, U_lo=0.0, nu=1.0, closure="sigma", C=0.0, axisym=False,
          sig0=None, k0=None, w0=None, x0=0.0, dx_frac=0.02, dx_max=None, picard=50, ptol=1e-8,
          remesh=False, record_every=1, kinf=0.0, nutinf_rel=1e-3, const=None, record_x=None,
          stop=None, verbose=False, umin_rel=1e-6, dx_fn=None, alpha=None, l0=None, engulf=False, fe=None, lam=None,
          diag=False, ntinf_rel=3.0, ladder=None):
    """March u (and sigma, or k-omega) from x0 to x_end.
    closure='carried' (Result 53): sigma and the carried length l (alpha; l0 initial length, default
    Result 50's length on u0).
    lower: 'wall' | 'symmetry' | 'stream' (U_lo); upper boundary: free stream U_hi (number or
    callable x -> U_e(x); a pressure gradient -dp/dx = U_e dU_e/dx is applied for a callable).
    axisym: radius = y (axis at y[0] = 0, lower = 'symmetry').
    remesh: uniform grids that are stretched (x1.5) when an edge passes 75% of the domain.
    diag (Result 105; False = unchanged): per-step log in final["steps"] (x, iterations, r = max|u - u_prev| / max|u|
    at the last Picard iterate, the stop test's own measure) and, for lower='wall', the interpolated velocity-maximum
    height "ymi" (walljet.ym_interp) and the 1% outer height "de" in each record.
    Returns (hist, final) with hist a list of per-step scale records."""
    k_ = {**CONST, **(const or {})}
    steps = []
    y = np.asarray(y, float).copy(); n = len(y)
    u = np.asarray(u0, float).copy(); v = np.zeros(n)
    Ue = U_hi if callable(U_hi) else (lambda xx, U=U_hi: U)
    pg = callable(U_hi)
    m = (y.copy() if axisym else np.ones(n))
    G = {}
    fe_lo = {"wall": "wall", "symmetry": "mirror", "stream": "const"}[lower]

    def nut_loc(u, l, S):
        """principle closure: l^2|S|, or the finite-eddy law (Result 57) on the current profile"""
        if fe is None:
            return l**2 * np.abs(S)
        return _FE.nut_fe(y, u, l, k_["kappa"], fe, fe_lo, "const")

    def geometry(u, uo, vv, dx, x_):
        """Length l on the current state.  The edges are taken from the previous station (uo) when it
        is given: within a step the edge-length-spreading feedback is otherwise a positive loop."""
        Ylo, Yhi = edges(y, u if uo is None else uo, lower, U_lo, Ue(x_), k_["c"], anchor=k_.get("edge_anchor"))
        if lower == "wall":
            tw = max(nu * (u[1] - u[0]) / (y[1] - y[0]), 1e-300)
            if uo is None:
                # start-up only (no balance yet): tau_hat = 1, i.e. a turbulent initial state; a
                # self-referential (nu + nu_t) S start is laminar and leaves a far-field transient
                th = np.ones(n)
            else:
                conv = u * (u - uo) / dx + vv * np.gradient(u, y) - (Ue(x_) * (Ue(x_) - Ue(x_ - dx)) / dx if pg else 0.0)
                tb = tw + np.concatenate([[0.0], np.cumsum(0.5 * (conv[1:] + conv[:-1]) * np.diff(y))])
                th = np.abs(tb) / tw
                G["tb"] = tb
            dw = y - y[0]; dwp = dw * np.sqrt(tw) / nu
            bm = dw
            bp = (Yhi - y) if Yhi is not None else np.full(n, INF)
            bp = np.where(y < (Yhi if Yhi is not None else INF), bp, 0.0)
        else:
            dw = np.full(n, INF); dwp = dw; th = np.ones(n)
            if lower == "symmetry":
                bm = (Yhi + y) if Yhi is not None else np.full(n, INF)
            else:
                bm = np.where(y > Ylo, y - Ylo, 0.0)
            bp = np.where(y < Yhi, Yhi - y, 0.0)
        if axisym:
            rb = np.clip(y / max(Yhi, 1e-300), 0.0, 1.0)
        else:
            rb = 1.0
        pp = None
        if lower == "wall" and k_.get("Bp_adv") and pg and dx:
            # Result 73: wall p+ = nu (dp/dx) / u_tau^3 = -nu U_e dU_e/dx / tau_w^(3/2) of the station
            pp = -nu * Ue(x_) * (Ue(x_) - Ue(x_ - dx)) / dx / tw**1.5
            if k_.get("Cp_lag"):
                # Result 81 (option): Kays & Moffat lag, d p+_eff/dx+ = (p+ - p+_eff)/C_lag, from the accepted
                # value at the previous station (start: the local p+); committed once per step below
                pa = G.get("pe_acc")
                pp = pp if pa is None else pa + (1.0 - np.exp(-dx * np.sqrt(tw) / nu / k_["Cp_lag"])) * (pp - pa)
                G["pe_new"] = pp
        outer = None
        if lower == "wall" and k_.get("lam_dw") and Yhi is not None:
            # Result 82 (option, off by default): the outer branch is a free-shear length lam_dw d_w, with d_w =
            # U_e / max dU/dy over 0.2-1.0 delta99 (outer mean-shear thickness; delta99 = edge / c), taken from the
            # previous station like the edges; replaces the edge cap H(y, Y - y); l = 0 beyond the edge (unchanged)
            ur = u if uo is None else uo
            d99 = (Yhi - y[0]) / k_["c"]
            wsel = (dw >= 0.2 * d99) & (dw <= d99)
            smax = float(np.max(np.gradient(ur, y)[wsel])) if np.any(wsel) else 0.0
            dth = Ue(x_) / smax if smax > 0 else INF
            outer = np.where(bp > 0, k_["lam_dw"] * dth / k_["kappa"], 0.0)
            G["d_w"] = dth
        elif lower == "wall" and k_.get("outer84") and Yhi is not None:
            # Result 84 (option, off by default): outer forms that keep an edge fall-off. d_om = U_e / max dU/dy over
            # 0.2-1.0 delta99 of the previous station (as Result 82); Y = c delta99 the edge; all forms 0 beyond Y.
            #  "a": min(y, lam d_om/kappa) (1 - y/Y)        plateau times the principle's edge factor
            #  "b": min(y (1 - y/Y), lam d_om/kappa)        the principle's cap, limited by the plateau
            #  "c": min(y, lam d_om/kappa) g_K(y/delta99)   plateau times Klebanoff intermittency 1/(1 + 5.5 eta^6)
            #  "esc": min(y, 0.09 delta99/kappa)            Escudier (1966), literature constant
            #  "cs":  sqrt(0.0168 U_e delta* g_K / |dU/dy|)/kappa, Cebeci-Smith outer nu_t as a length
            ur = u if uo is None else uo
            mode = k_["outer84"]
            Y = Yhi - y[0]
            d99 = Y / k_["c"]
            yw = y - y[0]
            inside = bp > 0
            gk = 1.0 / (1.0 + 5.5 * (yw / d99) ** 6)
            Su = np.gradient(ur, y)
            if mode in ("a", "b", "c"):
                wsel = (yw >= 0.2 * d99) & (yw <= d99)
                smax = float(np.max(Su[wsel])) if np.any(wsel) else 0.0
                dth = Ue(x_) / smax if smax > 0 else INF
                G["d_w"] = dth
                pl = k_["lam84"] * dth / k_["kappa"]
                if mode == "a":
                    o = np.minimum(yw, pl) * np.maximum(1.0 - yw / Y, 0.0)
                elif mode == "b":
                    o = np.minimum(yw * np.maximum(1.0 - yw / Y, 0.0), pl)
                else:
                    o = np.minimum(yw, pl) * gk
            elif mode == "esc":
                o = np.minimum(yw, 0.09 * d99 / k_["kappa"])
            elif mode == "cs":
                m99 = yw <= d99
                dst = float(np.trapezoid(np.where(m99, 1.0 - ur / Ue(x_), 0.0), y))
                with np.errstate(divide="ignore"):
                    o = np.sqrt(0.0168 * Ue(x_) * dst * gk / np.maximum(np.abs(Su), 1e-300)) / k_["kappa"]
            else:
                raise ValueError(f"outer84 mode {mode!r}")
            outer = np.where(inside, o, 0.0)
        l = length(dw, th, dwp, bm, bp, 1.0, rb, const, pplus=pp, outer=outer)
        if ladder is not None:
            # test-ladder baseline (option, absent = unchanged): textbook length of baselines.py on the reference profile
            l = _BL.march_length(ladder["rule"], y, u if uo is None else uo, lower, U_lo, Ue(x_), nu,
                                 tw if lower == "wall" else None, axisym)
        G.update(dw=dw, th=th, dwp=dwp)
        return l, (Ylo, Yhi)

    # initial turbulence state: the principle's equilibrium on u0 (unless given)
    S = np.gradient(u, y)
    if lower == "symmetry":
        S[0] = 0.0
    nut = np.zeros(n)
    RG = {}
    rmirror = lower == "symmetry" and not axisym
    rr = y if axisym else None
    for _ in range(60):
        l, _e = geometry(u, None, v, 1.0, x0)
        nut = 0.5 * nut + 0.5 * nut_loc(u, l, S)
    if closure == "region":
        # the stress used for W and tau_R is that of the previous station (lagged, like the edges: inside a
        # step the balance stress has a gain ~ 1/dx).  Start-up only: the turbulent initial state
        # used by every closure (the principle's equilibrium on u0, tau_hat = 1), tau = (nu + nu_t) S
        tb_lag = (nu + nut) * S
        nut, RG = region_nut(y, S, tb_lag, nu, lam, lower, const, rr, rmirror,
                             tau_hat=(np.ones(n) if lower == "wall" else None))
    if closure == "region_front":
        tb_lag = (nu + nut) * S                     # start-up: the turbulent initial state (as Result 56)
    sig = (nut * np.abs(S)).copy() if sig0 is None else np.asarray(sig0, float).copy()
    if closure == "region_front":
        sig = np.where(sig > FRONT_THR * max(float(sig.max()), 1e-300), sig, 0.0)
        if lower == "wall":
            sig[0] = 0.0
        lf, RG = front_length(y, tb_lag, sig, nu, lam, lower, const, rr, rmirror,
                              tau_hat=(np.ones(n) if lower == "wall" else None))
        nut = lf * np.sqrt(sig)
    if closure == "komega":
        Uref = max(abs(Ue(x0)), abs(U_lo), np.max(np.abs(u)))
        kinf_ = kinf if kinf else 1e-8 * Uref**2
        winf = kinf_ / (nutinf_rel * nu)
        kk = (sig / 0.3 + kinf_) if k0 is None else np.asarray(k0, float).copy()
        ww = (np.where(nut > 1e-12 * nut.max(), kk / np.maximum(nut, 1e-300), winf)) if w0 is None else np.asarray(w0, float).copy()
        ww = np.maximum(ww, winf)
        if lower == "wall":
            kk[0] = 0.0
        nut = komega_nut(kk, ww, S)
    elif closure == "sa":
        ntinf = ntinf_rel * nu                                # SA's recommended free-stream nu~ (3-5 nu); R113 option
        nt = np.maximum(nut.copy(), ntinf)
        if lower == "wall":
            raise ValueError("closure 'sa' in march(): free shear only (no wall distance)")
        nut = sa_nut(nt, nu)
    elif closure == "sigma":
        nut = l * np.sqrt(sig)
    elif closure == "carried":
        lc = (l.copy() if l0 is None else np.asarray(l0, float).copy())
        lc = np.where(lc > 1e-12 * max(float(lc.max()), 1e-300), lc, 0.0)
        if lower == "wall":
            lc[0] = 0.0
        nut = lc * np.sqrt(sig)
        bc_l_lo = {"wall": "zero", "symmetry": "free", "stream": "zero"}[lower]
    x = x0; hist = []; step = 0; final_extra = {}
    recx = sorted(record_x or []); xrec = {}
    bc_s_lo = "zero" if lower in ("wall", "stream") else "flux"
    # R106 options (defaults unchanged): Picard cap multiplier and a per-step loop record (scored-quantity proxy:
    # the wall-adjacent velocity u[1] (wall), the axis velocity u[0] (symmetry), the mid-grid velocity (stream))
    picard = _num.cap("sigma.march", picard)
    lr = _num.loop("sigma.march", picard, ptol, per_step=True, n_y=n, y1=float(y[1] - y[0]), dx_frac=dx_frac,
                   closure=closure, lower=lower)
    iq = {"wall": 1, "symmetry": 0, "stream": n // 2}[lower]
    while x < x_end:
        # step from an integral width (insensitive to the profile tail): 10 x int|u - U_e|/max|u - U_e| dy
        dd = np.abs(u - Ue(x)) if lower != "stream" else np.minimum(np.abs(u - Ue(x)), np.abs(u - U_lo))
        W = 10.0 * float(np.trapezoid(dd, y)) / max(float(dd.max()), 1e-300)
        dx = dx_frac * W if dx_fn is None else dx_fn(y, u)
        if dx_max is not None:
            dx = min(dx, dx_max)
        dx = min(dx, x_end - x + 1e-12)
        xn = x + dx
        uo = u.copy(); so = sig.copy()
        if closure == "komega":
            ko, wo = kk.copy(), ww.copy()
        if closure == "carried":
            lco = lc.copy()
        if closure == "sa":
            nto = nt.copy()
        ue_o, ue_n = Ue(x), Ue(xn)
        dpdx = ue_n * (ue_n - ue_o) / dx if pg else 0.0
        umin = umin_rel * max(abs(ue_n), np.max(np.abs(uo - ue_n)))
        for it in range(picard):
            up_ = u.copy()
            aw, ae = diff_coeffs(y, m, nu + nut)
            cw, ce = upwind(v, y)
            ux = np.maximum(uo, umin) / dx
            di = ux + aw + ae + cw + ce
            lo = -(aw + cw); up = -(ae + ce)
            rhs = ux * uo + dpdx
            if lower == "wall":
                di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
            elif lower == "stream":
                di[0], up[0], rhs[0] = 1.0, 0.0, U_lo
            di[-1], lo[-1], rhs[-1] = 1.0, 0.0, ue_n
            u = tri(lo, di, up, rhs)
            S = np.gradient(u, y)
            if lower == "symmetry":
                S[0] = 0.0
            l, _e = geometry(u, uo, v, dx, xn)
            if closure == "principle":
                nn = nut_loc(u, l, S)
            elif closure == "region":
                # ownership and tau_hat from the in-step balance stress (the principle's own, geometry());
                # W and tau_R from the previous station's discrete balance stress
                # amendment 1: the wall branch's tau_hat is the forcing-set stress tau_w + y dp/dx (a balance
                # stress there equals the solution's own flux, which makes tau_hat^p anti-diffusive);
                # ownership, W and tau_R from the previous station's discrete momentum-balance stress
                th_f = None
                if lower == "wall":
                    tw_ = max(nu * (u[1] - u[0]) / (y[1] - y[0]), 1e-300)
                    th_f = (tw_ - dpdx * (y - y[0])) / tw_
                nn, RG = region_nut(y, S, tb_lag, nu, lam, lower, const, rr, rmirror, tau_hat=th_f)
            elif closure == "sigma":
                sig = sigma_step(y, m, so, l, S, C, (ux, cw, ce, ux * so), bc_s_lo, "zero")
                nn = l * np.sqrt(sig)
            elif closure == "region_front":
                # Result 59: Omega, W, tau_R and ownership from the previous station (sigma and the discrete
                # balance stress); wall branch tau_hat = min(forcing-set stress (tau_w + y dp/dx)/tau_w, 1)
                th_f = None
                if lower == "wall":
                    tw_ = max(nu * (u[1] - u[0]) / (y[1] - y[0]), 1e-300)
                    th_f = (tw_ - dpdx * (y - y[0])) / tw_
                lf, RG = front_length(y, tb_lag, so, nu, lam, lower, const, rr, rmirror, tau_hat=th_f)
                sig = sigma_step(y, m, so, lf, S, C, (ux, cw, ce, ux * so), bc_s_lo, "zero", mean="arithmetic")
                nn = lf * np.sqrt(sig)
            elif closure == "carried":
                lw = (wall_length(G["dw"], G["th"], G["dwp"], 1.0, const) if lower == "wall"
                      else np.full(n, INF))
                sig = sigma_step(y, m, so, lc, S, C, (ux, cw, ce, ux * so), bc_s_lo, "zero", mean="arithmetic")
                wv = v + drift_velocity(y, sig, lc, C, "arithmetic", lower=("flux" if lower == "symmetry" else "wall"))
                eng = engulf_terms(y, sig, lc, lw, k_["kappa"]) if engulf else None
                lc = l_step(y, sig, lco, lw, alpha, ux, 0.0, ux * lco, wv, bc_l_lo, "zero", eng)
                nn = lc * np.sqrt(sig)
            elif closure == "sa":
                bcs = {"symmetry": "flux", "stream": "stream"}[lower]
                nt = sa_step(y, m, nt, S, nu, (ux, cw, ce, ux * nto), bcs, "stream", ntinf=ntinf)
                nn = sa_nut(nt, nu)
            else:
                chi = None
                if axisym:
                    chi = np.abs((0.5 * S) ** 2 * v / np.maximum(y, 1e-300)) / (KW06["bstar"] * ww) ** 3
                    chi[0] = 0.0
                bcl = {"wall": "wall", "symmetry": "flux", "stream": "stream"}[lower]
                wwall = 6.0 * nu / (KW06["beta0"] * (y[1] - y[0]) ** 2)
                kk, ww = komega_step(y, m, kk, ww, S, nu, (ux, cw, ce, ux * ko), (ux, cw, ce, ux * wo),
                                     bcl, "stream", kinf=kinf_, winf=winf, wwall=wwall, chi=chi)
                nn = komega_nut(kk, ww, S)
            nut = 0.5 * nut + 0.5 * nn
            if lr is not None:
                lr.value(u[iq])
            if np.max(np.abs(u - up_)) < ptol * max(np.max(np.abs(u)), 1e-300):
                hit = False
                break
        else:
            hit = True
        if diag:
            steps.append((xn, it + 1, float(np.max(np.abs(u - up_)) / max(np.max(np.abs(u)), 1e-300))))
        if lr is not None:
            lr.end(it + 1, hit)
        if closure in ("region", "region_front"):
            tw_ = nu * (u[1] - u[0]) / (y[1] - y[0]) if lower == "wall" else 0.0
            if axisym:
                tb_lag = balance_stress(y, u, uo, v, dx, lower, tw_, dpdx, y)
            else:
                tb_lag = balance_stress_discrete(y, u, uo, ux, cw, ce, dpdx, tw_)
        dudx = (u - uo) / dx
        if axisym:
            rv = -np.concatenate([[0.0], np.cumsum(0.5 * (y[1:] * dudx[1:] + y[:-1] * dudx[:-1]) * np.diff(y))])
            v = np.where(y > 0, rv / np.maximum(y, 1e-300), 0.0)
        else:
            v = -np.concatenate([[0.0], np.cumsum(0.5 * (dudx[1:] + dudx[:-1]) * np.diff(y))])
        x = xn; step += 1
        if "pe_new" in G:
            G["pe_acc"] = G["pe_new"]
        if step % record_every == 0 or x >= x_end:
            rec = _scales(y, u, lower, U_lo, ue_n)
            rec.update(x=x, Ylo=_e[0], Yhi=_e[1], it=it + 1,
                       M=float(np.trapezoid(m * u * (u - ue_n), y)),
                       tw=(nu * (u[1] - u[0]) / (y[1] - y[0]) if lower == "wall" else np.nan),
                       ue=ue_n, sig0=float(sig[0]), nut0=float(nut[0]),
                       theta=float(np.trapezoid(u / ue_n * (1 - u / ue_n), y)) if lower == "wall" and ue_n else np.nan)
            if lower == "wall" and ue_n:
                # recording only (Result 86): displacement thickness and delta99 (first y with u >= 0.99 U_e)
                j99 = int(np.argmax(u >= 0.99 * ue_n))
                rec.update(dstar=float(np.trapezoid(1 - u / ue_n, y)),
                           d99=float(np.interp(0.99 * ue_n, [u[j99 - 1], u[j99]], [y[j99 - 1], y[j99]])) if j99 > 0 else np.nan)
            if closure in ("region", "region_front"):
                rec.update(W=RG.get("W", np.nan), tR=RG.get("tR", np.nan), cap=RG.get("cap", np.nan))
            if diag and lower == "wall":
                from .walljet import ym_interp, edge as _wj_edge
                rec.update(ymi=ym_interp(y, u - ue_n, int(np.argmax(np.abs(u - ue_n) * (y > 0)))),
                           de=_wj_edge(y, u - ue_n, 0.01)[0])
            hist.append(rec)
            if verbose and step % 50 == 0:
                print(step, x, rec)
        while recx and x >= recx[0]:
            xrec[recx.pop(0)] = dict(y=y.copy(), u=u.copy(), nut=nut.copy(), sig=sig.copy(),
                                     l=(lc if closure == "carried" else l).copy(),
                                     tw=(nu * (u[1] - u[0]) / (y[1] - y[0]) if lower == "wall" else np.nan))
        if stop is not None and stop(hist[-1] if hist else None):
            break
        if remesh:
            Ylo, Yhi = _e
            grow_hi = Yhi is not None and Yhi > y[0] + 0.75 * (y[-1] - y[0])
            if lower == "stream":
                c0 = 0.5 * (y[0] + y[-1]); half = 0.5 * (y[-1] - y[0])
                need = max(Yhi - c0, c0 - Ylo) > 0.75 * half
                if need:
                    ynew = c0 + (y - c0) * 1.5
                else:
                    ynew = None
            elif grow_hi:
                ynew = y[0] + (y - y[0]) * 1.5
            else:
                ynew = None
            if ynew is not None:
                fill = lambda f, fe: np.interp(ynew, y, f, left=f[0], right=fe)
                u = fill(u, ue_n) if lower != "stream" else np.interp(ynew, y, u, left=U_lo, right=ue_n)
                v = np.interp(ynew, y, v, left=v[0], right=v[-1])
                sig = fill(sig, 0.0); nut = fill(nut, 0.0)
                if closure in ("region", "region_front"):
                    tb_lag = np.interp(ynew, y, tb_lag, left=tb_lag[0], right=tb_lag[-1])
                if closure == "carried":
                    lc = fill(lc, 0.0)
                if closure == "komega":
                    kk = fill(kk, kinf_); ww = fill(ww, winf)
                if closure == "sa":
                    nt = fill(nt, ntinf)
                y = ynew
                m = (y.copy() if axisym else np.ones(n))
                l, _e = geometry(u, None, v, 1.0, x)
    if lr is not None:
        lr.done(steps=step, n_y_end=len(y))
    final = dict(y=y, u=u, nut=nut, sig=sig, l=(lc if closure == "carried" else (lf if closure == "region_front" else l)),
                 v=v, x=x, xrec=xrec)
    if closure == "komega":
        final.update(k=kk, w=ww)
    if closure == "sa":
        final.update(nt=nt)
    if diag:
        final["steps"] = steps
    return hist, final


# ------------------------------------------------------------------------------------------------
# self-similar symmetric free flows (plane jet, round jet, small-deficit plane wake)
# The thin-layer equations above, reduced exactly with u - U_inf = U_s(x) f(xi), xi = y/y_1/2,
# sigma = U_s^2 Sigma (k = U_s^2 K, omega = U_s/y_1/2 W), nu_t = U_s y_1/2 N.  Momentum, integrated
# once:  N f' = -S w(xi),  w = F f/2 (plane jet), G f/xi (round jet), xi f (wake).  A carried
# quantity q = Q0(x) Q(xi), Q0 ~ x^e, has advection S (e a(xi) Q - b(xi) Q'), with
#   plane jet  a = f, b = F/2;   round jet  a = f, b = G/xi;   wake  a = 2, b = xi.
# Exponents e: sigma, k: -1 / -2 / -1; omega: -3/2 / -2 / -1.  The source terms keep their form.
# Result 62 adds the small-deficit round wake (a = 3, b = xi; e: sigma, k -4/3, omega -1, l 1/3, nu~ -1/3)
# and closure 'sa' (Spalart-Allmaras in free shear, exponent of nu~: 1/2, 0, 0, -1/3).
# ------------------------------------------------------------------------------------------------
_EXP = {"plane_jet": dict(sig=-1.0, w=-1.5, l=1.0, nu=0.5), "round_jet": dict(sig=-2.0, w=-2.0, l=1.0, nu=0.0),
        "plane_wake": dict(sig=-1.0, w=-1.0, l=0.5, nu=0.0),
        # Result 62: small-deficit axisymmetric wake, u0 ~ x^(-2/3), r_1/2 ~ x^(1/3): a = 3, b = xi; momentum
        # N f' = -S xi f (the plane wake's); sigma, k ~ u0^2 ~ x^(-4/3), omega ~ u0/r_1/2 ~ x^(-1), l ~ x^(1/3),
        # nu_t ~ u0 r_1/2 ~ x^(-1/3).  Axisymmetric metric m = xi; the f_beta vortex-stretching term is
        # O(u0/U_inf) and vanishes at small deficit (chi = 0).
        "round_wake": dict(sig=-4.0 / 3.0, w=-1.0, l=1.0 / 3.0, nu=-1.0 / 3.0)}
_WAKE_A = {"plane_wake": 2.0, "round_wake": 3.0}             # a = 1 / (growth exponent of y_1/2)
_AXI = ("round_jet", "round_wake")

# Spalart-Allmaras (1994) in free shear (Result 62, closure "sa"): no wall, so d = inf: the destruction
# and f_v2 terms vanish, S~ = |S|; trip terms omitted; f_v1(nu~/nu) (= 1 in similarity form, nu = 0).
SA = dict(cb1=0.1355, sig=2.0 / 3.0, cb2=0.622, cv1=7.1)


def sa_step(y, m, nt, S, nu, adv, bc_lo, bc_hi, ntinf=0.0):
    """One implicit update of the free-shear SA equation
        D nu~/Dt = cb1 |S| nu~ + (1/sig) [ (1/m) d/dy( m (nu + nu~) dnu~/dy ) + cb2 (dnu~/dy)^2 ]
    with the cb2 term in Spalart & Allmaras' implicit form, cb2 (dnu~)^2 = cb2 [ (1/m)(m nu~ nu~')' - nu~ (1/m)(m nu~')' ]
    (diffusivity (nu + (1 + cb2) nu~)/sig, minus cb2/sig nu~_i times the Laplacian; the matrix stays an
    M-matrix at a front).  Arithmetic face mean: the consistent form of degenerate diffusion (Result 53).
    adv = (ux, cw, ce, rhs0) as sigma_step; bc 'flux', 'stream' (nu~ = ntinf) or 'zero'."""
    c = SA
    ux, cw, ce, rhs0 = adv
    aw, ae = diff_coeffs(y, m, (nu + (1 + c["cb2"]) * nt) / c["sig"], "arithmetic")
    bw, be = diff_coeffs(y, m, np.ones_like(nt), "arithmetic")
    k2 = c["cb2"] / c["sig"] * nt
    aw = aw - k2 * bw; ae = ae - k2 * be
    di = ux + aw + ae + cw + ce
    lo = -(aw + cw); up = -(ae + ce)
    rhs = rhs0 + c["cb1"] * np.abs(S) * nt
    for side, bc in ((0, bc_lo), (-1, bc_hi)):
        if bc in ("stream", "zero"):
            di[side], rhs[side] = 1.0, (ntinf if bc == "stream" else 0.0)
            (up if side == 0 else lo)[side] = 0.0
    return np.maximum(tri(lo, di, up, rhs), 0.0)


def sa_nut(nt, nu):
    if nu <= 0:
        return nt.copy()
    chi3 = (nt / nu) ** 3
    return nt * chi3 / (chi3 + SA["cv1"] ** 3)


def _shoot_f(kind, S, xi, N, ns=None):
    """RK4 for f' = -S w / N, f(0) = 1 (f clamped at 0); N at nodes (linear between).
    ns (Result 91, optional): nodal c_n xi K added to w (the normal-stress term of spatial jets; linear between)."""
    h = xi[1] - xi[0]; m = len(xi)
    f = np.empty(m); I = np.empty(m); f[0] = 1.0; I[0] = 0.0
    Nh = 0.5 * (N[1:] + N[:-1])
    if ns is None:
        Eh = E = np.zeros(m)
    else:
        E = ns; Eh = 0.5 * (ns[1:] + ns[:-1])

    def rhs(x, fv_, Iv, Nv, Ev=0.0):
        fv_ = max(fv_, 0.0)
        if kind == "plane_jet":
            w, dI = 0.5 * Iv * fv_, fv_
        elif kind == "round_jet":
            w, dI = Iv * fv_ / max(x, 1e-12), fv_ * x
        else:
            w, dI = x * fv_, 0.0
        if ns is not None:
            w = w + Ev
        return -S * w / max(Nv, 1e-12), dI
    for k in range(m - 1):
        x = xi[k]
        k1 = rhs(x, f[k], I[k], N[k], E[k])
        k2 = rhs(x + h / 2, f[k] + h / 2 * k1[0], I[k] + h / 2 * k1[1], Nh[k], Eh[k])
        k3 = rhs(x + h / 2, f[k] + h / 2 * k2[0], I[k] + h / 2 * k2[1], Nh[k], Eh[k])
        k4 = rhs(x + h, f[k] + h * k3[0], I[k] + h * k3[1], N[k + 1], E[k + 1])
        f[k + 1] = max(f[k] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), 0.0)
        I[k + 1] = I[k] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
    return f, I


def similarity(kind, closure="sigma", C=0.0, advect=True, L=5.0, n=1001, iters=3000, tol=1e-7,
               relax=0.5, const=None, Kinf=1e-8, Winf=1e-4, verbose=False, xe0=3.0, alpha=None, inner=20,
               engulf=False, fe=None, lam=None, kl=None, init=None, ns_src=None, ladder=None):
    """Self-similar plane_jet / round_jet / plane_wake.  closure 'principle' (local equilibrium,
    Result 18), 'sigma' (the rule; advect=False drops advection, a diagnostic) or 'komega'
    (Wilcox 2006; free-stream K, W in similarity units).  Returns S (= dy_1/2/dx for jets,
    (U_inf/U_0) dy_1/2/dx for the wake), the profiles and convergence data."""
    k_ = {**CONST, **(const or {})}
    xi = np.linspace(0.0, L, n); h = xi[1] - xi[0]
    j = 1 if kind in _AXI else 0
    m = xi.copy() if j else np.ones(n)
    xe = xe0
    N = np.maximum(k_["kappa"] * H(xe + xi, np.maximum(xe - xi, 0)) * 0.3, 1e-6)
    Sig = None; K = W = None; S_old = None; conv = False; Shist = []; Lc = None; Ghist = []
    zero = np.zeros(n)
    # Result 91 (option, off by default): normal-stress term of spatial jets, w += c_n xi K (kl = dict(..., cn=))
    cn = float((kl or {}).get("cn", 0.0)) if closure == "kl" and kind in ("plane_jet", "round_jet") else 0.0
    # R106 options (defaults unchanged): cap multiplier, loop records (outer iteration: S per iterate; the 80-step
    # bisection: fixed cap, not varied), warm start init = dict(xi, N, xe [, Sig, K, W, Lc]) interpolated in xi
    init = _num.take_init("sigma.similarity") if init is None else init
    if init is not None:
        N = _num.interp(xi, init["xi"], init["N"]); xe = float(init["xe"])
        Sig, K, W, Lc = [(None if init.get(q) is None else _num.interp(xi, init["xi"], init[q]))
                         for q in ("Sig", "K", "W", "Lc")]
    iters = _num.cap("sigma.similarity", iters)
    lr = _num.loop("sigma.similarity", iters, tol, n_y=n, y1=float(h), closure=closure, warm=init is not None)
    lb = _num.loop("sigma.similarity.bisection", 80, 1e-10, n_y=n)
    for it in range(iters):
        ns = cn * xi * K if (cn and K is not None) else None
        if ns_src is not None:
            # D55 check F1 (option, off by default): a fixed normal-stress source xi n_hat(xi) on the xi grid (jets)
            ns = np.asarray(ns_src, float)
        # S such that f(1) = 1/2 (f(1) decreases with S)
        i1 = int(round(1.0 / h))
        lo, hi = 1e-6, 50.0
        if closure == "carried" and S_old is not None:
            # narrow bracket around the previous S (same root; fewer shots)
            flo, _ = _shoot_f(kind, S_old / 1.5, xi[: i1 + 1], N[: i1 + 1])
            fhi, _ = _shoot_f(kind, S_old * 1.5, xi[: i1 + 1], N[: i1 + 1])
            if flo[-1] > 0.5 > fhi[-1]:
                lo, hi = S_old / 1.5, S_old * 1.5
        for ib in range(80):
            mid = np.sqrt(lo * hi)
            fm, _ = _shoot_f(kind, mid, xi[: i1 + 1], N[: i1 + 1], None if ns is None else ns[: i1 + 1])
            if fm[-1] > 0.5:
                lo = mid
            else:
                hi = mid
            if hi / lo < 1 + 1e-10:
                bhit = False
                break
        else:
            bhit = True
        if lb is not None:
            lb.end(ib + 1, bhit)
        S = np.sqrt(lo * hi)
        f, I = _shoot_f(kind, S, xi, N, ns)
        if kind == "plane_jet":
            w = 0.5 * I * f; a, b = f, 0.5 * I
        elif kind == "round_jet":
            w = I * f / np.maximum(xi, 1e-12); a, b = f, I / np.maximum(xi, 1e-12)
        else:
            w = xi * f; a, b = np.full(n, _WAKE_A[kind]), xi.copy()
        if ns is not None:
            w = w + ns                                         # Result 91: stress S w includes the term
        fp = -S * w / np.maximum(N, 1e-12)
        fp[f <= 0] = 0.0
        # edge: c x the 1% point (reference: the axis)
        jj = int(np.argmax(f < 0.01))
        x01 = float(np.interp(0.01, [f[jj], f[jj - 1]], [xi[jj], xi[jj - 1]])) if jj > 0 else L
        if k_.get("edge_anchor") == "lobe":
            # D86 item 9' (option): the lobe that reaches x01 ends at the axis unless f reverses by more than 1%
            ax = lobe_anchor(xi, f, x01, True, None, float(np.max(np.abs(f))))
            xe_new = ax + k_["c"] * (x01 - ax)
        else:
            xe_new = k_["c"] * x01
        rb = np.clip(xi / xe, 0, 1) if j else 1.0
        Lam = length(np.full(n, INF), np.ones(n), np.full(n, INF), xe + xi, np.maximum(xe - xi, 0.0), 1.0, rb, const)
        if ladder is not None:
            # test-ladder baseline (option, absent = unchanged): textbook length of baselines.py on the current f
            Lam = _BL.similarity_length(ladder["rule"], xi, f, j == 1)
        if closure == "principle":
            Nn = Lam**2 * np.abs(fp) if fe is None else _FE.nut_fe(xi, f, Lam, k_["kappa"], fe, "mirror", "const")
        elif closure == "region_front":
            # Result 59: no wall: Lambda_l = lam W uniform over the region, nu_t = Lambda_l sqrt(Sigma); W from
            # the stress S w over the points with Sigma > 0 (all points at the start)
            tauw = S * w if Sig is None else np.where(Sig > FRONT_THR * max(float(Sig.max()), 1e-300), S * w, 0.0)
            Wr, tRr = region_scale(xi, tauw, mirror=(j == 0), r=(xi if j else None))
            Lf = np.full(n, lam * Wr)
            if Sig is None:
                Sig = (Lf * fp) ** 2
            e = _EXP[kind]["sig"]
            vel = -S * b
            cw, ce = upwind(vel, xi)
            for _ in range(inner):
                rs = np.sqrt(np.maximum(Sig, 1e-30))
                dt = 0.5 * Lf / np.maximum(rs, 1e-300)
                dt = np.minimum(dt, 0.5 / max(S, 1e-12))
                lin = S * e * a
                ux = 1.0 / dt + np.maximum(lin, 0.0)
                rhs0 = Sig / dt - np.minimum(lin, 0.0) * Sig
                Sig = sigma_step(xi, m, Sig, Lf, fp, C, (ux, cw, ce, rhs0), "flux", "zero", mean="arithmetic")
            Nn = Lf * np.sqrt(Sig)
        elif closure == "region":
            # Result 56: no wall, N = Lambda W sqrt(tau_R) uniform; stress = S w (U_s^2 units)
            Wr, tRr = region_scale(xi, S * w, mirror=(j == 0), r=(xi if j else None))
            Nn = np.full(n, lam * Wr * np.sqrt(tRr))
        elif closure == "sigma":
            if Sig is None:
                Sig = (Lam * fp) ** 2
            e = _EXP[kind]["sig"]
            vel = -S * b if advect else zero                  # 'v' of the advection operator
            cw, ce = upwind(vel, xi)
            for _ in range(20):
                rs = np.sqrt(np.maximum(Sig, 1e-30))
                dt = 0.5 * np.where(Lam > 0, Lam / np.maximum(rs, 1e-300), 1.0)
                lin = S * e * a if advect else zero
                ux = 1.0 / dt + np.maximum(lin, 0.0)
                rhs0 = Sig / dt - np.minimum(lin, 0.0) * Sig
                Sig = sigma_step(xi, m, Sig, Lam, fp, C, (ux, cw, ce, rhs0), "flux", "zero")
            Nn = Lam * np.sqrt(Sig)
        elif closure == "carried":
            # Result 53: Lambda = l/y_1/2 carried (no wall: l_w = inf, pure growth alpha sqrt(Sigma))
            if Sig is None:
                Sig = (Lam * fp) ** 2
                Lc = Lam.copy()
            e, el = _EXP[kind]["sig"], _EXP[kind]["l"]
            vel = -S * b
            cw, ce = upwind(vel, xi)
            lw = np.full(n, INF)
            for _ in range(inner):
                rs = np.sqrt(np.maximum(Sig, 1e-30))
                dt = 0.5 * np.where(Lc > 0, Lc / np.maximum(rs, 1e-300), 1.0)
                dt = np.minimum(dt, 0.5 / max(S, 1e-12))
                lin = S * e * a
                ux = 1.0 / dt + np.maximum(lin, 0.0)
                rhs0 = Sig / dt - np.minimum(lin, 0.0) * Sig
                Sig = sigma_step(xi, m, Sig, Lc, fp, C, (ux, cw, ce, rhs0), "flux", "zero", mean="arithmetic")
                wv = vel + drift_velocity(xi, Sig, Lc, C, "arithmetic", lower="flux")
                linl = S * el * a
                eng = engulf_terms(xi, Sig, Lc, lw, k_["kappa"]) if engulf else None
                Lc = l_step(xi, Sig, Lc, lw, alpha, 1.0 / dt + np.maximum(linl, 0.0), 0.0,
                            Lc / dt - np.minimum(linl, 0.0) * Lc, wv, "free", "zero", eng)
            Nn = Lc * np.sqrt(Sig)
        elif closure == "kl":
            # Result 74: nu_t = C sqrt(k) W, eps = C_D k^1.5/W, W = the solution's stress-weighted width
            # int_0^inf |tau| dxi / max|tau| (one-sided; R60/R71 amendment (c)); k transported with gradient
            # diffusion nu_t/sk.  kl = dict(C, CD, sk, q): q (optional) fixes sqrt(max K) (the inlet
            # intensity ratio as an input; the k equation then sets only the shape of K).
            Ck, CDk, sk = kl["C"], kl["CD"], kl.get("sk", 1.0)
            qk = kl.get("q")
            Wd = float(np.trapezoid(np.abs(w), xi)) / max(float(np.max(np.abs(w))), 1e-300)
            if kl.get("G") == "self" and j:
                # Result 90 (option, off by default): L = G W, G = l_s(axisym)/l_s(planar) of the current stress
                Gk = geom_factor(xi, w)
                Wd = Gk * Wd
                Ghist.append(Gk)
            if K is None:
                K = np.maximum((Lam * fp) ** 2 / 0.3, Kinf)
                if qk is not None:
                    K = np.maximum(K * qk**2 / K.max(), Kinf)
            ek = _EXP[kind]["sig"]
            cw, ce = upwind(-S * b, xi)
            a1k = kl.get("a1")   # D31 (option, off by default): stress bound |uv| <= a1 k, one nu_t throughout
            for _ in range(inner):
                rk = np.sqrt(K)
                Nk = Ck * rk * Wd
                if a1k is not None:
                    Nk = np.minimum(Nk, a1k * K / np.maximum(np.abs(fp), 1e-300))
                dt = 0.5 / (CDk * float(rk.max()) / Wd + float(np.max(np.abs(fp))) + S * 3.0 + 1e-12)
                lk = S * ek * a
                aw, ae = diff_coeffs(xi, m, Nk / sk)
                di = 1 / dt + np.maximum(lk, 0) + aw + ae + cw + ce + CDk * rk / Wd
                lo_ = -(aw + cw); up_ = -(ae + ce)
                rhs = K / dt - np.minimum(lk, 0) * K + Nk * fp**2
                di[-1], lo_[-1], rhs[-1] = 1.0, 0.0, Kinf
                K = np.maximum(tri(lo_, di, up_, rhs), Kinf)
                if qk is not None:
                    K = np.maximum(K * qk**2 / K.max(), Kinf)
            Nn = Ck * np.sqrt(K) * Wd
            if a1k is not None:
                Nn = np.minimum(Nn, a1k * K / np.maximum(np.abs(fp), 1e-300))
        elif closure == "sa":
            # Result 62: SA, nu~ = U_s y_1/2 Nt (f_v1 = 1, nu = 0); free stream Nt = Kinf
            if K is None:
                K = Lam**2 * np.abs(fp) + Kinf
            e = _EXP[kind]["nu"]
            cw, ce = upwind(-S * b, xi)
            for _ in range(inner):
                dt = 0.5 / (SA["cb1"] * float(np.max(np.abs(fp))) + S * abs(e) * float(np.max(np.abs(a))) + 1e-12)
                lin = S * e * a
                adv = (1 / dt + np.maximum(lin, 0), cw, ce, K / dt - np.minimum(lin, 0) * K)
                K = np.maximum(sa_step(xi, m, K, fp, 0.0, adv, "flux", "stream", ntinf=Kinf), Kinf)
            Nn = K.copy()
        else:
            if K is None:
                K = (Lam * fp) ** 2 / 0.3 + Kinf
                W = np.maximum(K / np.maximum(Lam**2 * np.abs(fp), 1e-12), Winf)
            ek, ew = _EXP[kind]["sig"], _EXP[kind]["w"]
            cw, ce = upwind(-S * b, xi)
            chi = None
            if kind == "round_jet":
                vv = S * (xi * f - I / np.maximum(xi, 1e-12))
                chi = np.abs(0.25 * fp**2 * vv / np.maximum(xi, 1e-12)) / (KW06["bstar"] * W) ** 3
                chi[0] = 0.0
            for _ in range(20):
                dt = 0.5 / (KW06["bstar"] * W + np.abs(fp) + 1e-12)
                lk, lw = S * ek * a, S * ew * a
                advk = (1 / dt + np.maximum(lk, 0), cw, ce, K / dt - np.minimum(lk, 0) * K)
                advw = (1 / dt + np.maximum(lw, 0), cw, ce, W / dt - np.minimum(lw, 0) * W)
                K, W = komega_step(xi, m, K, W, fp, 0.0, advk, advw, "flux", "stream",
                                   kinf=Kinf, winf=Winf, chi=chi)
            Nn = komega_nut(K, W, fp)
        Nn = np.maximum(Nn, 1e-12)
        dN = float(np.max(np.abs(np.log(Nn[f > 0.02]) - np.log(N[f > 0.02]))))
        N = np.exp((1 - relax) * np.log(N) + relax * np.log(Nn))
        if verbose and it % 50 == 0:
            print(it, S, xe, dN)
        conv = S_old is not None and abs(S / S_old - 1) < tol and abs(xe_new - xe) < 1e-6 and dN < 1e-5
        S_old = S; Shist.append(S)
        if lr is not None:
            lr.value(S)
        if conv:
            break
        if closure != "komega":
            xe = 0.5 * xe + 0.5 * xe_new
        else:
            xe = xe_new                                        # (unused by k-omega)
    if lr is not None:
        lr.end(it + 1, not conv); lr.done(); lb.done()
    _num.save("sigma.similarity", xi=xi, N=N, xe=xe, Sig=Sig, K=K, W=W, Lc=Lc)
    last = np.array(Shist[-200:])
    out = dict(S=S, xi=xi, f=f, N=N, xe=xe, x01=x01, iters=it + 1, converged=bool(conv),
               S_drift=float((last.max() - last.min()) / S), S_last=np.array(Shist[-10:]))
    if closure == "sigma":
        out["Sig"] = Sig; out["Sig_eq"] = (Lam * fp) ** 2
    if closure == "komega":                                    # additive output (line nonlocal, S10); no number changes
        out["K"] = K; out["W"] = W
    if closure == "carried":
        out["Sig"] = Sig; out["Lam"] = Lc; out["fp"] = fp
    if closure == "region":
        out["W"] = Wr; out["tau_R"] = tRr
    if closure == "region_front":
        out.update(W=Wr, tau_R=tRr, Sig=Sig, Lam=Lf, fp=fp)
    if closure == "komega":
        out.update(K=K, W=W)
    if closure == "sa":
        out.update(Nt=K)
    if closure == "kl":
        out.update(K=K, W=Wd, fp=fp, w=w, a=a, b=b)
        if Ghist:
            gl = np.array(Ghist[-200:])
            out.update(G=Ghist[-1], G_last_min=float(gl.min()), G_last_max=float(gl.max()))
    return out


def geom_factor(r, tau):
    """Result 90 / D18: G = l_s(axisymmetric)/l_s(planar), l_s = int|tau| s dA / int s^2 dA, s = |div tau|
    (axisymmetric s = |(1/r) d(r tau)/dr|, dA = r dr; planar s = |d tau/dr|, dA = dr).  The axis point has weight
    r dr = 0, so its axisymmetric integrand is set to its exact value 0 (1/r is not evaluated there)."""
    sp = np.abs(np.gradient(tau, r))
    sa = np.zeros_like(r)
    nz = r > 0
    sa[nz] = np.abs(np.gradient(r * tau, r)[nz] / r[nz])
    la = np.trapezoid(r * np.abs(tau) * sa, r) / np.trapezoid(r * sa * sa, r)
    lp = np.trapezoid(np.abs(tau) * sp, r) / np.trapezoid(sp * sp, r)
    return float(la / lp)


def mixing_layer_kl(kl, r=0.6, n=2401, L=None, iters=200000, tol=1e-9, Kinf=1e-8, dt_fac=0.5, verbose=False, init=None):
    """Result 74: the spatial mixing layer (U1 = 1, U2 = r) in similarity form, eta = y/x, closed with
    nu_t = C sqrt(k) W and a transported k (eps = C_D k^1.5/W, diffusion nu_t/sk), W = half the layer's
    stress-weighted width, 0.5 int |tau| d eta / max |tau| (the analogue of the one-sided width of wakes and jets).
        momentum  -F u' = (N u')',     k  -F K' = (N/sk K')' + N u'^2 - C_D K^1.5/W,     F = int u, F(mid) = 0.
    Pseudo-time, implicit in u and K (N lagged).  Returns S = (Uc/Us)(eta09 - eta01), r_m = S delta_m/(eta09 - eta01)."""
    Ck, CDk, sk = kl["C"], kl["CD"], kl.get("sk", 1.0)
    L = 1.5 * (1 - r) / (1 + r) if L is None else L
    eta = np.linspace(-L, L, n); h = eta[1] - eta[0]
    u = r + (1 - r) * 0.5 * (1 + np.tanh(eta / (0.08 * L)))
    du = np.gradient(u, h)
    Wd = 0.2 * L
    K = np.maximum(0.1 * (Wd * du) ** 2, Kinf)
    m = np.ones(n)
    i0 = n // 2
    hist = []
    # R106 options (defaults unchanged): cap multiplier, loop record (S every iteration), warm start
    # init = dict(eta, u, K, W) interpolated in eta
    init = _num.take_init("sigma.mixing_layer_kl") if init is None else init
    if init is not None:
        u = _num.interp(eta, init["eta"], init["u"]); K = _num.interp(eta, init["eta"], init["K"]); Wd = float(init["W"])
    iters = _num.cap("sigma.mixing_layer_kl", iters)
    lr = _num.loop("sigma.mixing_layer_kl", iters, tol, n_y=n, y1=float(h), warm=init is not None)
    for it in range(iters):
        F = np.concatenate([[0.0], np.cumsum(0.5 * (u[1:] + u[:-1]) * h)])
        F -= F[i0]                                    # dividing streamline at eta = 0 (as mixing_layer_history)
        du = np.gradient(u, h)
        N = Ck * np.sqrt(K) * Wd
        tau = N * du
        Wd = 0.5 * Wd + 0.25 * float(np.trapezoid(np.abs(tau), eta)) / max(float(np.abs(tau).max()), 1e-300)
        N = Ck * np.sqrt(K) * Wd
        rk = np.sqrt(K)
        dt = dt_fac / (CDk * float(rk.max()) / Wd + float(np.max(np.abs(du))) + 1e-12)
        cw, ce = upwind(-F, eta)
        # u
        aw, ae = diff_coeffs(eta, m, N)
        di = 1 / dt + aw + ae + cw + ce
        lo_ = -(aw + cw); up_ = -(ae + ce); rhs = u / dt
        di[0], up_[0], rhs[0] = 1.0, 0.0, r
        di[-1], lo_[-1], rhs[-1] = 1.0, 0.0, 1.0
        un = tri(lo_, di, up_, rhs)
        # K
        dun = np.gradient(un, h)
        aw, ae = diff_coeffs(eta, m, N / sk)
        di = 1 / dt + aw + ae + cw + ce + CDk * rk / Wd
        lo_ = -(aw + cw); up_ = -(ae + ce); rhs = K / dt + N * dun**2
        for side in (0, -1):
            di[side], rhs[side] = 1.0, Kinf
            (up_ if side == 0 else lo_)[side] = 0.0
        Kn = np.maximum(tri(lo_, di, up_, rhs), Kinf)
        ch = max(float(np.max(np.abs(un - u))) / (1 - r), float(np.max(np.abs(Kn - K))) / float(Kn.max())) / dt
        u, K = un, Kn
        if lr is not None:
            g_ = (u - r) / (1 - r)
            lr.value((0.5 * (1 + r) / (1 - r)) * float(np.interp(0.9, g_, eta) - np.interp(0.1, g_, eta)))
        if it % 10 == 0:
            g_ = (u - r) / (1 - r)
            hist.append((0.5 * (1 + r) / (1 - r)) * float(np.interp(0.9, g_, eta) - np.interp(0.1, g_, eta)))
            if verbose and it % 2000 == 0:
                print(it, hist[-1], ch, Wd)
        if ch < tol:
            break
    if lr is not None:
        lr.end(it + 1, not bool(ch < tol)); lr.done()
    _num.save("sigma.mixing_layer_kl", eta=eta, u=u, K=K, W=Wd)
    g_ = (u - r) / (1 - r)
    y01, y09 = float(np.interp(0.1, g_, eta)), float(np.interp(0.9, g_, eta))
    S = 0.5 * (1 + r) / (1 - r) * (y09 - y01)
    dm = float(np.trapezoid(g_ * (1 - g_), eta))
    last = np.array(hist[-10:]) if hist else np.array([S])        # the last 100 iterations
    return dict(S=S, rm=S * dm / (y09 - y01), eta=eta, u=u, K=K, N=N, W=Wd, iters=it + 1, converged=bool(ch < tol),
                S_last_min=float(last.min()), S_last_max=float(last.max()), res=ch)


def mixing_layer_sim(closure, r=0.6, n=2401, L=None, iters=200000, tol=1e-9, Ninf=1e-8, Kinf=1e-10, Winf=1e-2,
                     dt_fac=0.5, verbose=False):
    """Result 113, fix F3 (option; nothing calls it by default): the spatial mixing layer (U1 = 1, U2 = r) in
    similarity form, eta = y/x, in mixing_layer_kl's frame and numerics (uniform grid on [-L, L], L = 1.5 (1 - r)/(1 + r),
    F = int u d eta with F(0) = 0, first-order upwind eta-advection, pseudo-time implicit in each variable, Dirichlet
    free-stream values, tanh start, stop test on the change per unit pseudo-time), closed with
      'sa'      nu~ = U1 x Nt:   u Nt - F Nt' = cb1 |u'| Nt + (1/sig) [ (Nt Nt')' + cb2 Nt'^2 ]      (sa_step; no wall, fv1 = 1)
      'komega'  k = U1^2 K, omega = (U1/x) W (Wilcox 2006, komega_step: limiter, cross diffusion; f_beta = 1, planar):
                -F K' = N u'^2 - b* K W + (s* (K/W) K')',
                -u W - F W' = a (W/W~) u'^2 - b0 W^2 + (s (K/W) W')' + (sd/W) max(K' W', 0),   N = K/W~.
    Momentum -F u' = (N u')'.  Returns S = (Uc/Us)(eta09 - eta01) (the scorecard's unit), r_m, and S_B: the width
    between (U/U1)^2 = 0.9 and 0.1 (Bardina et al. 1997; meaningful at r = 0)."""
    if closure not in ("sa", "komega"):
        raise ValueError(closure)
    L = 1.5 * (1 - r) / (1 + r) if L is None else L
    eta = np.linspace(-L, L, n); h = eta[1] - eta[0]
    u = r + (1 - r) * 0.5 * (1 + np.tanh(eta / (0.08 * L)))
    du = np.gradient(u, h)
    m = np.ones(n); i0 = n // 2; hist = []
    if closure == "sa":
        Nt = np.maximum((0.2 * L) ** 2 * 0.1 * np.abs(du), Ninf)
    else:
        K = np.maximum(0.1 * (0.2 * L * du) ** 2, Kinf)
        W = np.maximum(np.abs(du) / np.sqrt(KW06["bstar"]), Winf)
    iters = _num.cap("sigma.mixing_layer_sim", iters)
    lr = _num.loop("sigma.mixing_layer_sim", iters, tol, n_y=n, y1=float(h), closure=closure)
    ch = np.inf
    for it in range(iters):
        F = np.concatenate([[0.0], np.cumsum(0.5 * (u[1:] + u[:-1]) * h)])
        F -= F[i0]
        du = np.gradient(u, h)
        N = Nt.copy() if closure == "sa" else komega_nut(K, W, du)
        decay = SA["cb1"] * float(np.max(np.abs(du))) if closure == "sa" else KW06["bstar"] * float(W.max())
        dt = dt_fac / (decay + float(np.max(np.abs(du))) + 1e-12)
        cw, ce = upwind(-F, eta)
        aw, ae = diff_coeffs(eta, m, N)
        di = 1 / dt + aw + ae + cw + ce
        lo_ = -(aw + cw); up_ = -(ae + ce); rhs = u / dt
        di[0], up_[0], rhs[0] = 1.0, 0.0, r
        di[-1], lo_[-1], rhs[-1] = 1.0, 0.0, 1.0
        un = tri(lo_, di, up_, rhs)
        dun = np.gradient(un, h)
        if closure == "sa":
            Ntn = np.maximum(sa_step(eta, m, Nt, dun, 0.0, (1 / dt + np.maximum(un, 0.0), cw, ce, Nt / dt - np.minimum(un, 0.0) * Nt),
                                     "stream", "stream", ntinf=Ninf), Ninf)
            ct = float(np.max(np.abs(Ntn - Nt))) / float(Ntn.max())
            Nt = Ntn
        else:
            Kn, Wn = komega_step(eta, m, K, W, dun, 0.0, (1 / dt, cw, ce, K / dt), (1 / dt, cw, ce, W / dt + un * W),
                                 "stream", "stream", kinf=Kinf, winf=Winf)
            Kn = np.maximum(Kn, Kinf); Wn = np.maximum(Wn, Winf)
            ct = max(float(np.max(np.abs(Kn - K))) / float(Kn.max()), float(np.max(np.abs(Wn - W))) / float(Wn.max()))
            K, W = Kn, Wn
        ch = max(float(np.max(np.abs(un - u))) / (1 - r), ct) / dt
        u = un
        if it % 10 == 0 or lr is not None:
            g_ = (u - r) / (1 - r)
            s_ = (0.5 * (1 + r) / (1 - r)) * float(np.interp(0.9, g_, eta) - np.interp(0.1, g_, eta))
            if lr is not None:
                lr.value(s_)
            if it % 10 == 0:
                hist.append(s_)
                if verbose and it % 2000 == 0:
                    print(it, s_, ch, dt)
        if ch < tol:
            break
    if lr is not None:
        lr.end(it + 1, not bool(ch < tol)); lr.done()
    g_ = (u - r) / (1 - r)
    y01, y09 = float(np.interp(0.1, g_, eta)), float(np.interp(0.9, g_, eta))
    S = 0.5 * (1 + r) / (1 - r) * (y09 - y01)
    dm = float(np.trapezoid(g_ * (1 - g_), eta))
    last = np.array(hist[-10:]) if hist else np.array([S])        # 10 stored samples = the last 100 iterations
    SB = float(np.interp(np.sqrt(0.9), u, eta) - np.interp(np.sqrt(0.1), u, eta)) if r == 0 else float("nan")
    out = dict(S=S, rm=S * dm / (y09 - y01), S_B=SB, eta=eta, u=u, N=N, iters=it + 1, converged=bool(ch < tol),
               S_last_min=float(last.min()), S_last_max=float(last.max()), res=float(ch))
    out.update(dict(Nt=Nt) if closure == "sa" else dict(K=K, W=W))
    return out
