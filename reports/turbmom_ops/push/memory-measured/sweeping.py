"""Lengths (area over the whole window) of the two curves at fixed points beside pure sweeping, exp(-(k u')^2 t^2 / 2), energy-weighted over each band. Unmarked control for singles.md. python sweeping.py"""
import numpy as np
for s, T in ((1, .72), (2, .60), (3, .72)):
    z = np.load("set%d.npz" % s); up = np.sqrt(2 * z["E"].sum(-1).mean() / 3); sp = z["spec"].mean(0); k = np.sqrt(np.arange(len(sp))); t = np.linspace(0, T, 21); L = lambda v: np.trapezoid(v / v[0], t); print("set %d, speed of one component %.2f" % (s, up))
    for i, (a, b) in ((1, (2.5, 5)), (2, (5, 8)), (3, (8, 12.7))):
        o = (k >= a) & (k < b); g = (sp[o][:, None] * np.exp(-(np.outer(k[o], t) * up)**2 / 2)).sum(0); print("  waves %g to %g: pure sweeping %.3f; fixed points: answer %.3f, average %.3f; moving: answer %.3f, average %.3f" % ((a, b, L(g)) + tuple(L(z[q].mean(0)[:, i]) for q in ("GE", "QE", "GL", "QL"))))
