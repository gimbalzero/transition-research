"""Launder-Sharma, Couette-Poiseuille off the rows from each wall's own friction velocity: CPQS (one wall near zero stress)
and Corenflos types, both starts, to 3200 intervals, against the second code.

The first CPQS case is the judge's: at f2cdfdf1 it "converged" from 0.09/0.003 to Re_tau 398.783 with an equation
residual of order one (the right value is 397.77, also reached from 0.09/0.09)."""
import numpy as np

from turbmom_b1d_ke_common import not_a_row, tag
from turbmom import b1d_ke
from turbmom import b1d, b1d_ke_second

CASES = (  # flow inputs, friction velocity of each wall (first wall at x0) for the start
    (dict(flow="cp_cpqs", Re=4500, P=0.0041), [[0.09, 0.003], [0.09, 0.09]]),
    (dict(flow="cp_cpqs", Re=9000, P=0.0036), [[0.084, 0.005]]),
    (dict(flow="cp_flowrate", Re_q=5500, Re_w=6600), [[0.016, 0.055]]),       # Corenflos intermediate type
    (dict(flow="cp_flowrate", Re_q=4500, Re_w=9300), [[0.044, 0.044]]),       # Corenflos Couette type
)
NAMES = dict(cp_cpqs=["Retau_fpg"], cp_flowrate=["Retau_fixed", "Retau_moving"])


def main():
    np.seterr(all="ignore")
    print("Launder-Sharma, Couette-Poiseuille from each wall's own value" + tag("src/turbmom/b1d_ke_second.py"))
    for inputs, guesses in CASES:
        not_a_row(inputs)
        other = b1d_ke_second.solve(dict(inputs, utau=max(guesses[0])))     # it takes one value, for both walls
        for utau in guesses:
            case = dict(inputs, utau=utau)
            name = f"{inputs['flow']} {' '.join(f'{k}={v:g}' for k, v in inputs.items() if k != 'flow')} u_tau {utau}"
            for mult in (1.0, 10.0):
                sol, rows = None, []
                for n in (200, 400, 800, 1600, 3200):
                    sol = b1d.solve(b1d.setup(case), "ke", n, mult, 1e-7, guess=sol)
                    if not sol.converged:
                        raise SystemExit(f"{name}: no solution on {n} intervals")
                    rows.append((n, b1d.outputs(case, sol), sol.prob.scaled_residual(sol.F, sol.g)))
                for q in NAMES[inputs["flow"]]:
                    diff = 100 * (rows[-1][1][q] / other[q] - 1)
                    print(f"{name} start x{mult:g} {q:13s} " + "  ".join(f"{n}: {o[q]:.7g}" for n, o, _ in rows)
                          + f"  second {other[q]:.7g} ({diff:+.4f} %, settled {other['settled']})"
                          + f"  largest scaled residual {max(r for _, _, r in rows):.0e}", flush=True)


if __name__ == "__main__":
    main()
