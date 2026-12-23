"""Test 1 of reports/turbmom_ops/b1d/v2_broken_assumption.md: swap one lump at a time. Shared by the rehearsal and, after its gate, the run.
b = (b11, b22, b12), S = 1, x = eps/(S k). R: rapid part over S k. L: everything else that isn't exact, over S k."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from turbmom_v2_tid_common import rate

FLOOR, HALVE, H = .040, .5, .05
E12 = np.array([0., 0., .4])                           # the exact start of the rapid part, 0.8 S: inside rate()


def exact(b, x):
    """2 db/dt from production, dilution and isotropic dissipation alone."""
    return 2 * rate(b, x, np.zeros(6), 0.) - E12


def rapid(b, g):
    """model R of the constants g = g1, g1s, g3s, g4, g5"""
    return 2 * rate(b, 0., np.array([0., *g[1:], 0.]), 0.) - exact(b, 0.)


def lump(b, x, g):
    return -g[0] * x * b


def march(b0, t, f):
    """b at the stations t from db/dt = f(t, b)"""
    b, out = np.array(b0, float), [np.array(b0, float)]
    for a, c in zip(t, t[1:]):
        n = max(int(np.ceil((c - a) / H)), 1)
        h = (c - a) / n
        for i in range(n):
            s = a + i * h
            k1 = f(s, b); k2 = f(s + h / 2, b + h / 2 * k1); k3 = f(s + h / 2, b + h / 2 * k2); k4 = f(s + h, b + h * k3)
            b = np.clip(b + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), -.7, .7)
        out.append(b)
    return np.array(out)


def swaps(run, g):
    """Errors [station, component] of the baseline and the two swaps. run: t, b [n, 3], x [n], R [n, 3] as printed."""
    t, b = run["t"], run["b"]
    X, B, Rm = PchipInterpolator(t, np.log(run["x"])), PchipInterpolator(t, b), PchipInterpolator(t, run["R"])
    x = lambda s: np.exp(X(s))
    dB = B.derivative()
    Lm = PchipInterpolator(t, np.array([2 * dB(s) - exact(B(s), x(s)) - Rm(s) for s in t]))
    f = {"0": lambda s, q: (exact(q, x(s)) + rapid(q, g) + lump(q, x(s), g)) / 2,
         "R": lambda s, q: (exact(q, x(s)) + Rm(s) + lump(q, x(s), g)) / 2,
         "L": lambda s, q: (exact(q, x(s)) + rapid(q, g) + Lm(s)) / 2}
    return {k: march(b[0], t, v)[1:] - b[1:] for k, v in f.items()}


def read(runs, g):
    """The reading for one paper: its runs pooled. Returns the name and e0, eR, eL."""
    e = [swaps(r, g) for r in runs]
    e0, eR, eL = (np.sqrt(np.mean(np.concatenate([d[k] for d in e])**2)) for k in "0RL")
    if e0 < FLOOR:
        return "not decided", (e0, eR, eL)
    r, l = eR <= HALVE * e0, eL <= HALVE * e0
    return ("rapid" if r and not l else "lump" if l and not r else "not decided"), (e0, eR, eL)
