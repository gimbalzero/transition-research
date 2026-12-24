"""Diagnosis S-DAMP-5: which part of version 1's length above y+ 30 is wrong.  Readings from simulations, no new form, no line.
Two views, version 1 on the linear total stress: (1) the U_b+ error at equal Re_tau by band; (2) its length over the simulation's,
sqrt(-uv)/(dU/dy), at fixed y+ and at fixed y/h.  An error of the damping's shape stays at fixed y+ as Re_tau changes; an error of the
outer length stays at fixed y/h.  Percentages and ratios only."""
import sys

import numpy as np

sys.argv = ["", "none"]
import low_re_refit as T  # noqa: E402

E, V = T.E, T.V
flows = [(k, v) for k, v in T.third.flows] + [("channel 1000", T.lee_moser(1000)), ("channel 5200", T.lee_moser(5200))]
YP, ETA = (20, 30, 40, 60, 80, 100, 150, 200, 300), (0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95)
print("U_b+ error of version 1, % of U_b: y+ 0-30, 30-100, 100 to y/h 0.2, y/h 0.2-0.5, 0.5-0.8, 0.8-1, total "
      "(bands that don't exist are 0)")
for name, d in flows:
    Rt = d["Rt"]
    y, _, S, _ = E.linear_stress(Rt, 3200, d["pipe"])
    w = (1 - y / Rt) ** (2 if d["pipe"] else 1)
    Sd = np.interp(y, d["yf"], d["S"])
    run = lambda f: np.r_[0.0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(y))]  # noqa: E731
    err = 100 * run((S - Sd) * w) / run(Sd * w)[-1]
    edges = np.maximum.accumulate([0, 30, min(100, Rt), 0.2 * Rt, 0.5 * Rt, 0.8 * Rt, Rt])
    print(f"{name:13s}", " ".join(f"{v:+6.2f}" for v in np.diff(np.interp(edges, y, err))), f"{err[-1]:+6.2f}")


def ratio(d, at):
    y, Rt = d["yf"], d["Rt"]
    keep = (y > 2) & (y < 0.985 * Rt)
    y, S = y[keep], np.abs(d["S"][keep])
    t = 1 - y / Rt
    sim = np.sqrt(np.maximum(t - S, 0)) / S
    r = V.length(y, y, t, t if d["pipe"] else 1.0) / np.maximum(sim, 1e-12)
    return [f"{np.interp(a, y, r):5.2f}" if a < 0.97 * Rt else "    -" for a in at]


print("\nversion 1's length over the simulation's, at y+", *YP)
for name, d in flows:
    print(f"{name:13s}", " ".join(ratio(d, YP)))
print("\nthe same at y/h", *ETA)
for name, d in flows:
    print(f"{name:13s}", " ".join(ratio(d, [e * d["Rt"] for e in ETA])))
