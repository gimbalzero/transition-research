"""Plain mixing length with van Driest damping: l = kappa y (1 - exp(-y+/A))."""
import numpy as np

NAME = "mixing length with van Driest damping"
CONSTANTS = {"kappa": (0.41, "textbook value of the log law"), "A": (26.0, "van Driest 1956, flat plate")}


def wall(q, c):
    u_tau = np.sqrt(abs(q["tau_wall"]))
    return {"l": c["kappa"] * q["y"] * (1 - np.exp(-q["y"] * u_tau / q["nu"] / c["A"]))}
