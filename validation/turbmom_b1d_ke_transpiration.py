"""Launder-Sharma with transpiration (F4), off the rows: the checks behind the cause of 2026-12-22 (baseline_ke.md 13).

1. Laminar injection channel against its exact solution, both codes, with the observed order.
2. Turbulent, Re_m 5000, V/U_m 0.0035 (the rows are at 4357 and 0.003443 and are not solved): first code from both starts
   on 200 to 1600 intervals with the largest residual, and the second code.
What was wrong: next to the blown wall k is smaller than the frozen finite-difference step, the Jacobian there was
garbage, Newton and the march could not move the first node, and the small change passed for convergence (residual of
the eps equation 5e-2 on 800 intervals).  b1d_ke now caps the step of k and eps at 1e-4 of the node's value and marches
all unknowns together, for transpired flows only."""
import numpy as np

from turbmom_b1d_ke_common import not_a_row, tag
from turbmom import b1d_ke  # noqa: F401
from turbmom import b1d, b1d_second, b1d_ke_second

CASE = dict(flow="injection", Re_m=5000, v_over_Um=0.0035, utau=0.06)


def laminar_exact():
    nu, V = 2 / CASE["Re_m"], CASE["v_over_Um"]
    r = V / nu
    y = np.linspace(0, 2, 400001)
    G = V / (np.trapezoid(y - 2 * np.expm1(r * y) / np.expm1(2 * r), y) / 2)
    return dict(Cf_blown=2 * abs(nu * G / V * (1 - 2 * r / np.expm1(2 * r))),
                Cf_suction=2 * abs(nu * G / V * (1 - 2 * r * np.exp(2 * r) / np.expm1(2 * r))))


def main():
    np.seterr(all="ignore")
    print("Launder-Sharma transpiration, off-row" + tag("src/turbmom/b1d_second.py", "src/turbmom/b1d_ke_second.py"))
    not_a_row(CASE)
    exact = laminar_exact()
    print("laminar exact " + "  ".join(f"{q} {v:.9g}" for q, v in exact.items()))
    sol, errors = None, []
    for n in (100, 200, 400):
        sol = b1d.solve(b1d.setup(CASE), "lam", n, 1.0, 1e-10, guess=sol)
        got = b1d.outputs(CASE, sol)
        errors.append(max(abs(got[q] / exact[q] - 1) for q in exact))
        print(f"laminar first code n {n:4d}  largest relative error {errors[-1]:.1e}")
    print(f"laminar first code observed order {np.log2(errors[1] / errors[2]):.2f}")
    got = b1d_second.solve(CASE, "lam")
    print(f"laminar second code largest relative error {max(abs(got[q] / exact[q] - 1) for q in exact):.0e}")
    for mult in (1.0, 10.0):
        sol = None
        for n in (200, 400, 800, 1600):
            sol = b1d.solve(b1d.setup(CASE), "ke", n, mult, 1e-7, guess=sol)
            res = np.abs(sol.prob.residual(sol.F, sol.g)[1:-1]).max()
            got = b1d.outputs(CASE, sol)
            print(f"turbulent first code start x{mult:g} n {n:4d} converged {sol.converged}  "
                  + "  ".join(f"{q} {v:.7g}" for q, v in got.items()) + f"  residual below 1e-9: {res < 1e-9}")
    got = b1d_ke_second.solve(CASE)
    print(f"turbulent second code settled {got['settled']}  Cf_blown {got['Cf_blown']:.7g}  "
          f"Cf_suction {got['Cf_suction']:.7g}")


if __name__ == "__main__":
    main()
