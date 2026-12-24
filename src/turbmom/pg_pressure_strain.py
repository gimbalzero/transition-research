"""Published Reynolds-stress models in homogeneous turbulence, for the proving ground's example candidates.
phi = -(g1 eps + g1s P) b + g2 eps (b b - tr/3) + k [(g3 - g3s |b|) S + g4 (b S + S b - 2/3 tr) + g5 (b W' + W b')],
b the anisotropy <u_i u_j>/2k - delta/3, W the absolute rotation rate; dissipation d eps/dt = eps/k (ce1 P - ce2 eps).
Constants as validation/turbmom_v2_class_limit.py writes these models; SSG's quadratic return term g2 is added."""
import numpy as np

I3 = np.eye(3)
_SRC = "published model"
LRR_IP = {k: (v, _SRC) for k, v in dict(g1=3.6, g1s=0.0, g2=0.0, g3=0.8, g3s=0.0, g4=1.2, g5=1.2, ce1=1.44, ce2=1.92).items()}
LRR_QI = {k: (v, _SRC) for k, v in dict(g1=3.0, g1s=0.0, g2=0.0, g3=0.8, g3s=0.0, g4=(18 * 0.4 + 12) / 11, g5=(20 - 14 * 0.4) / 11,
                                        ce1=1.44, ce2=1.92).items()}
SSG = {k: (v, _SRC) for k, v in dict(g1=3.4, g1s=1.8, g2=4.2, g3=0.8, g3s=1.3, g4=1.25, g5=0.4, ce1=1.44, ce2=1.83).items()}


def start(R, eps, c):
    return {"R": R, "eps": eps}


def rate(G, Om, s, c):
    R, eps = s["R"], s["eps"]
    k = np.trace(R) / 2
    b = R / (2 * k) - I3 / 3
    S = (G + G.T) / 2
    W = (G - G.T) / 2 + Om
    production = -(G @ R + R @ G.T)
    P = np.trace(production) / 2
    coriolis = -2 * (Om @ R - R @ Om)
    bS = b @ S
    phi = (-(c["g1"] * eps + c["g1s"] * P) * b + c["g2"] * eps * (b @ b - np.sum(b * b) / 3 * I3)
           + k * ((c["g3"] - c["g3s"] * np.sqrt(np.sum(b * b))) * S + c["g4"] * (bS + bS.T - 2 / 3 * np.trace(bS) * I3)
                  + c["g5"] * (b @ W.T + W @ b.T)))
    return {"R": production + coriolis + phi - 2 / 3 * eps * I3, "eps": eps / k * (c["ce1"] * P - c["ce2"] * eps)}
