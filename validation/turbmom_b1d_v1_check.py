#!/usr/bin/env python3
"""Is the version 1 solver (src/turbmom/b1d_v1.py) right?  SPEC section 8, on cases that are not benchmark rows.

  A. laminar (or prescribed-viscosity) exact solutions, within 0.01 %; the mixing layer has no closed form and is
     compared with a NUMERICAL reference (accepted by the judge as such)
  B. manufactured solutions of the rule's equations, with the observed order of accuracy
  C. both starts, steps 2 and 3, and the records as the frozen scorer reads them
  D. the independent second code (validation/turbmom_b1d_v1_second.py, written without reading the first)
  E. Corenflos form on both sides of its no-solution band (four starts, three grids, against the second code), and
     that the mixing layer converges at r = 0.02 and 0.8

Agreement between solutions is printed; no distance from data.  Injection/suction is not solved (held back), rough
walls have no form.  The curved channel uses tau = a + b/r^2 (judge, b1d_version1_statement_gate_rev2.md) and holds
the r-weighted mean of the velocity at 1 (SPEC section 4).
    python validation/turbmom_b1d_v1_check.py            all parts, 4 processes -> stdout
"""
from __future__ import annotations

import json
import math
import os
import sys
from multiprocessing import Pool
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import numpy as np                                                                                    # noqa: E402
from scipy.integrate import quad, solve_ivp                                                           # noqa: E402
from scipy.optimize import brentq, root                                                               # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools"), str(ROOT / "validation")]
from turbmom import b1d_v1 as V                                                                       # noqa: E402
from verify_logs import machine_class                                                                 # noqa: E402

CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/v1_cases.json").read_text())["cases"]
# every off-row record of the solver at commit 6da42297, before the check-solve and correction changes
BEFORE = ROOT / "reports/turbmom_ops/b1d/v1_records_before_check_solves.json"
# the machine class (verify_logs.machine_class) they were made on.  Rounding differs between classes, so bit equality
# can be tested on this one only; on another, every number must agree within AWAY of the step-2 limit and all else exactly.
BEFORE_CLASS = "x86v4-skylakex"
AWAY = 0.1
Q_ = lambda f, a, b: quad(f, a, b, epsabs=1e-14, epsrel=1e-13, limit=400)[0]


def case(name):
    c = dict(CASES[name])
    if name.startswith("mixing"):
        c["flow"] = "mixing_layer"
    return c


def guess(name):
    """friction velocity of the starting guess for an off-row case (any reasonable value: C shows both starts)."""
    return dict(case(name), utau=0.05)


def away(fresh, stored):
    """(largest difference of two records' numbers in units of the step-2 limit, 1e-3 of the stored value; whether
    everything else, structure, words, flags and grids, is equal)."""
    if isinstance(fresh, float) and isinstance(stored, float):
        if fresh == stored:
            return 0.0, True
        x = abs(fresh - stored) / max(1e-3 * abs(stored), 1e-300)
        return (x, True) if math.isfinite(x) else (math.inf, False)
    if isinstance(stored, dict) and isinstance(fresh, dict) and fresh.keys() == stored.keys():
        parts = [away(fresh[k], stored[k]) for k in stored]
    elif isinstance(stored, list) and isinstance(fresh, list) and len(fresh) == len(stored):
        parts = [away(a, b) for a, b in zip(fresh, stored)]
    else:
        return 0.0, type(fresh) is type(stored) and fresh == stored
    return max((x for x, _ in parts), default=0.0), all(ok for _, ok in parts)


# --------------------------------------------------------------------------------------------------- A. exact solutions

def exact_laminar(name):
    c = case(name)
    f = c["flow"]
    if f == "channel":
        return {"Ub_plus": c["Re_tau"] / 3}
    if f == "pipe":
        tw = 8.0 / c["Re_b"]
        return {"Ub_plus": 1 / math.sqrt(tw), "lambda": 64 / c["Re_b"]}
    if f == "rotating_pipe":
        return {"lambda": 64 / c["Re_b"]}
    if f in ("open_channel", "rotating_channel"):
        nu = 1 / c["Re_b"]
        tw = 3 * nu
        if f == "open_channel":
            return {"Ub_plus": 1 / math.sqrt(tw)}
        return {"Retau_unstable": math.sqrt(tw) / nu, "Retau_stable": math.sqrt(tw) / nu}
    if f == "couette":
        return {"Cf": 2 / c["Re_c"]}
    if f == "cp_kkh":
        nu, G = 1 / c["Re_w"], c["P"]
        return {"Retau_fixed": math.sqrt(abs(G + nu / 2)) / nu, "Retau_moving": math.sqrt(abs(nu / 2 - G)) / nu}
    if f == "cp_cpqs":
        nu = 1 / c["Re"]
        return {"Retau_fpg": math.sqrt(abs(nu + c["P"])) / nu}
    if f == "cp_flowrate":
        nu, w = 1 / c["Re_q"], c["Re_w"] / c["Re_q"]
        G = 12 * nu * (1 - w / 2)
        t1 = G / 2 - w * nu
        return {"Retau_moving": math.sqrt(abs(t1)) * 0.5 / nu, "Retau_fixed": math.sqrt(abs(t1 - G)) * 0.5 / nu}
    if f == "cp_cheng":
        return {"Retau_top": math.sqrt(6 * c["Re"] / math.sqrt(10.0))}
    if f == "curved_channel":
        ri, ro, nu = c["R"] - 0.5, c["R"] + 0.5, 1 / c["Re_b"]
        lr = lambda r: r * math.log(r)
        mean = [quad(lambda r: u(r) * r, ri, ro)[0] for u in (lambda r: lr(r) / nu, lambda r: -1 / (2 * nu * r),
                                                              lambda r: r)]
        rows = [[lr(r) / nu, -1 / (2 * nu * r), r] for r in (ri, ro)] + [mean]
        a, b, _ = np.linalg.solve(np.array(rows), [0, 0, 0.5 * (ro**2 - ri**2)])
        return {"Cf_convex": 2 * abs(a + b / ri**2), "Cf_concave": 2 * abs(a + b / ro**2)}
    if f == "annulus":
        ri = c["alpha"] / (1 - c["alpha"])
        ro, nu = ri + 1, 1 / c["R_b"]
        log = math.log(ro / ri)
        G = 8 * nu / (ro**2 + ri**2 - (ro**2 - ri**2) / log)
        du = lambda r: G / (4 * nu) * (-2 * r + (ro**2 - ri**2) / (r * log))
        return {"Cf_inner": 2 * nu * abs(du(ri)), "Cf_outer": 2 * nu * abs(du(ro))}
    raise ValueError(f)


def exact_compressible(c):
    """constant viscosity: U+ = y - y^2/(2 D), the temperature from the energy equation by a tight ODE solve."""
    pipe = c["flow"] == "compressible_pipe"
    U = lambda y, D: y - y * y / (2 * D)

    def state(D):
        w = lambda y: 1 - y / D if pipe else 1.0
        work = lambda y: Q_(lambda s: U(s, D) * w(s), y, D)
        ub = D / 3
        for _ in range(60):
            cp = 1 / (0.4 * (c["M"] / ub) ** 2)

            def rhs(y, T):
                q = (2.0 if pipe else 1.0) / D * work(y) / w(y) if w(y) > 0 else 0.0
                return [(q - U(y, D) * (1 - y / D)) / (cp / c["Pr"])]

            sol = solve_ivp(rhs, (0, D), [1.0], rtol=1e-11, atol=1e-13, dense_output=True)
            rho = lambda y: 1 / sol.sol(y)[0]
            area = Q_(w, 0, D)
            flux, rb = Q_(lambda y: rho(y) * U(y, D) * w(y), 0, D) / area, Q_(lambda y: rho(y) * w(y), 0, D) / area
            if abs(flux / rb - ub) < 1e-10 * ub:
                break
            ub = flux / rb
        return flux, rb, flux / rb

    D = brentq(lambda D: 2 * D * state(D)[0] - c["Re_b"], c["Re_b"] ** 0.5, 3 * c["Re_b"] ** 0.5, xtol=1e-9)
    _, rb, ub = state(D)
    return {"Cf": 2 / (rb * ub**2)}


def part_a(name):
    rule = V.length
    V.length = lambda d, dplus, that, ratio=1.0, damp_that=None: np.zeros_like(d)
    try:
        lines, c = [], guess(name)
        if c["flow"].startswith("compressible"):
            c["const_mu"] = True
            exact = exact_compressible(c)
            c["utau"] = 0.06
        elif c["flow"] == "sink":
            K = c["K"]
            shift = math.atanh(math.sqrt(2 / 3))
            f = lambda e: 3 * math.tanh(e * math.sqrt(K / 2) + shift) ** 2 - 2
            th = Q_(lambda e: f(e) * (1 - f(e)), 0, 4e4)
            exact = {"Re_theta": th, "H": Q_(lambda e: 1 - f(e), 0, 4e4) / th}
            slope = 6 * math.sqrt(2 / 3) * (1 / 3) * math.sqrt(K / 2)
            c.update(laminar=True, utau=math.sqrt(slope), delta=2000 * K)
        else:
            exact = exact_laminar(name)
            if name == "curved_channel":
                c["utau"] = math.sqrt(exact["Cf_convex"] / 2)
            if name == "pipe_high":
                c["utau"] = math.sqrt(8.0 / c["Re_b"])
        got = V.solve(c, 3200 if c["flow"] == "sink" else 1600)[0]
        for q, e in exact.items():
            err = abs(got[q] / e - 1)
            lines.append(f"A {name:22s} {q:15s} exact {e:.8g}  computed {got[q]:.8g}  err {err:.1e}  "
                         f"{'PASS' if err < 1e-4 else 'FAIL'}")
        return lines
    finally:
        V.length = rule


def part_a_free(kind):
    N = 0.02
    exact = dict(plane_jet=4 * math.acosh(math.sqrt(2)) ** 2, round_jet=8 * (math.sqrt(2) - 1),
                 plane_wake=2 * math.log(2), round_wake=2 * math.log(2))[kind] * N
    got = V.jet_eigen(kind, 3.0, 800, 25.0, 1e-8, visc=N)
    err = abs(got / exact - 1)
    return [f"A {kind:22s} {'S, constant N':15s} exact {exact:.8g}  computed {got:.8g}  err {err:.1e}  "
            f"{'PASS' if err < 1e-4 else 'FAIL'}"]


def part_a_mixing():
    """constant viscosity, -F f' = N f'': no closed form.  Reference by another method: scipy DOP853 integrated
    outwards from eta = 0 (the solver integrates with fixed-step RK4 from the lower end), at two tolerances."""
    r, N, X = 0.3, 4e-4, 0.2
    f0, f1 = r / (1 - r), 1 / (1 - r)

    def reference(rtol):
        def ends(z, side, dense=False):
            return solve_ivp(lambda x, y: [y[1], -y[2] * y[1] / N, y[0]], (0, side * X), [z[0], z[1], 0.0],
                             method="DOP853", rtol=rtol, atol=1e-30, dense_output=dense)

        def res(z):
            return [ends(z, -1).y[0, -1] - f0, ends(z, 1).y[0, -1] - f1]

        um = 0.5 * (f0 + f1)
        sol = root(res, [um, math.sqrt(um / (2 * math.pi * N))], method="hybr", options=dict(xtol=rtol))
        low, up = ends(sol.x, -1, True), ends(sol.x, 1, True)
        f = lambda x: (up if x >= 0 else low).sol(x)[0]
        at = lambda v: brentq(lambda x: f(x) - f0 - v, -X, X, xtol=1e-15)
        return (1 + r) / (2 * (1 - r)) * (at(0.9) - at(0.1)), max(map(abs, res(sol.x)))

    (S1, e1), (S2, e2) = reference(1e-12), reference(3e-14)
    got = V.mixing_laminar(r, N, X, 3200)
    err = abs(got / S2 - 1)
    good = err < 1e-4 and abs(S1 / S2 - 1) < 1e-8 and max(e1, e2) < 1e-8
    return [f"A {'mixing_r03':22s} {'S, constant N':15s} numerical reference {S2:.8g} (two tolerances differ "
            f"{abs(S1 / S2 - 1):.0e})  computed {got:.8g}  err {err:.1e}  {'PASS' if good else 'FAIL'}"]


# ----------------------------------------------------------------------------------------------- B. manufactured

def order_line(name, label, values, exact):
    """values on n, 2n, 4n: errors against the manufactured value and the observed order of the last pair."""
    errs = [abs(v / exact - 1) for v in values]
    order = math.log2(errs[1] / errs[2]) if errs[2] > 0 and errs[1] > 0 else float("inf")
    good = errs[2] < 1e-4 and (order > 1.8 or errs[2] < 1e-9)
    return (f"B {name:22s} {label:15s} errors {errs[0]:.1e} {errs[1]:.1e} {errs[2]:.1e}  order {order:5.2f}  "
            f"{'PASS' if good else 'FAIL'}")


def stress_of(S, nu, d, ut, that, ratio=1.0):
    l = V.length(d, d * ut / nu, that, ratio)
    return (nu + l * l * np.abs(S)) * S


def rule_shear(d, tau, tw, nu, ratio=1.0):
    """the rule's strain at distance d from a wall of stress magnitude tw, where the stress is tau (no solver code
    but the rule's own two formulas)."""
    l = V.length(d, d * np.sqrt(tw) / nu, np.abs(tau) / tw, ratio)
    return V.shear(tau, nu, l * l)


def region_integral(f, depth):
    """adaptive quadrature over one wall region, split where the strain turns over (near wall and far end)."""
    cuts = [0.0] + [depth * x for x in (1e-3, 1e-2, 0.1, 0.5, 0.9, 0.99, 0.999)] + [depth]
    return sum(quad(f, a, b, epsabs=1e-13, epsrel=1e-12, limit=400)[0] for a, b in zip(cuts, cuts[1:]))


def manufactured(name):
    """(case, {quantity: exact}, source).  The constants are those of the rule's own solution found by adaptive
    quadrature; the manufactured strain is that solution plus a smooth term p that changes none of the constraints;
    the source is the added stress that makes it solve the momentum equation."""
    c = guess(name)
    f = c["flow"]
    eps = 0.1
    if f in ("channel", "pipe", "open_channel", "rotating_channel", "rotating_pipe", "couette", "cp_cheng"):
        pipe = f in ("pipe", "rotating_pipe")
        if f == "channel":
            nu = 1 / c["Re_tau"]
        elif f == "couette":
            nu = 1 / c["Re_c"]
        elif f == "cp_cheng":
            nu = 1 / c["Re"]
        else:
            nu = (2 if pipe else 1) / c["Re_b"]
        H = 2.0 if f == "cp_cheng" else 1.0
        tau = lambda d, tw: tw + 0 * d if f == "couette" else tw * (1 - d / H)
        ratio = (lambda d: 1 - d) if pipe else (lambda d: 1.0)
        S = lambda d, tw: rule_shear(d, tau(d, tw), tw, nu, ratio(d))
        w = (lambda d: (1 - d) ** 2) if pipe else (lambda d: 1 - d)
        if f == "channel":
            tw = 1.0
        elif f == "couette":
            tw = brentq(lambda t: region_integral(lambda d: S(d, t), 1.0) - 1, 2e-4, 0.05, xtol=1e-15)
        elif f == "cp_cheng":
            def reynolds(t):
                top = region_integral(lambda d: S(d, t), 2.0)
                whole = region_integral(lambda d: S(d, t) * (2 - d), 2.0)
                return math.hypot(0.5 * top / nu, 0.5 * (whole - top) / nu)
            tw = brentq(lambda t: reynolds(t) - c["Re"], 3e-4, 0.05, xtol=1e-15)
        else:
            tw = brentq(lambda t: region_integral(lambda d: S(d, t) * w(d), 1.0) - 1, 2e-4, 0.05, xtol=1e-15)
        # p with no contribution to the constraint: orthogonal to 1 (couette), to 1 and 2 - d (cheng), to w (bulk)
        if f == "couette":
            p = lambda d: np.cos(math.pi * d)
        elif f == "cp_cheng":
            p = lambda d: np.cos(math.pi * d)
        elif f == "channel":
            p = lambda d: np.cos(math.pi * d)
        else:
            p1, p2 = (lambda d: np.cos(math.pi * d)), (lambda d: np.cos(3 * math.pi * d))
            k = Q_(lambda d: p1(d) * w(d), 0, 1) / Q_(lambda d: p2(d) * w(d), 0, 1)
            p = lambda d: p1(d) - k * p2(d)
        ut = math.sqrt(tw)
        if f == "channel":
            ref = region_integral(lambda d: S(d, tw) * (1 - d), 1.0)
            exact = {"Ub_plus": ref + eps * Q_(lambda d: p(d) * (1 - d), 0, 1)}
        else:
            exact = {"couette": {"Cf": 2 * tw}, "cp_cheng": {"Retau_top": ut / nu}, "rotating_pipe": {"lambda": 8 * tw},
                     "pipe": {"Ub_plus": 1 / ut, "lambda": 8 * tw}, "open_channel": {"Ub_plus": 1 / ut},
                     "rotating_channel": {"Retau_unstable": ut / nu}}[f]

        def source(d):
            d = np.asarray(d, float)
            return stress_of(S(d, tw) + eps * p(d), nu, d, ut, np.abs(tau(d, tw)) / tw, ratio(d)) - tau(d, tw)

        return dict(c, utau=ut), exact, source
    if f in ("cp_kkh", "cp_cpqs", "cp_flowrate"):
        H = 1.0 if f == "cp_flowrate" else 2.0
        nu = 1 / c["Re_q" if f == "cp_flowrate" else "Re_w" if f == "cp_kkh" else "Re"]

        def regions(t1, G):
            t2 = t1 - G * H
            z = t1 / G if t1 * t2 < 0 else H / 2
            return t2, z, ((z, t1, lambda d: d), (H - z, t2, lambda d: H - d))

        def integrals(t1, G):
            dU = moment = 0.0
            for depth, tw, to_y in regions(t1, G)[2]:
                s = lambda d: rule_shear(d, t1 - G * to_y(d), abs(tw), nu)
                dU += region_integral(s, depth)
                moment += region_integral(lambda d: s(d) * (H - to_y(d)), depth)
            return dU, moment

        if f == "cp_flowrate":
            w = c["Re_w"] / c["Re_q"]
            start = V.solve(c, 400)[0]
            x0 = [-(start["Retau_moving"] * 2 * nu) ** 2, None]
            t1_0 = (start["Retau_moving"] * 2 * nu) ** 2
            t2_0 = -((start["Retau_fixed"] * 2 * nu) ** 2)

            def res(x):
                dU, mom = integrals(x[0], x[0] - x[1])
                return [w + dU, w + mom - 1]

            del x0
            sol = None
            for s1 in (1, -1):
                trial = root(res, [s1 * t1_0, t2_0], tol=1e-13)
                if max(map(abs, res(trial.x))) < 1e-9:
                    sol = trial.x
                    break
            t1, G = sol[0], sol[0] - sol[1]
        else:
            G = c["P"]
            rise = 1.0 if f == "cp_kkh" else 2.0
            start = V.solve(c, 400)[0]
            mag = ((start["Retau_fixed" if f == "cp_kkh" else "Retau_fpg"]) * nu) ** 2
            t1 = brentq(lambda t: integrals(t, G)[0] - rise, 0.8 * mag, 1.2 * mag, xtol=1e-16)
        t2, z, _ = regions(t1, G)
        amp = 0.02 * max(abs(t1), abs(t2)) ** 0.5 / H
        p = lambda y: amp * np.cos(2 * math.pi * y / H) / eps

        def source(y):
            y = np.asarray(y, float)
            tw, d = np.where(y <= z, abs(t1), abs(t2)), np.where(y <= z, y, H - y)
            tau = t1 - G * y
            S = rule_shear(d, tau, tw, nu) + eps * p(y)
            return stress_of(S, nu, d, np.sqrt(tw), np.abs(tau) / tw) - tau

        ret = lambda t, k=1.0: math.sqrt(abs(t)) * k / nu
        exact = ({"Retau_fixed": ret(t1), "Retau_moving": ret(t2)} if f == "cp_kkh" else {"Retau_fpg": ret(t1)}
                 if f == "cp_cpqs" else {"Retau_moving": ret(t1, 0.5), "Retau_fixed": ret(t2, 0.5)})
        return c, exact, source
    if f == "curved_channel":
        ri, ro, nu = c["R"] - 0.5, c["R"] + 0.5, 1 / c["Re_b"]
        M = np.array([[1.0, ri**-2], [1.0, ro**-2]])

        def parts(x):
            a, b = np.linalg.solve(M, [x[0], -x[1]])
            r0 = math.sqrt(-b / a)
            tau = lambda r: a + b / r**2
            return tau, r0, ((r0 - ri, x[0], lambda d: ri + d), (ro - r0, x[1], lambda d: ro - d))

        def res(x):
            tau, _, regs = parts(x)
            noslip = mean = 0.0
            for depth, tw, to_r in regs:
                s = lambda d: rule_shear(d, tau(to_r(d)), tw, nu)
                noslip += region_integral(lambda d: s(d) / to_r(d), depth)
                mean -= region_integral(lambda d: s(d) * to_r(d) ** 2, depth) / 3 / (0.5 * (ro**2 - ri**2))
            return [noslip, mean - 1]

        got = V.solve(c, 400)[0]
        sol = root(res, [got["Cf_convex"] / 2, got["Cf_concave"] / 2], tol=1e-13).x
        tau, r0, _ = parts(sol)
        # p orthogonal to 1/r (no slip) and to r^2 (r-weighted mean) on [ri, ro]
        basis = [lambda r, k=k: np.cos(math.pi * k * (r - ri)) for k in (1, 2, 3)]
        A2 = np.array([[Q_(lambda r: q(r) / r, ri, ro) for q in basis],
                       [Q_(lambda r: q(r) * r * r, ri, ro) for q in basis]])
        k = np.linalg.svd(A2)[2][-1]
        p = lambda r: sum(kk * q(r) for kk, q in zip(k, basis))

        def source(r):
            r = np.asarray(r, float)
            low = r <= r0
            tw, d = np.where(low, sol[0], sol[1]), np.where(low, r - ri, ro - r)
            S = rule_shear(d, tau(r), tw, nu) + eps * p(r)
            return stress_of(S, nu, d, np.sqrt(tw), np.abs(tau(r)) / tw) - tau(r)

        return c, {"Cf_convex": 2 * sol[0], "Cf_concave": 2 * sol[1]}, source
    if f == "annulus":
        ri = c["alpha"] / (1 - c["alpha"])
        ro, nu = ri + 1, 1 / c["R_b"]
        M = np.array([[ri, 1 / ri], [ro, 1 / ro]])

        def parts(x):
            a, b = np.linalg.solve(M, [x[0], -x[1]])
            r0 = math.sqrt(-b / a)
            tau = lambda r: a * r + b / r
            return tau, r0, ((r0 - ri, x[0], lambda d: ri + d, ri), (ro - r0, x[1], lambda d: ro - d, ro))

        def res(x):
            tau, _, regs = parts(x)
            noslip = mean = 0.0
            for depth, tw, to_r, rw in regs:
                s = lambda d: rule_shear(d, tau(to_r(d)), tw, nu, to_r(d) / rw)
                noslip += region_integral(s, depth)
                mean -= region_integral(lambda d: s(d) * to_r(d) ** 2, depth) / (ro**2 - ri**2)
            return [noslip, mean - 1]

        got = V.solve(c, 400)[0]
        sol = root(res, [got["Cf_inner"] / 2, got["Cf_outer"] / 2], tol=1e-13).x
        tau, r0, _ = parts(sol)
        # p orthogonal to 1 and r^2 on [ri, ro]
        basis = [lambda r, k=k: np.cos(math.pi * k * (r - ri)) for k in (1, 2, 3)]
        A2 = np.array([[Q_(q, ri, ro) for q in basis], [Q_(lambda r: q(r) * r * r, ri, ro) for q in basis]])
        k = np.linalg.svd(A2)[2][-1]
        p = lambda r: sum(kk * q(r) for kk, q in zip(k, basis))

        def source(r):
            r = np.asarray(r, float)
            low = r <= r0
            tw, d, rw = np.where(low, sol[0], sol[1]), np.where(low, r - ri, ro - r), np.where(low, ri, ro)
            S = rule_shear(d, tau(r), tw, nu, r / rw) + eps * p(r)
            return stress_of(S, nu, d, np.sqrt(tw), np.abs(tau(r)) / tw, r / rw) - tau(r)

        return c, {"Cf_inner": 2 * sol[0], "Cf_outer": 2 * sol[1]}, source
    raise ValueError(f)


def part_b(name):
    c, exact, source = manufactured(name)
    if c["flow"] in ("pipe", "open_channel", "rotating_channel", "rotating_pipe", "couette", "cp_cheng"):
        # the added stress of a manufactured problem gives it further roots; search around its own wall stress only
        V.ROOT_LO, V.ROOT_HI = 0.6 * c["utau"] ** 2, 1.6 * c["utau"] ** 2
    got = [V.solve(c, n, source=source)[0] for n in (200, 400, 800)]
    return [order_line(name, q, [g[q] for g in got], e) for q, e in exact.items()]


def part_b_compressible(name):
    """momentum and energy: an exact velocity (the rule's strain at wall temperature), its temperature by a tight ODE
    solve, and the added stress and Re_b that make them the solution; the solver must return that Re_tau and C_f."""
    c = guess(name)
    pipe, D = c["flow"] == "compressible_pipe", 300.0
    w = lambda y: 1 - y / D if pipe else 1.0
    ratio = (lambda y: 1 - y / D) if pipe else (lambda y: 1.0)

    def S(y):
        l = V.length(y, y, 1 - y / D, ratio(y))
        return V.shear(1 - y / D, 1.0, l * l)

    usol = solve_ivp(lambda y, U: [S(y)], (0, D), [0.0], rtol=1e-12, atol=1e-13, dense_output=True)
    U = lambda y: usol.sol(y)[0]
    psol = solve_ivp(lambda y, P: [U(y) * w(y)], (0, D), [0.0], rtol=1e-12, atol=1e-12, dense_output=True)
    total = float(psol.sol(D)[0])

    def eddy(y, T):
        mu = T**1.5 * 1.41 / (T + 0.41)
        l = V.length(y, y * np.sqrt(1 / T) / mu, 1 - y / D, ratio(y))
        return mu, l * l * np.abs(S(y)) / T

    ub = 0.9 * float(U(D))
    for _ in range(100):
        cp = 1 / (0.4 * (c["M"] / ub) ** 2)

        def rhs(y, T):
            mu, mut = eddy(y, T[0])
            q = (2.0 if pipe else 1.0) / D * (total - float(psol.sol(y)[0])) / w(y) if w(y) > 1e-9 else 0.0
            return [(q - (mu + mut) * U(y) * S(y)) / (cp * (mu / c["Pr"] + mut / 0.9))]

        sol = solve_ivp(rhs, (0, D), [1.0], rtol=1e-11, atol=1e-13, dense_output=True)
        T = lambda y: sol.sol(y)[0]
        area = Q_(w, 0, D)
        flux, rb = Q_(lambda y: U(y) / T(y) * w(y), 0, D) / area, Q_(lambda y: w(y) / T(y), 0, D) / area
        if abs(flux / rb - ub) < 1e-11 * ub:
            break
        ub = flux / rb
    c.update(Re_b=2 * D * flux, utau=1 / flux)                     # the start's Re_tau = Re_b utau / 2 is D

    def source(y):
        y = np.minimum(np.asarray(y, float), D)                    # held constant beyond the manufactured layer
        Ty = sol.sol(y)[0]
        mu, mut = eddy(y, Ty)
        return (mu + mut) * S(y) - (1 - y / D)

    got = [V.solve(c, n, source=source)[0] for n in (200, 400, 800)]
    return [order_line(name, "Cf", [g["Cf"] for g in got], 2 / (rb * ub**2)),
            order_line(name, "Re_tau", [g["Re_tau"] for g in got], D)]


def part_b_sink():
    K, X, width = 2e-6, 6000.0, 300.0
    norm = -math.expm1(-X / width)
    f = lambda e: -np.expm1(-e / width) / norm
    df = lambda e: np.exp(-e / width) / width / norm
    Tw, L = 0.05**2, 800.0
    T = lambda e: Tw * np.exp(-e / L)
    e99 = -width * math.log(1 - 0.99 * norm)

    def s_f(e):
        that = T(e) / Tw
        D = -np.expm1(-e * math.sqrt(Tw) * np.sqrt(that) / V.A)
        l = D * V.KAPPA * e * np.minimum(that**V.P, np.maximum(1 - e / (V.C * e99), 0.0))
        return df(e) - 2 * T(e) / (1 + np.sqrt(1 + 4 * l * l * T(e)))

    s_T = lambda e: -T(e) / L + K * (1 - f(e) ** 2)
    values = []
    for n in (400, 800, 1600):
        eta, fn, *_ = V.sink(K, 0.05, 2000.0, X, n, source=(s_f, s_T))
        values.append(float(np.trapezoid(fn * (1 - fn), eta)))
    return [order_line("sink", "Re_theta", values, Q_(lambda e: f(e) * (1 - f(e)), 0, X))]


def part_b_free(kind):
    """jets and wakes: f = (1 - k xi^2)^2 with f(1) = 1/2, and the source factor that makes it the solution."""
    k, S, xe = 1 - math.sqrt(0.5), 0.1, 3.0

    def src(xi):
        if xi == 0.0:
            return 0.0
        f = (1 - k * xi**2) ** 2
        I = dict(plane_jet=xi - 2 * k * xi**3 / 3 + k * k * xi**5 / 5,
                 round_jet=xi**2 / 2 - k * xi**4 / 2 + k * k * xi**6 / 6, plane_wake=0.0, round_wake=0.0)[kind]
        W = {"plane_jet": 0.5 * I, "round_jet": I / xi, "plane_wake": xi, "round_wake": xi}[kind]
        L = V.KAPPA * (xe * xe - xi * xi) / (2 * xe) * ((xi / xe) ** V.Q if kind.startswith("round") else 1.0)
        del f
        return (2 * L * 2 * k * xi) ** 2 / (S * W) if W > 0 else 0.0

    errs = [abs(V.jet_eigen(kind, xe, n, 9.0, 1e-9, amp=_inside(src)) / S - 1) for n in (50, 100, 200)]
    order = math.log2(errs[1] / errs[2])
    good = errs[2] < 1e-4 and (order > 1.8 or errs[2] < 1e-9)
    shown = "round-off" if errs[2] < 1e-12 else f"{order:5.2f}"
    return [f"B {kind:22s} {'S':15s} errors {errs[0]:.1e} {errs[1]:.1e} {errs[2]:.1e}  order {shown}  "
            f"{'PASS' if good else 'FAIL'}"]


def _inside(src):
    """the manufactured profile reaches zero at xi = 1/sqrt(k) = 1.85; only xi below it is used."""
    return lambda xi: src(min(xi, 1.6))


def part_b_mixing():
    r, lo, hi, a, b = 0.3, -0.08, 0.09, -0.05, 0.06
    f0, f1 = r / (1 - r), 1 / (1 - r)
    s = lambda x: (x - a) / (b - a)
    f = lambda x: f0 + (f1 - f0) * s(x) ** 2 * (3 - 2 * s(x))
    df = lambda x: (f1 - f0) * 6 * s(x) * (1 - s(x)) / (b - a)
    prim = lambda x: f0 * x + (f1 - f0) * (b - a) * (s(x) ** 3 - s(x) ** 4 / 2)
    F = lambda x: prim(x) - prim(0.0)
    sig = lambda x: 4.0 * (x - a) * (b - x)
    dsig = lambda x: 4.0 * (a + b - 2 * x)
    L = lambda x: V.KAPPA * (x - lo) * (hi - x) / (hi - lo)
    source = (lambda x: dsig(x) + F(x) / (2 * L(x)), lambda x: df(x) - sig(x) / L(x))
    errs = []
    for n in (50, 100, 200):
        res = V.mixing_shoot(r, lo, hi, a, b, F(a), n, source=source)[0]
        errs.append(float(np.max(np.abs(res))))
    order = math.log2(errs[1] / errs[2])
    good = errs[2] < 1e-6 and (order > 1.8 or errs[2] < 1e-11)
    return [f"B {'mixing_r03':22s} {'end residuals':15s} errors {errs[0]:.1e} {errs[1]:.1e} {errs[2]:.1e}  "
            f"order {order:5.2f}  {'PASS' if good else 'FAIL'}"]


# ------------------------------------------------------------------------------------ C. starts and records, D. codes

QUANTITIES = dict(channel=["Ub_plus"], pipe=["Ub_plus", "lambda"], pipe_high=["lambda"], open_channel=["Ub_plus"],
                  couette=["Cf"], annulus=["Cf_inner", "Cf_outer"], cp_kkh=["Retau_fixed", "Retau_moving"],
                  cp_flowrate=["Retau_fixed", "Retau_moving"], cp_cpqs=["Retau_fpg"], cp_cheng=["Retau_top"],
                  rotating_channel=["Retau_unstable"], rotating_pipe=["lambda"], compressible_channel=["Cf"],
                  compressible_pipe=["Cf"], sink=["Re_theta", "H"], plane_jet_src=["S"], round_jet_src=["S"],
                  plane_wake_src=["S"], round_wake_src=["S"], mixing_r03=["S"])


def part_c(name):
    """both starts by SPEC's procedure; every start record is read by the frozen scorer's own start_state."""
    import b1d_score as S
    c, qs = guess(name), QUANTITIES[name]
    limits = {q: (lambda v: 1e-3 * abs(v)) for q in qs}
    beside = {}
    out = V.records(c, qs, limits, beside=beside)
    before = json.loads(BEFORE.read_text())[name]
    plain = {q: {k: v for k, v in beside[q].items() if k not in ("newton_correction", "newton_shift", "failed_checks")} for q in qs}
    fresh = json.loads(json.dumps(dict(solves=out, beside=plain)))
    other_states = False                                  # a state word the stored numbers would not give
    kind = "sink" if c["flow"] == "sink" else "free" if c["flow"] in V.FREE else "wall"
    lines = []
    for q in qs:
        row = dict(flow_kind=kind, w=0.01, value_unit="fraction of the centre", value_centre=1.0, quantity=q)
        siblings = {s: row for s in ("Re_theta", "H")}
        got = []
        for t in out[q]["starts"]:
            state = None
            for trial in S.STATES:
                try:
                    state = S.start_state(dict(t, status=trial), row, siblings, f"{name}.{q}")
                    break
                except S.Refused:
                    pass
            got.append(state)
        words = [g[0] if g else "refused" for g in got]
        stored = []
        for t in before["solves"][q]["starts"]:
            for trial in S.STATES:
                try:
                    stored.append(S.start_state(dict(t, status=trial), row, siblings, f"{name}.{q}")[0])
                    break
                except S.Refused:
                    pass
            else:
                stored.append("refused")
        other_states = other_states or words != stored
        if any(g is None or g[1] is None for g in got):
            lines.append(f"C {name:22s} {q:15s} states {words}  FAIL")
            continue
        a, b = got[0][1], got[1][1]
        diff = abs(b / a - 1)
        t = out[q]["starts"][0]
        good = words == ["turbulent", "turbulent"] and diff < 1e-3
        finer = beside[q]["finer_grids"]
        labels = sorted({x for f in finer for x in f["labels"]})
        good = good and not labels and all(f["grids"][-1] >= V.FINE_N for f in finer)
        lines.append(f"C {name:22s} {q:15s} {words[0]:10s} grids {t['grids']}  starts differ {diff:.1e}  "
                     f"tighter tolerance {abs(t['value_tight'] / t['values'][1] - 1):.1e}  to {finer[0]['grids'][-1]} "
                     f"{'; '.join(labels) or 'no label'}  {'PASS' if good else 'FAIL'}")
        if kind != "free":
            worst = beside[q].get("newton_correction", math.inf)
            ok = worst != "inf" and worst <= V.HELD_ABOVE
            lines.append(f"C {name:22s} {q:15s} largest Newton correction of its solves {float(worst):.1e}  "
                         f"{'PASS' if ok else 'FAIL'}")
    if machine_class() == BEFORE_CLASS:
        same = fresh == before
        lines.append(f"C {name:22s} records, without the fields added since, equal to those of the solver before the "
                     f"check-solve change: {same}  {'PASS' if same else 'FAIL'}")
    else:                                                 # equality cannot be tested here: no PASS is printed
        x, rest = away(fresh, before)
        equal = rest and not other_states
        lines.append(f"C {name:22s} stored records are from another machine class: largest difference {x:.1e} of the "
                     f"step-2 limit, statuses {'equal' if equal else 'DIFFERENT'}"
                     + ("" if equal and x <= AWAY else "  FAIL"))
    return lines


def part_f(name):
    """the correction test finds an error put into a solved state: every unknown is moved by about 1e-3 of its value."""
    probe = []
    c = guess(name)
    V.solve(c, 1600 if c["flow"] == "sink" else 800, probe=probe)
    p = probe[-1]
    if c["flow"] == "sink":
        return []                                       # its own Jacobian: tests/test_b1d_v1.py
    exact = p.x + p.step()
    with np.errstate(all="ignore"):
        move = 1e-3 * p.x * np.sin(np.linspace(3.0, 23.0, len(p.x)))           # of each value
        p.x = exact + move
        found = p.step()
    left = float(np.max(np.abs(p.x + found - exact) / p.scale))
    return [f"F {name:22s} each value moved by 1e-3: one correction returns it to {left:.1e}  "
            f"{'PASS' if left < 1e-5 else 'FAIL'}"]


def part_d(name):
    import turbmom_b1d_v1_second as second
    n_free = 800
    c = guess(name)
    n = n_free if c["flow"] in V.FREE else 3200 if c["flow"] == "sink" else 1600
    mine = V.solve(c, n)[0]
    other = second.solve(name, dict(CASES[name]), 800)
    lines = []
    for q, v in other.items():
        diff = abs(mine[q] / v - 1)
        lines.append(f"D {name:22s} {q:15s} first {mine[q]:.8g}  second {v:.8g}  diff {diff:.1e}  "
                     f"{'PASS' if diff < 1e-3 else 'FAIL'}")
    return lines


SEARCH = (V.ROOT_LO, V.ROOT_HI)
BAND_RE_Q = 6000
BAND = {1.1586: True, 1.17: True, 1.19: False, 1.23: False, 1.275: True, 1.29: True}   # Re_w/Re_q: has a solution?


def part_e_band(ratio):
    """the mid-gap switch leaves a band of wall speeds with no solution; a root next to it must be found whatever the
    start."""
    import turbmom_b1d_v1_second as second
    c = dict(flow="cp_flowrate", Re_q=BAND_RE_Q, Re_w=ratio * BAND_RE_Q)

    def first(n, utau):
        try:
            return V.solve(dict(c, utau=utau), n)[0]["Retau_moving"]
        except V.NoSolution:
            return None

    try:
        other = second.solve("cp_flowrate", c, 1600)["Retau_moving"]
    except RuntimeError:
        other = None
    lines = []
    for n in (400, 800, 1600):
        got = [first(n, u) for u in (0.04, 0.05, 0.055, 0.06)]
        if BAND[ratio]:
            good = all(x is not None for x in got) and other is not None
            spread = max(got) / min(got) - 1 if good else float("nan")
            diff = abs(got[0] / other - 1) if good else float("nan")
            good = good and spread < 1e-8 and diff < 1e-3
            said = f"Retau_moving {got[0]:.6g}  four starts differ {spread:.0e}  second code diff {diff:.1e}" if good else \
                f"starts {got}  second {other}"
        else:
            good = all(x is None for x in got) and other is None
            said = "no solution: all four starts and the second code" if good else f"starts {got}  second {other}"
        lines.append(f"E cp_flowrate ratio {ratio:<7g} n {n:<5d} {said}  {'PASS' if good else 'FAIL'}")
    return lines


def part_e_mixing(r):
    S = [V.mixing(r, n)[0] for n in (200, 400)]
    good = abs(S[1] / S[0] - 1) < 1e-3
    return [f"E mixing r {r:<5g} converges: S on 200 and 400 intervals differ {abs(S[1] / S[0] - 1):.1e}  "
            f"{'PASS' if good else 'FAIL'}"]


def run(task):
    part, name = task
    V.ROOT_LO, V.ROOT_HI = SEARCH                                    # a worker may have narrowed it (part B)
    fn = dict(a=part_a, af=part_a_free, b=part_b, bc=part_b_compressible, bf=part_b_free, c=part_c, d=part_d,
              f=part_f)
    try:
        if part == "bs":
            return part_b_sink()
        if part == "eb":
            return part_e_band(name)
        if part == "em":
            return part_e_mixing(name)
        if part == "am":
            return part_a_mixing()
        if part == "bm":
            return part_b_mixing()
        return fn[part](name)
    except Exception as e:                                    # noqa: BLE001  a crash is a failed check, shown
        return [f"{part.upper()} {name} {type(e).__name__}: {e}  FAIL"]


def main():
    import warnings
    warnings.filterwarnings("ignore", category=RuntimeWarning)          # trial stresses outside the domain
    wall = ["channel", "pipe", "pipe_high", "open_channel", "couette", "annulus", "cp_kkh", "cp_flowrate", "cp_cpqs",
            "cp_cheng", "rotating_channel", "rotating_pipe", "curved_channel"]
    comp = ["compressible_channel", "compressible_pipe"]
    jets = ["plane_jet", "round_jet", "plane_wake", "round_wake"]
    tasks = [("a", n) for n in wall + comp + ["sink"]] + [("af", n) for n in jets]
    tasks += [("am", "")]
    tasks += [("b", n) for n in wall] + [("bc", n) for n in comp] + [("bs", ""), ("bm", "")]
    tasks += [("bf", n) for n in jets]
    tasks += [("c", n) for n in QUANTITIES]
    tasks += [("d", n) for n in list(CASES)]
    tasks += [("f", n) for n in wall + comp]
    tasks += [("eb", r) for r in BAND] + [("em", r) for r in (0.02, 0.8)]
    print("version 1 (principle-c1) solver checks; no benchmark row, no target")
    with Pool(4) as pool:
        results = pool.map(run, tasks, chunksize=1)
    lines = [x for r in results for x in r]
    for x in lines:
        print(x)
    print("note: the mixing layer's A line is against a numerical reference, not an exact solution")
    kind = "" if machine_class() == BEFORE_CLASS else (
        f"  (stored records are from {BEFORE_CLASS}, this machine is {machine_class()}: compared within {AWAY} of the step-2 "
        "limit, not for equality)")
    print(f"failed: {sum(x.endswith('FAIL') for x in lines)}{kind}")


if __name__ == "__main__":
    main()
