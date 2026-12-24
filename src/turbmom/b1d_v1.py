"""Version 1 of our rule (`principle-c1`) on the 1-D benchmark, B1D.

The equations are those of reports/turbmom_ops/b1d/version1_statement.md (judged); section numbers below are its.
No option of any module is used and no default is touched.  The rule is algebraic (no transported quantity), so this
solver is small: each wall flow is a quadrature of the mean shear over the wall regions, plus a root search for the
unknown wall stresses; the sink flow is a two-point problem; the free-shear flows are shooting problems.

    nu_t = l^2 |S|,   l = D kappa d (r/r_w)^q min(that^p, 1),   D = 1 - exp(-d+ that^(1/2) / A)

Nothing here compares a solution with a row's centre or band.  Injection/suction is not coded: that flow is held back
for the final check (SPEC section 9).  Rough walls have no defined form and are recorded as "cannot run".
"""
from __future__ import annotations

import math

import numpy as np
import scipy.sparse as sp
from scipy.optimize import brentq, root
from scipy.sparse.linalg import LinearOperator, gmres, splu

from .sigma import CONST

KAPPA, A, P, Q, C = CONST["kappa"], CONST["A"], CONST["p"], CONST["q"], CONST["c"]
DAMP_EXP = 0.5
GAMMA, SUTH, PR_T = 1.4, 0.41, 0.9                     # SPEC section 4, supersonic flows
COMPRESSIBLE_RANGE = (1 / 400, 1 / 4)                  # Re_tau / Re_b searched for roots
NO_FORM = "no defined form"
# The mean velocity of the curved channel held at 1 (the u_b of Re_b and C_f): SPEC section 4, "r-weighted",
# int u r dr / (r_c H).  "gap", the plain mean int u dr / H, is solved too and printed beside, never scored.
CURVED_BULK = "r-weighted"
END_POWER = 4                                          # grading toward the far end of a wall region (numerics only)
GAP_GRID_UTAU = 0.1                                    # sets the first cell of the two-wall grids (numerics only)
N0, N_MAX = 200, 25600
FINE_N = 3200                        # SPEC section 4: after an accepted pair every solve goes on to at least this
MOVED = "finer grid moved more than the limit"
FAILED = "finer grid failed"
FREE_SIDE = ("Result 50 amendment 3 records other self-consistent solutions, reached from other starting edges: "
             "plane jet 0.181 or 0.111, round jet 0.124, 0.105 or 0.072, plane wake 0.069 or 0.049 (that code, "
             "its grids). Version 1 is the upper branch.")


class NoSolution(RuntimeError):
    """a named numerical failure on one grid: the inputs have no solution there, or the search for it failed.  These
    (and numpy's LinAlgError) are recorded as "unconverged" with the reason; any other error stops the run."""


class BracketFailure(NoSolution):
    """a bracket does not hold a sign change."""


class IterationFailure(NoSolution):
    """an iteration ended without converging."""


class SingularSystem(NoSolution):
    """the linear system of a Newton step cannot be factorised."""


class NotRun(RuntimeError):
    """the flow is held back."""


def bracket_root(f, a, b, **kw):
    """scipy's brentq with its two failures raised as ours.  An error inside f is not caught."""
    fa, fb = f(a), f(b)
    if fa == 0:
        return float(a)
    if fb == 0:
        return float(b)
    if not fa * fb < 0:
        raise BracketFailure(f"no sign change between {a:.6g} and {b:.6g}")
    x, result = brentq(f, a, b, full_output=True, disp=False, **kw)
    if not result.converged:
        raise IterationFailure(f"the bracketed search did not converge between {a:.6g} and {b:.6g}")
    return x


# ------------------------------------------------------------------------------------------------ the rule (section 1)

def length(d, dplus, that, ratio=1.0, damp_that=None):
    """l in the units of d.  that = |tau|/tau_w of the owning wall; ratio = r/r_w; dplus in wall units of that wall.
    damp_that: the stress ratio in the damping (default that; unlimited there, limited in the stress factor)."""
    t = np.asarray(that, float)
    td = t if damp_that is None else damp_that
    D = -np.expm1(-dplus * td**DAMP_EXP / A)
    return D * KAPPA * d * ratio**Q * np.minimum(t**P, 1.0)


def shear(tau, mu, rho_l2):
    """S from (mu + rho l^2 |S|) S = tau."""
    return 2.0 * tau / (mu + np.sqrt(mu**2 + 4.0 * rho_l2 * np.abs(tau)))


# ------------------------------------------------------------------------- what a solve is still off by (SPEC "Held")

HELD_ABOVE = 1e-5


class Probe:
    """one converged wall solve as a state x of its discrete equations, for the "newton" measure of
    validation/turbmom_b1d_solver_residual.py: the full Newton correction, no damping and no clipping.
    res(x): every equation, the node ones divided by their own derivative; scale: the size each unknown is measured
    against (a field's largest value); quantities(x): the outputs.  velocity: (slice of x, running integral) pairs, so
    that the correction of the velocity is measured too.  Nothing here changes the solution."""

    def __init__(self, x, res, scale, quantities, velocity=()):
        self.x, self.res, self.scale = np.asarray(x, float), res, np.asarray(scale, float)
        self.quantities, self.velocity = quantities, velocity

    def step(self):
        """the Newton correction, by GMRES on directional differences of res (the equations are solved, not the
        solver's own steps repeated)."""
        r = self.res(self.x)

        def times(v):
            big = float(np.max(np.abs(v)))
            if big == 0.0:
                return np.zeros_like(v)
            h = 1e-6 / big
            d = h * self.scale * v
            return (self.res(self.x + d) - self.res(self.x - d)) / (2 * h)

        A = LinearOperator((len(r), len(self.x)), matvec=times, dtype=float)
        y, info = gmres(A, -r, rtol=1e-6, atol=0.0, restart=200, maxiter=5)
        if info != 0:
            raise IterationFailure("the linear solve of the correction test did not converge")
        return self.scale * y

    def measure(self):
        """(largest relative correction, {quantity: its change when the full correction is added once},
        {quantity: its value}); (inf, {}, {}) if the correction cannot be had."""
        try:
            with np.errstate(all="ignore"):
                delta = self.step()
                worst = float(np.max(np.abs(delta) / self.scale))
                for part, integral in self.velocity:
                    u = integral(self.x[part])
                    du = integral((self.x + delta)[part]) - u
                    worst = max(worst, float(np.max(np.abs(du)) / max(float(np.max(np.abs(u))), 1e-300)))
                before, after = self.quantities(self.x), self.quantities(self.x + delta)
        except (NoSolution, np.linalg.LinAlgError):
            return math.inf, {}, {}
        shift = {q: abs(after[q] - before[q]) for q in before}
        if not (math.isfinite(worst) and all(math.isfinite(v) for v in shift.values())):
            return math.inf, {}, {}
        return worst, shift, before


class Direct:
    """a probe whose correction is already worked out (the sink flow, which has its own Jacobian)."""

    def __init__(self, worst, shift, before):
        self.value = (worst, shift, before) if math.isfinite(worst) else (math.inf, {}, {})

    def measure(self):
        return self.value


def shear_equation(S, tau, mu, rho_l2):
    """the node equation (mu + rho l^2 |S|) S = tau, divided by its derivative in S."""
    return ((mu + rho_l2 * np.abs(S)) * S - tau) / (mu + 2.0 * rho_l2 * np.abs(S))


def top(a):
    return max(float(np.max(np.abs(a))), 1e-300)


def one_wall_probe(g, depth, S, z, nu, state, closure, quantities):
    """one wall region.  z: the wall stresses solved for (none in the channel).  state(z): (tau, l^2, tau_w)."""
    n = len(S)

    def res(x):
        S, z = x[:n], x[n:]
        tau, l2 = state(z)
        r = shear_equation(S, tau, nu, l2) / top(x0[:n])
        return np.r_[r, closure(S, z)] if len(z) else r

    x0 = np.r_[S, z]
    scale = np.r_[np.full(n, top(S)), [abs(v) for v in z]]
    return Probe(x0, res, scale, lambda x: quantities(x[:n], x[n:]),
                 [(slice(0, n), lambda S: g.cumulative(S, depth))])


# ---------------------------------------------------------------------------------------------------- wall-region grid

class Grid:
    """fraction s of a region's depth (0 at the wall, 1 at its far end) and ds/dxi, xi uniform on [0, 1].
    first: wanted ds/dxi at the wall."""

    def __init__(self, n, first):
        a = min(first / END_POWER, 0.999)
        b = bracket_root(lambda b: 2 * b / math.sinh(2 * b) - a, 1e-4, 300)
        xi = np.linspace(0.0, 1.0, n + 1)
        rest = np.tanh(b * (1 - xi)) / math.tanh(b)                    # 1 - w
        dw = b / math.tanh(b) / np.cosh(b * (1 - xi)) ** 2
        self.s = 1.0 - rest**END_POWER
        self.ds = END_POWER * rest ** (END_POWER - 1) * dw
        self.h = 1.0 / n

    def integral(self, f, depth):
        g = f * self.ds
        return float(depth * self.h * (g.sum() - 0.5 * (g[0] + g[-1])))

    def cumulative(self, f, depth):
        g = f * self.ds
        return depth * self.h * np.r_[0.0, np.cumsum(0.5 * (g[1:] + g[:-1]))]


def region_shear(grid, depth, tau_of_d, tau_w, nu, ratio_of_d=None, nut=None, source=None):
    """nodes' distance d, strain S (sign of tau) and nu_t of one wall region.  nut: frozen eddy viscosity(d, utau) for
    the starting guess; source: added stress (manufactured solutions only)."""
    d = grid.s * depth
    tau = tau_of_d(d)
    ut = math.sqrt(max(abs(tau_w), 1e-300))
    total = tau if source is None else tau + source(d)
    if nut is not None:
        nt = nut(d, ut)
        return d, total / (nu + nt), nt
    that = np.abs(tau) / max(abs(tau_w), 1e-300)
    ratio = 1.0 if ratio_of_d is None else ratio_of_d(d)
    l = length(d, d * ut / nu, that, ratio)
    S = shear(total, nu, l * l)
    return d, S, l * l * np.abs(S)


# ------------------------------------------------------------------------------------------------------ root searching

# The range of wall stresses (and pressure gradients) searched, in the case's own units, where the driving velocity is
# 1.  Fixed: what is found does not depend on the start.
ROOT_LO, ROOT_HI = 1e-8, 1.0
ROOT_POINTS = 241                                      # per sign, log-spaced


def gap_edge(res, good, f_good, bad, rtol=1e-13):
    """the last point of the defined side, by bisection between `good` (residual finite) and `bad` (not)."""
    for _ in range(200):
        mid = 0.5 * (good + bad)
        if mid in (good, bad) or abs(bad - good) <= rtol * max(abs(good), ROOT_LO):
            break
        f = res(mid)
        if math.isfinite(f):
            good, f_good = mid, f
        else:
            bad = mid
    return good, f_good


class _Undefined(Exception):
    """the residual is not defined at a point inside a bracket."""


def _bracket(res, a, fa, b, fb, tol, roots, jumps, depth=0):
    """the roots of res between two points where it is defined.  A gap inside the interval (res not finite) is
    located and each side of it searched."""
    if fa == 0.0:
        roots.append(float(a))
        return
    if fa * fb < 0:
        def guarded(x):
            f = res(x)
            if not math.isfinite(f):
                raise _Undefined(x)
            return f
        try:
            x = bracket_root(guarded, a, b, xtol=1e-16, rtol=max(tol, 9e-16), maxiter=200)
        except _Undefined as gap:
            hole = gap.args[0]
        else:
            (roots if abs(res(x)) <= 1e-6 else jumps).append(float(x))
            return
    else:
        return
    if depth < 8:
        left, f_left = gap_edge(res, a, fa, hole)
        right, f_right = gap_edge(res, b, fb, hole)
        _bracket(res, a, fa, left, f_left, tol, roots, jumps, depth + 1)
        _bracket(res, right, f_right, b, fb, tol, roots, jumps, depth + 1)


def all_roots(res, signed=False, tol=1e-12, lo=None, hi=None, npts=ROOT_POINTS):
    """every root of the scalar residual between lo and hi (signed: also the negatives and zero), and the places
    where its sign changes at a jump, which are not solutions.  res may be undefined (nan) on parts of the range: the
    edges of those parts are found and the search runs up to them."""
    pos = np.geomspace(ROOT_LO if lo is None else lo, ROOT_HI if hi is None else hi, npts)
    xs = [float(x) for x in (np.r_[-pos[::-1], 0.0, pos] if signed else pos)]
    fs = [float(res(x)) for x in xs]
    roots, jumps = [], []
    for i in range(len(xs) - 1):
        a, b, fa, fb = xs[i], xs[i + 1], fs[i], fs[i + 1]
        if math.isfinite(fa) and not math.isfinite(fb):
            b, fb = gap_edge(res, a, fa, b)
        elif math.isfinite(fb) and not math.isfinite(fa):
            a, fa = gap_edge(res, b, fb, a)
        elif not math.isfinite(fa):
            continue
        if a != b:
            _bracket(res, a, fa, b, fb, tol, roots, jumps)
    if fs[-1] == 0.0:
        roots.append(xs[-1])
    distinct = []
    for x in sorted(roots):
        if not distinct or abs(x - distinct[-1]) > 1e-7 * max(abs(x), ROOT_LO):
            distinct.append(x)
    return distinct, jumps


def pick(res, start, signed=False, tol=1e-8, **kw):
    """start 1 takes the lowest root and start 2 the highest, so two roots come out as "not unique"."""
    roots, jumps = all_roots(res, signed, tol=tol * 1e-3, **kw)
    if not roots:
        raise NoSolution("the residual changes sign only at a jump" if jumps else "no root in the search range")
    return roots[0] if start == 1 else roots[-1]


def solve_system(res, x0, tol):
    """two unknowns: Newton-like (MINPACK hybr) from the start's linear solve."""
    sol = root(res, x0, method="hybr", options=dict(xtol=tol * 1e-2, maxfev=400))
    if np.max(np.abs(res(sol.x))) > max(tol, 1e-10) * 10:
        raise NoSolution(f"the root search did not converge: {sol.message}")
    return sol.x


def start_nut(mult, L):
    """SPEC section 4 step 4."""
    return lambda d, ut: mult * np.minimum(0.41 * ut * d, 0.09 * ut * L)


# ------------------------------------------------------------------------------------------------- wall flows (2.1)

def _one_wall(n, nu, utau, L=1.0):
    return Grid(n, 60.0 * nu / (max(utau, 1e-12) * L))


def _wall_l2(d, tau, tau_w, nu, ratio=1.0):
    """l^2 of the rule at the nodes of one region, as in region_shear."""
    ut = math.sqrt(max(abs(tau_w), 1e-300))
    return length(d, d * ut / nu, np.abs(tau) / max(abs(tau_w), 1e-300), ratio) ** 2


def _channel(case, n, start, tol, source, probe=None):
    nu = 1.0 / case["Re_tau"]
    g = _one_wall(n, nu, 1.0)
    d, S, nt = region_shear(g, 1.0, lambda y: 1 - y, 1.0, nu, source=source)
    if probe is not None:
        total = 1 - d if source is None else 1 - d + source(d)
        probe.append(one_wall_probe(g, 1.0, S, [], nu, lambda z: (total, _wall_l2(d, 1 - d, 1.0, nu)), None,
                                    lambda S, z: {"Ub_plus": g.integral(S * (1 - d), 1.0)}))
    return {"Ub_plus": g.integral(S * (1 - d), 1.0)}, float(nt.max() / nu)


def _driven(case, n, start, tol, source, utau, probe=None):
    """pipe, open channel, rotating channel and pipe: one wall, the bulk velocity (= 1) fixes the wall stress."""
    f = case["flow"]
    pipe = f in ("pipe", "rotating_pipe")
    nu = (2.0 if pipe else 1.0) / case["Re_b"]
    g = _one_wall(n, nu, utau)
    weight = (lambda d: (1 - d) ** 2) if pipe else (lambda d: 1 - d)
    ratio = (lambda d: 1 - d) if pipe else None

    def profile(tw):
        return region_shear(g, 1.0, lambda d: tw * (1 - d), tw, nu, ratio, source=source)

    def res(tw):
        d, S, _ = profile(tw)
        return g.integral(S * weight(d), 1.0) - 1.0

    tw = pick(res, start, tol=tol)
    nt = float(profile(tw)[2].max() / nu)

    def outputs(tw):
        ut = math.sqrt(tw)
        if f == "pipe":
            return {"Ub_plus": 1.0 / ut, "lambda": 8 * tw}
        if f == "rotating_pipe":
            return {"lambda": 8 * tw}
        if f == "rotating_channel":
            return {"Retau_unstable": ut / nu, "Retau_stable": ut / nu}
        return {"Ub_plus": 1.0 / ut}

    if probe is not None:
        d, S, _ = profile(tw)
        r = 1.0 if ratio is None else ratio(d)

        def state(z):
            tau = z[0] * (1 - d)
            return tau if source is None else tau + source(d), _wall_l2(d, tau, z[0], nu, r)

        probe.append(one_wall_probe(g, 1.0, S, [tw], nu, state,
                                    lambda S, z: g.integral(S * weight(d), 1.0) - 1.0, lambda S, z: outputs(z[0])))
    return outputs(tw), nt


def _couette(case, n, start, tol, source, utau, probe=None):
    nu = 1.0 / case["Re_c"]
    g = _one_wall(n, nu, utau)

    def profile(tw):
        return region_shear(g, 1.0, lambda d: np.full_like(d, tw), tw, nu, source=source)

    tw = pick(lambda t: g.integral(profile(t)[1], 1.0) - 1.0, start, tol=tol)
    if probe is not None:
        d, S, _ = profile(tw)

        def state(z):
            tau = np.full_like(d, z[0])
            return tau if source is None else tau + source(d), _wall_l2(d, tau, z[0], nu)

        probe.append(one_wall_probe(g, 1.0, S, [tw], nu, state, lambda S, z: g.integral(S, 1.0) - 1.0,
                                    lambda S, z: {"Cf": 2 * z[0]}))
    return {"Cf": 2 * tw}, float(profile(tw)[2].max() / nu)


class Gap:
    """plane flow between two walls with tau = t1 - G y, split at the zero stress or, one-signed, at mid-gap."""

    def __init__(self, n, H, nu, utau, source=None, nut=None):
        self.g = Grid(n // 2, 60.0 * nu / (max(utau, 1e-12) * H / 2))
        self.H, self.nu, self.source, self.nut = H, nu, source, nut

    def __call__(self, t1, G):
        H, nu = self.H, self.nu
        t2 = t1 - G * H
        z = t1 / G if t1 * t2 < 0 else 0.5 * H
        tau = lambda y: t1 - G * y
        src = self.source
        nut = self.nut
        dU = moment = peak = 0.0
        for depth, tw, to_y in ((z, t1, lambda d: d), (H - z, t2, lambda d: H - d)):
            d, S, nt = region_shear(self.g, depth, lambda d, to_y=to_y: tau(to_y(d)), tw, nu,
                                    nut=nut, source=None if src is None else (lambda d, to_y=to_y: src(to_y(d))))
            dU += self.g.integral(S, depth)
            moment += self.g.integral(S * (H - to_y(d)), depth)       # int U dy = U(0) H + int S (H - y) dy
            peak = max(peak, float(nt.max() / nu))
        return dU, moment, peak, t2

    def regions(self, t1, G):
        """[(depth, tau_w, y of d)] of the two walls, as __call__ takes them."""
        t2 = t1 - G * self.H
        z = t1 / G if t1 * t2 < 0 else 0.5 * self.H
        return [(z, t1, lambda d: d), (self.H - z, t2, lambda d: self.H - d)]

    def nodes(self, t1, G):
        """[S of region 1, S of region 2]."""
        nut, src = self.nut, self.source
        return [region_shear(self.g, depth, lambda d, to_y=to_y: t1 - G * to_y(d), tw, self.nu, nut=nut,
                             source=None if src is None else (lambda d, to_y=to_y: src(to_y(d))))[1]
                for depth, tw, to_y in self.regions(t1, G)]

    def probe(self, z, pressure, closure, quantities):
        """z: the scalars solved for.  pressure(z): (t1, G).  closure(dU, moment, z): their equations."""
        t1, G = pressure(z)
        S = self.nodes(t1, G)
        m = len(S[0])
        big = max(abs(t1), abs(t1 - G * self.H), 1e-300)
        x0 = np.r_[S[0], S[1], z]
        scale = np.r_[np.full(2 * m, max(top(S[0]), top(S[1]))),
                      [big if i == 0 else big / self.H for i in range(len(z))]]

        def res(x):
            t1, G = pressure(x[2 * m:])
            r, dU, moment = [], 0.0, 0.0
            for k, (depth, tw, to_y) in enumerate(self.regions(t1, G)):
                Sk = x[k * m:(k + 1) * m]
                d = self.g.s * depth
                tau = t1 - G * to_y(d)
                total = tau if self.source is None else tau + self.source(to_y(d))
                r.append(shear_equation(Sk, total, self.nu, _wall_l2(d, tau, tw, self.nu)) / scale[0])
                dU += self.g.integral(Sk, depth)
                moment += self.g.integral(Sk * (self.H - to_y(d)), depth)
            return np.r_[r[0], r[1], closure(dU, moment, x[2 * m:])]

        def velocity(k):
            return lambda Sk: self.g.cumulative(Sk, self.regions(t1, G)[k][0])

        return Probe(x0, res, scale, lambda x: quantities(x[2 * m:]),
                     [(slice(0, m), velocity(0)), (slice(m, 2 * m), velocity(1))])


def _cp_given_G(case, n, start, tol, source, utau, probe=None):
    """KKH (walls 0 and U_w, gap 2) and CPQS (walls -U_w and +U_w, gap 2): G given, t1 unknown."""
    kkh = case["flow"] == "cp_kkh"
    nu = 1.0 / case["Re_w" if kkh else "Re"]
    G, rise = case["P"], 1.0 if kkh else 2.0
    gap = Gap(n, 2.0, nu, GAP_GRID_UTAU, source)
    t1 = pick(lambda t: gap(t, G)[0] - rise, start, signed=True, tol=tol)
    _, _, nt, t2 = gap(t1, G)

    def outputs(t1, t2):
        if kkh:
            return {"Retau_fixed": math.sqrt(abs(t1)) / nu, "Retau_moving": math.sqrt(abs(t2)) / nu}
        return {"Retau_fpg": math.sqrt(abs(t1)) / nu}

    if probe is not None:
        probe.append(gap.probe([t1], lambda z: (z[0], G), lambda dU, moment, z: [dU - rise],
                               lambda z: outputs(z[0], z[0] - G * 2.0)))
    return outputs(t1, t2), nt


def _cp_flowrate(case, n, start, tol, source, utau, probe=None):
    """Corenflos: full gap 1, lower wall moving at U_w, upper at rest, bulk velocity 1; G and t1 unknown.
    For each G the wall stress is found on its own, then the flow rate fixes G.  The velocity rise increases with t1
    and jumps upward at the mid-gap switch, so one bracket holds its only crossing; where the crossing is a jump there
    is no solution at that G, and the search over G runs up to the edges of that region."""
    nu = 1.0 / case["Re_q"]
    U0 = case["Re_w"] / case["Re_q"]
    gap = Gap(n, 1.0, nu, GAP_GRID_UTAU, source)

    def inner(G):
        def rise(t):
            return U0 + gap(t, G)[0]

        lo, hi = -ROOT_HI, ROOT_HI
        f_lo, f_hi = rise(lo), rise(hi)
        if not f_lo < 0 < f_hi:
            return None
        t1 = bracket_root(rise, lo, hi, xtol=1e-16, rtol=max(tol * 1e-3, 9e-16), maxiter=200)
        return t1 if abs(rise(t1)) <= 1e-6 else None

    def outer(G):
        t1 = inner(G)
        return math.nan if t1 is None else U0 + gap(t1, G)[1] - 1.0

    G = pick(outer, start, signed=True, tol=tol, npts=121)
    t1 = inner(G)
    _, _, nt, t2 = gap(t1, G)

    def outputs(t1, t2):
        return {"Retau_moving": math.sqrt(abs(t1)) * 0.5 / nu, "Retau_fixed": math.sqrt(abs(t2)) * 0.5 / nu}

    if probe is not None:
        probe.append(gap.probe([t1, G], lambda z: (z[0], z[1]),
                               lambda dU, moment, z: [U0 + dU, U0 + moment - 1.0],
                               lambda z: outputs(z[0], z[0] - z[1] * 1.0)))
    return outputs(t1, t2), nt


def _cp_cheng(case, n, start, tol, source, utau, probe=None):
    """the frictionless wall owns nothing: the stressed wall (at rest, y = 0) owns the whole gap 2 (R43)."""
    nu = 1.0 / case["Re"]
    g = _one_wall(n, nu, utau, 2.0)

    def profile(tw):
        d, S, nt = region_shear(g, 2.0, lambda d: tw * (1 - d / 2.0), tw, nu, source=source)
        U = g.cumulative(S, 2.0)
        Re_c = 0.5 * U[-1] / nu
        Re_M = 0.5 * (g.integral(S * (2.0 - d), 2.0) - U[-1]) / nu            # M / (2 nu), M = int (U - U(2)/2)
        return Re_c, Re_M, nt

    tw = pick(lambda t: math.hypot(*profile(t)[:2]) / case["Re"] - 1.0, start, tol=tol)
    if probe is not None:
        d, S, _ = region_shear(g, 2.0, lambda d: tw * (1 - d / 2.0), tw, nu, source=source)

        def state(z):
            tau = z[0] * (1 - d / 2.0)
            return tau if source is None else tau + source(d), _wall_l2(d, tau, z[0], nu)

        def closure(S, z):
            U = g.cumulative(S, 2.0)
            return math.hypot(0.5 * U[-1] / nu, 0.5 * (g.integral(S * (2.0 - d), 2.0) - U[-1]) / nu) / case["Re"] - 1.0

        probe.append(one_wall_probe(g, 2.0, S, [tw], nu, state, closure,
                                    lambda S, z: {"Retau_top": math.sqrt(z[0]) / nu}))
    return {"Retau_top": math.sqrt(tw) / nu}, float(profile(tw)[2].max() / nu)


def _annular(case, n, start, tol, source, utau, probe=None):
    """annulus: tau = -G r/2 + C/r, strain dU/dr, (r/r_w)^q.  curved channel: tau = a + b/r^2 (azimuthal momentum
    with dp/dtheta constant across the gap), strain dU/dr - U/r, no radius factor.  Unknowns: the two wall stresses."""
    curved = case["flow"] == "curved_channel"
    if curved:
        ri, ro, nu = case["R"] - 0.5, case["R"] + 0.5, 1.0 / case["Re_b"]
    else:
        ri = case["alpha"] / (1 - case["alpha"])
        ro, nu = ri + 1.0, 1.0 / case["R_b"]
    g = Grid(n // 2, 60.0 * nu / (utau * 0.5))
    basis = (lambda r: (1.0, r**-2.0)) if curved else (lambda r: (r, 1.0 / r))
    M = np.array([basis(ri), basis(ro)])

    def profile(x, nut=None):
        ti, to = np.exp(x)
        a, b = np.linalg.solve(M, [ti, -to])
        r0 = math.sqrt(-b / a)                                       # the zero of either form
        tau = (lambda r: a + b / r**2) if curved else (lambda r: a * r + b / r)
        out = []
        for depth, tw, to_r, rw in ((r0 - ri, ti, lambda d: ri + d, ri), (ro - r0, to, lambda d: ro - d, ro)):
            d, S, nt = region_shear(g, depth, lambda d, to_r=to_r: tau(to_r(d)), tw, nu,
                                    None if curved else (lambda d, to_r=to_r, rw=rw: to_r(d) / rw), nut=nut,
                                    source=None if source is None else (lambda d, to_r=to_r: source(to_r(d))))
            out.append((depth, to_r(d), S, nt))
        return out

    def res(x, nut=None):
        return closure(profile(x, nut))

    def closure(parts):
        if curved:
            noslip = sum(g.integral(S / r, depth) for depth, r, S, _ in parts)
            bulk = case.get("bulk", CURVED_BULK)
            if bulk == "gap":                                  # by parts: u = r int S/r, u = 0 at both walls
                mean = -0.5 * sum(g.integral(S * r, depth) for depth, r, S, _ in parts) / (ro - ri)
            elif bulk == "r-weighted":
                mean = -sum(g.integral(S * r**2, depth) for depth, r, S, _ in parts) / 3.0 / (0.5 * (ro**2 - ri**2))
            else:
                raise ValueError(bulk)
        else:
            noslip = sum(g.integral(S, depth) for depth, r, S, _ in parts)
            mean = -sum(g.integral(S * r**2, depth) for depth, r, S, _ in parts) / (ro**2 - ri**2)
        return [noslip, mean - 1.0]

    mult = 1.0 if start == 1 else 10.0
    x0 = np.log([utau**2, utau**2])
    x0 = root(res, x0, args=(start_nut(mult, 0.5 * (ro - ri)),), method="hybr").x
    x = solve_system(res, x0, tol)
    ti, to = np.exp(x)
    nt = float(max(p[3].max() for p in profile(x)) / nu)
    key = ("Cf_convex", "Cf_concave") if curved else ("Cf_inner", "Cf_outer")
    if probe is not None:
        probe.append(_annular_probe(g, x, nu, ri, ro, M, curved, profile, closure, source, key))
    return {key[0]: 2 * ti, key[1]: 2 * to}, nt


def _annular_probe(g, x, nu, ri, ro, M, curved, profile, closure, source, key):
    """unknowns: S of the two regions and the logarithms of the two wall stresses (already relative)."""
    parts = profile(x)
    m = len(parts[0][2])
    big = max(top(parts[0][2]), top(parts[1][2]))

    def res(y):
        ti, to = np.exp(y[2 * m:])
        a, b = np.linalg.solve(M, [ti, -to])
        r0 = math.sqrt(-b / a)
        out, done = [], []
        for k, (depth, tw, to_r, rw) in enumerate(((r0 - ri, ti, lambda d: ri + d, ri),
                                                   (ro - r0, to, lambda d: ro - d, ro))):
            S = y[k * m:(k + 1) * m]
            d = g.s * depth
            r = to_r(d)
            tau = a + b / r**2 if curved else a * r + b / r
            total = tau if source is None else tau + source(r)
            out.append(shear_equation(S, total, nu, _wall_l2(d, tau, tw, nu, 1.0 if curved else r / rw)) / big)
            done.append((depth, r, S, None))
        return np.r_[out[0], out[1], closure(done)]

    def velocity(k):
        return lambda S: g.cumulative(S, parts[k][0])

    return Probe(np.r_[parts[0][2], parts[1][2], x], res, np.r_[np.full(2 * m, big), 1.0, 1.0],
                 lambda y: {key[0]: 2 * math.exp(y[2 * m]), key[1]: 2 * math.exp(y[2 * m + 1])},
                 [(slice(0, m), velocity(0)), (slice(m, 2 * m), velocity(1))])


# ------------------------------------------------------------------------------------- supersonic channel, pipe (2.2)

def _compressible(case, n, start, tol, source, utau, probe=None):
    """wall units (rho_w, mu_w, u_tau); unknowns Re_tau and the temperature profile.  Every root Re_tau between
    Re_b / 400 and Re_b / 4 is looked for (COMPRESSIBLE_RANGE), whatever the start: start 1 takes the lowest, start 2
    the highest."""
    pipe = case["flow"] == "compressible_pipe"
    M, Re_b, Pr = case["M"], case["Re_b"], case["Pr"]
    g = Grid(n, 60.0 / (Re_b / 20.0))
    eta = g.s
    w = 1.0 - eta if pipe else np.ones_like(eta)                        # (r/R)^m
    const_mu = case.get("const_mu", False)                              # laminar exact-solution check only

    def profile(D):
        d = eta * D
        tau = 1.0 - eta
        T = np.ones_like(eta)
        ratio = w if pipe else 1.0
        area = g.integral(w, D)
        for it in range(400):
            mu = np.ones_like(T) if const_mu else T**1.5 * (1 + SUTH) / (T + SUTH)
            rho = 1.0 / T
            l = length(d, d * np.sqrt(rho) / mu, tau, ratio)             # damping in y* = y+ sqrt(rho)/mu
            total = tau if source is None else tau + source(d)
            S = shear(total, mu, rho * l * l)
            mut = rho * l * l * np.abs(S)
            U = g.cumulative(S, D)
            flux = g.integral(rho * U * w, D) / area
            rb = g.integral(rho * w, D) / area
            ub = flux / rb
            cp = 1.0 / ((GAMMA - 1.0) * (M / ub) ** 2)                   # c_p T_w / u_tau^2
            work = g.cumulative(U * w, D)
            beyond = work[-1] - work                                    # int_y^h U (r/R)^m
            with np.errstate(divide="ignore", invalid="ignore"):
                q = np.where(w > 0, beyond / np.where(w > 0, w, 1.0), 0.0) * (2.0 if pipe else 1.0) / D
            dT = (q - (mu + mut) * U * S) / (cp * (mu / Pr + mut / PR_T))
            new = 1.0 + g.cumulative(dT, D)
            change = float(np.max(np.abs(new - T)))
            T = 0.5 * (T + new)
            if change < tol * 1e-2:
                break
        else:
            raise NoSolution("the temperature iteration did not converge")
        if keep is not None:
            keep.update(S=S, T=T)
        return flux, rb, ub, float(np.max(mut / mu))

    keep = None

    def res(D):
        try:
            with np.errstate(all="ignore"):
                return 2 * D * profile(D)[0] / Re_b - 1.0
        except NoSolution:                             # no temperature field at this Re_tau
            return math.nan

    lo, hi = (x * Re_b for x in COMPRESSIBLE_RANGE)
    D = pick(res, start, tol=tol, lo=lo, hi=hi, npts=25)
    keep = {} if probe is not None else None
    _, rb, ub, nt = profile(D)
    if probe is not None:
        probe.append(_compressible_probe(g, w, keep["S"], keep["T"], D, M, Re_b, Pr, pipe, const_mu, source))
    return {"Cf": 2.0 / (rb * ub**2), "Re_tau": D}, nt


def _compressible_probe(g, w, S, T, D, M, Re_b, Pr, pipe, const_mu, source):
    """unknowns: S and T at every node and Re_tau.  S and T satisfy the momentum and energy equations of profile()
    above, each written here as a residual."""
    m = len(S)
    tau = 1.0 - g.s
    ratio = w if pipe else 1.0

    def bulk(S, T, D):
        rho = 1.0 / T
        U = g.cumulative(S, D)
        area = g.integral(w, D)
        flux = g.integral(rho * U * w, D) / area
        rb = g.integral(rho * w, D) / area
        return U, rho, flux, rb

    def res(x):
        S, T, D = x[:m], x[m:2 * m], x[2 * m]
        d = g.s * D
        mu = np.ones_like(T) if const_mu else T**1.5 * (1 + SUTH) / (T + SUTH)
        U, rho, flux, rb = bulk(S, T, D)
        l2 = length(d, d * np.sqrt(rho) / mu, tau, ratio) ** 2
        total = tau if source is None else tau + source(d)
        mut = rho * l2 * np.abs(S)
        cp = 1.0 / ((GAMMA - 1.0) * (M / (flux / rb)) ** 2)
        work = g.cumulative(U * w, D)
        with np.errstate(divide="ignore", invalid="ignore"):
            q = np.where(w > 0, (work[-1] - work) / np.where(w > 0, w, 1.0), 0.0) * (2.0 if pipe else 1.0) / D
        dT = (q - (mu + mut) * U * S) / (cp * (mu / Pr + mut / PR_T))
        return np.r_[shear_equation(S, total, mu, rho * l2) / top(x0[:m]),
                     (T - 1.0 - g.cumulative(dT, D)) / top(x0[m:2 * m]), 2 * D * flux / Re_b - 1.0]

    def quantities(x):
        _, _, flux, rb = bulk(x[:m], x[m:2 * m], x[2 * m])
        return {"Cf": 2.0 / (rb * (flux / rb) ** 2), "Re_tau": float(x[2 * m])}

    x0 = np.r_[S, T, D]
    scale = np.r_[np.full(m, top(S)), np.full(m, top(T)), D]
    return Probe(x0, res, scale, quantities, [(slice(0, m), lambda S: g.cumulative(S, D))])


# ------------------------------------------------------------------------------------------------------ sink flow (2.4)

def sink(K, utau, delta_eta, X, n, start=1, tol=1e-8, laminar=False, source=None, probe=None):
    """((1+n) f')' = -K (1 - f^2) on [0, X], f(0) = 0, f(X) = 1, written as f' = F(T), T' = -K (1 - f^2), where T is
    the total stress (1+n) f'.  Returns (eta, f, T, n_t).  utau, delta_eta: the start's friction velocity (units of
    U_e) and layer thickness (in eta).  source: (s_f, s_T) added to the two equations (manufactured solutions)."""
    a = min(60.0 / (utau * X), 0.999)
    b = bracket_root(lambda b: 2 * b / math.sinh(2 * b) - a, 1e-4, 300)
    xi = np.linspace(0.0, 1.0, n + 1)
    eta = X * (1 - np.tanh(b * (1 - xi)) / math.tanh(b))
    h = np.diff(eta)
    m = n + 1
    sf, sT = (np.zeros(m), np.zeros(m)) if source is None else (source[0](eta), source[1](eta))

    def eta99(f):
        j = int(np.argmax(f >= 0.99))
        if j == 0:
            return X, None
        w = (0.99 - f[j - 1]) / (f[j] - f[j - 1])
        e = eta[j - 1] + w * (eta[j] - eta[j - 1])
        slope = (eta[j] - eta[j - 1]) / (f[j] - f[j - 1])
        return float(e), {j - 1: -(1 - w) * slope, j: -w * slope}

    def F(T, T0, etae, frozen):
        if frozen is not None:
            return T / (1.0 + frozen), frozen
        if laminar:
            return T.copy(), np.zeros(m)
        that = np.abs(T) / T0
        D = -np.expm1(-eta * math.sqrt(T0) * that**DAMP_EXP / A)
        L = D * KAPPA * eta * np.minimum(that**P, np.maximum(1.0 - eta / etae, 0.0))
        slope = 2.0 * T / (1.0 + np.sqrt(1.0 + 4.0 * L * L * np.abs(T)))
        return slope + sf, L * L * np.abs(slope)

    def residual(f, T, frozen):
        e99, de = eta99(f)
        Fv, nt = F(T, max(T[0], 1e-300), C * e99, frozen)
        r1 = np.diff(f) - 0.5 * h * (Fv[1:] + Fv[:-1])
        g = K * (1 - f * f) - sT
        r2 = np.diff(T) + 0.5 * h * (g[1:] + g[:-1])
        return np.r_[f[0], r1, r2, f[-1] - 1.0], nt, e99, de

    def jacobian(f, T, frozen, e99, de):
        T0, etae = max(T[0], 1e-300), C * e99
        Fv = F(T, T0, etae, frozen)[0]
        dT = 1e-7 * np.maximum(np.abs(T), 1e-3 * T0)
        dFdT = (F(T + dT, T0, etae, frozen)[0] - Fv) / dT
        dFdT0 = (F(T, T0 * (1 + 1e-7), etae, frozen)[0] - Fv) / (T0 * 1e-7)
        dFde = (F(T, T0, etae * (1 + 1e-7), frozen)[0] - Fv) / (etae * 1e-7)
        i = np.arange(n)
        rows, cols, vals = [[0]], [[0]], [[1.0]]

        def add(r, c, v):
            rows.append(r); cols.append(c); vals.append(v)

        r1, r2 = 1 + i, 1 + n + i
        add(r1, i, -np.ones(n)); add(r1, i + 1, np.ones(n))
        add(r1, m + i, -0.5 * h * dFdT[:-1]); add(r1, m + i + 1, -0.5 * h * dFdT[1:])
        add(r1, np.full(n, m), -0.5 * h * (dFdT0[:-1] + dFdT0[1:]))
        if de is not None:
            total = -0.5 * h * (dFde[:-1] + dFde[1:]) * C
            for j, v in de.items():
                add(r1, np.full(n, j), total * v)
        add(r2, m + i, -np.ones(n)); add(r2, m + i + 1, np.ones(n))
        add(r2, i, -h * K * f[:-1]); add(r2, i + 1, -h * K * f[1:])
        add([2 * n + 1], [n], [1.0])
        cat = lambda v: np.concatenate([np.atleast_1d(x) for x in v])
        return sp.csc_matrix((cat(vals), (cat(rows), cat(cols))), shape=(2 * m, 2 * m))

    def factor(matrix):
        try:
            return splu(matrix)
        except RuntimeError as e:
            if "singular" not in str(e).lower():          # anything else (memory) is no status of the flow
                raise
            raise SingularSystem(str(e)) from None

    def newton(f, T, frozen, tol_, maxit=200):
        r, nt, e99, de = residual(f, T, frozen)
        norm = float(np.linalg.norm(r))
        for _ in range(maxit):
            matrix = jacobian(f, T, frozen, e99, de)
            step = factor(matrix).solve(-r)
            lam = 1.0
            while True:
                f1, T1 = f + lam * step[:m], T + lam * step[m:]
                r1, nt1, e1, de1 = residual(f1, T1, frozen)
                new = float(np.linalg.norm(r1))
                if (np.isfinite(new) and new < norm * (1 - 1e-4 * lam)) or lam < 1.0 / 256:
                    break
                lam *= 0.5
            small = np.max(np.abs(lam * step[:m])) < tol_ and \
                np.max(np.abs(lam * step[m:])) < tol_ * max(abs(T1[0]), 1e-300)
            f, T, r, nt, e99, de, norm = f1, T1, r1, nt1, e1, de1, new
            if small and lam == 1.0:
                return f, T, nt, True
        return f, T, nt, False

    mult = 1.0 if start == 1 else 10.0
    f = -np.expm1(-eta / (0.2 * delta_eta))
    f[-1] = 1.0
    T = utau**2 * np.maximum(1 - eta / delta_eta, 0.0)
    if not laminar:
        frozen = mult * np.minimum(0.41 * utau * eta, 0.09 * utau * delta_eta)
        frozen = np.where(eta < delta_eta, frozen, 0.0)
        # Picard passes on the eddy viscosity bring either start into Newton's reach on the rule itself
        for _ in range(200):
            f, T, _, _ = newton(f, T, frozen, 1e-8)
            nt = residual(f, T, None)[1]
            change = float(np.max(np.abs(nt - frozen))) / max(float(np.max(nt)), 1.0)
            frozen = 0.5 * (frozen + nt)
            if change < 1e-3:
                break
    f, T, nt, ok = newton(f, T, None, tol)
    if not ok:
        raise NoSolution("Newton did not converge for the sink flow")
    if probe is not None:
        def integral(f):
            th = float(np.trapezoid(f * (1 - f), eta))
            return {"Re_theta": th, "H": float(np.trapezoid(1 - f, eta)) / th}

        try:
            r, _, e99, de = residual(f, T, None)
            step = factor(jacobian(f, T, None, e99, de)).solve(-r)
            worst = max(float(np.max(np.abs(step[:m]))) / top(f), float(np.max(np.abs(step[m:]))) / top(T))
            before, after = integral(f), integral(f + step[:m])
            probe.append(Direct(worst, {q: abs(after[q] - before[q]) for q in before}, before))
        except NoSolution:
            probe.append(Direct(math.inf, {}, {}))
    return eta, f, T, nt


def _sink(case, n, start, tol, source, utau, domain=1.0, probe=None):
    K = case["K"]
    delta_eta = case.get("delta", 0.02) / K                             # layer thickness in eta, for the start only
    X = case.get("X") or 3.0 * delta_eta
    for _ in range(30):
        trial = None if probe is None else []
        eta, f, T, nt = sink(K, utau, delta_eta, X, n, start, tol, case.get("laminar", False), source, trial)
        want = 3.0 * float(np.interp(0.99, f, eta))
        if case.get("X") or abs(want / X - 1) < 1e-3:
            break
        X = want
    else:
        raise NoSolution("the outer edge did not settle")
    if domain != 1.0:
        trial = None if probe is None else []
        eta, f, T, nt = sink(K, utau, delta_eta, domain * X, n, start, tol, case.get("laminar", False), source, trial)
    if probe is not None:
        probe.extend(trial)
    th = float(np.trapezoid(f * (1 - f), eta))
    return {"Re_theta": th, "H": float(np.trapezoid(1 - f, eta)) / th}, float(np.max(nt))


# ------------------------------------------------------------------------------------------------- free shear (2.3)

def jet_shoot(kind, S, xe, n, xmax, visc=None, amp=0.0):
    """jets and wakes from the axis: xi = t^2, RK4.  Rule: the variable is g = f^(1/2), which is smooth where f reaches
    zero: g' = -(S W (1 + a e^(-xi^2/2)))^(1/2) / (2 L), W = w/f.  visc: a constant N instead (exact-solution check).
    amp: the source factor 1 + amp e^(-xi^2/2) of the off-row cases (0 in the benchmark), or a function of xi that
    replaces the factor (manufactured solutions).  Returns (xi, f, N)."""
    t1 = np.linspace(0.0, 1.0, n + 1)
    t2 = np.linspace(1.0, math.sqrt(xmax if visc is not None else min(xmax, xe)), n + 1)     # f = 0 beyond the edge
    t = np.r_[t1, t2[1:]]
    y = np.zeros(len(t))
    N = np.zeros(len(t))
    dy = np.zeros(len(t))
    y[0] = 1.0
    I = 0.0

    def rhs(tt, v, I):
        xi = tt * tt
        f = max(v if visc is not None else v * v, 0.0)
        dI = 2 * tt * (f * xi if kind == "round_jet" else f)
        if tt == 0.0 or (visc is None and v <= 0.0):
            return 0.0, dI, 0.0
        W = 0.5 * I if kind == "plane_jet" else I / xi if kind == "round_jet" else xi       # the wakes: S eta f
        src = amp(xi) if callable(amp) else 1.0 + amp * math.exp(-0.5 * xi * xi)
        if visc is not None:
            return -2 * tt * S * W * f * src / visc, dI, visc
        L = KAPPA * max(xe * xe - xi * xi, 0.0) / (2 * xe)
        if kind.startswith("round"):                                 # axisymmetric: (r/r_b)^q, r_b the edge radius
            L *= min(xi / xe, 1.0) ** Q
        if L <= 0.0:
            return -1e30, dI, 0.0
        root_ = math.sqrt(max(S * W * src, 0.0))
        return -2 * tt * root_ / (2 * L), dI, L * root_ * v

    v = 1.0
    for i in range(len(t) - 1):
        h = t[i + 1] - t[i]
        a1, b1, n1 = rhs(t[i], v, I)
        a2, b2, _ = rhs(t[i] + h / 2, v + h / 2 * a1, I + h / 2 * b1)
        a3, b3, _ = rhs(t[i] + h / 2, v + h / 2 * a2, I + h / 2 * b2)
        a4, b4, _ = rhs(t[i] + h, v + h * a3, I + h * b3)
        N[i] = n1
        dy[i] = a1
        v = v + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        I = I + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        if visc is None and not v > 0.0:
            v = 0.0
        y[i + 1] = v
        if v == 0.0:
            break
    return t * t, (y if visc is not None else y * y), N, (t, y, dy)


def one_percent(nodes):
    """xi where f = 0.01 (g = 0.1), from the cubic Hermite interpolant of g in t."""
    t, g, dg = nodes
    j = int(np.argmax(g < 0.1))
    h = t[j] - t[j - 1]
    slope = dg[j] if dg[j] < 0 and g[j] > 0 else (g[j] - g[j - 1]) / h

    def cubic(u):
        u2, u3 = u * u, u * u * u
        return (g[j - 1] * (2 * u3 - 3 * u2 + 1) + h * dg[j - 1] * (u3 - 2 * u2 + u)
                + g[j] * (-2 * u3 + 3 * u2) + h * slope * (u3 - u2) - 0.1)

    u = bracket_root(cubic, 0.0, 1.0, xtol=1e-15)
    return float((t[j - 1] + u * h) ** 2)


def jet_eigen(kind, xe, n, xmax, tol, visc=None, amp=0.0):
    """S such that f(1) = 1/2 (f(1) falls as S grows)."""
    at1 = lambda S: jet_shoot(kind, S, xe, n, xmax, visc, amp)[1][n] - 0.5
    lo, hi = 1e-4, 1.0
    while at1(hi) > 0:
        hi *= 4
        if hi > 1e6:
            raise NoSolution("no spreading rate gives f(1) = 1/2")
    while at1(lo) < 0:
        lo /= 4
    return bracket_root(at1, lo, hi, xtol=1e-15, rtol=max(tol * 1e-3, 9e-16), maxiter=200)


def jet(kind, n, start=1, tol=1e-8, domain=1.0, amp=0.0):
    """page section 2.3: xi_e = 3 first, N = 0.3 kappa H(3+xi, 3-xi); then xi_e <- (xi_e + c xi_01)/2.  The first
    iterate solves the momentum equation with that N (ten times it for start 2); later ones with the rule."""
    xe, xmax = 3.0, 9.0 * domain
    n1 = n // 2
    mult = 1.0 if start == 1 else 10.0

    def first():
        def shoot(S):
            xi = np.linspace(0.0, 4.0, 2001)
            N = np.maximum(mult * 0.3 * KAPPA * np.maximum(9.0 - xi**2, 0.0) / 6.0, 1e-6)
            f, I = 1.0, 0.0
            h = xi[1] - xi[0]
            F = [1.0]
            for i in range(len(xi) - 1):
                x = xi[i]
                W = 0.5 * I if kind == "plane_jet" else (I / x if x > 0 else 0.0) if kind == "round_jet" else x
                f *= math.exp(-h * S * W / (0.5 * (N[i] + N[i + 1])))
                I += h * (f * x if kind == "round_jet" else f)
                F.append(f)
            return xi, np.array(F)
        S = bracket_root(lambda S: np.interp(1.0, *shoot(S)) - 0.5, 1e-6, 1e4)
        xi, f = shoot(S)
        return S, float(np.interp(0.01, f[::-1], xi[::-1]))

    _, x01 = first()
    xe = 0.5 * xe + 0.5 * C * x01
    for it in range(200):
        S = jet_eigen(kind, xe, n1, xmax, tol, amp=amp)
        xi, f, N, nodes = jet_shoot(kind, S, xe, n1, xmax, amp=amp)
        x01 = one_percent(nodes)
        step = 0.5 * (C * x01 - xe)
        if abs(step) < tol * xe:
            break
        xe += step
    else:
        raise NoSolution("the edge did not settle")
    return S, float(N.max()), xi, f, xe


def mixing_shoot(r, lo, hi, a, b, Fa, n, visc=None, source=None, sig_a=0.0):
    """(n f')' = -F f' across the turbulent span [a, b] with sigma = L f' (the square root of the stress):
    sigma' = -F/(2 L), f' = sigma/L, F' = f, from sigma = 0, f = r/(1-r) at a.  Returns [sigma(b), f(b) - 1/(1-r),
    F(0)] and the nodes.  visc: a constant viscosity instead of the rule (laminar check only): sig is then the stress
    visc f', sig_a its value at a, and lo, hi are unused."""
    out = []
    s, f, F = float(sig_a), float(r / (1 - r)), float(Fa)

    def rhs(x, sig, f, F):                                          # plain floats: this is the slow loop
        if visc is not None:
            return -F * sig / visc, sig / visc, f
        L = max(KAPPA * max(x - lo, 0.0) * max(hi - x, 0.0) / (hi - lo), 1e-12)
        s1, s2 = (0.0, 0.0) if source is None else (source[0](x), source[1](x))
        return -F / (2 * L) + s1, sig / L + s2, f

    F0 = None
    for x0, x1 in ((float(a), 0.0), (0.0, float(b))):
        half = n // 2
        h = (x1 - x0) / half
        for i in range(half):
            x = x0 + i * h
            out.append((x, s, f, F))
            a1, b1, c1 = rhs(x, s, f, F)
            a2, b2, c2 = rhs(x + h / 2, s + h / 2 * a1, f + h / 2 * b1, F + h / 2 * c1)
            a3, b3, c3 = rhs(x + h / 2, s + h / 2 * a2, f + h / 2 * b2, F + h / 2 * c2)
            a4, b4, c4 = rhs(x + h, s + h * a3, f + h * b3, F + h * c3)
            s = s + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
            f = f + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
            F = F + h / 6 * (c1 + 2 * c2 + 2 * c3 + c4)
        if F0 is None:
            F0 = F
    out.append((b, s, f, F))
    return np.array([s, f - 1 / (1 - r), F0]), np.array(out)


def mixing(r, n, start=1, tol=1e-8, source=None):
    """page section 2.3: first iterate U* = (1 + tanh(eta/(0.08 L)))/2, L = 1.5 (1-r)/(1+r); the edges are then those
    of the current solution.  The second start's ten times nu_t does not enter an edge, so both starts give one
    iteration."""
    scale = 0.08 * 1.5 * (1 - r) / (1 + r)
    half = scale * math.atanh(0.98)
    lo, hi = -C * half, C * half
    a, b = 0.8 * lo, 0.8 * hi
    z = np.array([a, b, a * (r / (1 - r) + 0.25)])
    for it in range(400):
        def res(z):
            if not (lo < z[0] < 0 < z[1] < hi):
                return np.full(3, 1e3)
            return mixing_shoot(r, lo, hi, z[0], z[1], z[2], n, source=source)[0]
        sol = root(res, z, method="hybr", options=dict(xtol=tol * 1e-2))
        if np.max(np.abs(res(sol.x))) > 1e-7:
            trial = [np.array([u * lo, v * hi, u * lo * (r / (1 - r) + w)]) for u in (0.9, 0.6, 0.35)
                     for v in (0.9, 0.6, 0.35) for w in (0.05, 0.25, 0.5)]
            for guess in trial:
                sol = root(res, guess, method="hybr", options=dict(xtol=tol * 1e-2))
                if np.max(np.abs(res(sol.x))) <= 1e-7:
                    break
            else:
                raise NoSolution("the two-point problem of the mixing layer did not converge")
        z = sol.x
        y = mixing_shoot(r, lo, hi, z[0], z[1], z[2], n, source=source)[1]
        eta, sig, f = y[:, 0], y[:, 1], y[:, 2]
        U = f - r / (1 - r)
        at = lambda v: float(np.interp(v, U, eta))
        mid, p1, p99 = at(0.5), at(0.01), at(0.99)
        lo1, hi1 = mid + C * (p1 - mid), mid + C * (p99 - mid)
        width = at(0.9) - at(0.1)
        S = (1 + r) / (2 * (1 - r)) * width
        if abs(lo1 - lo) + abs(hi1 - hi) < tol * (hi - lo):
            break
        lo, hi = 0.5 * (lo + lo1), 0.5 * (hi + hi1)
        z = np.array([max(min(z[0], -1e-6), 0.98 * lo), min(max(z[1], 1e-6), 0.98 * hi), z[2]])
    else:
        raise NoSolution("the edges did not settle")
    L = KAPPA * np.maximum(eta - lo, 0) * np.maximum(hi - eta, 0) / (hi - lo)
    return S, float(np.max(L * np.maximum(sig, 0)) / width), eta, f, (lo, hi)


def mixing_laminar(r, visc, X, n, tol=1e-12):
    """S of the mixing layer with a constant viscosity on [-X, X], by this solver's own integrator and definition of
    S (section 8 check 1; no part of the rule).  Unknowns: the stress and F at -X."""
    f0, f1 = r / (1 - r), 1 / (1 - r)

    def res(z):
        y = mixing_shoot(r, None, None, -X, X, z[1], n, visc=visc, sig_a=math.exp(z[0]))[0]
        return [y[1], y[2]]

    low = max(f0, 0.05)
    guess = [math.log(visc * math.sqrt((f0 + f1) / (4 * math.pi * visc))) - low * X * X / (2 * visc),
             -X * f0 - 0.01]
    sol = root(res, guess, method="hybr", options=dict(xtol=tol))
    if np.max(np.abs(res(sol.x))) > 1e-8:
        raise NoSolution("the laminar mixing layer did not converge")
    y = mixing_shoot(r, None, None, -X, X, sol.x[1], n, visc=visc, sig_a=math.exp(sol.x[0]))[1]
    eta, U = y[:, 0], y[:, 2] - f0
    return (1 + r) / (2 * (1 - r)) * float(np.interp(0.9, U, eta) - np.interp(0.1, U, eta))


# --------------------------------------------------------------------------------------------------------- one solution

def solve(case, n, start=1, tol=1e-8, source=None, domain=1.0, probe=None):
    """({quantity: value}, largest nu_t/nu, or nu_t/(U_s L) in free shear) on n intervals.  `case`: the flow's inputs
    (names as in v1_cases.json), with 'utau' as the start's friction velocity.  probe: a list that receives, for a wall
    flow, the state for the correction test (Probe)."""
    f = case["flow"]
    ut = case.get("utau", 0.05)
    ut = math.sqrt(float(np.mean(np.square(ut))))
    if f == "channel":
        return _channel(case, n, start, tol, source, probe)
    if f in ("pipe", "open_channel", "rotating_channel", "rotating_pipe"):
        return _driven(case, n, start, tol, source, ut, probe)
    if f == "couette":
        return _couette(case, n, start, tol, source, ut, probe)
    if f in ("cp_kkh", "cp_cpqs"):
        return _cp_given_G(case, n, start, tol, source, ut, probe)
    if f == "cp_flowrate":
        return _cp_flowrate(case, n, start, tol, source, ut, probe)
    if f == "cp_cheng":
        return _cp_cheng(case, n, start, tol, source, ut, probe)
    if f in ("annulus", "curved_channel"):
        return _annular(case, n, start, tol, source, ut, probe)
    if f in ("compressible_channel", "compressible_pipe"):
        return _compressible(case, n, start, tol, source, ut, probe)
    if f == "sink":
        return _sink(case, n, start, tol, source, ut, domain, probe)
    if f in ("plane_jet", "round_jet", "plane_wake", "round_wake"):
        S, nt, *_ = jet(f, n, start, tol, domain, case.get("source_amplitude", 0.0))
        return {"S": S}, nt
    if f == "mixing_layer":
        S, nt, *_ = mixing(case["r"], n, start, tol)
        return {"S": S}, nt
    if f == "injection":
        raise NotRun("injection/suction is held back for the final check (SPEC section 9)")
    raise ValueError(f)


# ------------------------------------------------------------------------------- records for tools/b1d_adapter.py

FREE = ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_layer")


def attempt(case, n, start, tol, domain=1.0, probe=None):
    """(outputs, nu_t ratio, None), or (None, None, why) after a named numerical failure on this grid.  Anything else
    (a programming error, a held-back flow, a fault of the machine) is raised and is no status."""
    try:
        return (*solve(case, n, start, tol, domain=domain, probe=probe), None)
    except (NoSolution, np.linalg.LinAlgError) as e:
        return None, None, f"{type(e).__name__}: {e}"


def finer_grids(levels, done, quantities, limits, case, start, tol, fine, failures, probes=None):
    """SPEC section 4: after an accepted pair solve on to at least `fine` intervals, whatever the pair says.  Returns
    {quantity: dict(start, grids, values (None: that grid failed), labels)}.  A label compares a later grid with the
    accepted (scored) value and never changes a status.  failures: {n: why} of every grid that failed, kept in the
    record."""
    if done:
        n = levels[-1][0]
        while n < fine:
            n *= 2
            out_n, nt, why = attempt(case, n, start, tol, probe=_keep(probes, n))
            levels.append((n, out_n, nt))
            if why:
                failures[n] = why
    out = {}
    for q in quantities:
        labels = []
        if q in done:
            accepted_n, value = done[q][1][0], done[q][1][1][q]
            later = [lv[1] for lv in levels if lv[0] > accepted_n]
            if any(v is None for v in later):
                labels.append(FAILED)
            if any(v is not None and abs(v[q] - value) > limits[q](v[q]) for v in later):
                labels.append(MOVED)
        out[q] = dict(start=start, grids=[lv[0] for lv in levels],
                      values=[None if lv[1] is None else lv[1][q] for lv in levels], labels=labels)
        if failures:
            out[q]["failures"] = [f"{k} intervals: {v}" for k, v in sorted(failures.items())]
    return out


def _keep(probes, key):
    """the list that receives the state of the solve `key`, or None when no correction is wanted."""
    if probes is None:
        return None
    probes[key] = []
    return probes[key]


def _start_record(case, start, quantities, limits, nmax=N_MAX, tol=1e-8, n0=N0, fine=FINE_N, newton=None, failed_checks=None):
    """one start by SPEC section 4 steps 2 and 3, for every wanted quantity: ({quantity: start record},
    {quantity: its finer grids}).  newton: a dict that receives {quantity: [(correction, change of the quantity in
    step-2 limits) of every converged solve of the accepted grids, their check solves and the finer grids]}.
    failed: a list that receives every check solve that failed to iterate."""
    f = case["flow"]
    free, is_sink = f in FREE, f == "sink"
    base = dict(start=start, iteration_converged=True, tol=tol, tol_tight=tol / 10)
    probes = None if newton is None or free else {}       # held rows are wall rows
    levels, done, failures, n = [], {}, {}, n0
    checks = []                                           # every failed check solve, printed with the row
    tight, wide, no_coarse = {}, {}, set()

    def check(m, v_n):
        """the check solves of grid m, each run once: (why the domain solve failed, why the tighter one did)."""
        if free and m not in wide:
            wide[m] = (attempt(case, m, start, tol, domain=2.0) if f != "mixing_layer" else (v_n, None, None))
            if wide[m][2]:
                checks.append(f"{m} intervals, doubled domain: {wide[m][2]}")
        if m not in tight:
            tight[m] = attempt(case, m, start, tol / 10, probe=_keep(probes, (m, "tight")))
            if tight[m][2]:
                checks.append(f"{m} intervals, tighter tolerance (step 3): {tight[m][2]}")
        if is_sink and m not in wide:
            wide[m] = attempt(case, 2 * m, start, tol, domain=2.0, probe=_keep(probes, (m, "domain")))
            if wide[m][2]:
                checks.append(f"{m} intervals, doubled domain on {2 * m}: {wide[m][2]}")
        return (wide[m][2] if m in wide else None), tight[m][2]

    refused = None                                        # the last grid met step 2 but a check solve failed
    while n <= nmax:
        out_n, nt, why = attempt(case, n, start, tol, probe=_keep(probes, n))
        levels.append((n, out_n, nt))
        refused = None
        if why:
            failures[n] = why
        if len(levels) > 1 and levels[-1][1] and levels[-2][1] and levels[-2][0] not in no_coarse:
            a, b = levels[-2], levels[-1]
            met = [q for q in quantities if q not in done and abs(b[1][q] - a[1][q]) <= limits[q](b[1][q])]
            if met:
                no_domain, no_tight = check(b[0], b[1])
                if no_domain:                             # not even the coarse half of the next pair
                    no_coarse.add(b[0])
                if no_domain or no_tight:
                    refused = no_domain or no_tight
                else:
                    for q in met:
                        done[q] = (a, b)
        if len(done) == len(quantities):
            break
        n *= 2
    pairs_levels = list(levels)                                  # the levels of steps 2 and 3; finer ones only print
    notes = [f"{k} intervals: {v}" for k, v in failures.items()]        # of steps 2 and 3 only
    finer = finer_grids(levels, done, quantities, limits, case, start, tol, fine, failures, probes)
    later = levels[len(pairs_levels):]
    levels = pairs_levels
    if failed_checks is not None:
        failed_checks += [f"start {start}, {x}" for x in checks]
    for q in quantities:
        if checks:
            finer[q]["failures"] = finer[q].get("failures", []) + checks
    out = {}
    for q in quantities:
        r = dict(base)
        pair = done.get(q)
        finished = pair is not None
        if pair is None and not refused and len(levels) > 1 and levels[-1][1] and levels[-2][1]:
            pair = (levels[-2], levels[-1])                      # step 2 (or 3) not met: recorded as it stands
        if pair is None:
            r = dict(start=start, iteration_converged=False, grid=levels[-1][0],
                     attempts=(notes + checks) or ["no two successive grids solved"])
        else:
            a, b = pair
            r.update(grids=[a[0], b[0]], values=[a[1][q], b[1][q]], nut_max=b[2])
        failed = None
        if free and r["iteration_converged"]:
            v = r["values"][1]
            m = r["grids"][1]
            if m not in wide:                                    # an unaccepted pair still has its domain solve
                wide[m] = (attempt(case, m, start, tol, domain=2.0) if f != "mixing_layer" else ({q: v}, None, None))
            failed = wide[m][2]
            if not failed:
                r.update(ambient_sequence=[v, v], domain_sequence=[v, wide[m][0][q]])
        if free and not r["iteration_converged"]:
            r.pop("tol", None)
        if finished:
            m = r["grids"][1]
            r["value_tight"] = tight[m][0][q]
        if is_sink:
            r.update(ambient_sequence=None,
                     ambient_null=dict(reason="version 1 carries no transported quantity", k=None, omega=None))
            if finished:
                here = pair[1][1]
                r["domain_sequence"] = [dict(Re_theta=here["Re_theta"], H=here["H"]), wide[r["grids"][1]][0]]
        if failed:                                   # a solve the procedure needs failed: the start is unconverged
            kept = {k: r[k] for k in ("ambient_sequence", "ambient_null") if k in r}
            r = dict(start=start, iteration_converged=False, grid=r["grids"][1], attempts=[failed], **kept)
        out[q] = r
        if probes is not None:
            keys = []
            if "grids" in r:                             # the accepted pair (or the recorded one) and its checks
                keys = [r["grids"][0], r["grids"][1], (r["grids"][1], "tight"), (r["grids"][1], "domain")]
                keys += [lv[0] for lv in later]
                keys += [lv[0] for lv in levels if lv[0] > r["grids"][1]]
            found = []
            for key in dict.fromkeys(keys):
                if probes.get(key):                      # empty: that solve did not converge or was not run
                    if not isinstance(probes[key][-1], tuple):
                        probes[key].append(probes[key][-1].measure())
                    worst, shift, value = probes[key][-1]
                    found.append((worst, shift[q] / limits[q](value[q]) if q in shift else math.inf))
            newton[q] = found
    return out, finer


def _held_fields(found):
    """{"newton_correction": ..., "newton_shift": ...} of one quantity from both starts' solves: the largest
    correction, and the largest change of the quantity it makes, in step-2 limits (of the flagged solves if any is
    above HELD_ABOVE, else of all); inf is written "inf"."""
    if not found:
        return {}
    text = lambda v: float(v) if math.isfinite(v) else "inf"
    high = [s for w, s in found if w > HELD_ABOVE]
    return dict(newton_correction=text(max(w for w, _ in found)),
                newton_shift=text(max(high or [s for _, s in found])))


def records(case, quantities, limits, beside=None, **kw):
    """{quantity: {"starts": [start 1, start 2]}} for one case, in the scorer's format.  beside: a dict that receives
    what the scorer has no field for, {quantity: {"finer_grids": [start 1, start 2], "gap_mean": value,
    "newton_correction": largest, "newton_shift": its change of the quantity in step-2 limits, "failed_checks":
    [every check solve that failed to iterate]}}."""
    one, two = ({}, {}) if beside is not None else (None, None)
    failed = []
    a, fa = _start_record(case, 1, quantities, limits, newton=one, failed_checks=failed, **kw)
    b, fb = _start_record(case, 2, quantities, limits, newton=two, failed_checks=failed, **kw)
    if beside is not None:
        for q in quantities:
            beside[q] = dict(finer_grids=[fa[q], fb[q]], failed_checks=list(failed),
                             **_held_fields(one.get(q, []) + two.get(q, [])))
            if case["flow"] == "curved_channel":
                if "grids" not in a[q]:
                    beside[q]["gap_mean_failed"] = "start 1 has no grid to solve it on"
                    continue
                out, _, why = attempt(dict(case, bulk="gap"), a[q]["grids"][1], 1, kw.get("tol", 1e-8))
                if why:
                    beside[q]["gap_mean_failed"] = why
                else:
                    beside[q]["gap_mean"] = out[q]
    return {q: {"starts": [a[q], b[q]]} for q in quantities}


def cannot_run():
    """the two starts of a flow with no defined form."""
    return {"starts": [dict(start=k, iteration_converged=False, cannot_run=NO_FORM) for k in (1, 2)]}
