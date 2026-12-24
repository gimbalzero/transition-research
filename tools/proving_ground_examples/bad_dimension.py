"""CONTROL, wrong on purpose: an eddy viscosity with the dimension of a velocity."""
import numpy as np

NAME = "control: wrong dimension"
CONSTANTS = {"a": (0.41, "made up")}


def wall(q, c):
    return {"nu_t": c["a"] * np.sqrt(abs(q["dUdy"]) * q["nu"])}
