"""B1D free-shear momentum solver, check (a): constant eddy viscosity (SPEC section 8; solver_verification_plan.md).

src/turbmom/b1d_free.py with nu_t held constant.  Exact similarity solutions (mixing layers: scipy solve_bvp at
tolerance 1e-10).  Pass: |S / S_exact - 1| <= 1e-4; errors are printed in units of 1e-4.  The turbulence equations of
the free-shear flows are NOT checked here.
"""
import math
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_bvp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from turbmom import b1d_free as free  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402
b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)
sys.path.insert(0, str(ROOT / "tools"))
from b1d_free_tag import tag  # noqa: E402

G, N = 0.003, 6400                                  # eddy viscosity (similarity units), intervals
# half width of the domain: the velocity excess or deficit there is below 1e-6 of its scale
WIDTH = {"plane_jet": 0.9, "round_jet": 5.0, "plane_wake": 7.0, "round_wake": 7.0, "mixing_r0": 0.9, "mixing_r06": 0.9,
         "mixing_r09": 0.9, "mixing_r03": 0.9}


def exact_mixing(r):
    """g f'' = -F f', F' = f on [-L, L] with f(-L), f(L) given and the gauge F(0) = 0: the two halves are mapped onto
    t in [0, 1] (eta = -L t and +L t) and solved together, so that F(0) = 0 is an ordinary boundary condition."""
    lo, hi = r / (1 - r), 1 / (1 - r)
    # moving streams: nine layer widths (the excess beyond is below 1e-15); a still stream has an exponential tail
    L = 0.9 if r == 0 else 9 * math.sqrt(2 * G / (lo + hi))
    t = np.linspace(0.0, 1.0, 401)
    d = math.sqrt(2 * G / (lo + hi))                # layer width; y[k + 1] = d * df/deta keeps the system well scaled

    def rhs(_, y):                                  # y = (f, d f', F - F_mean eta) on the left half, then the right
        out = np.empty_like(y)
        for k, sign in ((0, -L), (3, L)):
            f, q, H = y[k], y[k + 1], y[k + 2]
            F = H + lo * sign * _
            out[k], out[k + 1], out[k + 2] = sign * q / d, sign * (-F * q / G), sign * (f - lo)
        return out

    def bc(a, b):
        return np.array([a[0] - a[3], a[1] - a[4], a[2], a[5], b[0] - lo, b[3] - hi])

    guess = np.zeros((6, t.size))
    for k, sign in ((0, -L), (3, L)):
        guess[k] = lo + 0.5 * (hi - lo) * (1 + np.array([math.erf(sign * v / d) for v in t]))
        guess[k + 1] = (hi - lo) / math.sqrt(math.pi) * np.exp(-((L * t / d) ** 2))
        guess[k + 2] = np.r_[0.0, np.cumsum(0.5 * ((guess[k] - lo)[1:] + (guess[k] - lo)[:-1]) * sign * np.diff(t))]
    sol = solve_bvp(rhs, bc, t, guess, tol=1e-10, max_nodes=200000)
    if sol.status != 0:
        return float("nan")
    u = np.linspace(0.0, 1.0, 100001)
    y = sol.sol(u)
    eta = np.r_[-L * u[::-1], L * u[1:]]
    f = np.r_[y[0][::-1], y[3][1:]]
    w = np.interp(lo + 0.9, f, eta) - np.interp(lo + 0.1, f, eta)
    return (1 + r) / (2 * (1 - r)) * w


def exact(flow):
    kind, m, r = free.FLOWS[flow]
    if flow == "plane_jet":
        return math.acosh(math.sqrt(2)) * math.sqrt(4 * G)
    if flow == "round_jet":
        return math.sqrt(8 * G * (math.sqrt(2) - 1))
    if kind == "wake":
        return 2 * G * math.log(2)
    return exact_mixing(r)


def computed(flow):
    layer = free.Layer(flow, "lam", WIDTH[flow], N)
    layer.frozen = G
    U, g, edge = layer.start(1.0)
    if layer.kind == "wake":
        g["S"] = 2 * G * math.log(2) * 1.3
    ok, _ = layer.newton(U, g, edge, tol=1e-10, cfl=1.0, maxit=600)
    return (g["S"] if layer.kind == "wake" else layer.measure(U)[0]), ok


def main():
    np.seterr(all="ignore")
    bad = 0
    print(f"B1D free shear, constant eddy viscosity {G}, n = {N}; err in units of 1e-4 (pass <= 1.000)" + tag())
    for flow in free.FLOWS:
        ex = exact(flow)
        out, ok = computed(flow)
        err = abs(out / ex - 1) / 1e-4
        passed = ok and err <= 1
        bad += not passed
        print(f"{flow:11s} err {err:8.3f} {'PASS' if passed else 'FAIL'}"
              + ("" if ok else " (not converged)"), flush=True)
    print(f"failed: {bad}")


if __name__ == "__main__":
    main()
