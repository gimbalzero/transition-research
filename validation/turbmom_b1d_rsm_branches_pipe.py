"""Solution branches of the published model at the screen's unconverged points: N from 1 to 4 (rotating pipe, Re_b 44001).

Run:  python validation/turbmom_b1d_rsm_branches_pipe.py
Continuation from a converged neighbour, upward only, on 200 intervals: each value starts from the last converged
solution (damped march). There is no downward leg: the continuation reaches zero stresses, which are an exact solution
at every N, and continuing from them can only stay there. Where the turbulence dies, the next N starts from the last
turbulent solution. Where a value does not converge, a time march with a fixed step (implicit Euler in the model's own time for U,
the stresses and eps; half-width over u_tau is one turnover) is run from the last converged solution. No point other
than the screen's is compared with data.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

if __name__ == "__main__":
    S.branches("rotating pipe", S.PIPE, lambda v: S.rotating_pipe_case(S.pipe_point(v)),
               lambda t: {"lambda": 8 * abs(t[1][1])}, steps=1000, down=False)
