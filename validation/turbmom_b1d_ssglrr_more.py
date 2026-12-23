"""SSG/LRR-omega, first code, on annulus, open channel, Couette-Poiseuille and injection/suction off-row cases.

Run:  python validation/turbmom_b1d_ssglrr_more.py [flow ...]
None is a benchmark row (checked). Grids 100 to 1600 from the first start; the second start on 400. Beside each value,
its change from 800 to 1600. The comparison with the second code is turbmom_b1d_ssglrr_more_compare.py.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from turbmom import b1d_ssglrr as m  # noqa: E402
from turbmom import b1d_ssglrr_more as more  # noqa: E402

# (name, flow, inputs, guessed friction velocity)
CASES = (
    ("annulus", "annulus", dict(alpha=0.3, R_b=8000), 0.06),
    ("annulus_thin_core", "annulus", dict(alpha=0.01, R_b=8000), 0.06),
    ("open_channel", "open_channel", dict(Re_b=30000), 0.05),
    ("open_channel_high_re", "open_channel", dict(Re_b=500000), 0.04),
    ("cp_kkh", "cp_kkh", dict(Re_w=2200, P=0.0025), 0.06),
    ("cp_kkh_near_zero", "cp_kkh", dict(Re_w=2200, P=0.0012), 0.05),
    ("cp_flowrate", "cp_flowrate", dict(Re_q=6000, Re_w=5000), 0.05),
    ("cp_cpqs", "cp_cpqs", dict(Re=8000, P=0.0036), 0.08),
    ("cp_cheng", "cp_cheng", dict(Re=5000), 0.07),
    ("injection", "injection", dict(Re_m=6000, v_over_Um=0.002), 0.06),
)
# the names frozen_inputs.json uses, for the check that none of these is a row
FROZEN_NAMES = {"annulus": ("annulus_axial", {}), "open_channel": ("open_channel", {}),
                "cp_kkh": ("couette_poiseuille", {"Re_w": "Uw_delta_over_nu", "P": "minus_dP_dx_delta_over_rhoUw2"}),
                "cp_flowrate": ("couette_poiseuille", {}),
                "cp_cpqs": ("couette_poiseuille", {"Re": "Re_Uw_h_over_nu"}),
                "cp_cheng": ("couette_poiseuille", {}), "injection": ("injection_suction", {"v_over_Um": "v0_over_Um"})}

if __name__ == "__main__":
    np.seterr(all="ignore")
    for name, flow, p, utau in CASES:
        if sys.argv[1:] and name not in sys.argv[1:]:
            continue
        frozen, rename = FROZEN_NAMES[flow]
        m.check_not_a_row(frozen, **{rename.get(k, k): v for k, v in p.items()})
        run = more.refine(flow, p, utau)
        vals = {n: o for n, o, _ in run if o is not None}
        if 800 not in vals or 1600 not in vals:
            print("%-22s FAILED on %s" % (name, [n for n, o, _ in run if o is None]), flush=True)
            continue
        other = dict((n, o) for n, o, _ in more.refine(flow, p, utau, levels=(100, 200, 400), factor=10))[400]
        two = max(abs(other[k] / vals[400][k] - 1) for k in other) if other else float("nan")
        print("%-22s %s" % (name, json.dumps(p)))
        print("    %s  800/1600 %.1e  two starts on 400 %.1e  failed grids %s" % (
            "  ".join("%s %.7g" % (k, v) for k, v in vals[1600].items()),
            max(abs(vals[800][k] / vals[1600][k] - 1) for k in vals[1600]), two,
            [n for n, o, _ in run if o is None]), flush=True)
