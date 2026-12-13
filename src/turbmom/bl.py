"""Marching solver for the two-dimensional incompressible boundary-layer equations,

    u u_x + v u_y = d/dy[(1 + nu_t) u_y],   u_x + v_y = 0,

in units nu = 1, U_inf = 1 (so x is Re_x and y is Re_y), zero pressure gradient.
Implicit (backward Euler) in x, conservative second-order in y, Picard iterations per
step. The eddy viscosity comes from either

  "stress_length": l = kappa y+ tau^p (r/R)^q D(y+) in wall units of the local station, with
                   tau = (1 + nu_t) du/dy / tau_w lagged by one Picard iteration
  "sa":            Spalart-Allmaras transport equation, marched with the momentum equation.
  "lag":           Result 14: nu_t relaxes along the mean flow toward the stress length.

history (Result 48; default None leaves every closure unchanged): with closure "stress_length",
the local law becomes the equilibrium of a quantity carried along the mean flow only,
u dq/dx + v dq/dy = (q_eq - q)/T, T = lam l_eq/u_T (Result 41's H-nu / H-sigma, the same
update as walljet._history_update).

The march starts from a DNS profile (u and nu_t) and is compared with the DNS at later
stations by Re_theta, so the virtual origin does not matter.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import solve_banded

from . import sa as _sa
from . import numerics as _num


def make_grid(ymax=2.0e5, n=320, y1=0.3):
    return np.concatenate([[0.0], np.geomspace(y1, ymax, n - 1)])


def _tridiag_solve(lo, di, up, rhs):
    n = len(di)
    ab = np.zeros((3, n)); ab[0, 1:] = up[:-1]; ab[1] = di; ab[2, :-1] = lo[1:]
    return solve_banded((1, 1), ab, rhs)


def _diffusion(y, k):
    """Coefficients of d/dy(k du/dy) at interior nodes: aw*u[i-1] - (aw+ae) u[i] + ae*u[i+1]."""
    dyf = np.diff(y); kf = 0.5 * (k[1:] + k[:-1]) / dyf
    vol = np.zeros_like(y); vol[1:-1] = 0.5 * (y[2:] - y[:-2])
    aw = np.zeros_like(y); ae = np.zeros_like(y)
    aw[1:-1] = kf[:-1] / vol[1:-1]; ae[1:-1] = kf[1:] / vol[1:-1]
    return aw, ae


def _convection(v, y):
    """Upwind coefficients of v du/dy at interior nodes."""
    cw = np.zeros_like(y); ce = np.zeros_like(y)
    dm = np.zeros_like(y); dp = np.zeros_like(y)
    dm[1:-1] = y[1:-1] - y[:-2]; dp[1:-1] = y[2:] - y[1:-1]
    pos = v > 0
    cw[1:-1] = np.where(pos[1:-1], v[1:-1] / dm[1:-1], 0.0)
    ce[1:-1] = np.where(~pos[1:-1], -v[1:-1] / dp[1:-1], 0.0)
    return cw, ce


def delta99(y, u):
    ue = u[-1]
    j = np.flatnonzero(u >= 0.99 * ue)
    return float(y[j[0]]) if len(j) else float(y[-1])


def _delta99_interp(y, u):
    j = int(np.flatnonzero(u >= 0.99 * u[-1])[0])
    return float(np.interp(0.99 * u[-1], [u[j - 1], u[j]], [y[j - 1], y[j]])) if j > 0 else float(y[0])


def _flux99(y, u):
    """Q = int_0^delta99 u dy with delta99 interpolated (Result 52 entrainment)."""
    d = _delta99_interp(y, u); m = y < d
    return float(np.trapezoid(np.append(u[m], 0.99 * u[-1]), np.append(y[m], d)))


def stress_length_nut(y, u, nut_prev, kappa=0.4066, A=26.03, p=2 / 3, cap=None, s=0.0, tau_forcing=None, edge="node"):
    """Local stress length; cap = c: the eddy length is also limited by the distance to the
    turbulent/non-turbulent edge at c*delta99,  l <= kappa y (1 - y/(c delta99))  (external flows).
    s: exponent of the local stress in the damping argument (0 = classical van Driest).
    tau_forcing (Result 60; None = unchanged): -dp/dx = U_e dU_e/dx of the station; tau_hat is then the
    forcing-set stress (tau_w + y dp/dx)/tau_w capped at 1 (min(tau_hat, 1)^p and the damping in
    sqrt(min(tau_hat, 1)) units), instead of the lagged flux (1 + nu_t) du/dy / tau_w.
    edge (R106 diagnostic Rn; 'node' = unchanged): 'interp' reads delta99 of the edge cap with _delta99_interp
    (interpolated between nodes) instead of the node read delta99."""
    S = np.gradient(u, y)
    tw = S[0] if S[0] > 0 else np.gradient(u, y)[1]
    ut = np.sqrt(tw)
    yp = y * ut
    if tau_forcing is None:
        tau = np.clip((1.0 + nut_prev) * S / tw, 0.0, None)
    else:
        tau = np.clip(1.0 - y * tau_forcing / tw, 0.0, 1.0)
    F = tau**p
    if cap is not None:
        d99 = delta99(y, u) if edge == "node" else _delta99_interp(y, u)
        F = np.minimum(F, np.maximum(1.0 - y / (cap * d99), 0.0))
    # s > 0: damping in local-stress wall units, y+ tau^s (s = 1/2: y sqrt(tau_local)/nu)
    l = kappa * yp * F * (1 - np.exp(-yp * np.maximum(tau, 1e-12) ** s / A)) / ut   # dimensional (nu = 1)
    return l**2 * np.abs(S)


def history_update(y, u, uo, v, dx, nut_eq, qo, nut_cur, history):
    """Result 41's carried quantity (identical to walljet._history_update, kept here because walljet
    imports this module): u dq/dx + v dq/dy = (q_eq - q)/T, T = lam l_eq/u_T, no transverse diffusion
    (local wherever u = 0, i.e. at the wall, and in every parallel flow).
      ('nu', lam):    q = nu_t, u_T = sqrt((1 + nu_t)|du/dy|)                       (H-nu)
      ('sigma', lam): q = sigma, q_eq = nu_eq |du/dy|, u_T = sqrt(sigma + |du/dy|),
                      nu_t = l_eq sqrt(sigma)                                       (H-sigma)
    qo: q at the previous station (nu = 1 units). Returns (nu_t, q)."""
    kind, lam = history
    S = np.abs(np.gradient(u, y))
    leq = np.sqrt(np.maximum(nut_eq, 0.0) / np.maximum(S, 1e-30))
    if kind == "nu":
        qeq = nut_eq
        uT = np.sqrt(np.clip((1.0 + nut_cur) * S, 1e-12, None))
    else:
        qeq = nut_eq * S
        uT = np.sqrt(qo + S)
    T = lam * np.maximum(leq, 1e-30) / np.maximum(uT, 1e-300)     # u_T = 0 only in the free stream
    dq = np.zeros(len(y)); dm = np.diff(qo)
    dq[1:-1] = np.where(v[1:-1] > 0, dm[:-1] / np.diff(y)[:-1], dm[1:] / np.diff(y)[1:])
    q = np.maximum((uo / dx * qo + qeq / T - v * dq) / (uo / dx + 1.0 / T), 0.0)
    q[0] = qeq[0]; q[-1] = 0.0
    nut = q if kind == "nu" else leq * np.sqrt(q)
    return nut, q


def march(u0, nut0, y, x_end_theta, closure="sa", dx_frac=0.02, picard=40, ptol=1e-9, nu_inf=3.0,
          record=None, closure_kw=None, ue=None, x_end=None, record_x=None, history=None, q0=None,
          r52_beta=None, track_entrainment=False, r60_beta=None, r60_geometric=False):
    """r52_beta (Result 52; None = unchanged): with closure "stress_length", the edge cap's c is replaced
    each step by c_eff = 1 + r52_beta * v_E/u_m, where v_E = dQ/dx (Q = int_0^delta99 u dy, delta99
    interpolated), smoothed over about one delta99 of march, and u_m = sqrt(max |tau|) (Result 52's
    entrainment extrapolation length lambda_E = beta v_E delta99/u_m). track_entrainment=True records
    v_E/u_m and c_eff per step in out["vE_um"], out["c_eff"] (with or without r52_beta).
    r60_beta (Result 60; None = unchanged; excludes r52_beta): c_eff = 1 + r60_beta (v_E/u_m)(W/delta99),
    W = int_0^delta99 |tau| dy / tau_R the stress-weighted size of the layer (tau = (1 + nu_t) du/dy, the
    momentum-balance stress at convergence, tau_R its peak inside delta99, u_m = sqrt(tau_R)), and the wall
    factor from the forcing-set stress capped at 1 (stress_length_nut's tau_forcing). Tracking records
    out["Ws"] = W/delta99 per step as well. r60_geometric=True (Result 60 diagnostic D3): W = delta99.

    March from u0 (with eddy viscosity nut0) until Re_theta reaches x_end_theta.
    record: Re_theta values at which to store profiles. Returns dict of histories.
    history: None (default, unchanged) or ('sigma' | 'nu', lam), only with closure "stress_length"
    (Result 48). q0: initial carried quantity; default nut0 |du0/dy| for sigma (the inflow's own
    shear stress -uv) and nut0 for nu."""
    closure_kw = closure_kw or {}
    n = len(y)
    u = u0.copy(); v = np.zeros(n)
    if history is not None:
        if closure != "stress_length":
            raise ValueError("history= is an option of closure='stress_length' only")
        if q0 is not None:
            qhist = np.maximum(np.asarray(q0, float), 0.0).copy()
        elif history[0] == "sigma":
            qhist = np.maximum(nut0, 0.0) * np.abs(np.gradient(u0, y))
        else:
            qhist = np.maximum(nut0, 0.0).copy()
        qhist[-1] = 0.0
    if closure == "sa":
        # invert nu_t = nu~ fv1(nu~) for the initial nu~
        nt = np.maximum(nut0, 0.0)
        nu_t = nt.copy()
        for _ in range(60):
            fv1 = _sa._fv1(np.maximum(nu_t, 1e-12))
            nu_t = np.where(nt > 0, nt / np.maximum(fv1, 1e-6), 0.0)
            nu_t = np.minimum(nu_t, nt + 50)
        nut_tilde = np.maximum(nu_t, 0.0); nut_tilde[-1] = nu_inf
        nut = nut_tilde * _sa._fv1(nut_tilde)
    else:
        nut = np.maximum(nut0, 0.0)
    out = dict(Re_theta=[], cf=[], x=[], profiles={})
    rec = sorted(record or [])
    x = 0.0
    # ue: callable x -> U_e(x) (pressure gradient through U_e dU_e/dx); None = zero pressure gradient.
    # With ue, u0 must already be in the same units (u0[-1] = ue(0)); the march stops at x_end.
    uef = ue if ue is not None else (lambda xx: 1.0)
    recx = sorted(record_x or [])
    out["x_rec"] = {}
    ue_n = uef(0.0)
    theta = np.trapezoid(u / ue_n * (1 - u / ue_n), y)
    ent = r52_beta is not None or track_entrainment or r60_beta is not None
    if (r52_beta is not None or r60_beta is not None) and closure != "stress_length":
        raise ValueError("r52_beta / r60_beta are options of closure='stress_length' only")
    if r52_beta is not None and r60_beta is not None:
        raise ValueError("r52_beta and r60_beta exclude each other")
    if ent:
        closure_kw = dict(closure_kw)
        c_base = closure_kw.get("cap")
        Q_old, vE_s = _flux99(y, u), None
        out["vE_um"], out["c_eff"], out["Ws"] = [], [], []
    # R106 options (defaults unchanged): Picard cap multiplier and a per-step loop record (scored-quantity proxy: the
    # wall-adjacent velocity u[1]); the edge function of the stress-length cap is recorded
    picard = _num.cap("bl.march", picard)
    lr = _num.loop("bl.march", picard, ptol, per_step=True, n_y=n, y1=float(y[1] - y[0]), dx_frac=dx_frac,
                   closure=closure, edge=(closure_kw.get("edge", "node") if closure == "stress_length" else None))
    nstep = 0
    while (theta < x_end_theta) if x_end is None else (x < x_end):
        dx = dx_frac * max(theta, 50.0) * 10       # ~ step of 0.2 delta
        if x_end is not None:
            dx = min(dx, x_end - x + 1e-9)
        ue_o, ue_n = uef(x), uef(x + dx)
        dpdx = ue_n * (ue_n - ue_o) / dx            # -dp/dx = U_e dU_e/dx
        if r60_beta is not None:
            closure_kw["tau_forcing"] = dpdx
        uo = u.copy(); vo = v.copy()
        if closure == "sa":
            nto = nut_tilde.copy()
        nuo_lag = nut.copy()
        for ip in range(picard):
            uprev = u.copy()
            # momentum
            aw, ae = _diffusion(y, 1.0 + nut)
            cw, ce = _convection(v, y)
            ux = np.maximum(uo, 1e-8) / dx
            di = ux + aw + ae + cw + ce
            lo = -(aw + cw); up = -(ae + ce)
            rhs = ux * uo + dpdx
            di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
            di[-1], lo[-1], rhs[-1] = 1.0, 0.0, ue_n
            u = _tridiag_solve(lo, di, up, rhs)
            # v is lagged by one station (from the previous step's du/dx): iterating v inside
            # the step is unstable for small dx (the gain of the v-update grows like 1/dx)
            # eddy viscosity
            if closure == "sa":
                d = np.maximum(y, 1e-12)
                S = np.abs(np.gradient(u, y))
                chi = nut_tilde; fv1 = _sa._fv1(chi); fv2 = 1 - chi / (1 + chi * fv1)
                St = np.maximum(S + chi / (_sa.KAP**2 * d**2) * fv2, 0.3 * S)
                r = np.minimum(chi / (np.maximum(St, 1e-14) * _sa.KAP**2 * d**2), 10.0)
                g = r + _sa.CW2 * (r**6 - r)
                fw = g * ((1 + _sa.CW3**6) / (g**6 + _sa.CW3**6)) ** (1 / 6)
                P = _sa.CB1 * St * chi
                Dc = _sa.CW1 * fw * chi / d**2
                C = _sa.CB2 / _sa.SIG * np.gradient(chi, y) ** 2
                aw, ae = _diffusion(y, (1.0 + chi) / _sa.SIG)
                cw, ce = _convection(v, y)
                di = ux + aw + ae + cw + ce + Dc
                lo = -(aw + cw); up = -(ae + ce)
                rhs = ux * nto + P + C
                di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
                di[-1], lo[-1], rhs[-1] = 1.0, 0.0, nu_inf
                nut_tilde = np.maximum(_tridiag_solve(lo, di, up, rhs), 0.0)
                nut = nut_tilde * _sa._fv1(nut_tilde)
            elif closure == "lag":
                # lagged stress length: u dnu/dx + v dnu/dy = (nu_eq - nu) / T, T = lam * l / sqrt(tau)
                # (lam eddy turnover times); in a parallel flow this is the local law exactly
                kw = dict(closure_kw); lam = kw.pop("lam", 10.0)
                neq = stress_length_nut(y, u, nut, **kw)
                S_ = np.gradient(u, y); tw = max(S_[0], 1e-12)
                tau_ = np.clip((1 + nut) * S_, 1e-12, None)                    # dimensional stress (nu = 1)
                lq = np.sqrt(np.maximum(neq, 1e-12) / np.maximum(np.abs(S_), 1e-12))
                T = lam * lq / np.sqrt(tau_)
                dnu = np.zeros(n); dm = np.diff(nuo_lag)
                dnu[1:-1] = np.where(v[1:-1] > 0, dm[:-1] / np.diff(y)[:-1], dm[1:] / np.diff(y)[1:])
                new = (uo / dx * nuo_lag + neq / T - v * dnu) / (uo / dx + 1.0 / T)
                new[0] = 0.0; new[-1] = 0.0
                nut = 0.5 * nut + 0.5 * np.maximum(new, 0.0)
            elif history is not None:
                neq = stress_length_nut(y, u, nut, **closure_kw)
                nnew, qnew = history_update(y, u, uo, v, dx, neq, qhist, nut, history)
                nut = 0.5 * nut + 0.5 * nnew
            else:
                nut = 0.5 * nut + 0.5 * stress_length_nut(y, u, nut, **closure_kw)
            if lr is not None:
                lr.value(u[1])
            if np.max(np.abs(u - uprev)) < ptol:
                phit = False
                break
        else:
            phit = True
        if lr is not None:
            lr.end(ip + 1, phit)
        nstep += 1
        if history is not None:
            qhist = qnew
        dudx = (u - uo) / dx
        v = -np.concatenate([[0.0], np.cumsum(0.5 * (dudx[1:] + dudx[:-1]) * np.diff(y))])
        x += dx
        if ent:
            Qn = _flux99(y, u); raw = (Qn - Q_old) / dx; Q_old = Qn
            d99i = _delta99_interp(y, u)
            vE_s = raw if vE_s is None else vE_s + min(1.0, dx / d99i) * (raw - vE_s)
            tflux = np.abs((1.0 + nut) * np.gradient(u, y))
            m99 = y < d99i
            tR = float(tflux[m99].max()) if m99.any() else float(tflux.max())
            Ws = float(np.trapezoid(np.append(tflux[m99], np.interp(d99i, y, tflux)), np.append(y[m99], d99i))) / max(tR, 1e-30) / d99i
            um = float(np.sqrt(np.max(tflux))) if r60_beta is None else float(np.sqrt(tR))
            ratio = vE_s / max(um, 1e-30)
            if r52_beta is not None:
                closure_kw["cap"] = max(1.0 + r52_beta * ratio, 1.0)
            if r60_beta is not None:
                closure_kw["cap"] = max(1.0 + r60_beta * ratio * (1.0 if r60_geometric else Ws), 1.0)
            out["vE_um"].append(ratio); out["c_eff"].append(closure_kw.get("cap", c_base)); out["Ws"].append(Ws)
        theta = np.trapezoid(u / ue_n * (1 - u / ue_n), y)
        cf = 2.0 * (u[1] - u[0]) / (y[1] - y[0]) / ue_n**2
        out["Re_theta"].append(theta * ue_n); out["cf"].append(cf); out["x"].append(x)
        while recx and x >= recx[0]:
            out["x_rec"][recx.pop(0)] = dict(y=y.copy(), u=u.copy(), nut=nut.copy(), cf=cf,
                                             nut_eq=(stress_length_nut(y, u, nut, **closure_kw)
                                                     if closure == "stress_length" else None))
        while rec and theta >= rec[0]:
            out["profiles"][rec.pop(0)] = dict(y=y.copy(), u=u.copy(), nut=nut.copy(), cf=cf, theta=theta,
                                               nut_eq=(stress_length_nut(y, u, nut, **closure_kw)
                                                       if closure == "stress_length" else None))
    for k in ("Re_theta", "cf", "x", "vE_um", "c_eff", "Ws"):
        if k in out:
            out[k] = np.array(out[k])
    if lr is not None:
        lr.done(steps=nstep)
    return out
