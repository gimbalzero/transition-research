"""Self-similar free shear flows (high Reynolds number, thin-layer equations) closed with
the principle's mixing length, to test it where there is no wall.

The principle's outer limit in the boundary layer,  l = kappa y (1 - y/(c delta99)),  is
exactly  l = kappa d1 d2 / (d1 + d2)  with d1 = distance to the wall and d2 = distance to the
turbulent/non-turbulent edge at c*delta99.  Its wall-free reading, fixed before any free
shear flow was solved: the two bounding surfaces are the two turbulent edges, each placed
at c times the distance (from the flow's centre) of the point where the velocity difference
has fallen to 1% (the delta99 analogue).  No near-wall damping and no stress factor (both
are properties of wall-attached eddies).  Constants frozen: kappa = 0.401, c = 1.118.

    nu_t = l^2 |dU/dy|

Similarity forms (y_1/2 = half-width where the velocity difference is half its maximum,
xi = y / y_1/2, f = velocity difference / centreline difference, lambda = l / y_1/2):
  plane jet       lambda^2 |f'| f' = -(S/2) F f,      F = int_0^xi f,      S = d y_1/2 / dx
  round jet       lambda^2 |f'| f' = -S G f / xi,     G = int_0^xi f xi
  plane wake      lambda^2 |f'| f' = -S xi f          S = (U_inf/U_s) d y_1/2 / dx (small deficit)
  mixing layer    -F F'' = (lambda^2 |F''| F'')',   U = F'(eta), eta = y/x   (solved separately)
"""
from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

KAPPA, C_EDGE = 0.401, 1.118


def lam_edges(xi, xe, kappa=KAPPA, mode="edges", q=0.0):
    """Length / y_1/2 for a symmetric layer with edges at +-xe.
    mode 'edges': bounded by the two edges (eddies cross the centre plane);
    mode 'half':  bounded by the centre plane and one edge (a symmetry plane acting as a wall)."""
    a = np.abs(xi)
    if mode == "edges":
        d1, d2 = xe - a, xe + a
    else:
        d1, d2 = a, xe - a
    # q: the principle's transverse-curvature factor (r/R)^q from the pipe, with the round
    # jet's edge as the bounding radius R (axisymmetric flows only)
    return kappa * np.maximum(d1, 0) * np.maximum(d2, 0) / np.maximum(d1 + d2, 1e-12) * (np.minimum(a / xe, 1.0)) ** q


def _shoot(kind, S, xe, kappa, mode, xi_max, q=0.0):
    def rhs(x, z):
        f, I = z
        f = max(f, 0.0)
        lam = max(float(lam_edges(x, xe, kappa, mode, q)), 1e-9)
        if kind == "plane_jet":
            w = 0.5 * S * I * f
            dI = f
        elif kind == "round_jet":
            w = S * I * f / max(x, 1e-12)
            dI = f * x
        else:                                   # plane wake
            w = S * x * f
            dI = 0.0
        return [-np.sqrt(max(w, 0.0)) / lam, dI]
    ev = lambda x, z: z[0] - 1e-6
    ev.terminal = True
    x0 = 1e-6
    sol = solve_ivp(rhs, (x0, xi_max), [1.0, x0 if kind == "plane_jet" else 0.5 * x0**2],
                    events=ev, max_step=2e-3, rtol=1e-9, atol=1e-12, dense_output=True)
    return sol


def symmetric(kind, kappa=KAPPA, c=C_EDGE, mode="edges", iters=40, q=0.0):
    """Spreading rate S and profile for plane_jet, round_jet, plane_wake."""
    xe = 2.5
    for _ in range(iters):
        def miss(S):
            sol = _shoot(kind, S, xe, kappa, mode, 1.0, q)
            return (sol.sol(1.0)[0] if sol.t[-1] >= 1.0 - 1e-9 else 0.0) - 0.5
        S = brentq(miss, 1e-5, 5.0, xtol=1e-10)
        sol = _shoot(kind, S, xe, kappa, mode, 10.0, q)
        xi = np.linspace(1e-6, sol.t[-1], 4000); f = sol.sol(xi)[0]
        x01 = xi[np.argmax(f < 0.01)] if np.any(f < 0.01) else xi[-1]
        xe_new = c * x01
        if abs(xe_new - xe) < 1e-7:
            break
        xe = 0.5 * xe + 0.5 * xe_new
    return dict(S=S, xi=xi, f=f, xe=xe, x01=x01)


def mixing_layer(r=0.6, kappa=KAPPA, c=C_EDGE, n=1201, L=None, iters=200000, tol=1e-9):
    """Spatial plane mixing layer, U1 = 1 (high), U2 = r. Pseudo-time solution of
    -F F'' = (lambda^2 |F''| F'')' on eta = y/x in [-L, L], F(0) = 0.
    Returns Pope's S = (U_c/U_s) d(y_0.9 - y_0.1)/dx and the vorticity-thickness rate."""
    L = 1.5 * (1 - r) / (1 + r) if L is None else L        # ~ 20 layer widths
    eta = np.linspace(-L, L, n); h = eta[1] - eta[0]
    u = r + (1 - r) * 0.5 * (1 + np.tanh(eta / (0.08 * L)))
    i0 = n // 2
    for it in range(iters):
        F = np.concatenate([[0], np.cumsum(0.5 * (u[1:] + u[:-1]) * h)]); F -= F[i0]
        du = np.gradient(u, h)
        g = (u - r) / (1 - r)
        mid = np.interp(0.5, g, eta)
        lo1 = np.interp(0.01, g, eta); hi1 = np.interp(0.99, g, eta)
        e_lo, e_hi = mid + c * (lo1 - mid), mid + c * (hi1 - mid)
        d1, d2 = np.maximum(eta - e_lo, 0), np.maximum(e_hi - eta, 0)
        lam = kappa * d1 * d2 / np.maximum(d1 + d2, 1e-12)
        nut = lam**2 * np.abs(du) + 1e-6 * (1 - r) * L      # tiny floor, scaled with the layer
        kf = 0.5 * (nut[1:] + nut[:-1]) / h**2
        # explicit-in-coefficients implicit step: du/dt = (nut u')' + F u'
        dt = 0.4 * h**2 / nut.max() * 50
        aw = np.zeros(n); ae = np.zeros(n)
        aw[1:-1] = kf[:-1]; ae[1:-1] = kf[1:]
        cw = np.where(F < 0, -F / h, 0.0); ce = np.where(F > 0, F / h, 0.0)   # upwind for +F u'
        di = 1 / dt + aw + ae + cw + ce
        A = np.zeros((3, n)); A[1] = di; A[0, 1:] = -(ae + ce)[:-1]; A[2, :-1] = -(aw + cw)[1:]
        rhs = u / dt
        A[1, 0] = 1; A[0, 1] = 0; rhs[0] = r
        A[1, -1] = 1; A[2, -2] = 0; rhs[-1] = 1.0
        from scipy.linalg import solve_banded
        un = solve_banded((1, 1), A, rhs)
        ch = np.max(np.abs(un - u)) / ((1 - r) * dt); u = un
        if ch < tol:
            break
    g = (u - r) / (1 - r)
    y01, y09 = np.interp(0.1, g, eta), np.interp(0.9, g, eta)
    Us, Uc = 1 - r, 0.5 * (1 + r)
    dw = Us / np.max(np.gradient(u, h))
    return dict(S=(Uc / Us) * (y09 - y01), Sw=(Uc / Us) * dw, eta=eta, u=u, iters=it + 1)


# ---------------------------------------------------------------------------------------------
# Result 36: eddy-length rules stated on the stress region (one sign of stress), not edge to edge.
# New functions only; symmetric(), lam_edges() and mixing_layer() above are unchanged.
#
# A free stress region is a region of one sign of shear stress that touches no wall: in a jet or
# wake each half (centre plane / axis, a zero-stress surface, to the turbulent edge); in a mixing
# layer the whole layer (edge to edge); in a wall jet the outer layer (zero-stress height y0 to
# the edge).  W = its width.  Rules (lam = l / y_1/2):
#   'edges'    kappa * H(edges)                              (Result 18)
#   'region'   kappa_f * H(region boundaries)                (centre and edge for jets/wakes)
#   'cap'      kappa * min(H(edges), W/4)                    (no eddy larger than the largest
#                                                             harmonic eddy its region can hold)
#   'uniform'  alpha * W                                     (Prandtl's uniform length per region)
#   'stress'   kappa * H(edges) * (tau / tau_max,region)^p   (the wall flows' stress factor,
#                                                             normalised by the region's own peak)
# H(a, b) = d_a d_b / (d_a + d_b).  The round jet keeps the pipe's axis factor (r/R_edge)^q.
# ---------------------------------------------------------------------------------------------
P_STRESS = 0.639


def lam_rule(xi, xe, rule, kappa=KAPPA, alpha=None, q=0.0, tau_hat=None, p=P_STRESS):
    a = np.abs(xi)
    inside = a < xe
    if rule == "edges":
        lam = lam_edges(a, xe, kappa, "edges")
    elif rule == "region":
        lam = lam_edges(a, xe, kappa, "half")
    elif rule == "cap":
        lam = np.minimum(lam_edges(a, xe, kappa, "edges"), kappa * xe / 4)
    elif rule == "uniform":
        lam = np.where(inside, (kappa / 4 if alpha is None else alpha) * xe, 0.0)
    elif rule == "stress":
        lam = lam_edges(a, xe, kappa, "edges") * np.clip(tau_hat, 0.0, 1.0) ** p
    else:
        raise ValueError(rule)
    return lam * np.minimum(a / xe, 1.0) ** q


def _shoot_rule(kind, S, xe, rule, kappa, alpha, q, wmax, xi_max):
    """wmax: peak of the stress shape w/S from the previous iterate (for rule 'stress')."""
    def rhs(x, z):
        f, I = z
        f = max(f, 0.0)
        if kind == "plane_jet":
            ws, dI = 0.5 * I * f, f
        elif kind == "round_jet":
            ws, dI = I * f / max(x, 1e-12), f * x
        else:
            ws, dI = x * f, 0.0
        th = ws / wmax if wmax else 1.0
        lam = max(float(lam_rule(x, xe, rule, kappa, alpha, q, th)), 1e-9)
        return [-np.sqrt(max(S * ws, 0.0)) / lam, dI]
    ev = lambda x, z: z[0] - 1e-6
    ev.terminal = True
    x0 = 1e-6
    return solve_ivp(rhs, (x0, xi_max), [1.0, x0 if kind == "plane_jet" else 0.5 * x0**2],
                     events=ev, max_step=2e-3, rtol=1e-9, atol=1e-12, dense_output=True)


def _stress_shape(kind, xi, f):
    if kind == "plane_jet":
        F = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(xi))]); return 0.5 * F * f
    if kind == "round_jet":
        G = np.concatenate([[0], np.cumsum(0.5 * (f[1:] * xi[1:] + f[:-1] * xi[:-1]) * np.diff(xi))])
        return G * f / np.maximum(xi, 1e-9)
    return xi * f


def symmetric_rule(kind, rule, kappa=KAPPA, alpha=None, c=C_EDGE, q=0.0, iters=60):
    """Spreading rate for plane_jet / round_jet / plane_wake under a region rule; the edge is
    placed self-consistently at c times the solution's own 1% point (as in symmetric())."""
    xe, wmax = 2.5, None
    for _ in range(iters):
        def miss(S):
            sol = _shoot_rule(kind, S, xe, rule, kappa, alpha, q, wmax, 1.0)
            return (sol.sol(1.0)[0] if sol.t[-1] >= 1.0 - 1e-9 else 0.0) - 0.5
        S = brentq(miss, 1e-6, 5.0, xtol=1e-11)
        sol = _shoot_rule(kind, S, xe, rule, kappa, alpha, q, wmax, 10.0)
        xi = np.linspace(1e-6, sol.t[-1], 4000); f = np.maximum(sol.sol(xi)[0], 0.0)
        x01 = xi[np.argmax(f < 0.01)] if np.any(f < 0.01) else xi[-1]
        wm_new = float(_stress_shape(kind, xi, f).max())
        xe_new = c * x01
        done = abs(xe_new - xe) < 1e-7 and (wmax is None or rule != "stress" or abs(wm_new / wmax - 1) < 1e-7)
        if rule == "stress":
            wmax = wm_new if wmax is None else 0.5 * wmax + 0.5 * wm_new
        if done and (rule != "stress" or _ > 1):
            break
        xe = 0.5 * xe + 0.5 * xe_new
    return dict(S=S, xi=xi, f=f, xe=xe, x01=x01, lam=lam_rule(xi, xe, rule, kappa, alpha, q,
                np.clip(_stress_shape(kind, xi, f) / (wmax or 1.0), 0, 1)))


def mixing_layer_rule(rule, r=0.6, kappa=KAPPA, alpha=None, c=C_EDGE, n=1201, L=None,
                      iters=200000, tol=1e-9, p=P_STRESS):
    """mixing_layer() with the length taken from lam_rule's definitions; the whole layer is one
    stress region, so 'region' and 'cap' coincide with 'edges'."""
    from scipy.linalg import solve_banded
    L = 1.5 * (1 - r) / (1 + r) if L is None else L
    eta = np.linspace(-L, L, n); h = eta[1] - eta[0]
    u = r + (1 - r) * 0.5 * (1 + np.tanh(eta / (0.08 * L)))
    i0 = n // 2
    for it in range(iters):
        F = np.concatenate([[0], np.cumsum(0.5 * (u[1:] + u[:-1]) * h)]); F -= F[i0]
        du = np.gradient(u, h)
        g = (u - r) / (1 - r)
        mid = np.interp(0.5, g, eta)
        lo1 = np.interp(0.01, g, eta); hi1 = np.interp(0.99, g, eta)
        e_lo, e_hi = mid + c * (lo1 - mid), mid + c * (hi1 - mid)
        d1, d2 = np.maximum(eta - e_lo, 0), np.maximum(e_hi - eta, 0)
        H = d1 * d2 / np.maximum(d1 + d2, 1e-12)
        W = e_hi - e_lo
        if rule in ("edges", "region", "cap"):
            lam = kappa * H
        elif rule == "uniform":
            lam = np.where((d1 > 0) & (d2 > 0), (kappa / 4 if alpha is None else alpha) * W, 0.0)
        elif rule == "stress":
            # stress from the momentum balance, tau = -int_{-L}^{eta} F u' (exact for the solution)
            tb = -np.concatenate([[0], np.cumsum(0.5 * (F[1:] * du[1:] + F[:-1] * du[:-1]) * h)])
            lam = kappa * H * np.clip(np.abs(tb) / max(np.abs(tb).max(), 1e-30), 0, 1) ** p
        else:
            raise ValueError(rule)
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
        if ch < tol:
            break
    g = (u - r) / (1 - r)
    y01, y09 = np.interp(0.1, g, eta), np.interp(0.9, g, eta)
    Us, Uc = 1 - r, 0.5 * (1 + r)
    return dict(S=(Uc / Us) * (y09 - y01), eta=eta, u=u, lam=lam, W=W, iters=it + 1)
