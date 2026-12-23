"""Version 1 of the project's rule, principle-c1, as src/turbmom/principle.py writes it (constants from its calibration record)."""
import numpy as np

from turbmom.principle import length

NAME = "principle-c1 (version 1)"
_SET = "reports/turbmom_ops/constants/calibration/principle-c1.json"
CONSTANTS = {"kappa": (0.401, f"channels, {_SET}"), "A": (25.2, f"channels, {_SET}"), "p": (0.639, f"channels, {_SET}"),
             "q": (0.352, f"one pipe case, {_SET}"), "c": (1.118, f"one boundary-layer station, {_SET}")}


def wall(q, c):
    u_tau = np.sqrt(abs(q["tau_wall"]))
    eta = q["y"] / q["delta"]
    tau = q["tau"] / q["tau_wall"]
    # no flow name is given: a surrounding wall means transverse curvature (the factor q); no wall beyond means a free outer edge
    geometry = "pipe" if np.isfinite(q["R_outer"]) else "open"
    edge = None if np.isfinite(q["R_outer"]) or np.isfinite(q["gap"]) else c["c"]
    lp = length(q["y"] * u_tau / q["nu"], tau, geometry, eta, edge, const=c)
    return {"l": float(lp) * q["nu"] / u_tau}
