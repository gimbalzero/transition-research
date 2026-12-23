"""Rough walls for our rule on the 1-D benchmark: an option beside version 1 (src/turbmom/b1d_v1.py, frozen, unchanged).

Equations: reports/turbmom_ops/b1d/rough_equations.md.  Default form "origin" (D90 revision 2, section 5 there): the length is the
smooth one and U equals the wall's speed from the zero plane up to d = delta, with U0+(delta+) = Delta U+(k_s+), U0 the rule's own
smooth constant-stress profile.  Form "shift" (revision 1): d + delta in the length and in the damping.
Only fully rough walls have a form; the transition between smooth and fully rough has none yet.
A wall with k_s = 0 takes version 1's own function, and a case without roughness goes to b1d_v1.solve, so the smooth
results are bit-identical.  Nothing here reads a row's centre or band.
"""
from __future__ import annotations

import math
from functools import lru_cache

import numpy as np

from . import b1d_v1 as V

BS = 8.5                                               # fully rough intercept: what k_s means (Nikuradse's sand)
K_ROUGH = 90.0                                         # k_s+ from which sand is fully rough (Ligrani & Moffat's fit)
LAYER_TOP, LAYER_N = 1e8, 400_000                      # the canonical layer's table (numerics only)
MID_GAP = 0.5
SCREEN = "screen"
FORMS = ("origin", "shift")
ROW_FLOW = "rough_wall"                                # the row class that declares a wall fully rough


@lru_cache(maxsize=1)
def canonical():
    """(y+, U0+, B0) of the smooth constant-stress layer.  The table is even in ln(1 + y+)."""
    x = np.linspace(0.0, math.log1p(LAYER_TOP), LAYER_N + 1)
    y = np.expm1(x)
    f = V.shear(1.0, 1.0, V.length(y, y, 1.0) ** 2) * (1.0 + y)
    h = x[1]
    # trapezoid with its end-point derivative correction, so that the table is fourth order in h
    U = np.r_[0.0, np.cumsum(0.5 * h * (f[1:] + f[:-1]))]
    df = np.gradient(f, h, edge_order=2)
    U = U - h * h / 12.0 * (df - df[0])
    tail = 1.0 / (2.0 * V.KAPPA**2 * y[-1])            # U0' = 1/(kappa y) - 1/(2 kappa^2 y^2) + ... far out
    return y, U, float(U[-1] - math.log(y[-1]) / V.KAPPA - tail)


def sand(k_plus, B0):
    """Not part of the rule: it failed its screen (b1d/screen_rough.md) and is kept to reproduce that.  Delta U+ of uniform sand: Ligrani & Moffat (1986) as printed by Durbin & Yin (2026), eq. 2, with the onset where
    the fully rough and the smooth log laws cross."""
    if k_plus <= 0.0:
        return 0.0
    onset = math.exp(V.KAPPA * (BS - B0))
    if k_plus <= onset:
        return 0.0
    b = math.log(k_plus / onset) / V.KAPPA
    if k_plus >= K_ROUGH:
        return b
    return b * math.sin(0.5 * math.pi * math.log(k_plus / onset) / math.log(K_ROUGH / onset))


def fully_rough(k_plus, B0):
    """Delta U+ once viscosity no longer matters: the definition of k_s, ln(k_s+)/kappa + B0 - Bs.  It is not a form for the
    transition: the case has to be declared fully rough.  The zero below the crossing only keeps a root search defined."""
    return max(math.log(k_plus) / V.KAPPA + B0 - BS, 0.0) if k_plus > 0.0 else 0.0


def shift(k_plus, law=fully_rough):
    """delta+ of a wall."""
    y, U, B0 = canonical()
    dU = law(k_plus, B0)
    if dU < 0.0:
        raise ValueError("the shift form has no solution for a negative Delta U+")
    if dU > U[-1]:
        raise ValueError("k_s+ beyond the canonical table")
    return float(np.interp(dU, U, y)) if dU else 0.0


def layer(grid, depth, tau_of_d, tau_w, nu, ks=0.0, ratio_of_d=None, law=fully_rough, form="origin", source=None):
    """(d, S, nu_t, span) at the nodes of one wall region, as b1d_v1.region_shear; ks in the units of depth.  span is the depth
    the nodes cover: integrals over the region take it in place of depth.
    form "origin" (D90 revision 2): the smooth length, and U = the wall's speed from the zero plane up to d = delta.
    form "shift" (D90 revision 1): d + delta in the length and in the damping.
    source: added stress (manufactured solutions only), as in b1d_v1."""
    if form not in FORMS:
        raise ValueError(form)
    if not ks:
        return *V.region_shear(grid, depth, tau_of_d, tau_w, nu, ratio_of_d, source=source), depth
    ut = math.sqrt(max(abs(tau_w), 1e-300))
    delta = shift(ks * ut / nu, law) * nu / ut
    start, moved = (delta, 0.0) if form == "origin" else (0.0, delta)
    span = max(depth - start, 0.0)
    d = start + grid.s * span
    tau = tau_of_d(d)
    ratio = 1.0 if ratio_of_d is None else ratio_of_d(d)
    l = V.length(d + moved, (d + moved) * ut / nu, np.abs(tau) / max(abs(tau_w), 1e-300), ratio)
    S = V.shear(tau if source is None else tau + source(d), nu, l * l)
    return d, S, l * l * np.abs(S), span


def region(grid, depth, tau_of_d, tau_w, nu, ks=0.0, ratio_of_d=None, law=fully_rough):
    """(d, S, nu_t) of the shift form, whose nodes cover the whole depth."""
    return layer(grid, depth, tau_of_d, tau_w, nu, ks, ratio_of_d, law, "shift")[:3]


def _pair(ks):
    return (float(ks[0]), float(ks[1])) if np.ndim(ks) else (float(ks), float(ks))


def channel(case, n, law=fully_rough, form="origin", source=None):
    """both walls alike, u_tau = h = 1.  Bulk, centre-line and 0.2-0.3 band velocities."""
    nu = 1.0 / case["Re_tau"]
    g = V._one_wall(n, nu, 1.0)
    d, S, nt, span = layer(g, 1.0, lambda y: 1 - y, 1.0, nu, case.get("ks", 0.0), law=law, form=form, source=source)
    U = g.cumulative(S, span)                          # zero at the first node; np.interp keeps it there below
    y = np.linspace(0.2, 0.3, 2001)
    return {"Ub_plus": g.integral(S * (1 - d), span), "Uc_plus": g.integral(S, span),
            "Uband_plus": float(np.trapezoid(np.interp(y, d, U), y) / 0.1)}, float(nt.max() / nu)


def pipe(case, n, start=1, tol=1e-8, law=fully_rough, form="origin", source=None):
    nu = 2.0 / case["Re_b"]
    g = V._one_wall(n, nu, case.get("utau", 0.05))

    def profile(tw):
        return layer(g, 1.0, lambda d: tw * (1 - d), tw, nu, case.get("ks", 0.0), lambda d: 1 - d, law, form, source)

    def res(tw):
        d, S, _, span = profile(tw)
        return g.integral(S * (1 - d) ** 2, span) - 1.0

    tw = V.pick(res, start, tol=tol)
    return {"lambda": 8 * tw, "Ub_plus": 1 / math.sqrt(tw)}, float(profile(tw)[2].max() / nu)


class NoForm(RuntimeError):
    """a rough wall that is not declared fully rough: the rule has no form for it ("cannot run")."""


def check_declared(case, law):
    """a rough wall is solved only for the benchmark's row class rough_wall, with the rule's own law (SPEC section 9).  Any other
    law is a screen's: it needs row_flow = "screen", which no benchmark row carries."""
    if np.any(np.asarray(case["ks"], float) > 0):
        wanted = ROW_FLOW if law is fully_rough else SCREEN
        if case.get("row_flow") != wanted:
            raise NoForm(f"{V.NO_FORM}: a rough wall needs row_flow = '{wanted}' with this law")


class Gap:
    """plane flow between two walls that may differ, tau = t1 - G y, gap H, split at zero stress or at mid-gap."""

    def __init__(self, n, H, nu, utau, ks, law=fully_rough, form="origin"):
        self.g = V.Grid(n // 2, 60.0 * nu / (max(utau, 1e-12) * H / 2))
        self.H, self.nu, self.ks, self.law, self.form = H, nu, _pair(ks), law, form

    def __call__(self, t1, G):
        """(U(H) - U(0), int (U - U(0)) dy, largest nu_t/nu, t2)"""
        H = self.H
        t2 = t1 - G * H
        z = t1 / G if t1 * t2 < 0 else MID_GAP * H
        rise = flow = peak = 0.0
        for depth, tw, to_y, ks in ((z, t1, lambda d: d, self.ks[0]), (H - z, t2, lambda d: H - d, self.ks[1])):
            d, S, nt, span = layer(self.g, depth, lambda d, to_y=to_y: t1 - G * to_y(d), tw, self.nu, ks, law=self.law,
                                   form=self.form)
            rise += self.g.integral(S, span)
            flow += self.g.integral(S * (H - to_y(d)), span)
            peak = max(peak, float(nt.max() / self.nu))
        return rise, flow, peak, t2


def two_walls(case, n, start=1, tol=1e-8, law=fully_rough, form="origin"):
    """channel whose walls may differ, h = G = 1 (gap 2), both walls at rest."""
    gap = Gap(n, 2.0, 1.0 / case["Re_star"], 1.0, case["ks"], law, form)
    t1 = V.pick(lambda t: gap(t, 1.0)[0], start, tol=tol, lo=0.02, hi=1.98)
    _, flow, nt, t2 = gap(t1, 1.0)
    return {"tau_ratio": t1 / abs(t2), "Ub": flow / 2.0}, nt


def couette(case, n, start=1, tol=1e-8, law=fully_rough, form="origin"):
    """walls at -1 and +1 (their speed is the unit), gap 2."""
    gap = Gap(n, 2.0, 1.0 / case["Re_c"], case.get("utau", 0.05), case["ks"], law, form)
    tw = V.pick(lambda t: gap(t, 0.0)[0] - 2.0, start, tol=tol)
    return {"Cf": 2 * tw}, gap(tw, 0.0)[2]


def annulus(case, n, start=1, tol=1e-8, law=fully_rough, form="origin"):
    """gap 1, bulk velocity 1; ks = (inner, outer) in units of the gap."""
    ri = case["alpha"] / (1 - case["alpha"])
    ro, nu, ks = ri + 1.0, 1.0 / case["R_b"], _pair(case["ks"])
    utau = case.get("utau", 0.05)
    g = V.Grid(n // 2, 60.0 * nu / (utau * 0.5))
    M = np.array([[ri, 1 / ri], [ro, 1 / ro]])

    def profile(x):
        ti, to = np.exp(x)
        a, b = np.linalg.solve(M, [ti, -to])
        r0 = math.sqrt(-b / a)
        out = []
        for depth, tw, to_r, rw, k in ((r0 - ri, ti, lambda d: ri + d, ri, ks[0]),
                                       (ro - r0, to, lambda d: ro - d, ro, ks[1])):
            d, S, nt, span = layer(g, depth, lambda d, to_r=to_r: a * to_r(d) + b / to_r(d), tw, nu, k,
                                   lambda d, to_r=to_r, rw=rw: to_r(d) / rw, law, form)
            out.append((span, to_r(d), S, nt))
        return out

    def res(x):
        parts = profile(x)
        return [sum(g.integral(S, depth) for depth, _, S, _ in parts),
                -sum(g.integral(S * r**2, depth) for depth, r, S, _ in parts) / (ro**2 - ri**2) - 1.0]

    x = V.solve_system(res, np.log([utau**2] * 2) + (0.0 if start == 1 else 0.7), tol)
    ti, to = np.exp(x)
    return {"Cf_inner": 2 * ti, "Cf_outer": 2 * to}, float(max(p[3].max() for p in profile(x)) / nu)


FLOWS = {"rough_channel": channel, "rough_pipe": pipe, "two_walls": two_walls, "rough_couette": couette,
         "rough_annulus": annulus}


def solve(case, n, start=1, tol=1e-8, law=fully_rough, form="origin"):
    """({quantity: value}, largest nu_t/nu).  A case without the key 'ks' is version 1's: b1d_v1.solve, unchanged.
    A rough wall needs case["row_flow"] = "rough_wall" (another law: "screen"), else NoForm is raised."""
    if "ks" not in case:
        return V.solve(case, n, start, tol)
    check_declared(case, law)
    f = FLOWS[case["flow"]]
    return f(case, n, law=law, form=form) if f is channel else f(case, n, start, tol, law, form)


def roughness_function(case, n, measure="Uband_plus", law=fully_rough, form="origin"):
    """Delta U+ of a channel: smooth minus rough at the same Re_tau, by Uband_plus, Uc_plus or Ub_plus."""
    smooth = solve(dict(case, ks=0.0), n)[0][measure]
    return smooth - solve(case, n, law=law, form=form)[0][measure]
