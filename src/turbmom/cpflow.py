"""Plane two-wall flows with moving walls and a pressure gradient (Couette-Poiseuille family), Result 89.

Rule (D7 form of src/turbmom/klwidth.py, constants frozen):
    nu_t = C sqrt(k) L,  eps = C_D k^1.5 / (2 L),  k transported (sigma_k 1), integrated to the wall (k = 0 there)
    L = D * [ (1.43 y)^-n + cap^-n ]^(-1/n),  n = 2,  D = 1 - exp(-y*/A),  y* = y sqrt|tau| / nu
Velocity may have one or two wall-parallel components (skewed flows); they share nu_t, P = nu_t |dU/ds|^2.
Half gap = 1, walls at s = 0 and s = 2. Exact stress balance, per component: tau(s) = T1 - G s (T1 = stress at
wall 1, G = -dP/dx). Regions: wall 1 owns [0, s_sp], wall 2 owns [s_sp, 2],
    s_sp = 2 |tau(0)| / (|tau(0)| + |tau(2)|)
which is the zero-stress plane when the stress changes sign (or vanishes at a wall: that wall owns nothing), and
mid-gap in pure Couette flow. y = distance to the owning wall.
cap per region:  'W'  -> integral(|tau|) / |tau_wall|                         (D7, R87)
                 'ls' -> integral(|tau| s) / integral(s^2), s = |d tau/ds| = |G| (D12): integral(|tau|)/(|G| H)
                 'none' -> no cap.
                 'region' -> one length for both regions, L_o^2 = 1/2 sum_i T_i^2 over the layers of one-signed stress
                             (Result 92, D20; see region_length). The split s_sp and y are unchanged.
eps_cap: None (default) -> L_eps = 2 L (D7).  A number c (D23/Result 93: c = 1) -> L_eps = D [(2 x 1.43 y)^-n + (c cap)^-n]^(-1/n),
         the same region cap, damping and exponent as L; no cap -> L_eps = 2 L.
Modes: 'G'    given G (vector) and wall velocities; T1 from U(2) = U2.
       'bulk' given bulk velocity (vector) and wall velocities; T1 and G from U(2) = U2 and the bulk.
       'tau'  given T1 and G; U(2) free (wall-unit solves: T1 = 1, nu = 1/Re_tau).
With one component, fixed walls and mode 'G' (G = 1, nu = 1/Re_tau) this is klwidth.solve('channel', form='d7').
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import solve_banded

from turbmom import klwidth as _KW
from turbmom import numerics as _num
from turbmom.klwidth import C, CD, A, CK7, LW7, blend, grid, _cum


def _split(t1, t2):
    a, b = np.linalg.norm(t1), np.linalg.norm(t2)
    return 2.0 * a / (a + b) if a + b > 0 else 1.0


def _absint(T1, G, a, b, m=4001):
    if b <= a:
        return 0.0
    x = np.linspace(a, b, m)
    t = np.linalg.norm(T1[:, None] - G[:, None] * x[None, :], axis=0)
    return float(np.trapezoid(t, x))


def region_length(T1, G, rtol=1e-9):
    """Result 92 (D20): one outer length for the gap, L_o^2 = 1/2 sum_i T_i^2 over the layers of one-signed stress.
    Layers are separated by zeros of the stress vector tau(s) = T1 - G s strictly inside (0, 2) (min |tau| <= rtol x
    max |tau|); T_i = int |tau| ds / max |tau| over layer i. No interior zero (one-signed stress, pure Couette,
    non-collinear skewed stress, zero exactly at a wall): one layer, L_o = T/sqrt(2). Returns (L_o, (T_i, ...))."""
    T1 = np.atleast_1d(np.asarray(T1, float)); G = np.atleast_1d(np.asarray(G, float))
    nrm = lambda x: float(np.linalg.norm(T1 - G * x))
    tmax = max(nrm(0.0), nrm(2.0))
    if tmax <= 0:
        return np.inf, ()
    gg = float(G @ G)
    bounds = [0.0, 2.0]
    if gg > 0:
        s0 = float(T1 @ G) / gg
        if 0.0 < s0 < 2.0 and nrm(s0) <= rtol * tmax:
            bounds = [0.0, s0, 2.0]
    Ts = []
    for a, b in zip(bounds[:-1], bounds[1:]):
        Ts.append(_absint(T1, G, a, b) / max(nrm(a), nrm(b)))     # |tau| is convex in s: max at an end of the layer
    return float(np.sqrt(0.5 * np.sum(np.square(Ts)))), tuple(Ts)


def caps(T1, G, cap):
    """split point and cap of each wall's region for the linear stress tau(s) = T1 - G s."""
    T1 = np.atleast_1d(np.asarray(T1, float)); G = np.atleast_1d(np.asarray(G, float))
    t1, t2 = T1, T1 - 2 * G
    ssp = _split(t1, t2)
    if cap == "region":
        Lo = region_length(T1, G)[0]
        return ssp, Lo, Lo
    out = []
    for (a, b, tw) in ((0.0, ssp, np.linalg.norm(t1)), (ssp, 2.0, np.linalg.norm(t2))):
        H = b - a
        if cap == "none" or H <= 0:
            out.append(np.inf); continue
        I = _absint(T1, G, a, b)
        if cap == "W":
            out.append(I / tw if tw > 0 else np.inf)
        elif cap == "ls":
            g = np.linalg.norm(G)
            out.append(I / (g * H) if g > 0 else np.inf)
        else:
            raise ValueError(cap)
    return ssp, out[0], out[1]


def solve(Re, mode="G", U0=0.0, U2=1.0, G=None, Ub=None, T1=None, cap="W", nexp=2.0, n=800, ret=None,
          yp1=0.3, tol=1e-10, maxit=6000, relax=0.4, freeze=300, eps_cap=None, const=None, wfac=1.0,
          oracle=None, nut_scale=None, init=None):
    """Re: 1/nu (half gap 1). Vectors may be scalars (one component). ret: friction Reynolds number used only to
    size the first cell (yp1 wall units); default 0.1 Re.
    const: None (default) -> klwidth's constants. A dict (Result 96, candidate K1) with any of C, CD, kappa, A: those
    constants, with k+ = sqrt(2/(C C_D)) and the log-layer length kappa/(C sqrt(k+)) recomputed (klwidth form d7).
    wfac: multiplier on every finite region cap (Result 96: lambda = 1/sqrt 2 reading); 1.0 leaves the path unchanged.
    oracle: None (default) -> the D7 length above. A callable (Result 98, diagnostic) Lam_u(y) -> undamped
    dissipation length in half-gap units at distance y from the owning wall; it replaces the whole length expression,
    outer cap included: Lam = D(y*) Lam_u(y), transport length L = Lam/2, dissipation length Lam (D7 split).
    cap, wfac and nexp then do not act on the length (cap still sets the region split); eps_cap must be None.
    nut_scale: None (default) -> unchanged. A callable (Result 99, diagnostic, reading A) s(y) -> multiplier on nu_t at
    distance y from the owning wall: s nu_t replaces nu_t wherever nu_t appears (momentum mu = nu + s nu_t, S, the
    production nu_t S^2 and the k diffusion). The sink C_D k^1.5/L_eps is unchanged (a nu_t multiplier, not an energy
    change). The returned nut is the scaled one."""
    C, CD, A, CK7, LW7 = _KW.C, _KW.CD, _KW.A, _KW.CK7, _KW.LW7
    if oracle is not None and eps_cap is not None:
        raise ValueError("oracle replaces the whole dissipation length; eps_cap must be None")
    if const is not None:
        C, CD = const.get("C", C), const.get("CD", CD)
        A = const.get("A", A)
        CK7 = np.sqrt(2.0 / (C * CD)); LW7 = const.get("kappa", _KW.KAP) / (C * np.sqrt(CK7))
    U0 = np.atleast_1d(np.asarray(U0, float)); U2 = np.atleast_1d(np.asarray(U2, float))
    nc = max(len(U0), len(U2), len(np.atleast_1d(G if G is not None else 0)), len(np.atleast_1d(Ub if Ub is not None else 0)),
             len(np.atleast_1d(T1 if T1 is not None else 0)))
    vec = lambda v: np.broadcast_to(np.atleast_1d(np.asarray(v, float)), (nc,)).copy()
    U0, U2 = vec(U0), vec(U2)
    Gv = vec(G) if G is not None else None; Ubv = vec(Ub) if Ub is not None else None
    T1v = vec(T1) if T1 is not None else None
    ret = 0.1 * Re if ret is None else ret
    s = grid("channel", n, None, yp1 / ret)
    nu = 1.0 / Re

    def momentum(nut):
        mu = nu + nut
        Ps = _cum(1.0 / mu, s); Ph = _cum(s / mu, s)
        if mode == "G":
            Gm = Gv; T = (U2 - U0 + Gm * Ph[-1]) / Ps[-1]
        elif mode == "tau":
            Gm, T = Gv, T1v
        else:
            M = np.array([[Ps[-1], -Ph[-1]], [np.trapezoid(Ps, s) / 2.0, -np.trapezoid(Ph, s) / 2.0]])
            sol = np.array([np.linalg.solve(M, [U2[j] - U0[j], Ubv[j] - U0[j]]) for j in range(nc)])
            T, Gm = sol[:, 0], sol[:, 1]
        U = U0[None, :] + np.outer(Ps, T) - np.outer(Ph, Gm)
        tau = T[None, :] - np.outer(s, Gm)
        return U, tau, T, Gm

    mask = [None]

    def geometry(T, Gm):
        ssp, c1, c2 = caps(T, Gm, cap)
        if wfac != 1.0:
            c1, c2 = wfac * c1, wfac * c2
        own1 = s <= ssp if mask[0] is None else mask[0]
        y = np.where(own1, s, 2.0 - s)
        return y, np.where(own1, c1, c2), ssp, (c1, c2)

    def length(y, cp, ta):
        yp = y * np.sqrt(ta) / nu
        D = 1 - np.exp(-yp / A)
        if oracle is not None:
            return 0.5 * D * np.asarray(oracle(y), float)
        return D * np.where(np.isfinite(cp), blend(LW7 * y, np.where(np.isfinite(cp), cp, 1.0), nexp), LW7 * y)

    def scaled(nut, y):
        if nut_scale is None:
            return nut
        return nut * np.asarray(nut_scale(y), float)

    def elength2(y, cp, ta, L):
        """the dissipation length L_eps (D7: 2 L)."""
        if eps_cap is None:
            return 2.0 * L
        yp = y * np.sqrt(ta) / nu
        D = 1 - np.exp(-yp / A)
        fin = np.isfinite(cp)
        return D * np.where(fin, blend(2.0 * LW7 * y, eps_cap * np.where(fin, cp, 1.0), nexp), 2.0 * LW7 * y)

    nut0 = nu * 50 * np.sin(np.pi * s / 2.0) ** 2
    # R106 options (defaults unchanged): warm start init = dict(s, nut, k) interpolated in s, cap multiplier, the
    # ownership-freeze iteration (R5: 3000), loop record
    init = _num.take_init("cpflow.solve") if init is None else init
    if init is not None:
        nut0 = _num.interp(s, init["s"], init["nut"])
    U, tau, T, Gm = momentum(nut0)
    y, cp, ssp, cc = geometry(T, Gm)
    ta = np.linalg.norm(tau, axis=1); tw = max(np.linalg.norm(tau[0]), np.linalg.norm(tau[-1]))
    k = CK7 * np.maximum(ta, 0.05 * tw)
    if init is not None:
        k = _num.interp(s, init["s"], init["k"])
    maxit = _num.cap("cpflow.solve", maxit)
    freeze = _num.param("cpflow.freeze", freeze)
    lr = _num.loop("cpflow.solve", maxit, tol, n_y=len(s), y1=float(s[1] - s[0]), freeze=freeze, warm=init is not None)
    hit = True
    hist = []; th = []
    walls = (0, len(s) - 1)
    for it in range(maxit):
        if it == freeze:                       # stop the node at the split flipping owner (limit cycle)
            mask[0] = s <= ssp
        nut = scaled(C * np.sqrt(k) * length(y, cp, ta), y)
        U, tau, T, Gm = momentum(nut)
        y, cp, ssp, cc = geometry(T, Gm)
        ta = np.linalg.norm(tau, axis=1)
        L = length(y, cp, ta)
        nut = scaled(C * np.sqrt(k) * L, y)
        S = ta / (nu + nut)
        df = 0.5 * (nut[1:] + nut[:-1]) + nu
        g = df / np.diff(s)
        vol = np.zeros_like(s); vol[1:-1] = 0.5 * (s[2:] - s[:-2])
        vol[0] = 0.5 * (s[1] - s[0]); vol[-1] = 0.5 * (s[-1] - s[-2])
        a = np.zeros_like(s); c = np.zeros_like(s); a[1:] = -g; c[:-1] = -g
        sink = CD * np.sqrt(k) / np.maximum(elength2(y, cp, ta, L), 1e-300)
        b = -(a + c) + vol * sink * 1.5
        d = vol * (nut * S**2 + 0.5 * sink * k)
        for w in walls:
            a[w] = c[w] = 0.0; b[w] = 1.0; d[w] = 0.0
        ab = np.zeros((3, len(s))); ab[0, 1:] = c[:-1]; ab[1] = b; ab[2, :-1] = a[1:]
        kn = np.maximum(solve_banded((1, 1), ab, d), 0.0)
        err = np.max(np.abs(kn - k)) / np.max(kn)
        k = (1 - relax) * k + relax * kn
        hist.append(err); th.append((np.linalg.norm(T), np.linalg.norm(T - 2 * Gm)))
        if lr is not None:
            lr.value(np.linalg.norm(T))
        if err < tol:
            hit = False
            break
    if lr is not None:
        lr.end(it + 1, hit)
    nut = scaled(C * np.sqrt(k) * length(y, cp, ta), y)
    U, tau, T, Gm = momentum(nut)
    y, cp, ssp, cc = geometry(T, Gm)
    ta = np.linalg.norm(tau, axis=1)
    # a node next to the region split can flip owner every iteration (y jumps there): after `freeze` iterations the
    # ownership mask is frozen; mask_off = number of nodes whose frozen owner disagrees with the final split (<= 2 accepted
    # in R89: on a 1600 grid the one case with 2 moved Re_tau by 0.2% against the unfrozen limit cycle).
    tl = np.array(th[-50:]); spread = float(np.max((tl.max(0) - tl.min(0)) / np.maximum(tl.max(0), 1e-300)))
    out = dict(s=s, U=U, k=k, nut=nut, tau=tau, T1=T, G=Gm, T2=T - 2 * Gm, ssp=ssp, caps=cc, it=it,
               err=hist[-1], last=(min(hist[-20:]), max(hist[-20:])), spread=spread,
               mask_off=int(np.sum((s <= ssp) != (s <= ssp if mask[0] is None else mask[0]))),
               converged=hist[-1] < tol,
               Ub=np.trapezoid(U, s, axis=0) / 2.0, tw1=float(np.linalg.norm(T)), tw2=float(np.linalg.norm(T - 2 * Gm)))
    if lr is not None:
        lr.done(mask_off=out["mask_off"])
    _num.save("cpflow.solve", s=s, nut=nut, k=k)
    return out
