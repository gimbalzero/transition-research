"""Mixing length on the thin cylinders from the blind reading of figure 3.6 and the exact stress; version 1's length beside it as a control.
Flat references at equal y+: plane channel at Re_tau 5186 (nearly constant stress) and at 182 (similar Re_tau), Lee & Moser, exact balance.
   python data/thin_cylinder_neves1992/length.py > data/thin_cylinder_neves1992/length.log"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE.parent
rows = [r for r in csv.DictReader(open(HERE / "blind_reading.csv")) if "3.6" in r["figure"]]
key = {"channel": "channel", "5": "a43", "11": "a21"}
read = {}
for r in rows:
    c = next(v for k, v in key.items() if r["curve"].strip().split("=")[-1].strip().endswith(k))
    read[c, float(r["yplus"])] = (float(r["value"]), float(r["error"]))
flat = {n: np.loadtxt(DATA / p, comments="%") for n, p in (("5186", "wall_budget_dns/channel_lee_moser/LM_Channel_5200_mean_prof.dat"),
                                                          ("182", "channel_dns_lm2015/LM_Channel_0180_mean_prof.txt"))}
Re = {"5186": 5185.897, "182": 182.088}
CASE = {"a43": (214.0, 214 / 5), "a21": (239.0, 239 / 11)}


def L(t, u):
    return np.sqrt(u) / (t - u)


def ref(n, y):
    t = 1 - y / Re[n]
    return L(t, t - np.interp(y, flat[n][:, 1], flat[n][:, 3]))


def v1(y, t, x):
    return 0.639 * np.log(t) + 0.352 * np.log(x) + np.log((1 - np.exp(-y * np.sqrt(t) / 25.2)) / (1 - np.exp(-y / 25.2)))


print("ln of the length over a flat wall's at equal y+; range: reading error of the stress (about 2 sigma) only")
print("case   y+   stress (channel 182)   against 5186               against 182              version 1 against its own at constant stress")
mean = {}
for c, (d, a) in CASE.items():
    for y in (10, 15, 20, 25, 30, 40):
        u, e = read[c, y]
        t = a / (a + y) * ((a + d) ** 2 - (a + y) ** 2) / ((a + d) ** 2 - a**2)
        g = {n: [np.log(L(t, u + s * e) / ref(n, y)) for s in (0, -1, 1)] for n in flat}
        m = v1(y, t, 1 + y / a)
        if 15 <= y <= 30:
            mean.setdefault(c, []).append((g["5186"][0], g["182"][0], m))
        print(f"{c}   {y:3d}   {t:.2f}   ({1 - y / Re['182']:.2f})      " + "   ".join(f"{g[n][0]:+.2f} ({g[n][1]:+.2f} to {g[n][2]:+.2f})" for n in ("5186", "182")) + f"      {m:+.2f}")
    own = np.mean([v1(y, 1 - y / Re["182"], 1.0) for y in (15, 20, 25, 30)])
    m = np.mean(mean[c], 0)
    print(f"{c}   like for like, mean: version 1 minus simulation, against 5186 {m[2] - m[0]:+.2f} ({m[2]:+.2f} and {m[0]:+.2f}), "
          f"against 182 {m[2] - own - m[1]:+.2f} ({m[2] - own:+.2f} and {m[1]:+.2f})")
    print(f"{c}   mean over 15, 20, 25, 30: " + ", ".join(f"{n} {v:+.2f}" for n, v in zip(("against 5186", "against 182", "version 1"), np.mean(mean[c], 0))))
print("figure's own channel against Lee & Moser at 182, stress: " + ", ".join(f"y+ {y}: {read['channel', y][0] - (1 - y / Re['182'] - np.interp(y, flat['182'][:, 1], flat['182'][:, 3])):+.3f}" for y in (10, 15, 20, 25, 30, 40)))
