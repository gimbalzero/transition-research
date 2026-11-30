"""Local (parallel) N-factor integration along a sharp cone or flat plate."""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy.integrate import cumulative_trapezoid

from .lst import build


@dataclass
class Track:
    f: float
    x: np.ndarray
    alpha: np.ndarray            # nondimensional (by local L)
    sigma: np.ndarray            # spatial growth rate, 1/m  (= -alpha_i / L)
    N: np.ndarray = field(default=None)

    @property
    def peak(self):
        i = int(np.nanargmax(self.N))
        return float(self.N[i]), float(self.x[i])


def station(edge, x, cone=True):
    L = np.sqrt(edge.nu * x / edge.U) / (np.sqrt(3.0) if cone else 1.0)
    return L, edge.U * L / edge.nu


def find_second_mode(profile, edge, f, x, cone=True, beta=0.0, **kw):
    """Most unstable discrete mode with a plausible phase speed at station x."""
    L, R = station(edge, x, cone)
    om = 2 * np.pi * f * L / edge.U
    w, _ = build(profile, R, om, beta, **kw).spectrum()
    w = w[(w.real > 0) & np.isfinite(w)]
    c = om / w.real
    keep = (c > 1 - 1.5 / profile.Me) & (c < 1.0) & (w.imag < 0) & (abs(w.imag) < 0.2 * w.real)
    cand = sorted(w[keep], key=lambda a: a.imag)
    # Reject spurious modes: a physical mode persists at higher resolution.
    kw2 = dict(kw)
    kw2["N"] = kw.get("N", 120) + 30
    P2 = build(profile, R, om, beta, **kw2)
    for a in cand:
        a2, _ = P2.nearest(a)
        if abs(a2 - a) < 1e-4 * abs(a):
            return a
    return None


def branch_I(profile, edge, f, x_unstable, alpha, cone=True, beta=0.0, dx=None, **kw):
    """Follow a mode upstream from an unstable station to its lower neutral point.

    Steps of dx (default 5% of x) with shift-invert tracking until alpha_i > 0, then secant
    iteration on alpha_i(x) = 0. Returns (x_I, alpha at x_I in local-L units)."""
    def at(x, guess):
        L, R = station(edge, x, cone)
        om = 2 * np.pi * f * L / edge.U
        return build(profile, R, om, beta, **kw).nearest(guess)[0], L

    x, a = x_unstable, alpha
    L = station(edge, x, cone)[0]
    while a.imag < 0:
        xn = x - (dx or 0.05 * x)
        if xn <= 0.002:
            raise RuntimeError("no lower neutral point found")
        Ln = station(edge, xn, cone)[0]
        an, _ = at(xn, a * Ln / L)
        if an.imag >= 0:
            xa, aa, xb, ab = xn, an, x, a
            break
        x, a, L = xn, an, Ln
    else:
        return x, a
    for _ in range(30):
        xm = xb - ab.imag * (xb - xa) / (ab.imag - aa.imag)
        Lm = station(edge, xm, cone)[0]
        am, _ = at(xm, ab * Lm / station(edge, xb, cone)[0])
        if abs(am.imag) < 1e-9:
            return xm, am
        xa, aa, xb, ab = xb, ab, xm, am
    return xm, am


def follow(profile, edge, f, x_from, alpha, x_to, ratio=0.97, cone=True, beta=0.0, **kw):
    """Track one mode from x_from to x_to (either direction) in geometric steps of ratio.
    alpha in local-L units; returns alpha at x_to."""
    x, a = x_from, alpha
    up = x_to < x_from
    while (x > x_to * (1 + 1e-9)) if up else (x < x_to * (1 - 1e-9)):
        xn = max(x_to, x * ratio) if up else min(x_to, x / ratio)
        L, R = station(edge, xn, cone)
        Lp = station(edge, x, cone)[0]
        om = 2 * np.pi * f * L / edge.U
        a, _ = build(profile, R, om, beta, **kw).nearest(a * L / Lp)
        x = xn
    return a


def track(profile, edge, f, xs, x_start, alpha0, cone=True, beta=0.0, **kw):
    """Follow one mode along xs (sorted) from the station nearest x_start."""
    xs = np.asarray(xs, float)
    i0 = int(np.argmin(abs(xs - x_start)))
    al = np.full(xs.size, np.nan, complex)
    for direction in (+1, -1):
        guess = alpha0
        rng = range(i0, xs.size) if direction > 0 else range(i0 - 1, -1, -1)
        prev_ratio = None
        for i in rng:
            L, R = station(edge, xs[i], cone)
            om = 2 * np.pi * f * L / edge.U
            # alpha scales ~ with L between stations; rescale the guess accordingly
            a, _ = build(profile, R, om, beta, **kw).nearest(guess)
            al[i] = a
            Lp = L
            if i + direction in range(xs.size):
                Ln, _ = station(edge, xs[i + direction], cone)
                guess = a * Ln / L
            # stop well past branch II / before branch I once strongly damped
            if a.imag > 0.02:
                break
    L = np.array([station(edge, x, cone)[0] for x in xs])
    sig = -al.imag / L
    ok = np.isfinite(sig)
    t = Track(f, xs, al, sig)
    N = np.full(xs.size, np.nan)
    pos = np.where(ok, np.maximum(sig, 0.0), 0.0)
    N[:] = cumulative_trapezoid(pos, xs, initial=0.0)
    N[~ok] = np.nan
    t.N = N
    return t
