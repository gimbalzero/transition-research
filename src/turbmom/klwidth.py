"""k-L rule with a constant-free outer width (derivations D4/D5; Result 87).

    nu_t = C sqrt(k) L,   eps = C_D k^1.5 / L,   k transported (sigma_k = 1), integrated to the wall
    L = LW * D(y+) * [ y^-n + W^-n ]^(-1/n),   D = 1 - exp(-y+/A)   (the principle's damping, A 25.2)
    W = (integral of |tau| over the region a wall owns) / (that wall's stress x its perimeter)

Constants: C 0.1374, C_D 0.8371 (plane wake, Result 74), kappa 0.401, LW = kappa / (C sqrt(k+)) = 1.70,
k+ = 1/sqrt(C C_D). With L_nu = L_eps = L, local equilibrium gives exactly the van Driest mixing length
l = kappa y D (see R87.md), so no new constant enters at the wall.

One-dimensional parallel flows: 'channel' (planar, walls at s = 0 and 2), 'pipe' (r from axis 0 to wall 1),
'annulus' (r from r_i to r_i + 2; half gap = 1). Exact stress balance tau = C psi(s) - G phi(s):
planar tau = C - G s; cylindrical tau = -G r/2 + C/r. Each wall owns the region out to the zero-stress point;
y is the distance to that wall. Mode 'tau': nu = 1/Re_tau, wall stress 1 (channel, pipe). Mode 'bulk':
nu = 1/Re_b (bulk velocity 1, half gap 1), G and C from U = 0 on both walls and the bulk velocity.
"""
from __future__ import annotations

import numpy as np

from . import numerics as _num

C, CD, KAP, A = 0.1374, 0.8371, 0.401, 25.2
CK = 1.0 / np.sqrt(C * CD)
LW = KAP / (C * np.sqrt(CK))
# D7 form (derivations D6/D7): L_eps = 2 L, k+ = sqrt(2/(C C_D)) = 4.17, log-layer length 1.43 y,
# 1/L^2 = 1/(1.43 y)^2 + 1/W^2 (coefficient 1 on W, the free-shear rule's).
CK7 = np.sqrt(2.0 / (C * CD))
LW7 = KAP / (C * np.sqrt(CK7))


def _tri(a, b, c, d):
    n = len(d); cp = np.zeros(n); dp = np.zeros(n)
    cp[0] = c[0] / b[0]; dp[0] = d[0] / b[0]
    for i in range(1, n):
        m = b[i] - a[i] * cp[i - 1]
        cp[i] = c[i] / m if i < n - 1 else 0.0
        dp[i] = (d[i] - a[i] * dp[i - 1]) / m
    x = np.zeros(n); x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def _cum(g, s):
    return np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(s))])


def blend(y, W, n):
    y = np.maximum(y, 1e-300)
    if n == np.inf:
        return np.minimum(y, W)
    return y * (1.0 + (y / W) ** n) ** (-1.0 / n)


def grid(geom, n, ri=None, first=None):
    """Nodes clustered at the walls (tanh); pipe: clustered at r = 1 only. The stretching is the weakest
    whose first cell is at most `first` (half-gap units)."""
    t = np.linspace(0, 1, n)

    def mk(b):
        if geom == "pipe":
            return np.tanh(b * t) / np.tanh(b)
        x = 2 * 0.5 * (1 + np.tanh(b * (2 * t - 1)) / np.tanh(b))   # 0..2, both ends clustered
        return x if geom == "channel" else ri + x
    for b in np.linspace(1.0, 12.0, 1101):
        x = mk(b)
        if (geom == "pipe" or x[1] - x[0] <= first) and x[-1] - x[-2] <= first:
            return x
    return x


def solve(geom, Re, mode="tau", n=600, nexp=1.5, ri=None, width=True, tol=1e-10, maxit=3000, yp1=0.3, damp="local", form="d5",
          wmode="r87", ynear=False, eps_cap=None, wfac=1.0, const=None, share=None, init=None):
    """yp1: first-cell height in wall units of the estimated friction Reynolds number (mode 'bulk':
    the Dean correlation, Re_tau ~ 0.09 (2 Re_b)^0.88, times 1.5 for the faster inner wall).
    damp: 'wall' -> y+ = y u_tau(wall)/nu; 'local' -> y* = y sqrt(|tau|)/nu (the principle's form,
    d sqrt(tau_w) sqrt(t)/nu; the R87 rule).
    form: 'd5' -> L = 1.70 D [y^-n + W^-n]^(-1/n), L_eps = L (n 1.5 the rule);
          'd7' -> L = D [(1.43 y)^-n + W^-n]^(-1/n), L_eps = 2 L (n 2 the rule). With D on the whole L both reduce
          to the van Driest mixing length in local equilibrium.
    wmode: 'r87' (default) -> W = int|tau| dA over the wall's region / (tau_w x perimeter) (pipe: R/3 fixed);
           'G' (Result 90, D18) -> W = G x planar width, planar width = int|tau| dr / tau_w over the region and
           G = sigma.geom_factor of the solution's stress on that region (radius r; the zero-stress point added
           with tau = 0), recomputed every iteration.
           'region' (Result 92, D20) -> one outer length for the whole gap, L_o^2 = 1/2 sum_i T_i^2 over the layers
           of one-signed stress (split at the zero-stress point), T_i = G_i x int|tau| dr / max|tau| on layer i (G_i as
           in 'G'; 1 in the planar channel). Pipe: two mirrored layers along a diameter, L_o = T. One layer (zero-stress
           point at a wall): L_o = T/sqrt(2).
    ynear: y = distance to the nearest wall instead of to the owning wall (Result 92, reading B). Default False.
    eps_cap: None (default) -> D7's L_eps = 2 L.  A number c (form 'd7' only; D23/Result 93 uses c = 1) ->
           L_eps = D [(2 x 1.43 y)^-n + (c W)^-n]^(-1/n): the wall branch of L_eps stays 2 x that of L, its cap is c W
           (D23: both lengths equal W far from the wall, the wake model). Same damping D and blend exponent as L.
    wfac: core coefficient a on the width (Result 94, D22's scan in this solver): W -> a W wherever W enters
           (L, and the cap of L_eps when eps_cap is set). Default 1.0 leaves the code path unchanged.
    const: None (default) -> the module constants. A dict (Result 96, candidate K1) with any of C, CD, kappa, A:
           the solve uses those, and every wall-branch number follows from them by the module's formulas
           (k+ = 1/sqrt(C C_D) [d5] or sqrt(2/(C C_D)) [d7], log-layer length kappa/(C sqrt(k+))).
    share: None (default) -> unchanged. A dict (Result 97, candidate K2; form 'd7' with eps_cap only) with phi_inf,
           xi and optionally damped (default False): the dissipation length is Lambda = elength's
           D [(2 x 1.43 y)^-n + (eps_cap W)^-n]^(-1/n) and the transport length becomes (3/2) Phi Lambda instead of
           Lambda/2, Phi = phi_inf / (1 + xi Lambda/y). damped False: Phi from the undamped Lambda, and D multiplies
           the whole transport length (as form d7 does now); damped True: Phi from the damped Lambda."""
    C, CD, A = globals()["C"], globals()["CD"], globals()["A"]
    LW, CK, CK7, LW7 = globals()["LW"], globals()["CK"], globals()["CK7"], globals()["LW7"]
    if const is not None:
        C, CD = const.get("C", C), const.get("CD", CD)
        kap, A = const.get("kappa", KAP), const.get("A", A)
        CK = 1.0 / np.sqrt(C * CD); LW = kap / (C * np.sqrt(CK))
        CK7 = np.sqrt(2.0 / (C * CD)); LW7 = kap / (C * np.sqrt(CK7))
    ck, er = (CK, 1.0) if form == "d5" else (CK7, 2.0)
    if eps_cap is not None and form != "d7":
        raise ValueError("eps_cap is defined for form 'd7' only")
    if share is not None and (form != "d7" or eps_cap is None or not width):
        raise ValueError("share needs form 'd7', eps_cap and width")

    def length(y, W, yp):
        D = 1 - np.exp(-yp / A)
        if form == "d5":
            return LW * D * (blend(y, W, nexp) if width else y)
        return D * (blend(LW7 * y, W, nexp) if width else LW7 * y)

    def elength(y, W, yp, L):
        """dissipation length divided by er (so that eps = C_D k^1.5 / (er x elength))."""
        if eps_cap is None:
            return L
        D = 1 - np.exp(-yp / A)
        return D * (blend(2.0 * LW7 * y, eps_cap * W, nexp) if width else 2.0 * LW7 * y) / er

    if share is not None:                                            # Result 97: L_nu = (3/2) Phi Lambda
        p_inf, xi, sdamp = share["phi_inf"], share["xi"], bool(share.get("damped", False))

        def length(y, W, yp):
            D = 1 - np.exp(-yp / A)
            Lu = blend(2.0 * LW7 * y, eps_cap * W, nexp)
            Lp = D * Lu if sdamp else Lu
            phi = p_inf / (1.0 + xi * Lp / np.maximum(y, 1e-300))
            return D * 1.5 * phi * Lu
    ret = Re if mode == "tau" else 1.5 * 0.09 * (2 * Re) ** 0.88
    s = grid(geom, n, ri, yp1 / ret)
    cyl = geom != "channel"
    m = s if cyl else np.ones_like(s)
    nu = 1.0 / Re
    phi = 0.5 * s if cyl else s
    psi = (1.0 / np.maximum(s, 1e-300)) if cyl else np.ones_like(s)
    if geom == "pipe":
        psi = np.zeros_like(s)                                       # C = 0 on the axis
    area = np.trapezoid(m, s)
    walls = [0, n - 1] if geom != "pipe" else [n - 1]

    def momentum(nut):
        mu = nu + nut
        if geom == "pipe":                                           # U(1) = 0, integrate from the wall
            Ph = _cum(phi / mu, s); Ph = Ph - Ph[-1]
            if mode == "tau":
                G = 2.0
            else:
                G = 1.0 / (np.trapezoid(-Ph * m, s) / area)
            U = -G * Ph; Cc = 0.0
        else:
            Ph = _cum(phi / mu, s); Ps = _cum(psi / mu, s)           # U = C Ps - G Ph, U(0) = 0
            if mode == "tau":                                        # channel only: tau_w = 1, symmetric
                G = 1.0; Cc = G * Ph[-1] / Ps[-1]
            else:
                M = np.array([[Ps[-1], -Ph[-1]],
                              [np.trapezoid(Ps * m, s) / area, -np.trapezoid(Ph * m, s) / area]])
                Cc, G = np.linalg.solve(M, [0.0, 1.0])
            U = Cc * Ps - G * Ph
        tau = Cc * psi - G * phi
        return U, tau, G, Cc

    def gwidth(sr, tr, tw):
        """Result 90: G x planar width on one region (nodes sr, stress tr, wall stress tw)."""
        from .sigma import geom_factor
        o = np.argsort(sr); sr, tr = sr[o], tr[o]
        if tw is None:                                               # Result 92: normalise by the layer's max |tau|
            tw = np.max(np.abs(tr))
        return (geom_factor(sr, tr) if cyl else 1.0) * np.trapezoid(np.abs(tr), sr) / tw

    lay = {}

    def geometry(tau, G, Cc):
        """zero-stress point, owner of each node, distance y to its wall, wall stress, width W."""
        if geom == "pipe":
            y = 1 - s; tw = np.full_like(s, abs(tau[-1]))
            Wp = gwidth(s, tau, abs(tau[-1])) if wmode == "G" else 1.0 / 3.0
            if wmode == "region":                                    # two mirrored layers: sqrt(1/2 (T^2 + T^2)) = T
                T = gwidth(s, tau, None); Wp = np.sqrt(0.5 * (T**2 + T**2)); lay["T"] = (T, T)
            W = np.full_like(s, Wp)
            return y, tw, W, 0.0
        if cyl:
            r0 = np.sqrt(max(2 * Cc / G, 0.0)); F = lambda r: -G * r**3 / 6 + Cc * r
        else:
            r0 = Cc / G; F = lambda r: Cc * r - G * r**2 / 2
        r0 = min(max(r0, s[0]), s[-1])
        own1 = s <= r0
        t1, t2 = abs(tau[0]), abs(tau[-1])
        p1, p2 = (s[0], s[-1]) if cyl else (1.0, 1.0)
        W1 = abs(F(r0) - F(s[0])) / (t1 * p1); W2 = abs(F(s[-1]) - F(r0)) / (t2 * p2)
        if wmode == "G":
            W1 = gwidth(np.append(s[own1], r0), np.append(tau[own1], 0.0), t1)
            W2 = gwidth(np.append(r0, s[~own1]), np.append(0.0, tau[~own1]), t2)
        if wmode == "region":
            if s[0] < r0 < s[-1]:                                    # two layers of one-signed stress
                T1 = gwidth(np.append(s[own1], r0), np.append(tau[own1], 0.0), None)
                T2 = gwidth(np.append(r0, s[~own1]), np.append(0.0, tau[~own1]), None)
                W1 = W2 = np.sqrt(0.5 * (T1**2 + T2**2)); lay["T"] = (T1, T2)
            else:                                                    # one layer over the whole gap
                W1 = W2 = gwidth(s, tau, None) / np.sqrt(2.0); lay["T"] = (W1 * np.sqrt(2.0),)
        y = np.where(own1, s - s[0], s[-1] - s)
        if ynear:
            y = np.minimum(s - s[0], s[-1] - s)
        return y, np.where(own1, t1, t2), np.where(own1, W1, W2), r0

    if wfac != 1.0:                                                  # Result 94: core coefficient a on W
        _geometry = geometry

        def geometry(tau, G, Cc):
            y, tw, W, r0 = _geometry(tau, G, Cc)
            return y, tw, wfac * W, r0

    # initial guess: equilibrium k with the laminar-like start
    nut0 = nu * 50 * ((1 - s**2) if geom == "pipe" else np.sin(np.pi * (s - s[0]) / (s[-1] - s[0])) ** 2)
    # R106 options (defaults unchanged): warm start init = dict(s, nut, k) interpolated in s, cap multiplier, record
    init = _num.take_init("klwidth.solve") if init is None else init
    if init is not None:
        nut0 = _num.interp(s, init["s"], init["nut"])
    U, tau, G, Cc = momentum(nut0)
    y, tw, W, r0 = geometry(tau, G, Cc)
    k = ck * np.maximum(np.abs(tau), 0.05 * tw)
    if init is not None:
        k = _num.interp(s, init["s"], init["k"])
    maxit = _num.cap("klwidth.solve", maxit)
    lr = _num.loop("klwidth.solve", maxit, tol, n_y=len(s), y1=float(s[1] - s[0]), warm=init is not None)
    hit = True
    hist = []
    for it in range(maxit):
        yp = y * np.sqrt(tw if damp == 'wall' else np.abs(tau)) / nu
        L = length(y, W, yp)
        nut = C * np.sqrt(k) * L
        U, tau, G, Cc = momentum(nut)
        y, tw, W, r0 = geometry(tau, G, Cc)
        yp = y * np.sqrt(tw if damp == 'wall' else np.abs(tau)) / nu
        L = length(y, W, yp)
        nut = C * np.sqrt(k) * L
        S = tau / (nu + nut)
        # k equation: d/ds[m (nu + nut) dk/ds] + m (P - eps) = 0
        mf = 0.5 * (m[1:] + m[:-1]); df = 0.5 * (nut[1:] + nut[:-1]) + nu
        g = mf * df / np.diff(s)
        vol = np.zeros_like(s); vol[1:-1] = 0.5 * (s[2:] - s[:-2]) * m[1:-1]
        vol[0] = 0.5 * (s[1] - s[0]) * max(m[0], 0.25 * (s[1] - s[0]))
        vol[-1] = 0.5 * (s[-1] - s[-2]) * m[-1]
        a = np.zeros_like(s); c = np.zeros_like(s); a[1:] = -g; c[:-1] = -g
        sink = CD * np.sqrt(k) / np.maximum(er * elength(y, W, yp, L), 1e-300)
        b = -(a + c) + vol * sink * 1.5
        d = vol * (nut * S**2 + 0.5 * sink * k)
        for w in walls:
            a[w] = c[w] = 0.0; b[w] = 1.0; d[w] = 0.0
        kn = np.maximum(_tri(a, b, c, d), 0.0)
        err = np.max(np.abs(kn - k)) / np.max(kn)
        k = 0.6 * k + 0.4 * kn
        hist.append(err)
        if lr is not None:
            lr.value(np.trapezoid(U * m, s) / area)
        if err < tol:
            hit = False
            break
    if lr is not None:
        lr.end(it + 1, hit); lr.done()
    yp = y * np.sqrt(tw if damp == 'wall' else np.abs(tau)) / nu
    L = length(y, W, yp)
    nut = C * np.sqrt(k) * L
    U, tau, G, Cc = momentum(nut)
    y, tw, W, r0 = geometry(tau, G, Cc)
    Ub = np.trapezoid(U * m, s) / area
    _num.save("klwidth.solve", s=s, nut=nut, k=k)
    out = dict(s=s, U=U, k=k, nut=nut, tau=tau, G=G, C=Cc, r0=r0, Ub=Ub, it=it, err=hist[-1],
               last=(min(hist[-20:]), max(hist[-20:])), converged=hist[-1] < tol)
    if geom == "pipe":
        out["tw"] = (abs(tau[-1]),); out["W"] = (float(W[0]),)
    else:
        out["tw"] = (abs(tau[0]), abs(tau[-1])); out["W"] = (W[0], W[-1])
    if "T" in lay:
        out["T"] = lay["T"]
    if mode == "tau":
        out["Ub_plus"] = Ub / np.sqrt(out["tw"][-1]) * (1.0 if geom == "pipe" else 1.0)
    return out
