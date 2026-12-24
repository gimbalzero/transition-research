"""Exploration, screen-grade: how much of the eddies' energy does the work?  Page: reports/turbmom_ops/ideas/v2_working_energy.md.  Nothing fitted or tuned.
Paper.  The wall lets a wave much longer than the distance y carry no v, so no stress (exact in the limit k y -> 0: v ~ (k y)^2).  Such waves only slide.  The energy
that works is that of the waves up to a size in proportion to y.  In Kolmogorov's range the energy of all waves shorter than l is proportional to (eps l)^(2/3), so
    k_a = K (0.4 eps y)^(2/3),   never more than k.   In a log layer eps = tau^(3/2)/(0.4 y), so k_a = K tau, and <-uv>/k_a = 0.3 (published) gives K = 1/0.3.
k_a takes the place of k everywhere in turbmom_v2_streak_length.py: eddy life k_a/eps, streak length S k_a/eps, eddy size in b.  The rest is unchanged:
    M = (2/3) eps (<-uv>/k_a)/0.3 (b/b_log).
Assumed: Kolmogorov's range down to y+ 5, where it does not exist; a sharp cut; the same proportion of y everywhere.
Lines, before the run: paper limits; then <vv> within 15% at y+ 5, 8, 10, 15, 20, 30 at every Re_tau.  Only if that passes: pipes and flat plates, not used so far.
Author's estimate by hand before the run: better at Re_tau 2004, too high at y+ 10 at 182, speed effect not repaired."""
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "turbmom_v2_streak_length.py"), encoding="utf-8").read()
ns = {"__file__": os.path.join(HERE, "turbmom_v2_streak_length.py")}
exec(src[src.index("import csv"):src.index('print("1. PAPER")')], ns)
low = src.index("def flow(R)")
exec(src[low:src.index('print("2. LENGTH")')], ns)
share, solve, points, supply, flow, B_LOG, A0 = (ns[q] for q in ("share", "solve", "points", "supply", "flow", "B_LOG", "A0"))


def working(k, eps, y):
    return np.minimum(k, (0.4 * eps * y) ** (2 / 3) / 0.3)


print("PAPER")
for tau, y, k in ((1.0, 1e4, 4.0), (1.0, 1e4, 9.0), (0.5, 1e4, 9.0)):
    e = tau ** 1.5 / (0.4 * y)
    a = working(k, e, y)
    print("  log layer, stress %.1f, all energy %.0f: working energy/stress %.3f (wanted 3.333), M/eps %.3f (wanted 0.667)" % (tau, k, a / tau, supply(0.3 * a, a, e, share(y, a, e, (3000, 400))) / e))
print("  wall: k ~ y^2 is below y^(2/3), so k_a = k and the exact balance is kept: k_a/k at y = 0.01 is", working(0.1 * 1e-4, 0.2, 0.01) / (0.1 * 1e-4))
print("  never above k; no loss, no working energy:", working(4.0, 0.0, 10.0))
print("DATA")
Y = np.array([2., 5, 8, 10, 15, 20, 30, 50, 80])
print("%-34s" % "y+", " ".join("%7g" % q for q in Y))
miss, ten = 0, {}
for R in (182, 547, 934, 2004):
    p, kb, vb, g, k = flow(R)
    out = {}
    for n in (1500, 3000):
        y = points(float(p[-1, 1]), n)
        eps, tau, uv, vv = -g(y, kb, 2), np.maximum(1 - y / y[-1], 1e-6), np.abs(g(y, p, 10)), g(y, p, 4) ** 2
        nut = np.clip(uv / np.maximum(tau - uv, 1e-3), 0, 0.12 * R)
        q = np.geomspace(0.3, y[-1], 120)
        ka = working(np.maximum(k(y), 1e-9), eps, np.maximum(y, 1e-9))
        b = np.interp(y, q, [share(a, np.interp(a, y, ka), np.interp(a, y, eps)) for a in q], left=0)
        M = supply(uv, np.maximum(ka, 1e-9), eps, b)
        M[0] = 0
        out[n] = np.interp(Y, y, solve(y, M, np.r_[0, 12 / y[1:] ** 2] + 2 / 3 * eps / (A0 * np.maximum(tau, 0.05)), nut))
        M2 = g(y, vb, 4) + g(y, vb, 5) + np.r_[0, 4 * vv[1:] / y[1:] ** 2]
    sim = g(Y, p, 4) ** 2
    assert np.abs(out[1500] / out[3000] - 1)[1:].max() < 0.02
    print("Re_tau", R)
    for label, v in (("working part of the energy", np.interp(Y, y, ka) / k(Y)), ("made, over simulation", np.interp(Y, y, M) / np.interp(Y, y, M2)), ("<vv>, over simulation", out[3000] / sim)):
        print("   %-31s" % label, " ".join("%7.2f" % z for z in v))
    miss = max(miss, np.abs(out[3000] / sim - 1)[1:7].max())
    ten[R], ten["sim", R] = out[3000][3], sim[3]
print("largest miss, y+ 5 to 30: %.0f%%" % (100 * miss))
print("speed effect at y+ 10, ln(182/2004): %.2f, simulation %.2f" % (np.log(ten[182] / ten[2004]), np.log(ten["sim", 182] / ten["sim", 2004])))
