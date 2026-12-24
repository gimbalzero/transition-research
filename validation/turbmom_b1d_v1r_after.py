"""After the run: which step of the freeze page's estimate of the two channel references was wrong.  Data only, no solve.
Written after the result was known.  Reference = smooth DNS minus rough DNS over 0.2 <= (y - d)/H <= 0.3, split at the source's
smooth law ln(y+)/0.4 + 5.2.  Smooth channel DNS nearest in Re_tau: Hoyas & Jimenez 550, 950 and 2000, line in ln Re_tau."""
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
rough = np.array([[float(x) for x in s.split()] for s in (ROOT / "data/rough_wall/yang2022_G24_profiles.dat").read_text().splitlines()
                  if s and not s.startswith("#")])
centre = {r["case_inputs"]["Re_tau"]: r["value_centre"] for r in json.loads((ROOT / "reports/turbmom_ops/b1d/rows.json").read_text())["rows"]
          if r["quantity"] == "dU+"}
law = lambda y: np.log(y) / 0.4 + 5.2
eta = np.linspace(0.2, 0.3, 201)


def smooth(name):
    lines = (ROOT / f"data/channel_dns/hoyas_jimenez_{name}.prof").read_text().splitlines()
    t = np.array([[float(x) for x in s.split()] for s in lines if s.strip() and s.lstrip()[0] not in "%#"])
    return t[:, 0], t[:, 1], t[:, 2]                      # y/h, y+, U+


tables = [(t[1][-1] / t[0][-1], t) for t in map(smooth, ("Re550", "Re950", "Re2000"))]
print("Re_tau  smooth-law  law-rough  sum  row centre | expected: smooth-law  law-rough (eq. 2.9)  sum | source prints")
for Re in (750.0, 1000.0):
    us = [np.interp(eta, t[0], t[2]) for _, t in tables]
    i = max(1, int(np.searchsorted([r for r, _ in tables], Re)))
    f = math.log(Re / tables[i - 1][0]) / math.log(tables[i][0] / tables[i - 1][0])
    s = us[i - 1] + f * (us[i] - us[i - 1])
    r = rough[rough[:, 0] == Re]
    u = np.interp(eta * Re, r[:, 4], r[:, 5])
    a, b = float(np.mean(s - law(eta * Re))), float(np.mean(law(eta * Re) - u))
    y = eta * Re
    ea = float(np.mean(np.log(y) / 0.384 + 4.27 - law(y)))
    k = 0.105 * Re
    eb = math.log(k) / 0.4 + 5.2 - 8.48
    print(f"{Re:6.0f}  {a:+.3f}  {b:.3f}  {a + b:.3f}  {centre[Re]:.3f} | {ea:+.3f}  {eb:.3f}  {ea + eb:.3f} | {r[0, 3]:.3f}")
    shape = law(r[:, 4]) - r[:, 5]
    print("        law minus rough at (y-d)+ = " + ", ".join(f"{h * Re:.0f}: {np.interp(h * Re, r[:, 4], shape):.2f}" for h in (0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.6, 0.8)))
    print("        smooth minus law at y+    = " + ", ".join(f"{h * Re:.0f}: {np.interp(h, eta, s - law(y)):+.2f}" for h in (0.2, 0.25, 0.3)))
