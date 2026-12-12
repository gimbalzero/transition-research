"""Result 52: walls and turbulent/non-turbulent interfaces (TNTIs) as one kind of boundary of an
eddy-bearing region (new module; every default elsewhere is unchanged).

    l = kappa * D * (r/r_o)^q * d_o * min( tau_hat^p , omega ),      nu_t = l^2 |dU/dy|

  d_o      distance to the virtual position of the owning boundary (wall: the wall itself; TNTI: its
           1% front displaced outward by lambda_E)
  omega    harmonic measure (Laplace) of the owner: 1 on the owner, 0 at the virtual position of every
           other TNTI (and of walls, for points owned by a TNTI), Neumann on walls that do not own the
           point when the owner is a wall; zero-stress surfaces are interior. In 1-D, d_o*omega is the
           harmonic length between the owner and the opposite bounding surface, or omega = 1.
  tau_hat  |tau| / tau_o, tau_o = stress at the point of the stress region where tau |dU/dy| is largest
           (= tau_w in every attached wall region). Amended after the first free-shear iterations: the
           rule as first declared took the point of largest |dU/dy|, which the stress factor itself
           drives to the zero-stress plane (tau_o -> 0); kept as tau_ref='shear'.
  lambda_E = beta * v_E * W / u_m   (v_E entrainment velocity relative to the front, W region width,
           u_m = sqrt(tau_max) of the region); walls: v = 0, lambda = 0.

beta replaces the edge constant c and is fixed on the ZPG boundary layer at Re_theta 2001 (see
validation/turbmom_unify_boundary.py). Similarity forms as in freeshear.py (xi = y/y_1/2, f = velocity
difference / centreline difference, lam = l/y_1/2, lam^2 |f'| f' = -S w(xi)).
"""
from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.linalg import solve_banded

from .principle import CONST
from . import numerics as _num

KAPPA, P, Q_PIPE = CONST["kappa"], CONST["p"], 0.352
AXI = ("round_jet", "round_wake")          # axisymmetric similarity flows


# ------------------------------------------------------------------------------------------------
# the one length function
# ------------------------------------------------------------------------------------------------
def length(d_o, omega, tau_hat, kappa=KAPPA, p=P, D=1.0, curv=1.0):
    """l = kappa D curv d_o min(tau_hat^p, omega). All arguments broadcast."""
    th = np.maximum(tau_hat, 0.0)
    return kappa * D * curv * np.maximum(d_o, 0.0) * np.minimum(th ** p, np.clip(omega, 0.0, 1.0))


def closure_parallel(const=None):
    """rans1d closure for parallel wall flows under Result 52: no TNTI, so omega = 1, tau_o = tau_w,
    d_o = y. Written from length() (not from principle.length) so the identity is a check."""
    k = {**CONST, **(const or {})}

    def f(yp, eta, S, ctx):
        tau = np.maximum(ctx["tau"], 1e-12)
        D = 1.0 - np.exp(-yp * np.sqrt(tau) / k["A"])
        curv = np.maximum(1.0 - eta, 1e-12) ** k["q"] if (ctx["geometry"] == "pipe" and k["q"]) else 1.0
        l = length(yp, 1.0, tau, k["kappa"], k["p"], D, curv)
        return l**2 * np.abs(S)
    f.label = "Result 52 (parallel: omega = 1)"
    return f


def closure_parallel_r60(const=None):
    """Result 60 in parallel flows: Result 52's parallel closure with the bounded wall factor
    min(tau_hat, 1)^p (tau_hat the exact forcing-set balance, <= 1 in every parallel flow), the damping
    in sqrt(min(tau_hat, 1)) local-stress units."""
    k = {**CONST, **(const or {})}

    def f(yp, eta, S, ctx):
        tau = np.minimum(np.maximum(ctx["tau"], 1e-12), 1.0)
        D = 1.0 - np.exp(-yp * np.sqrt(tau) / k["A"])
        curv = np.maximum(1.0 - eta, 1e-12) ** k["q"] if (ctx["geometry"] == "pipe" and k["q"]) else 1.0
        l = length(yp, 1.0, tau, k["kappa"], k["p"], D, curv)
        return l**2 * np.abs(S)
    f.label = "Result 60 (parallel: omega = 1, min(tau, 1))"
    return f


# ------------------------------------------------------------------------------------------------
# symmetric free flows: plane jet, round jet, plane wake (small deficit)
# ------------------------------------------------------------------------------------------------
def _ws(kind, x, f, I):
    if kind == "plane_jet":
        return 0.5 * I * f, f
    if kind == "round_jet":
        return I * f / max(x, 1e-12), f * x
    return x * f, 0.0


def _lam_sym(a, Yv, th, q, kappa, p, r_o=None):
    d_o = Yv - a                                   # owner: the near virtual front
    om = (Yv + a) / (2.0 * Yv)                     # 1 at the owner, 0 at the opposite virtual front
    if r_o is None:
        curv = np.minimum(a / Yv, 1.0) ** q if q else 1.0
    else:                                          # Result 60 diagnostic D2: (r/r*)^q, r* = production site
        curv = (np.maximum(a, 0.0) / r_o) ** q if q else 1.0
    return length(d_o, om, th, kappa, p, 1.0, curv)


def _shoot(kind, S, Yv, w_o, q, kappa, p, xi_max, r_o=None, max_step=2e-3, nu=None):
    """nu (Result 63; None = Result 52/61's local nu_t = lam^2 |f'|): uniform eddy viscosity nu_hat of the
    front-owned region, f' = -S w / nu_hat out to the virtual front Yv (nu_t = 0 beyond: f = 0 there)."""
    def rhs(x, z):
        f, I = z
        f = max(f, 0.0)
        ws, dI = _ws(kind, x, f, I)
        if nu is not None:
            return [-S * ws / nu, dI]
        th = ws / w_o if w_o else 1.0
        lam = max(float(_lam_sym(x, Yv, th, q, kappa, p, r_o)), 1e-9)
        return [-np.sqrt(max(S * ws, 0.0)) / lam, dI]
    ev = lambda x, z: z[0] - 1e-6
    ev.terminal = True
    evs = [ev]
    if nu is not None:
        ev2 = lambda x, z: x - Yv
        ev2.terminal = True
        evs.append(ev2)
    x0 = 1e-6
    return solve_ivp(rhs, (x0, xi_max), [1.0, x0 if kind == "plane_jet" else 0.5 * x0**2],
                     events=evs, max_step=max_step, rtol=1e-9, atol=1e-12, dense_output=True)


def symmetric(kind, beta, q=None, kappa=KAPPA, p=P, iters=300, tol=1e-6, relax=0.5, verbose=False, tau_ref="work",
              r60=False, W_measure="stress", axis="owner", max_step=2e-3, nxi=6000, nut="local", init=None):
    """Self-consistent S, front x01, extrapolation length lambda_E and stress scale w_o (stress shape at
    the point of largest |f'|), all lengths in y_1/2. q defaults to the pipe value for the round jet.
    kind: 'plane_jet', 'round_jet', 'plane_wake' (small deficit), or 'round_wake' (Result 61: the small-deficit
    axisymmetric wake, u0 ~ x^-2/3, r_1/2 ~ x^1/3, S = (U_inf/u0) dr_1/2/dx; its momentum balance gives the same
    stress shape as the plane wake, w = xi f, and v_E = U_inf S xi_f; it differs from the plane wake only by the
    geometry: the axis factor and the r weighting of the production site and of W).

    r60 (Result 60; False = Result 52 unchanged):
      W_measure 'stress': W in lambda_E is the stress-weighted size of the stress region (centre plane to
                front), planar int|tau| dxi/tau_R, round jet sqrt(2 int|tau| xi dxi/tau_R); 'geometric': x01
                (diagnostic D3).
      tau_o at the largest work-rate density with the geometry's weighting (round jet: xi tau |f'|).
      length with min(tau_hat, 1)^p (identical to tau_hat^p under omega <= 1).
      axis 'owner' (the rule: R52's (r/Y_v)^q), 'none' (D1: q = 0), 'production' (D2: (r/r*)^q, r* = the
      production site where tau_o is taken).

    nut (Result 63; 'local' = unchanged): 'region' makes the front-owned region's eddy viscosity uniform,
      nu_R = <lam sqrt(S w)> (Result 61's local nu_t = lam^2|f'| = lam sqrt(S w), averaged over the stress region
      0 < xi < x01 with the geometry's weighting, xi d xi in axisymmetric flows), out to the virtual front Yv.

    R106 options (defaults unchanged): cap multipliers of the outer loop and of brentq (maxiter, default 100), loop
    records, warm start init = dict(Yv, w_o, r_o, c_nu) (the iterated state; scalars in units of y_1/2)."""
    q = (Q_PIPE if kind in AXI else 0.0) if q is None else q
    if r60 and axis == "none":
        q = 0.0
    Yv, w_o, S_old, r_o = 2.5, None, None, None
    region = nut == "region"
    c_nu = 0.1 if region else None                 # Result 63: nu_hat / sqrt(S), the Picard iterate of nu_R
    if r60 and axis == "production" and q:
        r_o = 1.2
    hist = []
    init = _num.take_init("unify.symmetric") if init is None else init
    if init is not None:
        Yv, w_o, r_o = float(init["Yv"]), init.get("w_o"), init.get("r_o")
        c_nu = init.get("c_nu") if region else c_nu
    iters = _num.cap("unify.symmetric", iters)
    lr = _num.loop("unify.symmetric", iters, tol, n_y=nxi, y1=max_step, warm=init is not None)
    bmax = _num.cap("brentq", 100)
    lbq = _num.loop("brentq", bmax, 1e-12)
    for it in range(iters):
        nuf = (lambda S: c_nu * np.sqrt(S)) if region else (lambda S: None)

        def miss(S):
            sol = _shoot(kind, S, Yv, w_o, q, kappa, p, 1.0, r_o, max_step, nuf(S))
            return (sol.sol(1.0)[0] if sol.t[-1] >= 1.0 - 1e-9 else 0.0) - 0.5
        S, bq = brentq(miss, 1e-6, 20.0, xtol=1e-12, maxiter=bmax, full_output=True)
        if lbq is not None:
            lbq.end(bq.iterations, not bq.converged)
        sol = _shoot(kind, S, Yv, w_o, q, kappa, p, 12.0, r_o, max_step, nuf(S))
        xi = np.linspace(1e-6, sol.t[-1], nxi)
        z = sol.sol(xi); f = np.maximum(z[0], 0.0); I = z[1]
        x01 = float(xi[np.argmax(f < 0.01)]) if np.any(f < 0.01) else float(xi[-1])
        if region and np.any(f < 0.01) and np.argmax(f < 0.01) > 0:   # interpolated (the sampled grid moves with Yv)
            j = int(np.argmax(f < 0.01))
            x01 = float(np.interp(0.01, [f[j], f[j - 1]], [xi[j], xi[j - 1]]))
        ws = np.array([_ws(kind, x, ff, ii)[0] for x, ff, ii in zip(xi, f, I)])
        fp = np.gradient(f, xi)
        inside = xi < x01
        # tau_ref 'work' (amended rule): tau_o at the largest tau |dU/dy|; 'shear' (as first declared): at the
        # largest |dU/dy|, which the stress factor itself drives to the zero-stress plane (degenerate)
        wgt = xi if (r60 and kind in AXI) else 1.0
        k_star = int(np.argmax((wgt * np.abs(fp) * (ws if tau_ref == "work" else 1.0)) * inside))
        w_o_new = float(ws[k_star]); w_max = float(ws[inside].max())
        Ff = float(np.interp(x01, xi, I))
        if kind == "plane_jet":
            vE = S * Ff / 2.0                       # U_c S F(xi_f)/2   (U_c = 1)
        elif kind == "round_jet":
            vE = S * Ff / x01                        # U_c S G(xi_f)/xi_f
        else:
            vE = S * x01                             # U_s S xi_f (small deficit, V_e = 0; plane or round wake)
        um = np.sqrt(S * w_max)
        W = x01                                      # W = x01 (centre plane to front)
        if r60 and W_measure == "stress":
            wi, xin = np.abs(ws[inside]), xi[inside]
            W = (np.sqrt(2.0 * np.trapezoid(wi * xin, xin) / w_max) if kind in AXI
                 else np.trapezoid(wi, xin) / w_max)
        lamE = beta * vE * W / um
        Yv_new = x01 + lamE
        r_new = float(xi[k_star])
        c_new = None
        if region:                                   # region mean of Result 61's local lam sqrt(S w), / sqrt(S)
            lam_loc = _lam_sym(xi, Yv, np.clip(ws / (w_o if w_o else w_o_new), 0, None), q, kappa, p, r_o)
            g = (xi if kind in AXI else np.ones_like(xi))[inside]
            c_new = float(np.trapezoid((lam_loc * np.sqrt(np.maximum(ws, 0.0)))[inside] * g, xi[inside])
                          / np.trapezoid(g, xi[inside]))
        done = (S_old is not None and w_o is not None and abs(S / S_old - 1) < tol
                and abs(Yv_new / Yv - 1) < tol and abs(w_o_new / w_o - 1) < tol
                and (r_o is None or abs(r_new / r_o - 1) < tol)
                and (c_new is None or abs(c_new / c_nu - 1) < tol))
        hist.append(S)
        if lr is not None:
            lr.value(S)
        if verbose:
            print(it, S, x01, lamE / x01, w_o_new / w_max)
        S_old = S
        w_o = w_o_new if w_o is None else (1 - relax) * w_o + relax * w_o_new
        if done:
            break
        Yv = (1 - relax) * Yv + relax * Yv_new
        if r_o is not None:
            r_o = (1 - relax) * r_o + relax * r_new
        if region:
            c_nu = (1 - relax) * c_nu + relax * c_new
    if lr is not None:
        lr.end(it + 1, not done); lr.done(n_xi_used=len(xi)); lbq.done()
    _num.save("unify.symmetric", Yv=Yv, w_o=w_o, r_o=r_o, c_nu=c_nu)
    lam = _lam_sym(xi, Yv, np.clip(ws / w_o, 0, None), q, kappa, p, r_o)
    lam_r18 = kappa * np.maximum(1.118 * x01 - xi, 0) * (1.118 * x01 + xi) / (2 * 1.118 * x01) \
        * (np.minimum(xi / (1.118 * x01), 1) ** q if q else 1.0)
    nut_out = (np.where(xi < Yv, c_nu * np.sqrt(S), 0.0) if region else lam**2 * np.abs(fp))
    return dict(S=S, xi=xi, f=f, ws=ws, x01=x01, nut=nut_out, c_nu=c_nu, lamE=lamE, W=W, Yv=Yv, vE=vE, vE_um=vE / um, w_o=w_o, w_max=w_max, r_o=r_o,
                xi_star=float(xi[k_star]), lam=lam, lam_r18=lam_r18, iters=it + 1, converged=bool(done),
                S_last=np.array(hist[-10:]))


# ------------------------------------------------------------------------------------------------
# spatial mixing layer (U1 = 1 high side, U2 = r), pseudo-time as freeshear.mixing_layer
# ------------------------------------------------------------------------------------------------
def mixing_layer(beta, r=0.6, kappa=KAPPA, p=P, n=1201, L=None, iters=400000, tol=1e-9, tau_ref="work", r60=False,
                 nut="local", init=None):
    """r60 (Result 60; False = Result 52 unchanged): W in lambda_E is the stress-weighted size of the layer's
    single stress region, int_{front}^{front} |tau| d eta / tau_R (planar), instead of the 1%-to-99% width.
    nut (Result 63; 'local' = unchanged): 'region' makes the layer's eddy viscosity uniform between the two virtual
    fronts, nu_R = mean over the stress region (1% to 99%) of the local lam sqrt|tau| (= lam^2 |du/deta| at
    self-consistency); zero (the numerical floor) outside."""
    L = 1.5 * (1 - r) / (1 + r) if L is None else L
    eta = np.linspace(-L, L, n); h = eta[1] - eta[0]
    u = r + (1 - r) * 0.5 * (1 + np.tanh(eta / (0.08 * L)))
    i0 = n // 2
    lam_lo = lam_hi = None
    S_hist = []                                   # S every 200 pseudo-time steps (diagnostic only)
    nuR = None
    region = nut == "region"
    dnu = 0.0
    # R106 options (defaults unchanged): cap multiplier, loop record (S every iteration), warm start
    # init = dict(eta, u, lam_lo, lam_hi, nuR) (u interpolated in eta)
    init = _num.take_init("unify.mixing_layer") if init is None else init
    if init is not None:
        u = _num.interp(eta, init["eta"], init["u"]); lam_lo, lam_hi, nuR = init.get("lam_lo"), init.get("lam_hi"), init.get("nuR")
    iters = _num.cap("unify.mixing_layer", iters)
    lr = _num.loop("unify.mixing_layer", iters, tol, n_y=n, y1=float(h), warm=init is not None)
    for it in range(iters):
        F = np.concatenate([[0], np.cumsum(0.5 * (u[1:] + u[:-1]) * h)]); F -= F[i0]
        du = np.gradient(u, h)
        g = (u - r) / (1 - r)
        lo1 = np.interp(0.01, g, eta); hi1 = np.interp(0.99, g, eta)
        tb = -np.concatenate([[0], np.cumsum(0.5 * (F[1:] * du[1:] + F[:-1] * du[:-1]) * h)])
        tau = np.abs(tb)
        inside = (eta > lo1) & (eta < hi1)
        tmax = max(float(tau[inside].max()) if inside.any() else 0.0, 1e-30)
        wk = np.abs(du) * (tau if tau_ref == "work" else 1.0)
        tau_o = max(float(tau[int(np.argmax(wk))]), 1e-30)
        W = hi1 - lo1
        if r60:
            W = float(np.trapezoid(tau[inside], eta[inside])) / tmax if inside.sum() > 1 else W
        um = np.sqrt(tmax)
        vE_hi = max(float(np.interp(hi1, eta, F)), 0.0)        # v_E = F at the high front
        vE_lo = max(-float(np.interp(lo1, eta, F)), 0.0)       # v_E = -F at the low front
        lh_new, ll_new = beta * vE_hi * W / um, beta * vE_lo * W / um
        lam_hi = lh_new if lam_hi is None else lam_hi + 0.01 * (lh_new - lam_hi)
        lam_lo = ll_new if lam_lo is None else lam_lo + 0.01 * (ll_new - lam_lo)
        e_lo, e_hi = lo1 - lam_lo, hi1 + lam_hi
        d1, d2 = np.maximum(eta - e_lo, 0), np.maximum(e_hi - eta, 0)
        own_lo = d1 <= d2
        d_o = np.where(own_lo, d1, d2)
        om = np.where(own_lo, d2, d1) / np.maximum(d1 + d2, 1e-12)
        lam = length(d_o, om, tau / tau_o, kappa, p)
        if region:                                   # Result 63: uniform nu_R between the virtual fronts
            nl = lam * np.sqrt(tau)
            nr_new = (float(np.trapezoid(nl[inside], eta[inside])) / max(hi1 - lo1, 1e-30) if inside.sum() > 1
                      else float(nl.max()))
            nuR = nr_new if nuR is None else nuR + 0.01 * (nr_new - nuR)
            dnu = abs(nr_new - nuR) / max(nuR, 1e-30)
            nut = np.where((d1 > 0) & (d2 > 0), nuR, 0.0) + 1e-6 * (1 - r) * L
        else:
            nut = lam**2 * np.abs(du) + 1e-6 * (1 - r) * L
        kf = 0.5 * (nut[1:] + nut[:-1]) / h**2
        dt = 0.4 * h**2 / nut.max() * 50
        aw = np.zeros(n); ae = np.zeros(n)
        aw[1:-1] = kf[:-1]; ae[1:-1] = kf[1:]
        cw = np.where(F < 0, -F / h, 0.0); ce = np.where(F > 0, F / h, 0.0)
        di = 1 / dt + aw + ae + cw + ce
        A = np.zeros((3, n)); A[1] = di; A[0, 1:] = -(ae + ce)[:-1]; A[2, :-1] = -(aw + cw)[1:]
        rhs = u / dt
        A[1, 0] = 1; A[0, 1] = 0; rhs[0] = r
        A[1, -1] = 1; A[2, -2] = 0; rhs[-1] = 1.0
        un = solve_banded((1, 1), A, rhs)
        ch = np.max(np.abs(un - u)) / ((1 - r) * dt); u = un
        if lr is not None:
            gq = (u - r) / (1 - r)
            lr.value(0.5 * (1 + r) / (1 - r) * (np.interp(0.9, gq, eta) - np.interp(0.1, gq, eta)))
        if it % 200 == 0:
            gg = (u - r) / (1 - r)
            S_hist = (S_hist + [0.5 * (1 + r) / (1 - r) * (np.interp(0.9, gg, eta) - np.interp(0.1, gg, eta))])[-10:]
        if ch < tol and abs(lh_new - lam_hi) < 1e-6 * W and abs(ll_new - lam_lo) < 1e-6 * W and dnu < 1e-6:
            break
    if lr is not None:
        lr.end(it + 1, not bool(ch < tol and abs(lh_new - lam_hi) < 1e-6 * W and abs(ll_new - lam_lo) < 1e-6 * W
                                and dnu < 1e-6)); lr.done(converged_flag=bool(ch < tol))
    _num.save("unify.mixing_layer", eta=eta, u=u, lam_lo=lam_lo, lam_hi=lam_hi, nuR=nuR)
    g = (u - r) / (1 - r)
    y01, y09 = np.interp(0.1, g, eta), np.interp(0.9, g, eta)
    Us, Uc = 1 - r, 0.5 * (1 + r)
    return dict(S=(Uc / Us) * (y09 - y01), eta=eta, u=u, lam=lam, nut=nut, nuR=nuR, W=W, Wg=hi1 - lo1, lamE_hi=lam_hi / W,
                lamE_lo=lam_lo / W, vE_um_hi=vE_hi / um, vE_um_lo=vE_lo / um, iters=it + 1,
                converged=bool(ch < tol), S_last=np.array(S_hist))
