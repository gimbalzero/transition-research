"""B1D 1-D solver, check (a): laminar exact solutions, every flow (SPEC section 8).

Cases: reports/turbmom_ops/b1d/solver_cases.json (none is a row).  Turbulence off, n = 400 intervals.
Pass: |computed / exact - 1| <= 1e-4 (dUplus, zero when laminar: |computed| <= 1e-4).  Errors are printed in units
of 1e-4, so a printed value up to 1.000 passes.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d  # noqa: E402
from turbmom_b1d_solver_common import solver_tag  # noqa: E402

N = 400
CASES = json.loads((ROOT / "reports/turbmom_ops/b1d/solver_cases.json").read_text())["cases"]
XG, WG = np.polynomial.legendre.leggauss(60)


def quad(f, a, b):
    return float(0.5 * (b - a) * np.sum(WG * f(0.5 * (b - a) * XG + 0.5 * (a + b))))


def annulus(c):
    ri = c["alpha"] / (1 - c["alpha"])
    ro, nu = ri + 1, 1.0 / c["R_b"]
    ln = math.log(ro / ri)
    G = 8 * nu / (ro**2 + ri**2 - (ro**2 - ri**2) / ln)
    tau = lambda r: G / 4 * (-2 * r + (ro**2 - ri**2) / (ln * r))
    return {"Cf_inner": 2 * abs(tau(ri)), "Cf_outer": 2 * abs(tau(ro))}


def curved(c):
    """Dean: w / r = -(G / 2 nu) ln r - A / (2 nu r^2) + B,  tau = -G / 2 + A / r^2."""
    ri, ro, nu = c["R"] - 0.5, c["R"] + 0.5, 1.0 / c["Re_b"]
    base = [lambda r: -r * np.log(r) / (2 * nu), lambda r: -1 / (2 * nu * r), lambda r: r]
    M = [[f(ri) for f in base], [f(ro) for f in base], [quad(lambda r: f(r) * r, ri, ro) for f in base]]
    G, A, _ = np.linalg.solve(M, [0.0, 0.0, c["R"]])      # int w r dr = r_c H (SPEC section 4)
    return {"Cf_convex": 2 * abs(-G / 2 + A / ri**2), "Cf_concave": 2 * abs(-G / 2 + A / ro**2)}


def injection(c):
    V, nu = c["v_over_Um"], 2.0 / c["Re_m"]
    E = math.exp(2 * V / nu)
    G = V / (1 - ((nu / V) * (E - 1) - 2) / (E - 1))
    t0 = G * nu / V * (1 - 2 * (V / nu) / (E - 1))
    t2 = G * nu / V * (1 - 2 * (V / nu) * E / (E - 1))
    return {"Cf_blown": 2 * abs(t0), "Cf_suction": 2 * abs(t2)}


def compressible(c, pipe):
    mu, M, Pr = 2.0 / c["Re_b"], c["M"], c["Pr"]

    def mismatch(F):
        a = Pr * 0.4 * M**2 * F**2 / mu**2
        if pipe:
            u = lambda r: F * (1 - r**2) / (4 * mu)
            th = lambda r: 1 + a / 64 * (1 - r**4)
            w = lambda r: 2 * r
        else:
            u = lambda y: F / mu * (y - y**2 / 2)
            th = lambda y: 1 + a / 12 * (1 - (1 - y) ** 4)
            w = lambda y: np.ones_like(y)
        return quad(lambda y: w(y) * u(y) / th(y), 0, 1) / quad(lambda y: w(y) / th(y), 0, 1) - 1

    F = brentq(mismatch, 0.1 * mu, 100 * mu, xtol=1e-15)
    return {"Cf": F if pipe else 2 * F}


def sink(c):
    K = c["K"]
    s = math.sqrt(2 * K)
    f = lambda y: 3 * np.tanh(y / s + math.atanh(math.sqrt(2 / 3))) ** 2 - 2
    th = quad(lambda y: f(y) * (1 - f(y)), 0, 25 * s)
    return {"Re_theta": th / K, "H": quad(lambda y: 1 - f(y), 0, 25 * s) / th}


def exact(name, c, inertial):
    f = c["flow"]
    if f == "channel":
        return {"Ub_plus": c["Re_tau"] / 3}
    if f == "pipe":
        return {"Ub_plus": math.sqrt(8 * c["Re_b"] / 64), "lambda": 64 / c["Re_b"]}
    if f == "open_channel":
        return {"Ub_plus": math.sqrt(c["Re_b"] / 3)}
    if f == "couette":
        return {"Cf": 2 / c["Re_c"]}
    if f == "annulus":
        return annulus(c)
    if f == "cp_kkh":
        nu = 1 / c["Re_w"]
        return {"Retau_fixed": math.sqrt(c["P"] + nu / 2) / nu, "Retau_moving": math.sqrt(abs(c["P"] - nu / 2)) / nu}
    if f == "cp_flowrate":
        nu, Uw = 1 / c["Re_q"], c["Re_w"] / c["Re_q"]
        G = 12 * nu * (1 - Uw / 2)
        return {"Retau_fixed": math.sqrt(abs(-nu * Uw - G / 2)) * 0.5 / nu,
                "Retau_moving": math.sqrt(abs(-nu * Uw + G / 2)) * 0.5 / nu}
    if f == "cp_cpqs":
        nu = 1 / c["Re"]
        return {"Retau_fpg": math.sqrt(nu + c["P"]) / nu}
    if f == "cp_cheng":
        return {"Retau_top": math.sqrt(2 * c["Re"] / (math.sqrt(10) / 3))}
    if f == "rotating_channel":
        v = math.sqrt(3 * c["Re_b"])
        return {"Retau_unstable": v, "Retau_stable": v}
    if f == "rotating_pipe":
        return {"lambda": 64 / c["Re_b"]}
    if f == "curved_channel":
        return curved(c)
    if f == "injection":
        return injection(c)
    if f == "rough_pipe":
        return {"lambda": 64 / c["Re_D"]}
    if f == "rough_channel":
        return {"dUplus": 0.0}
    if f.startswith("compressible"):
        return compressible(c, f.endswith("pipe"))
    if f == "sink":
        return sink(c)
    raise ValueError(f)


def computed(c, inertial):
    if c["flow"].startswith("compressible"):
        su = b1d.setup(c)
        su.comp = dict(su.comp, const_mu=True)
        sol = b1d.refine(su, "lam", N, tol=1e-9)
        return b1d.outputs(c, sol), sol.converged
    run = b1d.CaseRun(c, "lam", tol=1e-9, inertial=inertial)
    out = run.level(N)
    return out, run.ok


def main():
    print(f"B1D laminar exact solutions, n = {N}; err in units of 1e-4 (pass <= 1.000)" + solver_tag())
    todo = [(n, c, False) for n, c in CASES.items()]
    todo += [(n + " (inertial side)", c, True) for n, c in CASES.items() if n in ("rotating_channel", "rotating_pipe")]
    bad = 0
    for name, c, inertial in todo:
        ex = exact(name, c, inertial)
        out, ok = computed(c, inertial)
        for k, v in ex.items():
            err = abs(out[k]) if v == 0 else abs(out[k] / v - 1)
            passed = ok and err <= 1e-4
            bad += not passed
            print(f"{name:34s} {k:15s} exact {v:13.6g} computed {out[k]:13.6g} err {err / 1e-4:8.3f} "
                  f"{'PASS' if passed else 'FAIL'}" + ("" if ok else " (not converged)"), flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
