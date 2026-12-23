"""CONTROL, wrong on purpose: a mixing length that uses the velocity in the laboratory's frame (not U - U_wall)."""
import numpy as np

NAME = "control: frame dependent"
CONSTANTS = {"kappa": (0.41, "made up")}


def wall(q, c):
    u_tau = np.sqrt(abs(q["tau_wall"]))
    return {"nu_t": c["kappa"] * q["y"] * abs(q["U"]) * u_tau / (abs(q["U"]) + u_tau)}


def shear_start(R, eps, c):
    return {"k": np.trace(R) / 2, "eps": eps}


def shear_stress(G, Om, s, c):
    # uses the rotation rate relative to the frame and forgets the frame's own: not the same law in two frames
    W = (G - G.T) / 2
    nu_t = 0.09 * s["k"] ** 2 / s["eps"] / (1 + 0.1 * np.sum(W * W) * (s["k"] / s["eps"]) ** 2)
    return 2 / 3 * s["k"] * np.eye(3) - nu_t * (G + G.T)


def shear_rate(G, Om, s, c):
    P = -np.sum(shear_stress(G, Om, s, c) * G)
    return {"k": P - s["eps"], "eps": s["eps"] / s["k"] * (1.44 * P - 1.92 * s["eps"])}
