"""Test-ladder baselines (validation/turbmom_ladder.py): textbook mixing lengths that share nothing with any candidate.

Used only through the option ladder=dict(rule=...) of sigma.parallel / sigma.march / sigma.similarity with closure
'principle' (nu_t = l^2 |S|); absent = unchanged.  No number here is imported from the Principle (principle.CONST,
sigma.CONST): every constant is in TEXTBOOK or FLOOR below and registered as fitted or chosen in
reports/turbmom_ops/constants/baseline_textbook.json.

rule "textbook" (the baseline to beat)
  wall flows and boundary layers:  l = min( kappa y [1 - exp(-y+/A+)],  lam_w delta )
      Van Driest (1956) damping with the wall friction velocity (y+ = y u_tau/nu of the owning wall), kappa 0.41,
      A+ 26 (both as given in the Georgia Tech AE turbulence-modelling notes, algebraic models, part 2); outer cap
      lam_w delta with lam_w = 0.09 (Escudier 1966 as quoted in Launder & Spalding 1972 and Wilcox, Turbulence
      Modeling for CFD: a textbook value cited from memory by the coordinator, primary source not read), delta = channel half-height, pipe radius, open-channel depth, half-gap (Couette, two-wall
      flows), boundary-layer delta99 of the current profile.
  free shear (no wall): l = lam y_G, constant across the layer (Launder, Morse, Rodi & Spalding 1973, NASA SP-321,
      Table 1, p. 408): lam = 0.125 plane flows, 0.11 axisymmetric flows; y_G = y(0.9) - y(0.1) of
      (U - U_I)/(U_E - U_I) for a monotonic profile (mixing layer); for a profile with an extremum (jets, wakes)
      y_G = the distance from the extremum to the point where (U - U_bar)/(U_E - U_bar) = 0.9 (outer region).
      l is applied over the whole computational domain, as written in the table (a cut at a level point, e.g. the
      1% point, freezes the front; a cut 0.5-1 y_G beyond the 10/90% points changed no mixing-layer row: scratch
      runs of 2026-12-16, NOT committed, made before the ladder's rule was frozen).
  wall jet (a wall profile with an interior maximum): Launder's two regions, inner y_G,in = y_max - y(U = 0.1 U_max)
      capped near the wall by the Van Driest branch, outer y_G,out = y(0.9 of the way from U_max to U_E) - y_max;
      l = min(kappa y D, lam y_G,in) below y_max, lam y_G,out above.  The composition is the ladder's choice.
rule "floor" (labelled floor, not a baseline to beat): l = kappa min(d_w, H(b-, b+)), H(a, b) = ab/(a + b), b-/b+ the
  distances to the 1% points of |U - U_E| (no edge factor), kappa 0.41, no damping, no cap.
"""
from __future__ import annotations

import numpy as np

TEXTBOOK = dict(kappa=0.41, A=26.0, lam_w=0.09, lam_plane=0.125, lam_axi=0.11)
FLOOR = dict(kappa=0.41)
PTS = dict(lo=0.1, hi=0.9, d99=0.99, edge=0.01)       # width definitions (Launder Table 1; delta99; floor edge)


def _H(a, b):
    a = np.asarray(a, float); b = np.asarray(b, float)
    with np.errstate(invalid="ignore", divide="ignore"):
        out = np.where(np.isinf(a), b, np.where(np.isinf(b), a, a * b / np.maximum(a + b, 1e-300)))
    return np.maximum(out, 0.0)


def _cross(y, g, level, start, step):
    """First y, walking from index start in direction step, where g falls below level (linear interpolation)."""
    n = len(y); j = start
    while 0 <= j + step < n and g[j + step] >= level:
        j += step
    if not 0 <= j + step < n:
        return float(y[j])
    a, b = g[j], g[j + step]
    t = (a - level) / (a - b) if a != b else 0.0
    return float(y[j] + t * (y[j + step] - y[j]))


def _vd(L, dw, dwp):
    return L["kappa"] * dw * (1.0 - np.exp(-dwp / L["A"]))


def parallel_length(rule, dw, dwp, y, upper):
    """Fully developed flows: dw distance to the owning wall, dwp = dw u_tau/nu; delta = the wall-to-centre distance
    (half the gap between two walls; the whole domain up to a symmetry plane, axis or free surface)."""
    if rule == "floor":
        return FLOOR["kappa"] * dw
    L = TEXTBOOK
    delta = (y[-1] - y[0]) / (2.0 if upper == "wall" else 1.0)
    return np.minimum(_vd(L, dw, dwp), L["lam_w"] * delta)


def march_length(rule, y, u, lower, U_lo, U_e, nu, tw, axisym):
    """Thin layers of sigma.march on the reference profile u (the previous station's)."""
    n = len(y)
    if lower == "wall":
        dw = y - y[0]; dwp = dw * np.sqrt(max(tw, 1e-300)) / nu
        d = np.abs(u - U_e); im = int(np.argmax(d))
        if rule == "floor":
            ye = _cross(y, d / max(d[im], 1e-300), PTS["edge"], im, 1)
            return FLOOR["kappa"] * np.minimum(dw, _H(dw, np.maximum(ye - y, 0.0)))
        L = TEXTBOOK
        if im == 0:                                                # boundary layer: |U - U_e| largest at the wall
            g = u / U_e
            d99 = _cross(y, 1.0 - g, 1.0 - PTS["d99"], 0, 1) - y[0]
            return np.minimum(_vd(L, dw, dwp), L["lam_w"] * d99)
        um = u[im]                                                 # wall jet: interior maximum
        yin = y[im] - _cross(y, u / um, PTS["lo"], im, -1)
        exc = (u - U_e) / (um - U_e)
        yout = _cross(y, exc, 1.0 - PTS["hi"], im, 1) - y[im]
        return np.where(np.arange(n) <= im, np.minimum(_vd(L, dw, dwp), L["lam_plane"] * yin), L["lam_plane"] * yout)
    lam = TEXTBOOK["lam_axi"] if axisym else TEXTBOOK["lam_plane"]
    if lower == "stream":                                          # mixing layer: monotonic profile
        g = (u - U_lo) / (U_e - U_lo)
        o = np.argsort(y)
        if rule == "floor":
            ylo = float(np.interp(PTS["edge"], g[o], y[o])); yhi = float(np.interp(1 - PTS["edge"], g[o], y[o]))
            return FLOOR["kappa"] * _H(np.maximum(y - ylo, 0.0), np.maximum(yhi - y, 0.0))
        yG = float(np.interp(PTS["hi"], g[o], y[o]) - np.interp(PTS["lo"], g[o], y[o]))
        return np.full(n, lam * yG)
    d = np.abs(u - U_e)                                            # symmetric layer, extremum on the axis y[0]
    g = d / max(d[0], 1e-300)
    if rule == "floor":
        ye = _cross(y, g, PTS["edge"], 0, 1)
        return FLOOR["kappa"] * _H(ye + y, np.maximum(ye - y, 0.0))
    return np.full(n, lam * (_cross(y, g, 1.0 - PTS["hi"], 0, 1) - y[0]))


def similarity_length(rule, xi, f, axisym):
    """Self-similar jets and wake (f = 1 on the axis, xi in half-widths): Lambda = l / y_1/2."""
    if rule == "floor":
        xe = _cross(xi, f, PTS["edge"], 0, 1)
        return FLOOR["kappa"] * _H(xe + xi, np.maximum(xe - xi, 0.0))
    lam = TEXTBOOK["lam_axi"] if axisym else TEXTBOOK["lam_plane"]
    return np.full(len(xi), lam * _cross(xi, f, 1.0 - PTS["hi"], 0, 1))
