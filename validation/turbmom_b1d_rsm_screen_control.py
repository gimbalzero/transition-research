"""Screen S-RSM, control added after the plan: plane channel, no rotation, no curvature, Re_b 20000 on the half gap.

Run:  python validation/turbmom_b1d_rsm_screen_control.py
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_rsm as m  # noqa: E402
from turbmom import b1d_rsm_screen as S  # noqa: E402


def case(p, weight=None):
    return m.Case("plane", 0.0, 1.0, "wall", "sym", nu=1.0 / p["Re_b"], f=p["dns"]["wall"], utau=np.sqrt(p["dns"]["wall"]),
                  lref=1.0, stretch=m.stretch_for(1000.0, 100), constraint=("area", 0, 1.0), drive="f")


def friction_wall(kind, s, q):
    return dict(wall=abs(s.wall_stress(q)[0][0]))


if __name__ == "__main__":
    tab = S.numeric(S.DATA / "rotating_channel_dns" / "brethouwer2017_table1.dat")
    row = tab[(tab[:, 0] == 20000) & (tab[:, 1] == 0)][0]
    p = dict(name="plane", Re_b=row[0], dns=dict(wall=(row[2] / row[0])**2))
    S.friction = friction_wall
    status, fine, two, _ = S.run_point("control", case, p)
    v, d = fine["fr"]["wall"], p["dns"]["wall"]
    print("  status: %s" % status)
    print("\nplane channel Re_b %.0f: u_tau^2/U_b^2 model %.6e, simulation %.6e (Re_tau %.0f), error %+.1f%%, n %d"
          % (p["Re_b"], v, d, row[2], 100 * (v / d - 1), fine["n"]))
