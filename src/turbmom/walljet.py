"""Plane turbulent wall jet in still surroundings, marched with the principle unchanged
(the boundary-layer form: wall and turbulent edge are the two bounding surfaces).

    u u_x + v u_y = d/dy[(1 + nu_t) u_y]      (nu = 1; no pressure gradient)
    l = kappa y (1 - exp(-y+ sqrt(tau)/A)) * min(tau^p, 1 - y/(c delta_e)),  nu_t = l^2 |u_y|

tau = |total stress| / tau_w (the stress changes sign near the velocity maximum and exceeds
tau_w in the outer layer, where the edge cap then governs). delta_e = the outer height
where u = 0.01 U_m (the delta99 analogue). Constants frozen from src/turbmom/principle.py.
"""
from __future__ import annotations

import numpy as np

from .bl import _convection, _diffusion, _tridiag_solve
from .principle import CONST


def edge(y, u, frac):
    """Outer height where u falls to frac * U_m."""
    im = int(np.argmax(u)); um = u[im]
    j = im + int(np.argmax(u[im:] < frac * um))
    return float(np.interp(frac * um, [u[j], u[j - 1]], [y[j], y[j - 1]])), float(y[im]), float(um)


def nut_r52(y, u, conv, lamE, const=None, r60=False, geometric=False, region=False):
    """Result 52 (src/turbmom/unify.py): inner region [0, y0) owned by the wall, l = kappa y D
    min(tau^p, omega), omega = 1 - y/Ye' (tau / tau_w); outer region owned by the TNTI, whose virtual
    position is Ye' = delta_e + lamE: l = kappa D d_o min(tau_hat^p, omega), d_o = Ye' - y, omega = y/Ye'
    (the wall bounds TNTI-owned eddies), tau_hat = |tau| / tau_o, tau_o = |tau| at the largest |tau du/dy|
    of the outer region. tau from the momentum balance. Returns (nu_t, info).
    r60 (Result 60; False = unchanged): the wall-owned inner region takes the forcing-set stress factor
    min(tau_hat, 1) = 1 (no pressure gradient; damping in plain wall units), and info["W"] is the
    stress-weighted size of the outer (front-owned) stress region, int_{y0}^{delta_e} |tau| dy / tau_R.
    geometric (Result 61, with r60=True): keep the forcing-set inner factor but W = delta_e - y0 (Result 52's W).
    region (Result 63; False = unchanged): the outer (front-owned) region's eddy viscosity is uniform from y0 to
    the virtual front, nu_R = mean over [y0, delta_e) of the local l sqrt|tau| (tau the balance stress); the
    wall-owned inner region keeps l^2 |du/dy|."""
    from .unify import length
    k = {**CONST, **(const or {})}
    S = np.gradient(u, y)
    tw = max(S[0], 1e-12)
    tb = tw + np.concatenate([[0.0], np.cumsum(0.5 * (conv[1:] + conv[:-1]) * np.diff(y))])
    de, _, _ = edge(y, u, 0.01)
    j = int(np.argmax(tb <= 0.0))
    y0 = float(np.interp(0.0, [tb[j], tb[j - 1]], [y[j], y[j - 1]])) if j > 0 else y[int(np.argmax(u))]
    Yv = de + lamE
    inner = y < y0
    outer = (y >= y0) & (y < de)
    tau_in = np.abs(tb) / tw if not r60 else np.ones_like(y)
    D_in = 1 - np.exp(-y * np.sqrt(tw) * np.sqrt(np.maximum(tau_in, 1e-12)) / k["A"])
    l_in = length(y, 1.0 - y / Yv, tau_in, k["kappa"], k["p"], D_in)
    if outer.any():
        io = np.flatnonzero(outer)
        tau_o = max(abs(float(tb[io[int(np.argmax(np.abs(S[io] * tb[io])))]])), 1e-30)
        tmax = float(np.abs(tb[io]).max())
    else:
        tau_o = tmax = 1e-30
    th = np.abs(tb) / tau_o
    d_o = Yv - y
    D_out = 1 - np.exp(-np.maximum(d_o, 0.0) * np.sqrt(np.abs(tb)) / k["A"])
    l_out = length(d_o, y / Yv, th, k["kappa"], k["p"], D_out)
    l = np.where(inner, l_in, np.where(y < Yv, l_out, 0.0))
    W = max(de - y0, 1e-12)
    nuR = None
    if region and outer.sum() > 1:
        nl = l_out * np.sqrt(np.abs(tb))
        nuR = float(np.trapezoid(nl[outer], y[outer])) / max(float(y[outer][-1] - y[outer][0]), 1e-30)
    if r60 and not geometric and outer.sum() > 1:
        W = max(float(np.trapezoid(np.abs(tb[outer]), y[outer])) / max(tmax, 1e-30), 1e-12)
    nut = l**2 * np.abs(S)
    if nuR is not None:
        nut = np.where(inner, nut, np.where(y < Yv, nuR, 0.0))
    return nut, dict(y0=y0, de=de, um=np.sqrt(tmax), W=W, nuR=nuR)


def nut_principle(y, u, nut_prev, const=None, s=0.5, conv=None, outer=None, alpha=None):
    """conv: u u_x + v u_y; if given, the stress comes from the momentum balance,
    tau(y) = tau_w + int_0^y conv dy (as in parallel flows, where tau is set by the forcing);
    otherwise from the eddy viscosity itself, (1 + nu_t) u_y (self-referential).

    outer (Result 36; None = the principle unchanged): rule for the free stress region above the
    zero-stress height y0 (first sign change of the balance stress; y_m before a balance exists)
    up to the edge Ye = c delta_e, width W = Ye - y0.  Below y0 nothing changes.
      'region'  kappa_f (y - y0)(Ye - y)/(Ye - y0)      (alpha = kappa_f, default kappa)
      'cap'     min(principle, kappa W / 4)                (alpha = kappa_f rescales it)
      'uniform' alpha W                                  (default alpha = kappa / 4)
      'stress'  kappa y (1 - y/Ye) (|tau| / max_outer |tau|)^p   (alpha = kappa_f)
      'maxstress' (Result 47 B2) the principle's l, but nu_t = l sqrt(max_outer |tau|) in the
                outer region (the region's peak stress velocity instead of l |du/dy|)"""
    k = {**CONST, **(const or {})}
    S = np.gradient(u, y)
    tw = max(S[0], 1e-12); ut = np.sqrt(tw)
    if conv is None:
        tau = np.abs((1.0 + nut_prev) * S) / tw
    else:
        tb = tw + np.concatenate([[0.0], np.cumsum(0.5 * (conv[1:] + conv[:-1]) * np.diff(y))])
        tau = np.abs(tb) / tw
    de, _, _ = edge(y, u, 0.01)
    F = np.minimum(np.maximum(tau, 1e-12) ** k["p"], np.maximum(1.0 - y / (k["c"] * de), 0.0))
    yp = y * ut
    l = k["kappa"] * y * (1 - np.exp(-yp * np.maximum(tau, 1e-12) ** s / k["A"])) * F
    if outer is not None:
        Ye = k["c"] * de
        if conv is None:
            y0 = y[int(np.argmax(u))]
        else:
            j = int(np.argmax(tb <= 0.0))
            y0 = float(np.interp(0.0, [tb[j], tb[j - 1]], [y[j], y[j - 1]])) if j > 0 else y[int(np.argmax(u))]
        W = max(Ye - y0, 1e-12)
        out = (y >= y0) & (y < Ye)
        if outer == "region":
            lo = (k["kappa"] if alpha is None else alpha) * (y - y0) * (Ye - y) / W
        elif outer == "cap":
            lo = np.minimum(l, k["kappa"] * W / 4) * (1.0 if alpha is None else alpha / k["kappa"])
        elif outer == "uniform":
            lo = np.full_like(y, (k["kappa"] / 4 if alpha is None else alpha) * W)
        elif outer == "stress":
            t_out = np.where(out, tau, 0.0)
            lo = (k["kappa"] if alpha is None else alpha) * y * np.maximum(1 - y / Ye, 0) \
                * (t_out / max(t_out.max(), 1e-30)) ** k["p"]
        elif outer == "maxstress":
            lo = l
        else:
            raise ValueError(outer)
        l = np.where(out, lo, np.where(y >= Ye, 0.0, l))
        if outer == "maxstress":
            tmax = max(float(np.where(out, tau, 0.0).max()), 1e-30) * tw
            return np.where(out, l * np.sqrt(tmax), l**2 * np.abs(S))
    return l**2 * np.abs(S)


def _history_update(y, u, uo, v, dx, nut_eq, qo, nut_cur, history):
    """Result 41 (history=None leaves the march unchanged): the carried quantity relaxes toward
    the principle's equilibrium along the mean flow,  u dq/dx + v dq/dy = (q_eq - q)/T,
    T = lam l_eq / u_T  (no transverse diffusion; local wherever u = 0, e.g. at the wall).
      ('nu', lam):    q = nu_t, u_T = sqrt(tau), tau = (1 + nu_t)|du/dy|   (Result 14, bl.py 'lag')
      ('sigma', lam): q = sigma, q_eq = nu_eq |du/dy|, u_T = sqrt(sigma + |du/dy|), nu_t = l_eq sqrt(sigma)
    qo: q at the previous station. Returns (nu_t, q)."""
    kind, lam = history
    S = np.abs(np.gradient(u, y))
    leq = np.sqrt(np.maximum(nut_eq, 0.0) / np.maximum(S, 1e-30))
    if kind == "nu":
        qeq = nut_eq
        uT = np.sqrt(np.clip((1.0 + nut_cur) * S, 1e-12, None))
    else:
        qeq = nut_eq * S
        uT = np.sqrt(qo + S)                      # molecular seed (nu = 1), as (1 + nu_t) S
    T = lam * np.maximum(leq, 1e-30) / uT
    dq = np.zeros(len(y)); dm = np.diff(qo)
    dq[1:-1] = np.where(v[1:-1] > 0, dm[:-1] / np.diff(y)[:-1], dm[1:] / np.diff(y)[1:])
    q = np.maximum((uo / dx * qo + qeq / T - v * dq) / (uo / dx + 1.0 / T), 0.0)
    q[0] = qeq[0]; q[-1] = 0.0
    nut = q if kind == "nu" else leq * np.sqrt(q)
    return nut, q


def march(y, u0, x_end, dx_frac=0.04, picard=40, ptol=1e-8, const=None, nrec=60, balance=True,
          outer=None, alpha=None, history=None, r52_beta=None, ufloor=1e-6, r60=False, r60_geometric=False,
          nut_region=False):
    """history: None (the principle, unchanged) or ('nu' | 'sigma', lam), Result 41.
    r52_beta (Result 52; None = unchanged): eddy viscosity from nut_r52 with lambda_E = beta v_E W/u_m,
    v_E = dQ/dx (Q = flux inside the 1% front), smoothed over about one y_1/2 of march.
    r60 (Result 60, with r52_beta = Result 60's beta): nut_r52(..., r60=True).
    r60_geometric (Result 61, with r60=True): nut_r52(..., r60=True, geometric=True).
    nut_region (Result 63; False = unchanged): nut_r52(..., region=True)."""
    n = len(y); u = u0.copy(); v = np.zeros(n)
    if r52_beta is not None:
        lamE, Q_old, vE_s, nstep, guard = 0.118 * edge(y, u, 0.01)[0], None, None, 0, False
    nut = nut_principle(y, u, np.zeros(n), const, outer=outer, alpha=alpha)
    for _ in range(30):
        nut = 0.5 * nut + 0.5 * nut_principle(y, u, nut, const, outer=outer, alpha=alpha)
    if history is not None:
        qhist = nut.copy() if history[0] == "nu" else nut * np.abs(np.gradient(u, y))
    x = 0.0; hist = []
    xrec = np.geomspace(x_end / 200, x_end, nrec); ir = 0
    while x < x_end:
        yh, ym, um = edge(y, u, 0.5)
        dx = dx_frac * yh
        uo = u.copy()
        for _ in range(picard):
            up_ = u.copy()
            aw, ae = _diffusion(y, 1.0 + nut)
            cw, ce = _convection(v, y)
            ux = np.maximum(uo, ufloor * um) / dx
            di = ux + aw + ae + cw + ce
            lo = -(aw + cw); up = -(ae + ce)
            rhs = ux * uo
            di[0], up[0], rhs[0] = 1.0, 0.0, 0.0
            di[-1], lo[-1], rhs[-1] = 1.0, 0.0, 0.0
            u = _tridiag_solve(lo, di, up, rhs)
            conv = (u * (u - uo) / dx + v * np.gradient(u, y)) if balance else None
            if r52_beta is not None:
                neq, info = nut_r52(y, u, conv, lamE, const, r60=r60, geometric=r60_geometric, region=nut_region)
            else:
                neq = nut_principle(y, u, nut, const, conv=conv, outer=outer, alpha=alpha)
            if history is not None:
                neq, qnew = _history_update(y, u, uo, v, dx, neq, qhist, nut, history)
            nut = 0.5 * nut + 0.5 * neq
            if np.max(np.abs(u - up_)) < ptol * um:
                break
        if history is not None:
            qhist = qnew
        dudx = (u - uo) / dx
        v = -np.concatenate([[0.0], np.cumsum(0.5 * (dudx[1:] + dudx[:-1]) * np.diff(y))])
        x += dx
        if r52_beta is not None:
            de = info["de"]; m = y < de
            Qn = float(np.trapezoid(np.append(u[m], np.interp(de, y, u)), np.append(y[m], de)))
            nstep += 1
            if Q_old is not None:
                raw = (Qn - Q_old) / dx
                vE_s = raw if vE_s is None else vE_s + min(1.0, dx / yh) * (raw - vE_s)
                if nstep > 50:      # numerical guard: no update during the start-up transient of the arbitrary
                    lam_new = max(r52_beta * vE_s * info["W"] / max(info["um"], 1e-30), 0.0)
                    guard = lam_new > 0.5 * info["W"]               # and lambda_E <= W/2 (reported)
                    lamE = min(lam_new, 0.5 * info["W"])
            Q_old = Qn
        while ir < nrec and x >= xrec[ir]:
            yh, ym, um = edge(y, u, 0.5)
            tw = (u[1] - u[0]) / (y[1] - y[0])
            M = np.trapezoid(u**2, y)
            hist.append(dict(x=x, yh=yh, ym=ym, um=um, cf=2 * tw / um**2, Rem=um * yh, M=M, de=edge(y, u, 0.01)[0],
                             **({} if r52_beta is None else dict(lamE=lamE, vE_um=(vE_s or 0.0) / max(info["um"], 1e-30),
                                                                 W=info["W"], guard=guard))))
            ir += 1
    return hist, dict(y=y, u=u, nut=nut)
