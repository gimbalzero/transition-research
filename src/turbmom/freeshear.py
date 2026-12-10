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
        elif rule == "maxstress":
            # Result 47 B2: nu_t = kappa H(edges) sqrt(tau_max of the region) (one region here)
            tb = -np.concatenate([[0], np.cumsum(0.5 * (F[1:] * du[1:] + F[:-1] * du[:-1]) * h)])
            lam = kappa * H
        else:
            raise ValueError(rule)
        if rule == "maxstress":
            nut = lam * np.sqrt(max(np.abs(tb).max(), 1e-30)) + 1e-6 * (1 - r) * L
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
        if ch < tol:
            break
    g = (u - r) / (1 - r)
    y01, y09 = np.interp(0.1, g, eta), np.interp(0.9, g, eta)
    Us, Uc = 1 - r, 0.5 * (1 + r)
    return dict(S=(Uc / Us) * (y09 - y01), eta=eta, u=u, lam=lam, W=W, iters=it + 1)


# ---------------------------------------------------------------------------------------------
# Result 41: turbulence history (advection-only memory) on top of the Result 18 edge length.
# New functions only; everything above is unchanged.
#
# The equilibrium is the principle's free-shear reading (Result 18): l = kappa H(edges),
# nu_eq = l^2 |dU/dy|.  A carried quantity q relaxes toward its equilibrium along the mean flow,
#
#     U dq/dx + V dq/dy = (q_eq - q) / T,      T = lam * l / u_T,
#
# with no transverse diffusion, so every parallel flow (dq/dx = 0, V = 0) is the local principle
# exactly.  Two readings of what is carried (hist):
#   'nu'     q = nu_t, u_T = sqrt(nu_t |dU/dy|)      Result 14's lag; lam = 9.61 from one
#                                                     boundary-layer station
#   'sigma'  q = sigma, a stress-like intensity:     D sigma/Dt = nu_t S^2 - sigma^(3/2)/(lam l),
#            nu_t = l sqrt(sigma), u_T = sqrt(sigma)  i.e. production from the principle's own
#                                                     nu_t S^2 and a dissipation fixed so that the
#                                                     equilibrium is the principle; lam = 1 is the
#                                                     energy-equation value (no new constant)
# In similarity variables (q = Q0(x) Q(xi), Q0 ~ x^n) the advection becomes  g (a Q - b Q'),
# b > 0 an inward velocity in xi:
#   plane jet  (xi = y/y_1/2, U = U_c f, F = int f):   S lam Lam (n f Q - F/2 Q')      nu: n = 1/2, sigma: n = -1
#   round jet  (G = int f xi):                        S lam Lam (n f Q - G/xi Q')     nu: n = 0,   sigma: n = -2
#   plane wake (small deficit, S = (U_inf/U_s) dy_1/2/dx):  S lam Lam (2n Q - xi Q')   nu: n = 0,   sigma: n = -1
#   mixing layer (eta = y/x, U = F'):                    lam Lam (n F' Q - F Q')        nu: n = 1,   sigma: n = 0
# equal to  u_T-hat (Q_eq - Q), u_T-hat = sqrt(N |f'|) ('nu') or sqrt(Sigma) ('sigma').
# ---------------------------------------------------------------------------------------------
LAM_LAG_BL = 9.61          # Result 14 (validation/turbmom_bl_lag.log), eddy turnovers


def _hist_n(kind, hist):
    return {("plane_jet", "nu"): 0.5, ("plane_jet", "sigma"): -1.0,
            ("round_jet", "nu"): 0.0, ("round_jet", "sigma"): -2.0,
            ("plane_wake", "nu"): 0.0, ("plane_wake", "sigma"): -1.0,
            ("mixing", "nu"): 1.0, ("mixing", "sigma"): 0.0,
            # Result 62: small-deficit axisymmetric wake, nu_t ~ u0 r_1/2 ~ x^(-1/3), sigma ~ u0^2 ~ x^(-4/3)
            ("round_wake", "nu"): -1.0 / 3.0, ("round_wake", "sigma"): -4.0 / 3.0}[(kind, hist)]


def _sweep_inward(a, b, g, eps, fp, qeq, hist, h):
    """Upwind march from the outer edge inward of  g (a Q - b Q') = u_T (Q_eq - Q), Q(end) = 0,
    u_T = sqrt((Q + eps)|f'|) ('nu') or sqrt(Q + eps |f'|) ('sigma'); eps = 1/Re is the molecular
    seed of Result 14's tau = (nu + nu_t)|dU/dy| (without it Q = 0 is an absorbing state at the
    turbulent front). Each node is solved exactly (scalar root, unique positive root)."""
    n = len(a); Q = np.zeros(n); afp = np.abs(fp)
    for i in range(n - 2, -1, -1):
        be = g[i] * (a[i] + b[i] / h); de = g[i] * b[i] / h * Q[i + 1]
        if hist == "nu":
            uT = lambda x: np.sqrt((x + eps) * afp[i])
        else:
            uT = lambda x: np.sqrt(x + eps * afp[i])
        res = lambda x: be * x - de - uT(x) * (qeq[i] - x)
        lo = 0.0
        if res(lo) >= 0:
            Q[i] = 0.0; continue
        hi = max(qeq[i], de / be if be > 0 else 0.0, 1e-30) * 2 + 1e-30
        while res(hi) < 0:
            hi *= 4
        Q[i] = brentq(res, lo, hi, xtol=1e-14 * hi + 1e-300, rtol=1e-12)
    return Q


def _rk4_shoot(kind, S, xi, lam_e, lam_h):
    """Fixed-step RK4 for f' = -sqrt(S w)/lam_e, I' = (f | f xi), for an ARRAY of S at once.
    lam_e at the nodes xi, lam_h at the midpoints. f is clamped at 0 (the front)."""
    S = np.atleast_1d(np.asarray(S, float)); h = xi[1] - xi[0]; m = len(xi)
    f = np.ones_like(S); I = np.zeros_like(S)
    F = np.empty((m, len(S))); G = np.empty((m, len(S))); F[0] = f; G[0] = I

    def rhs(x, f, I, le):
        f = np.maximum(f, 0.0)
        if kind == "plane_jet":
            ws, dI = 0.5 * I * f, f
        elif kind == "round_jet":
            ws, dI = I * f / max(x, 1e-12), f * x
        else:
            ws, dI = x * f, 0.0 * f
        return -np.sqrt(np.maximum(S * ws, 0.0)) / le, dI
    for k in range(m - 1):
        x = xi[k]
        k1 = rhs(x, f, I, lam_e[k])
        k2 = rhs(x + h / 2, f + h / 2 * k1[0], I + h / 2 * k1[1], lam_h[k])
        k3 = rhs(x + h / 2, f + h / 2 * k2[0], I + h / 2 * k2[1], lam_h[k])
        k4 = rhs(x + h, f + h * k3[0], I + h * k3[1], lam_e[k + 1])
        f = np.maximum(f + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), 0.0)
        I = I + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        F[k + 1] = f; G[k + 1] = I
    return F, G


def symmetric_history(kind, hist="nu", lam=LAM_LAG_BL, q=0.0, c=C_EDGE, kappa=KAPPA, Re=1e4,
                      h=1e-3, iters=400, tol=1e-4, relax=0.3, verbose=False, stress_factor=None):
    """Self-similar plane_jet / round_jet / plane_wake with the history ingredient above.
    The momentum equation keeps the form of symmetric(): lam_eff^2 |f'| f' = -S w(xi), with
    lam_eff = sqrt(R) Lam, R = nu_t / nu_eq from the carried quantity (fixed-point iteration).
    Edges at c x the solution's own 1% point (Result 18).  lam = 0 reproduces symmetric().
    Re = U_s y_1/2 / nu sets the molecular seed of u_T (see _sweep_inward).
    stress_factor (Result 47 rule B3; None = unchanged): exponent p of a factor (Q/Q_max)^p on the
    length, evaluated with the carried intensity Q from the previous iterate ('sigma' only)."""
    xe = 2.5; R = None; S_old = None; conv = False; Shist = []
    Fsf = None
    xmax = 6.0
    xi = np.arange(0.0, xmax + h / 2, h); xm = xi[:-1] + h / 2
    i1 = int(round(1.0 / h))
    for it in range(iters):
        Rn_ = np.ones_like(xi) if R is None else R
        Rm = np.ones_like(xm) if R is None else 0.5 * (R[1:] + R[:-1])
        Fn = np.ones_like(xi) if Fsf is None else Fsf
        Fm = 0.5 * (Fn[1:] + Fn[:-1])
        le = np.maximum(lam_edges(xi, xe, kappa, "edges", q) * Fn * np.sqrt(Rn_), 1e-9)
        lh = np.maximum(lam_edges(xm, xe, kappa, "edges", q) * Fm * np.sqrt(Rm), 1e-9)
        # bracket and refine S with f(1) = 1/2 (f(1) decreases with S)
        lo, hi = 1e-5, 5.0
        for rnd in range(4):
            Ss = np.geomspace(lo, hi, 40)
            F1, _ = _rk4_shoot(kind, Ss, xi[: i1 + 1], le[: i1 + 1], lh[:i1])
            v = F1[-1] - 0.5
            j = int(np.argmax(v < 0))
            lo, hi = Ss[max(j - 1, 0)], Ss[j]
        S = float(lo + (hi - lo) * v[max(j - 1, 0)] / (v[max(j - 1, 0)] - v[j])) if j > 0 else float(lo)
        Fs, Gs = _rk4_shoot(kind, [S], xi, le, lh)
        f = Fs[:, 0]; I = Gs[:, 0]
        inside = f > 0
        x_end = xi[inside][-1] if inside.any() else xi[-1]
        Lam = lam_edges(xi, xe, kappa, "edges", q) * Fn
        if kind == "plane_jet":
            ws = 0.5 * I * f
        elif kind == "round_jet":
            ws = I * f / np.maximum(xi, 1e-12)
        else:
            ws = xi * f
        fp = np.where(inside, -np.sqrt(np.maximum(S * ws, 0.0)) / le, 0.0)
        x01 = float(np.interp(0.01, f[::-1], xi[::-1])) if f.min() < 0.01 else xi[-1]
        if lam == 0:
            Rn = np.ones_like(xi)
        else:
            nn = _hist_n(kind, hist)
            if kind == "plane_jet":
                a, b = nn * f, 0.5 * I
            elif kind == "round_jet":
                a, b = nn * f, I / np.maximum(xi, 1e-12)
            else:                                   # wakes: a = 1/(growth exponent of y_1/2) x n
                a, b = np.full_like(xi, (3 if kind == "round_wake" else 2) * nn), xi.copy()
            qeq = Lam**2 * np.abs(fp) if hist == "nu" else Lam**2 * fp**2
            Q = _sweep_inward(a, b, S * lam * Lam, 1.0 / Re, fp, qeq, hist, h)
            ok = inside & (qeq > 1e-10 * qeq.max())
            ratio = np.full_like(xi, np.nan)
            ratio[ok] = Q[ok] / qeq[ok]
            if hist == "sigma":
                ratio = np.sqrt(ratio)
            idx = np.where(np.isfinite(ratio))[0]
            Rn = np.clip(np.interp(xi, xi[idx], ratio[idx]), 1e-3, 1e3)
            if stress_factor is not None:
                Fnew = np.clip(Q / max(Q[inside].max(), 1e-300), 1e-3, 1.0) ** stress_factor
                Fsf = Fnew if Fsf is None else np.exp((1 - relax) * np.log(Fsf) + relax * np.log(Fnew))
        if R is None:
            Rnew, dR = Rn, np.inf
        else:
            Rnew = np.exp((1 - relax) * np.log(R) + relax * np.log(Rn))
            core = f > 0.02
            dR = float(np.max(np.abs(np.log(Rn[core]) - np.log(R[core]))))
        xe_new = c * x01
        if verbose:
            print(it, round(S, 6), round(xe, 5), dR)
        conv = (S_old is not None and abs(S - S_old) < tol * S and abs(xe_new - xe) < 1e-4
                and (lam == 0 or dR < 1e-2))
        S_old = S; R = Rnew; Shist.append(S)
        if conv:
            break
        xe = 0.5 * xe + 0.5 * xe_new
    last = np.array(Shist[-30:])
    return dict(S=S, xi=xi, f=f, R=R, xe=xe, x01=x01, iters=it + 1, converged=bool(conv),
                S_spread=float((last.max() - last.min()) / S) if len(last) > 1 else 0.0,
                Q=(Q if lam != 0 else None), fp=fp, Lam=Lam)


def mixing_layer_history(hist="nu", lam=LAM_LAG_BL, r=0.6, kappa=KAPPA, c=C_EDGE, n=1201, L=None,
                         iters=400000, tol=1e-9, Re=1e4):
    """mixing_layer() with the history ingredient: each pseudo-time step solves
    lam Lam (n F' Q - F Q') = u_T (Q_eq - Q) by upwind differences (inward from both ends; the
    coefficient u_T taken from the previous step, so the converged state is the exact solution)."""
    from scipy.linalg import solve_banded
    L = 1.5 * (1 - r) / (1 + r) if L is None else L
    eta = np.linspace(-L, L, n); h = eta[1] - eta[0]
    u = r + (1 - r) * 0.5 * (1 + np.tanh(eta / (0.08 * L)))
    i0 = n // 2
    nn = _hist_n("mixing", hist)
    Q = None
    for it in range(iters):
        F = np.concatenate([[0], np.cumsum(0.5 * (u[1:] + u[:-1]) * h)]); F -= F[i0]
        du = np.gradient(u, h)
        g_ = (u - r) / (1 - r)
        mid = np.interp(0.5, g_, eta)
        lo1 = np.interp(0.01, g_, eta); hi1 = np.interp(0.99, g_, eta)
        e_lo, e_hi = mid + c * (lo1 - mid), mid + c * (hi1 - mid)
        d1, d2 = np.maximum(eta - e_lo, 0), np.maximum(e_hi - eta, 0)
        Lam = kappa * d1 * d2 / np.maximum(d1 + d2, 1e-12)
        qeq = Lam**2 * np.abs(du) if hist == "nu" else Lam**2 * du**2
        if Q is None or lam == 0:
            Q = qeq.copy()
        if lam > 0:
            eps = (1 - r) * 0.1 / Re                          # nu, with Re = U_s (layer width ~ 0.1 x) / nu
            uT = np.sqrt((Q + eps) * np.abs(du)) if hist == "nu" else np.sqrt(Q + eps * np.abs(du))
            g = lam * Lam
            cvel = -F                                        # velocity in eta of the operator -F Q'
            A = np.zeros((3, n)); rhs = uT * qeq
            di = g * nn * u + g * np.abs(cvel) / h + uT
            A[1] = di
            # c > 0 (eta < 0 side): Q' ~ (Q_i - Q_{i-1})/h -> sub-diagonal; c < 0: super-diagonal
            sub = np.where(cvel > 0, -g * cvel / h, 0.0)
            sup = np.where(cvel < 0, g * cvel / h, 0.0)
            A[0, 1:] = sup[:-1]; A[2, :-1] = sub[1:]
            empty = di <= 1e-300                             # outside the layer: no shear, no length
            A[1] = np.where(empty, 1.0, A[1]); rhs = np.where(empty, 0.0, rhs)
            A[0, 1:] = np.where(empty[:-1], 0.0, A[0, 1:]); A[2, :-1] = np.where(empty[1:], 0.0, A[2, :-1])
            A[1, 0] = 1; A[0, 1] = 0; rhs[0] = 0.0
            A[1, -1] = 1; A[2, -2] = 0; rhs[-1] = 0.0
            Q = np.maximum(solve_banded((1, 1), A, rhs), 0.0)
        nut = (Q if hist == "nu" else Lam * np.sqrt(Q)) + 1e-6 * (1 - r) * L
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
    g_ = (u - r) / (1 - r)
    y01, y09 = np.interp(0.1, g_, eta), np.interp(0.9, g_, eta)
    Us, Uc = 1 - r, 0.5 * (1 + r)
    du = np.gradient(u, h)
    Rr = np.where(Lam**2 * np.abs(du) > 1e-12, (nut - 1e-6 * (1 - r) * L) / np.maximum(Lam**2 * np.abs(du), 1e-30), np.nan)
    return dict(S=(Uc / Us) * (y09 - y01), eta=eta, u=u, R=Rr, iters=it + 1, converged=bool(ch < tol))


# ---------------------------------------------------------------------------------------------
# Result 47 rule B2: the eddy velocity is the stress region's peak stress velocity,
#     nu_t = kappa H(edges) sqrt(tau_max,region)      (instead of l^2 |dU/dy| = l sqrt(tau_local))
# New function only. In similarity form tau / U_s^2 = S w(xi), so  f' = -sqrt(S) w / (Lam sqrt(w_max)).
# ---------------------------------------------------------------------------------------------
def symmetric_maxstress(kind, kappa=KAPPA, c=C_EDGE, q=0.0, iters=200, tol=1e-5):
    xe, wmax, S_old = 2.5, None, None

    def shoot(S, xe, wmax, xi_max):
        def rhs(x, z):
            f, I = z
            f = max(f, 0.0)
            if kind == "plane_jet":
                ws, dI = 0.5 * I * f, f
            elif kind == "round_jet":
                ws, dI = I * f / max(x, 1e-12), f * x
            else:
                ws, dI = x * f, 0.0
            lam = max(float(lam_edges(x, xe, kappa, "edges", q)), 1e-9)
            wm = wmax if wmax else max(ws, 1e-12)
            return [-np.sqrt(S) * ws / (lam * np.sqrt(wm)), dI]
        ev = lambda x, z: z[0] - 1e-6
        ev.terminal = True
        x0 = 1e-6
        return solve_ivp(rhs, (x0, xi_max), [1.0, x0 if kind == "plane_jet" else 0.5 * x0**2],
                         events=ev, max_step=2e-3, rtol=1e-9, atol=1e-12, dense_output=True)
    for it in range(iters):
        def miss(S):
            sol = shoot(S, xe, wmax, 1.0)
            return (sol.sol(1.0)[0] if sol.t[-1] >= 1.0 - 1e-9 else 0.0) - 0.5
        S = brentq(miss, 1e-6, 5.0, xtol=1e-12)
        sol = shoot(S, xe, wmax, 10.0)
        xi = np.linspace(1e-6, sol.t[-1], 4000); f = np.maximum(sol.sol(xi)[0], 0.0)
        x01 = xi[np.argmax(f < 0.01)] if np.any(f < 0.01) else xi[-1]
        wm_new = float(_stress_shape(kind, xi, f).max())
        xe_new = c * x01
        done = (wmax is not None and S_old is not None and abs(xe_new / xe - 1) < tol
                and abs(wm_new / wmax - 1) < tol and abs(S / S_old - 1) < tol)
        wmax = wm_new if wmax is None else 0.5 * wmax + 0.5 * wm_new
        S_old = S
        if done:
            break
        xe = 0.5 * xe + 0.5 * xe_new
    return dict(S=S, xi=xi, f=f, xe=xe, x01=x01, wmax=wmax, iters=it + 1, converged=bool(done))
