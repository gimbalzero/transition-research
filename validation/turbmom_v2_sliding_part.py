"""Exploration, screen-grade: the part of the near-wall motion that only slides, without any number.  Page: reports/turbmom_ops/ideas/v2_sliding_part.md
Paper.  Motions much larger and slower than the wall layer only change the friction it feels: strength q = 1 + e, direction a (slow, small).  In the frame of the local friction
the layer is one universal state with mean U and stresses F (uu), V (vv), W (ww), C (-uv), functions of y q (dimensional analysis; exact in the limit).  Averaging over q and
a, with the mean friction fixed, <q^2 cos a> = 1, so m = <e> = A/4 - E/2, E = <e^2>, A = <a^2>, to second order:
   uu = F + m(2F + yF') + E(F + 2yF' + y^2F''/2) + A(W - F) + E(U + yU')^2        the last term is the sliding along the stream
   ww = W + m(2W + yW') + E(W + 2yW' + y^2W''/2) + A(F - W) + A U^2                the last term is the sliding across
   vv = V + m(2V + yV') + E(V + 2yV' + y^2V''/2)                                   no sliding term: large motions carry no v here
   -uv = C + m(2C + yC') + E(C + 2yC' + y^2C''/2) - A C/2
The ONE assumption: what a faster channel adds near the wall is only more of such large, slow motions.  No number enters.  Its two strengths are not predicted here; they are read at
the wall itself (uu/y^2 and ww/y^2 at y -> 0) and then every other height and vv and -uv follow.
Test: from Re_tau 2004 (as the state) to 547 and 934; 182 is shown only, its total stress isn't constant over the layer.
Line, before the run: added uu, added ww and added vv, each within 30% of the simulation at y+ 5, 8, 10, 15, 20, 30, for both.  Known relatives: quasi-steady theory (Chernyshenko and
co-workers), from memory; no novelty claimed."""
import os

import numpy as np
from scipy.interpolate import make_smoothing_spline

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/channel_dns/")
RUNS = {182: "hoyas_jimenez_Re180", 547: "hoyas_jimenez_Re550", 934: "hoyas_jimenez_Re950", 2004: "hoyas_jimenez_Re2000"}
Y = np.array([5., 8, 10, 15, 20, 30, 50])


def read(R):
    p = np.loadtxt(D + RUNS[R] + ".prof", comments="%")
    return p[:, 1], dict(U=p[:, 2], uu=p[:, 3] ** 2, vv=p[:, 4] ** 2, ww=p[:, 5] ** 2, uv=np.abs(p[:, 10]))


def at_wall(y, f):
    """limit of f/y^2 at the wall, linear in y over the points 0.3 < y+ < 1.5"""
    s = (y > 0.3) & (y < 1.5)
    return np.polyfit(y[s], f[s] / y[s] ** 2, 1)[1]


def terms(y, f):
    """f, y f', y^2 f'' at Y, from a spline in ln y"""
    s = (y > 0.5) & (y < 200)
    g = make_smoothing_spline(np.log(y[s]), f[s], lam=1e-9)
    x = np.log(Y)
    return g(x), g(x, 1), g(x, 2) - g(x, 1)


y0, f0 = read(2004)
T = {k: terms(y0, v) for k, v in f0.items()}
fw, ww = at_wall(y0, f0["uu"]), at_wall(y0, f0["ww"])
print("wall, uu/y^2 and ww/y^2 at 2004: %.4f %.4f" % (fw, ww))


def scale(k, E, A):
    f, f1, f2 = T[k]
    return (A / 4 - E / 2) * (2 * f + f1) + E * (f + 2 * f1 + f2 / 2)


# paper check: total stress stays 1 where C + U' = 1
E, A = 0.01, 0.02
print("paper: change of the total stress for a constant-stress layer: %.1e" % ((A / 4 - E / 2) * 2 + E - A / 2))
worst = {}
for R in (547, 934, 182):
    y, f = read(R)
    d = [at_wall(y, f["uu"]) - fw, at_wall(y, f["ww"]) - ww]
    # y -> 0:  F = fw y^2, W = ww y^2, U = y
    M = [[fw * (-2 + 6) + 4, fw + (ww - fw)], [ww * (-2 + 6), ww + (fw - ww) + 1]]
    E, A = np.linalg.solve(M, d)
    U, U1, _ = T["U"]
    model = {"uu": scale("uu", E, A) + A * (T["ww"][0] - T["uu"][0]) + E * (U + U1) ** 2,
             "ww": scale("ww", E, A) + A * (T["uu"][0] - T["ww"][0]) + A * U ** 2,
             "vv": scale("vv", E, A), "uv": scale("uv", E, A) - A * T["uv"][0] / 2}
    print("Re_tau %d against 2004:  E = %.4f, A = %.4f (change; must be negative for less sliding)" % (R, E, A))
    print("   %-22s" % "y+", " ".join("%7g" % q for q in Y))
    for k, m in model.items():
        sim = np.interp(Y, y, f[k]) - T[k][0]
        print("   %-22s" % ("change of %s, sim" % k), " ".join("%7.3f" % q for q in sim))
        print("   %-22s" % "      formula", " ".join("%7.3f" % q for q in m))
        if R != 182 and k != "uv":
            worst[R, k] = np.abs(m / sim - 1)[:6].max()
print("largest miss, y+ 5 to 30:", {"%d %s" % k: "%.0f%%" % (100 * v) for k, v in worst.items()})

print()
# Written after the channels were seen: added uu passed there (15%, 9%), added ww and vv failed.  So only the uu formula goes on, to flows not read for it.
# Line, before those were read: added uu within 30% at y+ 5 to 30, from the fastest case of the same kind to every slower one.  Rival: the plain shape U^2 with the same wall value.
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "turbmom_v2_takeover_other_flows.py"), encoding="utf-8").read()
ns = {"np": np, "D": os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/")}
exec(src[src.index("def table("):src.index("def pair(")], ns)
table = ns["table"]


def other(kind, case):
    if kind == "pipe":
        p = table("pipe_dns/Pipe_profiles_Retau%s.dat" % case)
        return p[:, 0], dict(U=p[:, 1], uu=p[:, 3], vv=p[:, 4], ww=p[:, 5])
    p = table(("bl_dns/vel_%s_dns.prof" if kind == "flat plate" else "couette_dns/coue%s.dat") % case)
    return p[:, 1], dict(U=p[:, 2], uu=p[:, 3] ** 2, vv=p[:, 4] ** 2, ww=p[:, 5] ** 2)


print("added uu in other flows, formula over simulation")
print("%-28s" % "y+", " ".join("%6g" % q for q in Y), "  within 30% to y+ 30")
for kind, cases in (("pipe", ("6000", "2000", "1140", "500")), ("flat plate", ("4060", "2000", "1000", "0670")), ("Couette, has rolls", ("986", "507", "260", "171"))):
    y0, f0 = other(kind, cases[0])
    T = {k: terms(y0, v) for k, v in f0.items()}
    fw, ww = at_wall(y0, f0["uu"]), at_wall(y0, f0["ww"])
    for c in cases[1:]:
        y, f = other(kind, c)
        d = [at_wall(y, f["uu"]) - fw, at_wall(y, f["ww"]) - ww]
        E, A = np.linalg.solve([[fw * 4 + 4, ww], [ww * 4, fw + 1]], d)
        sim = np.interp(Y, y, f["uu"]) - T["uu"][0]
        m = scale("uu", E, A) + A * (T["ww"][0] - T["uu"][0]) + E * (T["U"][0] + T["U"][1]) ** 2
        for label, v in (("", m / sim), ("   rival U^2", d[0] * T["U"][0] ** 2 / sim)):
            print("%-28s" % ("%s %s from %s" % (kind.split(",")[0], c, cases[0]) if not label else label), " ".join("%6.2f" % q for q in v), "  ", "yes" if np.abs(v - 1)[:6].max() <= 0.3 else "NO")
