"""Step 3: the pipe term switched off, at the Re_tau of the four simulated pipes.  usage: pipeterm.py card"""
import sys

import numpy as np

from common import flows, laws, starter

card = int(sys.argv[1])
F = flows()
offs = {"off": dict(area=False)}
if card == 2:
    offs = {"channel's law (p = 1/R)": dict(area=False), "weight only (chi = 1)": dict(chi=1.0)}
for name in ("p181", "p361", "p550", "p1000"):
    Re = F[name][1]
    y, S, U, Ub = starter.solve("pipe", Re, laws.law(card, "pipe"))
    for label, mv in offs.items():
        y2, S2, U2, Ub2 = starter.solve("pipe", Re, laws.law(card, "pipe", **mv))
        d = [100 * (np.interp(a, y2, S2) / np.interp(a, y, S) - 1) for a in (5, 15, 40)]
        print(f"PIPE card {card} {name} {label}: dS at y+ 5,15,40 {d[0]:+.3f} {d[1]:+.3f} {d[2]:+.3f} %; dU_b {100 * (Ub2 / Ub - 1):+.3f} %")
