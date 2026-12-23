"""Step 7: mean ln(S/S at 5186) over y+ 10-40 for E1, E2, E3.  usage: forced.py card|control"""
import sys

import numpy as np

from common import flows, laws, script_law, starter

arg = sys.argv[1]
R = flows()["c5186"][1]
yz = np.linspace(10, 40, 301)
if arg == "control":
    runs = [("control", starter.control(), starter.control())]
else:
    card = int(arg)
    runs = [("mine", laws.law(card, "channel"), laws.law(card, "forced")), ("script", script_law(card, "channel"), script_law(card, "channel"))]
for who, chan, forc in runs:
    yc, Sc, _, _ = starter.solve("channel", R, chan)
    out = []
    for which in ("E1", "E2", "E3"):
        for n in (4000, 8000):
            y, tau, S = starter.forced(which, forc, n)
            out.append(float(np.mean(np.log(np.interp(yz, y, S) / np.interp(yz, yc, Sc)))))
    print(f"E card {arg} {who}: E1 {out[0]:+.4f} E2 {out[2]:+.4f} E3 {out[4]:+.4f}; change on doubling the grid",
          " ".join(f"{out[i + 1] - out[i]:+.1e}" for i in (0, 2, 4)))
