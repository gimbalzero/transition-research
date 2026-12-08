"""Variable-property (compressible, cold-wall) channel and pipe flow with the principle:
the fluid-property axis of the programme.

Mean momentum in wall units (u_tau = sqrt(tau_w/rho_w), nu_w), exact for parallel flow:
    (mu^ + rho^ l+^2 |S|) S = tau(eta) = 1 - eta,       mu^ = mu/mu_w, rho^ = rho/rho_w
Principle with local properties (no new constants): the eddy length in absolute distance,
the near-wall damping in local-stress, local-property (semi-local) units:
    l+ = kappa y+ (1 - exp(-y* sqrt(tau)/A)) tau^p (r/R)^q,    y* = y+ sqrt(rho^)/mu^
Energy (step B, fully predictive): the same principle for heat with Pr_t = 0.9, ideal gas at
uniform pressure (rho^ = 1/T^), power-law viscosity mu^ = T^^w; total-energy balance with the
body force f = tau_w/h (channel) or 2 tau_w/R (pipe) doing work f U:
    c_p (mu/Pr + mu_t/Pr_t) dT/dy + (mu + mu_t) U dU/dy = +f int_y^h U (r/R)^m dy' / (r/R)^m

Optional (off by default, Result 42): intrinsic-compressibility thickening of the stress-gradient
buffer layer, const={"BM": value}:
    A_eff = A / (1 + BM * M_tau * p*)   for p* < 0,     p* = d tau / d y*  (local, semi-local units)
with M_tau = u_tau/c_w the friction Mach number (the model's own, M_b/u_b+) and y* = y+ sqrt(rho^)/mu^,
so p* = -(1/Re_tau)/(dy*/dy+) includes the property stretching of the semi-local length. M_tau = 0
(incompressible) leaves the principle unchanged. BM = 0 / absent (default) leaves it unchanged.
"""
from __future__ import annotations

import numpy as np

from .principle import CONST, damping_A


def semilocal_pstar(yp, ys, dtau_dyp):
    """p* = d tau/d y* = (d tau/d y+) / (d y*/d y+): the stress gradient per local semi-local length."""
    return dtau_dyp / np.maximum(np.gradient(ys, yp), 1e-12)


def _length(yp, eta, rho, mu, geometry, const=None, Mt=0.0):
    k = {**CONST, **(const or {})}
    tau = np.maximum(1 - eta, 1e-12)
    ys = yp * np.sqrt(rho) / mu
    A = k["A"]
    if k.get("Bp"):
        # optional (Result 37): stress-gradient damping, p+ = d tau / d y* in local semi-local units,
        # = -(mu^/sqrt(rho^)) / Re_tau (channel and pipe, tau = 1 - eta)
        Re_tau = yp[-1] / eta[-1]
        A = damping_A(k["A"], k["Bp"], -(mu / np.sqrt(rho)) / Re_tau)
    if k.get("BM") and Mt:
        # optional (Result 42): intrinsic-compressibility thickening, A / (1 + BM M_tau p*)
        Re_tau = yp[-1] / eta[-1]
        A = damping_A(A, k["BM"] * Mt, semilocal_pstar(yp, ys, -1.0 / Re_tau))
    F = tau ** k["p"]
    if geometry == "pipe":
        F = F * np.maximum(1 - eta, 1e-12) ** (k["q"] if k["q"] else 0.352)
    return k["kappa"] * yp * (1 - np.exp(-ys * np.sqrt(tau) / A)) * F


def momentum(Re_tau, eta, rho, mu, geometry="channel", const=None, Mt=0.0):
    """Velocity for given property profiles (functions of eta, arrays on the grid eta).
    Mt: friction Mach number, used only by the optional BM term (Result 42)."""
    yp = eta * Re_tau
    tau = 1 - eta
    l = _length(yp, eta, rho, mu, geometry, const, Mt)
    S = 2 * tau / (mu + np.sqrt(mu**2 + 4 * rho * l**2 * tau))
    U = np.concatenate([[0.0], np.cumsum(0.5 * (S[1:] + S[:-1]) * np.diff(yp))])
    return U, S, rho * l**2 * S


def bulk(eta, U, rho, geometry):
    w = 2 * (1 - eta) if geometry == "pipe" else np.ones_like(eta)
    m = np.trapezoid(rho * U * w, eta); rb = np.trapezoid(rho * w, eta)
    return m, rb                    # mass flux (rho_w u_tau units) and bulk density / rho_w


def grid(n=800):
    s = np.linspace(0, 1, n)
    return 1 - np.cos(0.5 * np.pi * s)          # clustered at the wall, eta in [0, 1]


def solve_props(Re_b, eta_d, rho_d, mu_d, geometry="channel", const=None, n=800, M_b=None):
    """Step A: properties from DNS (interpolated in eta); Re_tau from the mass-flux Reynolds number
    Re_b = 2 Re_tau * (mass flux in rho_w u_tau units). Returns Cf = 2 tau_w/(rho_b u_b^2).
    M_b (bulk Mach number u_b/c_w) is needed only by the optional BM term (Result 42): the friction
    Mach number is then the model's own, M_tau = M_b / u_b+, iterated to convergence."""
    eta = grid(n)
    rho = np.interp(eta, eta_d, rho_d); mu = np.interp(eta, eta_d, mu_d)
    from scipy.optimize import brentq
    Mt = 0.0
    for _ in range(50 if ((const or {}).get("BM") and M_b) else 1):
        def f(Re):
            U, _, _ = momentum(Re, eta, rho, mu, geometry, const, Mt)
            return 2 * Re * bulk(eta, U, rho, geometry)[0] - Re_b
        Re = brentq(f, 20, Re_b, xtol=1e-8)
        U, S, mut = momentum(Re, eta, rho, mu, geometry, const, Mt)
        m, rb = bulk(eta, U, rho, geometry)
        ub = m / rb
        if not ((const or {}).get("BM") and M_b):
            break
        Mt_new = M_b / ub
        if abs(Mt_new - Mt) < 1e-10:
            break
        Mt = Mt_new
    return dict(Re_tau=Re, eta=eta, U=U, Cf=2 / (rb * ub**2), ub=ub, rb=rb, Mt=Mt)


def solve_full(Re_b, M_b, geometry="channel", Pr=0.71, Prt=0.9, omega=0.76, gamma=1.4, const=None,
               n=800, iters=200):
    """Step B: temperature, density and viscosity predicted as well (isothermal wall T_w).
    M_b = u_b / c_w with u_b the mass-flux bulk velocity, Re_b = 2 rho_b u_b h / mu_w (h = R for pipe)."""
    eta = grid(n)
    T = np.ones(n)
    w = (1 - eta) if geometry == "pipe" else np.ones(n)            # (r/R)^m
    fc = 2.0 if geometry == "pipe" else 1.0                         # f h / tau_w
    Re = 0.05 * Re_b
    Mt = 0.0                                                         # previous iterate (optional BM term only)
    for it in range(iters):
        rho = 1 / T; mu = T**omega
        # Re_tau for this property field
        from scipy.optimize import brentq
        def g(R):
            U, _, _ = momentum(R, eta, rho, mu, geometry, const, Mt)
            return 2 * R * bulk(eta, U, rho, geometry)[0] - Re_b
        Re = brentq(g, 20, Re_b, xtol=1e-9)
        U, S, mut = momentum(Re, eta, rho, mu, geometry, const, Mt)
        m, rb = bulk(eta, U, rho, geometry); ub = m / rb
        Mt_prev = Mt
        Mt = M_b / ub                                                # u_tau / c_w
        cpT = 1 / ((gamma - 1) * Mt**2)                              # c_p T_w / u_tau^2
        yp = eta * Re
        # work integral: int_y^h U w dy' (wall units) ; heat flux balance
        Iw = np.concatenate([np.cumsum((0.5 * (U[1:] * w[1:] + U[:-1] * w[:-1]) * np.diff(yp))[::-1])[::-1], [0.0]])
        rhs = (fc / Re) * Iw / np.maximum(w, 1e-12) - (mu + mut) * U * S        # d/dy[k_eff T' + mu_eff U U'] = -f U
        dT = rhs / (cpT * (mu / Pr + mut / Prt))
        Tn = 1 + np.concatenate([[0.0], np.cumsum(0.5 * (dT[1:] + dT[:-1]) * np.diff(yp))])
        if np.max(np.abs(Tn - T)) < 1e-10 and (not (const or {}).get("BM") or abs(Mt - Mt_prev) < 1e-10):
            T = Tn
            break
        T = 0.5 * T + 0.5 * Tn
    return dict(Re_tau=Re, eta=eta, U=U, T=T, rho=1 / T, Cf=2 / (rb * ub**2), ub=ub, Mt=Mt, iters=it + 1)
