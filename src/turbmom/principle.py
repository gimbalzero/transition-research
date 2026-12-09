"""The working principle for turbulent momentum transport in wall-bounded flows (living;
see reports/Turbulent momentum transport plan.md, Results 2-16).

    l+ = kappa y+ (1 - exp(-y+ sqrt(tau)/A)) * min( tau^p (r/R)^q ,  1 - y/(c delta_edge) )
    nu_t+ = l+^2 |dU+/dy+|

  y+       distance from the (nearest) wall in wall units
  tau      total shear stress / wall shear stress SET BY THE FORCING: in parallel flows the exact
           balance (1 - eta, r/R, 1); in general the stress field of the laminar flow under the same
           forcing (square duct, Result 19). Taking it from the eddy viscosity itself, (1+nu_t)|dU/dy|,
           is ill-posed (nu_t ~ nu_t^(2p), 2p > 1).
  r/R      transverse curvature: radius at the eddy over the radius of its bounding wall (pipe:
           1 - y/R; outside a convex cylinder > 1, Result 25 annulus; planar flows: 1)
  delta_edge  height of the turbulent/non-turbulent edge (external flows only; none in
           channels, pipes, Couette, open channels)

Constants: kappa, A, p fitted on channel flow (Re_tau 550-4179) with s = 1/2 damping;
q fitted on one pipe case; c on one zero-pressure-gradient boundary-layer station.

Optional (off by default, Result 37): thickening of the viscous layer by a stress that falls away
from the wall, in the form of Kays & Crawford's pressure-gradient van Driest modification,
A_eff = A / (1 + Bp * p+) for p+ < 0, with p+ = d tau/d y+ at the wall, the wall gradient of the
forcing-set stress in wall units (channel, open channel and pipe -1/Re_tau; Couette 0; equal to
Kays & Crawford's nu/(rho u_tau^3) dP/dx on a flat wall). Enabled by const={"Bp": value};
Bp = 0 (default) or p+ >= 0 leaves the principle unchanged.
"""
from __future__ import annotations

import numpy as np

CONST = dict(kappa=0.401, A=25.2, p=0.639, q=None, c=1.118)
BP_KAYS_CRAWFORD = 7.1 * 4.25          # a * b, favourable gradient (Kays & Crawford 1980)


def wall_pplus(geometry, Re_tau):
    """p+ = d tau / d y+ at the wall of a fully developed parallel flow (tau = 1 - eta or 1)."""
    return 0.0 if geometry == "couette" else -1.0 / Re_tau


def damping_A(A, Bp, pplus):
    """A_eff = A / (1 + Bp p+) for favourable p+ (< 0); unchanged otherwise."""
    if not Bp:
        return A
    return A / (1.0 + Bp * np.minimum(pplus, 0.0))


def length(yp, tau, geometry="channel", eta=None, edge_eta=None, const=None, pplus=0.0, roughness=None):
    """roughness (optional, Result 39): dict(ks_plus=k_s+, d0=d0/k_s[, dD=dD/k_s]). The near-wall
    part sees a displaced origin: the wall distance y+ -> y+ + d0 k_s+ and the damping argument
    y+ -> y+ + dD k_s+ (dD defaults to d0); tau, r/R and the edge stay functions of the true y (the
    outer part is unchanged). None = smooth wall. pplus: optional stress-gradient damping (Result 37).

    Optional transitional switch (Result 49): with roughness["krms_plus"] (r.m.s. roughness height in
    wall units) and roughness["cv"] given, both shifts are multiplied by the fraction of roughness
    peaks that protrude through the viscous sublayer, taking Rayleigh-distributed peak amplitudes
    of r.m.s. krms+ and a sublayer of height cv*A:  g = exp(-(cv*A/krms+)^2 / 2). Without these
    keys g = 1 (Result 39 unchanged)."""
    k = {**CONST, **(const or {})}
    A = damping_A(k["A"], k.get("Bp", 0.0), pplus)
    t = np.maximum(tau, 1e-12)
    yd = yp
    if roughness is not None:
        ks = roughness["ks_plus"]
        g = 1.0
        if roughness.get("krms_plus") is not None and roughness.get("cv") is not None:
            g = float(np.exp(-0.5 * (roughness["cv"] * A / max(roughness["krms_plus"], 1e-12)) ** 2))
        yd = yp + g * roughness.get("dD", roughness["d0"]) * ks
        yp = yp + g * roughness["d0"] * ks
    F = t ** k["p"]
    if geometry == "pipe" and k["q"]:
        F = F * np.maximum(1.0 - eta, 1e-12) ** k["q"]
    if edge_eta is not None:
        F = np.minimum(F, np.maximum(1.0 - eta / edge_eta, 0.0))
    return k["kappa"] * yp * (1.0 - np.exp(-yd * np.sqrt(t) / A)) * F


def closure(const=None, roughness=None):
    """Closure for rans1d.solve (parallel flows: no edge). roughness: see length()."""
    Bp = (const or {}).get("Bp", 0.0)

    def f(yp, eta, S, ctx):
        pp = wall_pplus(ctx["geometry"], ctx["Re_tau"]) if Bp else 0.0
        l = length(yp, ctx["tau"], ctx["geometry"], eta, None, const, pplus=pp, roughness=roughness)
        return l**2 * np.abs(S)
    f.label = "stress length (principle)"
    return f
