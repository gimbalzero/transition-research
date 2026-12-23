"""Sweep case curved_channel 0, SST: what the second code's failing start does (frozen b1d_second, only watched).

1. The ten attempts of start x1 of tools/b1d_second_starts.py (same factors), solved on the first mesh only (20
   elements): which converged state each reaches.
2. Starts x1 and x0.1, one settled and one failed attempt each, mesh by mesh: the Newton update norm, its range over
   the last 200 iterations, and the sign of k at interior nodes.  omega needs no check: the unknown is ln(omega s^2).
Off the benchmark's rows.  Prints no value.
    python tools/b1d_second_why.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "validation"), str(ROOT / "src")]
import numpy as np  # noqa: E402

import b1d_second_starts as tries  # noqa: E402
from turbmom import b1d_second as second  # noqa: E402
from turbmom_b1d_sweep_common import CASES, quiet  # noqa: E402

REC = []
ASSEMBLE, NORM, SOLVE = second.System.assemble, second.System.update_norm, second.System.solve


def assemble(self, U, dt):
    if REC:
        i = self.F.index("k")
        k = np.real(U[i * self.nn:(i + 1) * self.nn])
        REC[-1]["neg"].append(int((k[1:-1] < 0).sum()))
    return ASSEMBLE(self, U, dt)


def update_norm(self, U, dU):
    r = NORM(self, U, dU)
    REC[-1]["upd"].append(float(r))
    return r


def watched(self, U, *a, **k):
    REC.append(dict(n=self.nn, neg=[], upd=[]))
    return SOLVE(self, U, *a, **k)


def factors():
    """the same attempts as tools/b1d_second_starts.py: per start, the factor as it is and nine times perturbed."""
    rng = np.random.default_rng(20261223)
    return {m: [m] + [m * (1 + float(rng.choice((-1, 1)) * 10 ** rng.uniform(-15, -13))) for _ in range(9)]
            for m in second.START_LIST}


def main():
    np.seterr(all="ignore")
    case = CASES["curved_channel"][0]
    every = factors()
    print("first mesh (20 elements), start x1: converged state against the unperturbed one, largest output difference")
    base = None
    for f in every[1.0]:
        with quiet():
            system = second.System(second.Problem(case, "sst", start_mult=f), 20, tries.DEGREE)
            U, ok, mr, it = system.solve(system.initial(), maxit=1500)
        out = second.outputs(system, U)
        base = base or out
        print(f"  d {f - 1:+.0e}  converged {ok}  iterations {it:4d}  apart {max(abs(out[q] / base[q] - 1) for q in out):.1e}")

    second.System.assemble, second.System.update_norm, second.System.solve = assemble, update_norm, watched
    for mult in (1.0, 0.1):
        seen = set()
        for f in every[mult]:
            del REC[:]
            with quiet():
                how, _, grids = tries.attempt(case, "sst", f)
            if (how == "settled") in seen:
                continue
            seen.add(how == "settled")
            print(f"start x{mult:g} d {f / mult - 1:+.0e}: {how}  [{grids}]")
            for r in REC:
                u = np.array(r["upd"])
                print(f"    nodes {r['n']:4d}  iterations {len(u):4d}  update norm: last {u[-1]:.1e}, last 200 from "
                      f"{u[-200:].min():.1e} to {u[-200:].max():.1e}; interior nodes with k<0: most {max(r['neg'])}, "
                      f"at the end {r['neg'][-1]}")
            if len(seen) == 2:
                break


if __name__ == "__main__":
    main()
