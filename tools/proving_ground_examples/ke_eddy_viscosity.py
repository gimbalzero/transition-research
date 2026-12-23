"""Standard k-epsilon eddy viscosity in homogeneous turbulence: it cannot feel rotation."""
import numpy as np

NAME = "k-epsilon eddy viscosity (blind to rotation)"
CONSTANTS = {"cmu": (0.09, "Launder & Spalding 1974"), "ce1": (1.44, "as cmu"), "ce2": (1.92, "as cmu, decay")}


def shear_start(R, eps, c):
    return {"k": np.trace(R) / 2, "eps": eps}


def shear_stress(G, Om, s, c):
    nu_t = c["cmu"] * s["k"] ** 2 / s["eps"]
    return 2 / 3 * s["k"] * np.eye(3) - nu_t * (G + G.T)


def shear_rate(G, Om, s, c):
    P = -np.sum(shear_stress(G, Om, s, c) * G)
    return {"k": P - s["eps"], "eps": s["eps"] / s["k"] * (c["ce1"] * P - c["ce2"] * s["eps"])}
