"""Exploration, screen-grade: how much energy does pressure pass into the wall-normal motion near a wall?
Page: reports/turbmom_ops/ideas/v2_pressure_transfer.md
Balance of <vv> (exact): 0 = PI - loss_vv + d2<vv>/dy2 - d<vvv>/dy,  PI = -2 <v dp/dy>, no production.
Exact at the wall: v = a y^2 gives loss_vv = 8 <aa> y^2, viscous transport 12 <aa> y^2, so PI = -4 <aa> y^2: pressure TAKES energy there.
Form A: PI = C (eps/k) ( b 2k/3 - <vv> ).  Pressure evens out the directions, but towards what the wall lets through, b 2k/3, not towards 2k/3.
  b = share of an isotropic <vv> that survives the wall: each wave solved with v = dv/dy = 0 (turbmom_v2_wall_blocking.py), Pope's spectrum with the
      flow's own k and eps at that distance.  b ~ y^4 at the wall.
  C: at the wall eps/k = 2/y^2 and b k -> 0 faster, so PI -> -2 C <aa> y^2: the exact limit gives C = 2.  Nothing is fitted.
  The rapid part is left out: for isotropic eddies in shear its exact (Crow) value for this component is zero.
Form B: A plus the usual rapid term 0.6 (2/3) production, times b.  Control: A without the wall, b = 1.
Read from the simulation: k, eps, <vv>, production.
Line written before the run: PI within 30% of the simulation at y+ 8, 10, 15, 20, 30 at every Re_tau; else the form fails."""
import os

import numpy as np

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/channel_dns/")
RUNS = {182: "hoyas_jimenez_Re180", 547: "hoyas_jimenez_Re550", 934: "hoyas_jimenez_Re950", 2004: "hoyas_jimenez_Re2000"}
Y = np.array([1., 2, 3, 5, 8, 10, 15, 20, 30, 50, 80])
LINE = slice(4, 9)


def share(y, k, eps, n=(400, 160)):
    """b: <vv> with the wall over <vv> without it, slow waves"""
    L, eta = k ** 1.5 / eps, eps ** -0.25
    x = np.linspace(np.log(1e-3 / max(L, y, eta)), np.log(20 / eta), n[0])
    g, w = np.polynomial.legendre.leggauss(n[1])
    q = np.exp(x)[:, None]
    k2, kh, ql = q * g, q * np.sqrt(1 - g * g), np.exp(x) * L
    E = np.exp(x) ** (-5 / 3) * (ql / np.sqrt(ql ** 2 + 6.78)) ** (11 / 3) * np.exp(-5.2 * (((np.exp(x) * eta) ** 4 + 0.4 ** 4) ** 0.25 - 0.4))
    v = np.exp(1j * k2 * y) - (1 + (kh + 1j * k2) * y) * np.exp(-kh * y)
    ang = 0.5 * w * (1 - g * g)
    return float(np.trapezoid(E * np.exp(x) * (ang * np.abs(v) ** 2).sum(1), x) / np.trapezoid(E * np.exp(x) * ang.sum(), x))


def row(label, v, form="%8.2f"):
    print("  %-30s" % label + " ".join(form % q for q in v))


worst = {"A": 0.0, "B": 0.0, "b = 1": 0.0}
print("%-32s" % "y+" + " ".join("%8g" % q for q in Y))
for R, name in RUNS.items():
    p, kb, vb = (np.loadtxt(D + name + s, comments="%") for s in (".prof", ".bal.kbal", ".bal.vv"))
    at = lambda t, c: np.interp(Y, t[:, 1], t[:, c])
    k = 0.5 * sum(np.interp(Y, p[:, 1], p[:, c] ** 2) for c in (3, 4, 5))
    vv, eps, prod = np.interp(Y, p[:, 1], p[:, 4] ** 2), -at(kb, 2), at(kb, 3)
    PI = at(vb, 4) + at(vb, 5)
    b = np.array([share(*z) for z in zip(Y, k, eps)])
    b2 = np.array([share(*z, (900, 320)) for z in zip(Y, k, eps)])
    assert np.abs(b / b2 - 1).max() < 0.01
    A = 2 * eps / k * (b2 * 2 * k / 3 - vv)
    forms = {"A": A, "B": A + b2 * 0.4 * prod, "b = 1": 2 * eps / k * (2 * k / 3 - vv)}
    print("Re_tau %d" % R)
    row("PI, simulation, x 1000", 1000 * PI)
    row("exact wall limit, -4 vv/y^2", -4000 * vv / Y ** 2)
    row("b", b2, "%8.4f")
    for f, v in forms.items():
        row("form %s, x 1000" % f, 1000 * v)
        worst[f] = max(worst[f], np.abs(v / PI - 1)[LINE].max())
    row("form A over simulation", A / PI)
print("largest miss, y+ 8 to 30:", {f: "%.0f%%" % (100 * v) for f, v in worst.items()})
