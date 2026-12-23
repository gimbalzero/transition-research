"""Exploration, screen-grade.  Seen first in the channels (turbmom_v2_takeover_budget.py), then written down before any flow below was read:
at one y+ from 8 to 20 the length  ell = (-uv/S)/v'  (v' = root of <vv>) is the same in every flow over a smooth wall.
Line: |ln(ell/ell of the channel at Re_tau 2004)| <= 0.05 at y+ 8, 10, 12, 15, 20.  A flow outside it refutes "every flow".
Compared beside it: the same difference for the eddy viscosity itself.  No solve, no target.  Page: reports/turbmom_ops/ideas/v2_takeover_budget.md"""
import os

import numpy as np

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/")
Y = np.array([8., 10, 12, 15, 20])


def table(path):
    """the numeric rows of a file with a text header"""
    out = []
    for line in open(D + path, encoding="utf-8", errors="replace"):
        try:
            row = [float(x) for x in line.split()]
        except ValueError:
            continue
        if len(row) >= 6 and (not out or len(row) == len(out[0])):
            out.append(row)
    return np.array(out)


def pair(y, S, uv, v):
    nut = np.interp(Y, y, uv) / np.interp(Y, y, S)
    return nut, nut / np.interp(Y, y, v)


def channel(name):
    p = table("channel_dns/" + name)
    uv = np.abs(p[:, 10])
    return pair(p[:, 1], 1 - p[:, 0] - uv, uv, p[:, 4])


def pipe(re):
    p = table(f"pipe_dns/Pipe_profiles_Retau{re}.dat")
    R = {500: 495.6}.get(re) or header(f"pipe_dns/Pipe_profiles_Retau{re}.dat")
    uv = np.abs(p[:, 6])
    return pair(p[:, 0], 1 - p[:, 0] / R - uv, uv, np.sqrt(p[:, 4]))


def header(path):
    for line in open(D + path, encoding="utf-8"):
        if "Friction Reynolds number" in line:
            return float(line.split("=")[1])


def plate(re):
    p = table(f"bl_dns/vel_{re}_dns.prof")
    return pair(p[:, 1], p[:, 12], np.abs(p[:, 6]), p[:, 4])


def couette(re):
    p = table(f"couette_dns/coue{re}.dat")
    uv = np.abs(p[:, 6])
    return pair(p[:, 1], 1 - uv, uv, p[:, 4])


nut0, ell0 = channel("hoyas_jimenez_Re2000.prof")
print("y+                                       ", " ".join("%6g" % q for q in Y), "  within 0.05")
print("ell, channel 2004                        ", " ".join("%6.3f" % q for q in ell0))
worst = {}
for kind, f, cases in (("channel (seen)", lambda r: channel(f"hoyas_jimenez_Re{r}.prof"), ("180", "550", "950")), ("pipe", pipe, (500, 1140, 2000, 6000)),
                       ("flat plate", plate, ("0670", "1000", "2000", "4060")), ("Couette", couette, (171, 260, 507, 986))):
    for c in cases:
        nut, ell = f(c)
        a, b = np.log(nut / nut0), np.log(ell / ell0)
        worst.setdefault(kind, []).append(np.abs(b).max())
        print("%-15s %5s  ln eddy viscosity ratio " % (kind, c), " ".join("%+6.3f" % q for q in a))
        print("%-15s %5s  ln ell ratio            " % (kind, c), " ".join("%+6.3f" % q for q in b), "  ", "yes" if np.abs(b).max() <= 0.05 else "NO")
print("largest difference by kind:", {k: round(float(max(v)), 3) for k, v in worst.items()})
