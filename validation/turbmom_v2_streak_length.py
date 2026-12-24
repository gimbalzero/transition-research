"""Exploration, screen-grade: what sets the length of the streaks, and does it repair the supply of the wall-normal motion?
Page: reports/turbmom_ops/ideas/v2_streak_length.md.  Nothing is fitted or tuned; each choice below was made once.
Length (paper).  In a mean shear S a wave with wavenumbers k_x along the stream and k_c across it is tilted at the rate S k_x (exact).  After a life T it has kept
its shape only if S k_x T <= k_c.  So the longest-lived pattern has   k_x/k_c = 1/(S T),  and with the eddies' own life T = k/eps:
    r = k_x/k_c = eps/(S k):  length over width = S k/eps.   Order of magnitude: the factor 1 is a choice; only r over its log-layer value is used.
Supply.  Exact: u gives up -2<p du/dx>, nothing if the streak doesn't vary along the stream; at a given pressure, proportional to k_x.  So the supply of
turbmom_v2_supply_carriage.py is multiplied by r/r_log, r_log = <-uv>/k = 0.3 (published, production = loss):
    M = (2/3) production (b/b_log)(r/0.3) = (2/3) eps (<-uv>/k)/0.3 (b/b_log).      The rest of that equation is unchanged.
Lines, written before the run.  (1) paper limits.  (2) Length: typical k_x/k_z of u in the simulated spectra (geometric mean), relative to its mean over the planes
with y+ > 90, within 25% of r relative to the same, on the planes below y+ 60.  One of them (Re 180, y+ 17) had been seen in another measure.  (3) <vv> within 15% at
y+ 5, 8, 10, 15, 20, 30 at every Re_tau.  Before the run the author had worked out by hand, from numbers already logged, that M falls to about 0.65 to 0.9 of the simulation."""
import csv
import os

import numpy as np
from scipy.linalg import solve_banded

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data/")
D = DATA + "channel_dns/"
ns = {"np": np, "solve_banded": solve_banded}
for name, a, b in (("turbmom_v2_pressure_transfer.py", "def share(", "def row("), ("turbmom_v2_supply_carriage.py", "def solve(", 'print("PAPER')):
    src = open(os.path.join(HERE, name), encoding="utf-8").read()
    exec(src[src.index(a):src.index(b)], ns)
share, solve, points = ns["share"], ns["solve"], ns["points"]
A0, R_LOG = 1.55, 0.3
B_LOG = share(1e6, 1 / 0.09 ** 0.5, 1 / (0.4 * 1e6), (3000, 400))
RUNS = {182: "hoyas_jimenez_Re180", 547: "hoyas_jimenez_Re550", 934: "hoyas_jimenez_Re950", 2004: "hoyas_jimenez_Re2000"}


def supply(uv, k, eps, b):
    return 2 / 3 * eps * uv / k / R_LOG * b / B_LOG


print("1. PAPER")
print("   log layer: M/eps = %.3f, wanted 2/3" % supply(0.3, 1.0, 1.0, B_LOG))
print("   endless streak (S T -> inf at fixed production): r -> 0, M -> 0")
f = [supply(1e-3 * q ** 3, 0.1 * q ** 2, 0.2, share(q, 0.1 * q * q, 0.2, (1200, 160))) for q in (0.05, 0.025)]
print("   wall: M ~ y^%.1f, faster than the y^2 of the exact balance: that balance is kept" % (np.log(f[0] / f[1]) / np.log(2)))
print("   -uv <= k (always true, |uv| <= (uu+vv)/2 <= k): M <= %.1f eps, finite, also where S = 0" % (2 / 3 / R_LOG / B_LOG))


def flow(R):
    p, kb, vb = (np.loadtxt(D + RUNS[R] + s, comments="%") for s in (".prof", ".bal.kbal", ".bal.vv"))
    g = lambda y, t, c: np.interp(y, t[:, 1], t[:, c])
    k = lambda y: 0.5 * sum(g(y, p, c) ** 2 for c in (3, 4, 5))
    return p, kb, vb, g, k


print("2. LENGTH")
near, far = [], []
Rs = {180: 182, 550: 547, 950: 934, 2000: 2004}
for kind in ("", "_blind"):
    z = np.load(DATA + "channel_spectra_shape/shape_distributions%s.npz" % kind)
    if not kind:
        print("   arrays:", list(z.keys())[:4], "...")
    lk = np.linspace(np.log(1e-3), np.log(1e3), 49)
    c = 0.5 * (lk[1:] + lk[:-1])
    for q in csv.DictReader(open(DATA + "channel_spectra_shape/shape_measures%s.csv" % kind)):
        if q["quantity"] != "uu" or int(q["Re_tau"]) not in Rs:
            continue
        key = [n for n in z.keys() if q["Re_tau"] in n.split("_")[0] and n.endswith("uu") and ("_%s_" % q["plane"] in n or "_p%s_" % q["plane"] in n or "j%02d" % int(q["plane"]) in n)]
        if len(key) != 1:
            print("   no array for", q["Re_tau"], q["plane"], key)
            continue
        w = z[key[0]]
        shape = float(np.exp((w * (c[:, None] - c[None, :])).sum() / w.sum()))
        p, kb, vb, g, k = flow(Rs[int(q["Re_tau"])])
        y = float(q["y_plus"])
        S = 1 - y / p[-1, 1] + g(y, p, 10)
        r = -g(y, kb, 2) / (S * k(y))
        a = float(q["a"])
        (near if y < 60 else far if y > 90 else []).append((int(q["Re_tau"]), y, shape, r, (a / (1 - a)) ** 0.5))
if near and far:
    m = np.array(far)[:, 2:].mean(0)
    print("   planes above y+ 90: %d, k_x/k_z %.3f, r %.3f, root-mean-square measure %.3f" % (len(far), *m))
    for R, y, s, r, a in near:
        print("   Re %4d y+ %5.1f  k_x/k_z %.3f  relative %.2f   r relative %.2f   r over measured %.2f   (other measure, relative %.2f)" % (R, y, s, s / m[0], r / m[1], r / m[1] / s * m[0], a / m[2]))

print("3. <vv>")
Y = np.array([2., 5, 8, 10, 15, 20, 30, 50, 80])
print("%-34s" % "over simulation;  y+", " ".join("%7g" % q for q in Y))
miss, ten = 0, {}
for R in RUNS:
    p, kb, vb, g, k = flow(R)
    out = {}
    for n in (1500, 3000):
        y = points(float(p[-1, 1]), n)
        eps, tau, uv, vv = -g(y, kb, 2), np.maximum(1 - y / y[-1], 1e-6), np.abs(g(y, p, 10)), g(y, p, 4) ** 2
        nut = np.clip(uv / np.maximum(tau - uv, 1e-3), 0, 0.12 * R)
        q = np.geomspace(0.3, y[-1], 120)
        b = np.interp(y, q, [share(a, k(a), -g(a, kb, 2)) for a in q], left=0)
        M = supply(uv, np.maximum(k(y), 1e-9), eps, b)
        out[n] = np.interp(Y, y, solve(y, M, np.r_[0, 12 / y[1:] ** 2] + 2 / 3 * eps / (A0 * np.maximum(tau, 0.05)), nut))
        M2 = g(y, vb, 4) + g(y, vb, 5) + np.r_[0, 4 * vv[1:] / y[1:] ** 2]
        made = np.interp(Y, y, M) / np.interp(Y, y, M2)
    sim = g(Y, p, 4) ** 2
    assert np.abs(out[1500] / out[3000] - 1)[1:].max() < 0.02
    print("Re_tau", R)
    print("   %-31s" % "<vv>", " ".join("%7.2f" % z for z in out[3000] / sim))
    print("   %-31s" % "made", " ".join("%7.2f" % z for z in made))
    miss = max(miss, np.abs(out[3000] / sim - 1)[1:7].max())
    ten[R] = out[3000][3]
    ten["sim", R] = sim[3]
print("largest miss, y+ 5 to 30: %.0f%%" % (100 * miss))
print("speed effect at y+ 10, ln(182/2004): %.2f, simulation %.2f" % (np.log(ten[182] / ten[2004]), np.log(ten["sim", 182] / ten["sim", 2004])))
