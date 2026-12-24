"""Exploration, screen-grade: is the wall-normal motion near a wall made further out and carried in?  Page: reports/turbmom_ops/ideas/v2_supply_carriage.md
Equation (wall units, V = <vv>):   0 = M - 12 V/y^2 - (2/3) (eps/(1.55 tau)) V + d/dy[(1 + nu_t) dV/dy],   V(0) = 0, dV/dy = 0 at the centre.
  12 V/y^2: exact at the wall, where loss 8 V/y^2 and pressure 4 V/y^2 both take energy.  Alone with viscosity it gives V ~ y^4, and what is made at s
    arrives at y < s as (s/7) (y/s)^4: the survival of the trip.
  (2/3) eps: loss of one component at high Re, written so that V = 1.55 tau far out (Heisel et al. 2026).
  M = (2/3) (production) b/b_log: what is made, cut by the share b of each wave that the wall lets through (turbmom_v2_pressure_transfer.py);
    b_log its value in a log layer, so that M = loss there.  nu_t = -<uv>/S, the eddies carry V as they carry momentum (chosen, factor 1).
Nothing is fitted.  Read from the simulation: production, eps, tau, nu_t, k.
Paper checks first, no data.  Then the line, written before the run: V within 15% of the simulation at y+ 5, 8, 10, 15, 20, 30 at every Re_tau.
Author's guess before the run: too high near y+ 10.  Diagnostic beside it: the same equation with M read from the simulation tests the carriage alone."""
import os

import numpy as np
from scipy.linalg import solve_banded

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(os.path.dirname(HERE), "data/channel_dns/")
RUNS = {182: "hoyas_jimenez_Re180", 547: "hoyas_jimenez_Re550", 934: "hoyas_jimenez_Re950", 2004: "hoyas_jimenez_Re2000"}
src = open(os.path.join(HERE, "turbmom_v2_pressure_transfer.py"), encoding="utf-8").read()
ns = {"np": np}
exec(src[src.index("def share("):src.index("def row(")], ns)
share = ns["share"]
A0 = 1.55
K_LOG = 1 / 0.09 ** 0.5
B_LOG = share(1e6, K_LOG, 1 / (0.4 * 1e6), (3000, 400))


def solve(y, M, sink, nut):
    """conservative differences on the points y (y[0] = 0), V(0) = 0, no flux at the last point"""
    n = len(y)
    f = (1 + 0.5 * (nut[1:] + nut[:-1])) / np.diff(y)
    h = np.empty(n)
    h[1:-1], h[-1] = 0.5 * (y[2:] - y[:-2]), 0.5 * (y[-1] - y[-2])
    a = np.zeros((3, n))
    r = np.zeros(n)
    a[1, 0] = 1
    a[1, 1:] = -f - sink[1:] * h[1:]
    a[1, 1:-1] -= f[1:]
    a[2, :-1] = f
    a[0, 2:] = f[1:]
    r[1:] = -M[1:] * h[1:]
    return solve_banded((1, 1), a, r)


def points(R, n):
    return R * np.sinh(np.linspace(0, 1, n) * np.arcsinh(R / 0.5)) * 0.5 / R


print("PAPER (no data)")
y = points(100., 4000)
wall = np.r_[0, 12 / y[1:] ** 2]
V = solve(y, np.where((y > 39) & (y < 41), 1.0, 0.0), wall, 0 * y)
at = lambda q, y=y: np.interp(q, y, V)
print("  power at the wall, supply only at y = 40: %.2f (exact 4)" % (np.log(at(4) / at(2)) / np.log(2)))
print("  arriving at y = 10 over the exact (s/7)(y/s)^4 without an outer wall: %.2f" % (at(10) / (2 * 40 / 7 * (10 / 40) ** 4)))
R = 1e6
y = points(R, 6000)
t = np.maximum(1 - y / R, 1e-9)
S = np.sqrt(t) / (0.4 * np.maximum(y, 1))
V = solve(y, 2 / 3 * t * S, np.r_[0, 12 / y[1:] ** 2] + 2 / 3 * S / A0, t / S)
print("  log layer, V/tau at y/R 0.0001, 0.001, 0.01 (wanted 1.55):", np.round([np.interp(q * R, y, V / t) for q in (1e-4, 1e-3, 1e-2)], 3))
print("  no production gives V = %g; all sinks and M have one sign, so V >= 0; M <= production: b/b_log at most %.2f, times 2/3" % (np.abs(solve(y, 0 * y, 1 + 0 * y, 0 * y)).max(), 1 / B_LOG))

print("DATA;  b_log = %.3f" % B_LOG)
Y = np.array([2., 5, 8, 10, 15, 20, 30, 50, 80])
print("%-34s" % "form over simulation;  y+", " ".join("%7g" % q for q in Y))
worst, ten = {}, {}
for R, name in RUNS.items():
    p, kb, vb = (np.loadtxt(D + name + s, comments="%") for s in (".prof", ".bal.kbal", ".bal.vv"))
    out = {}
    for n in (1500, 3000):
        y = points(float(p[-1, 1]), n)
        g = lambda t, c: np.interp(y, t[:, 1], t[:, c])
        k, eps, prod = 0.5 * sum(g(p, c) ** 2 for c in (3, 4, 5)), -g(kb, 2), np.maximum(g(kb, 3), 0)
        tau, uv, vv = np.maximum(1 - y / y[-1], 1e-6), np.abs(g(p, 10)), g(p, 4) ** 2
        nut = np.clip(uv / np.maximum(tau - uv, 1e-3), 0, 0.12 * R)
        q = np.geomspace(0.3, y[-1], 120)
        b = np.interp(y, q, [share(a, np.interp(a, y, k), np.interp(a, y, eps)) for a in q], left=0)
        sink = np.r_[0, 12 / y[1:] ** 2] + 2 / 3 * eps / (A0 * np.maximum(tau, 0.05))
        M1 = 2 / 3 * prod * b / B_LOG
        M2 = g(vb, 4) + g(vb, 5) + np.r_[0, 4 * vv[1:] / y[1:] ** 2]
        out[n] = {f: np.interp(Y, y, solve(y, M, sink, nut)) for f, M in (("equation", M1), ("carriage only", M2))}
        made = np.interp(Y, y, M1) / np.interp(Y, y, M2)
    sim = np.interp(Y, p[:, 1], p[:, 4] ** 2)
    print("Re_tau", R)
    for f, v in out[3000].items():
        assert np.abs(out[1500][f] / v - 1)[1:].max() < 0.02, (R, f, out[1500][f] / v)
        print("   %-31s" % f, " ".join("%7.2f" % z for z in v / sim))
        worst[f] = max(worst.get(f, 0), np.abs(v / sim - 1)[1:7].max())
        ten[f, R] = v[3]
    print("   %-31s" % "made, equation over simulation", " ".join("%7.2f" % z for z in made))
    ten["sim", R] = sim[3]
print("largest miss, y+ 5 to 30:", {f: "%.0f%%" % (100 * v) for f, v in worst.items()})
print("speed effect at y+ 10, ln(182/2004):", {f: round(float(np.log(ten[f, 182] / ten[f, 2004])), 2) for f in ("sim", "equation", "carriage only")})
