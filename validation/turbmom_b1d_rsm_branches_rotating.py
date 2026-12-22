"""Solution branches of the published model at the screen's unconverged points: Ro from 0.12 to 1.5 (rotating channel, Re_b 20000).

Run:  python validation/turbmom_b1d_rsm_branches_rotating.py
Continuation from a converged neighbour, upward and then back downward, on 200 intervals: each value starts from the
last converged solution (damped march). Two solutions would show as different friction on the way up and on the way
down. Where a value does not converge, a time march with a fixed step (implicit Euler in the model's own time for U,
the stresses and eps; half-width over u_tau is one turnover) is run from the last converged solution. No point other
than the screen's is compared with data.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm_screen as S  # noqa: E402

if __name__ == "__main__":
    S.branches("rotating channel", S.ROT, lambda v: S.rotating_channel_case(S.rot_point(v)),
               lambda t: dict(unstable=abs(t[0][0]), stable=abs(t[1][0])), steps=1500)
