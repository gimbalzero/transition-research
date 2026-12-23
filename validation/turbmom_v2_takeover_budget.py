"""Exploration, screen-grade: what sets how fast eddies take the stress over from viscosity, y+ 5 to 20?  Simulated channels only, no solve of a flow.
Exact: tau = 1 - y/R = S + (-uv);  -uv/S = <vv> T defines T.  <vv> has no production: only pressure feeds it.
Line written before the run: from Re_tau 182 to 2004, at y+ 8, 10, 12, 15 and 20, <vv> is the CARRIER of the slower takeover if it holds at least 70% of the
change of ln(-uv/S) at every one; T is the carrier if it does; else shared.  Page: reports/turbmom_ops/ideas/v2_takeover_budget.md"""
import os

import numpy as np

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/channel_dns/")
RUNS = {182: "hoyas_jimenez_Re180", 547: "hoyas_jimenez_Re550", 934: "hoyas_jimenez_Re950", 2004: "hoyas_jimenez_Re2000", 4179: "lozano_jimenez_Re4200"}
K, A, P = 0.401, 25.2, 0.639
Y = np.array([5., 8, 10, 12, 15, 20, 30])


def read(name):
    return np.loadtxt(D + name, comments="%")


def show(label, v, form="%8.3f"):
    print("   %-38s" % label + " ".join(form % x for x in v))


got = {}
for R, f in RUNS.items():
    p = read(f + ".prof")
    y, vv, uv = p[:, 1], p[:, 4] ** 2, -p[:, 10]
    Re = p[-1, 1] / p[-1, 0]
    at = lambda q: np.interp(Y, y, q)
    S = 1 - y / Re - uv
    t = 1 - Y / Re
    L = K * Y * (1 - np.exp(-Y * np.sqrt(t) / A)) * t ** P
    Sr = 2 * t / (1 + np.sqrt(1 + 4 * L ** 2 * t))
    got[R] = dict(nut=at(uv) / at(S), vv=at(vv), rule=t / Sr - 1, t=t, share=at(uv) / t)
    got[R]["T"] = got[R]["nut"] / got[R]["vv"]
print("y+", " " * 38, " ".join("%8g" % q for q in Y))
for R, g in got.items():
    print("Re_tau", R)
    show("share of the stress carried by eddies", g["share"])
    show("eddy/molecular viscosity, simulation", g["nut"])
    show("the same, version 1", g["rule"])
    show("<vv>", g["vv"])
    show("T", g["T"], "%8.2f")
print("change from 2004, in ln")
for R in (182, 547, 934, 4179):
    a, b = got[R], got[2004]
    print("Re_tau", R)
    for k, name in (("nut", "eddy viscosity, simulation"), ("rule", "eddy viscosity, version 1"), ("vv", "<vv>"), ("T", "T")):
        show(name, np.log(a[k] / b[k]))
    show("<vv>, part of the change", np.log(a["vv"] / b["vv"]) / np.log(a["nut"] / b["nut"]), "%8.2f")
print("budget of the energy k, as a share of production; and of <vv>, times 1000")
for R in (182, 547, 934, 2004):
    k, v = read(RUNS[R] + ".bal.kbal"), read(RUNS[R] + ".bal.vv")
    print("Re_tau", R)
    for name, c in (("lost to heat", 2), ("moved by eddies", 6), ("moved by viscosity", 7), ("moved by pressure", 5)):
        show("k: " + name, np.interp(Y, k[:, 1], k[:, c]) / np.interp(Y, k[:, 1], k[:, 3]))
    show("production of k", np.interp(Y, k[:, 1], k[:, 3]))
    show("<vv>: pressure, both parts", 1000 * np.interp(Y, v[:, 1], v[:, 4] + v[:, 5]), "%8.2f")
    show("<vv>: lost to heat", 1000 * np.interp(Y, v[:, 1], v[:, 2]), "%8.2f")
    show("<vv>: moved by eddies and viscosity", 1000 * np.interp(Y, v[:, 1], v[:, 6] + v[:, 7]), "%8.2f")
print("published formula for <vv> (Heisel, Deshpande & Katul 2026, eq. 11, C_w 0.65) from the simulation's stress and loss, over the simulation's <vv>")
Z = np.array([10., 15, 20, 30, 50, 80])
print("y+", " " * 38, " ".join("%8g" % q for q in Z))
for R in (182, 547, 934, 2004):
    p, k = read(RUNS[R] + ".prof"), read(RUNS[R] + ".bal.kbal")
    t, eps = 1 - Z / R, -np.interp(Z, k[:, 1], k[:, 2])
    r = t ** 1.5 * eps ** -0.75
    show("Re_tau %d" % R, t * (1.55 - 1.5 * 0.65 * r ** (-2 / 3) - 18 * r ** -2.0) / np.interp(Z, p[:, 1], p[:, 4] ** 2), "%8.2f")
