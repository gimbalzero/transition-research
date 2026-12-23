"""Launder-Sharma, sink flow (off-row case): how much the two numerical floors move the answer.

The free stream of this model runs k and eps to zero.  b1d_ke keeps omega = eps / (Cmu k) above SPEC's floor (as k-omega
and SST) and k above SINK_K_FLOOR.  First ambient level, first domain, 400 intervals; each floor changed by itself.  Then the ambient level that SPEC's
sequence accepts for each sink case: from six tenfold reductions on, the k outside is below SINK_K_FLOOR, and the k floor
is tested again at that level."""
import numpy as np

from turbmom_b1d_ke_common import CASES, not_a_row, tag
from turbmom import b1d_ke
from turbmom import b1d


def solve(case, mult):
    sol = None
    for n in (200, 400):
        sol = b1d.solve(b1d.setup(case), "ke", n, mult, 1e-8, guess=sol)
        if not sol.converged:
            return None
    return b1d.outputs(case, sol)


def accepted_levels(case):
    q = {"Re_theta": lambda v: 2e-4 * abs(v), "H": lambda v: 2e-4 * abs(v)}
    out = []
    for mult in (1.0, 10.0):
        rec = b1d.records(case, "ke", mult, q)["H"]["main"]
        out.append((len(rec.get("ambient_sequence") or []) - 1, rec.get("grids")))
    return out


def main():
    np.seterr(all="ignore")
    print("Launder-Sharma sink flow: floors" + tag())
    case = CASES["sink"]
    not_a_row(case)
    k0, w0 = b1d_ke.SINK_K_FLOOR, b1d.SINK_OMEGA_FLOOR
    base = None
    for k_floor, w_floor in ((k0, w0), (1e-14, w0), (1e-10, w0), (k0, 1e-8), (k0, 1e-6)):
        b1d_ke.SINK_K_FLOOR, b1d.SINK_OMEGA_FLOOR = k_floor, w_floor
        for mult in (1.0, 10.0):
            got = solve(case, mult)
            text = f"k floor {k_floor:.0e}  omega floor {w_floor:.0e}  start {mult:g}: "
            if got is None:
                print(text + "no converged solution", flush=True)
                continue
            base = base or got
            print(text + "  ".join(f"{q} {v:.8g} ({100 * (v / base[q] - 1):+.1e} %)" for q, v in got.items()), flush=True)
    b1d_ke.SINK_K_FLOOR, b1d.SINK_OMEGA_FLOOR = k0, w0
    for name in ("sink", "sink_x", "sink_hi"):
        case = CASES[name]
        not_a_row(case)
        levels = accepted_levels(case)
        print(f"{name}: accepted ambient level (start 1, start 2): {[x[0] for x in levels]}", flush=True)
        level, grids = levels[0]
        if level >= 6 and grids:
            for k_floor in (k0, k0 / 100, k0 * 100):
                b1d_ke.SINK_K_FLOOR, sol, n = k_floor, None, 200
                while n <= grids[1]:
                    sol = b1d.solve(b1d.setup(case, kinf=2.25e-7 / 10**level), "ke", n, 1.0, 1e-8, guess=sol)
                    n *= 2
                got = b1d.outputs(case, sol) if sol.converged else "did not converge"
                print(f"{name} at level {level}, {grids[1]} intervals, k floor {k_floor:.0e}: {got}", flush=True)
            b1d_ke.SINK_K_FLOOR = k0


if __name__ == "__main__":
    main()
