"""python check_fresh.py : the way 'fresh' as coded (memory-sheared/sheory.py) against the same way kept perpendicular to the moved wave, N 36, made-up spectrum, S = 0.05. Prints the first-order readings' areas over the unsheared area, per S, and how far the answer sticks out along the wave."""
import numpy as np
from nudge import *
from sheory import Sheory
th = Sheory(36, .0169); k = np.maximum(np.sqrt(np.arange(th.K2 + 1)), 1); U = np.maximum(k, 1.5)**(-11 / 3) * np.exp(-5.2 * k * .0169**.75); U[0] = 0; U *= 2.25 / (U * th.cnt).sum(); t = np.linspace(0, .48, 21); H = th.rates0(U, t); S = .05; w = np.full(21, .024); w[[0, -1]] /= 2; o = {}
for s in (S, -S):
    G = th.fresh(th.answers(U, s, t, "size", H), U, s, t, H); K = np.array([th.waves(s, x, th.kr) for x in t]); P = np.eye(3) - K[..., :, None] * K[..., None, :] / (K**2).sum(-1)[..., None, None]; o["as coded", s] = G; o["perpendicular", s] = P @ G
    print("S %+.2f: largest part of the coded answer along its wave, over S: %.1e" % (s, np.abs(np.einsum("tki,tkij->tkj", K / np.sqrt((K**2).sum(-1))[..., None], G)).max() / S))
for q in ("as coded", "perpendicular"):
    for a, b in ((2.5, 5), (5, 8), (8, 12.1)):
        x, y = (th.singles(o[q, s], U, a, b) for s in (S, -S)); B = (x + y)[:, 0] @ w / 2; print("%-14s %4.1f to %4.1f: direction %+.4f, xy %+.4f, turning %+.4f" % (q, a, b, *((x - y)[:, 1:].T @ w / (2 * S) / B)))
