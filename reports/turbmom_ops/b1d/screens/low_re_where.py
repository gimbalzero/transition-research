"""Where the low-Re miss of version 1 sits, and how the measured length falls with height.  Readings made after S-DAMP-1 and
S-DAMP-2, no line; they led to the form of S-DAMP-3 (ideas/v2_low_re_damping.md, sections 5 and 8).  Percentages only."""
import contextlib
import io
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.argv = ["", sys.argv[1] if len(sys.argv) > 1 else str(HERE.parents[3] / "data/sources/kasagi")]
with contextlib.redirect_stdout(io.StringIO()), np.errstate(all="ignore"):
    import low_re_driver_damping as third
    E, cause = third.E, third.cause

EDGES = (0, 5, 15, 30, 60)
print("error of version 1 in U_b+ at equal Re_tau, % of U_b, by y+ band: 0-5, 5-15, 15-30, 30-60, above 60, total")
for label, d in third.flows:
    y, _, S, _ = E.linear_stress(d["Rt"], 3200, d["pipe"])
    w = (1 - y / d["Rt"]) ** (2 if d["pipe"] else 1)
    Sd = np.interp(y, d["yf"], d["S"])
    run = lambda f: np.r_[0.0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(y))]  # noqa: E731
    at = np.interp([*EDGES, d["Rt"]], y, run((S - Sd) * w)) / run(Sd * w)[-1] * 100
    print(f"{label:12s}", " ".join(f"{v:+6.2f}" for v in np.diff(at)), f"{at[-1]:+6.2f}")

HEIGHTS = (5, 8, 10, 15, 20, 30, 40)
m = np.loadtxt(cause.B / "channel_lee_moser/LM_Channel_5200_mean_prof.dat", comments="%")
f = np.loadtxt(cause.B / "channel_lee_moser/LM_Channel_5200_vel_fluc_prof.dat", comments="%")
ref = np.interp(HEIGHTS, m[:, 1], np.sqrt(np.abs(f[:, 5])) / m[:, 3])
print("\n-ln of the measured length over that at channel Re_tau 5200, at y+", *HEIGHTS)
for label, d in third.flows:
    y = d["yf"]
    uv = np.maximum(1 - y / d["Rt"] - d["S"], 0)
    print(f"{label:12s}", " ".join(f"{v:5.2f}" for v in -np.log(np.interp(HEIGHTS, y, np.sqrt(uv) / d["S"]) / ref)))
