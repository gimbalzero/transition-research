"""Exploration, screen-grade: can the wall's blocking, solved exactly for each eddy size, give <vv> at every distance from the wall?
Page: reports/turbmom_ops/ideas/v2_wall_blocking.md
Exact step.  Taking the divergence of the momentum equation removes the pressure: linearised, (d/dt - nu lap) lap v = 0, with v = dv/dy = 0 at the wall.
For one wave (k_h along the wall, k_2 across it, frequency w) that has arrived at the wall:
    v = exp(i k_2 y) - (1 - c) exp(-k_h y) - c exp(-m y),   m^2 = k_h^2 + i w/nu,   c = -(k_h + i k_2)/(m - k_h).
Assumed: the arriving waves are isotropic, with Pope's published spectrum for the stress and the loss AT that distance; no shear acts on them.
Forms: "no friction" (v = 0 only), "slow" (w = 0), "turnover" (w = eps^(1/3) k^(2/3)).
One number, not from near-wall data: the energy k0 = K0 tau of the arriving waves, set so that far out <vv>/tau = 1.55 (Heisel et al. 2026, high Re).
Line written before the run: a LEAD if one form is within 15% of the simulated <vv> at y+ 5, 8, 10, 15, 20, 30 at every Re_tau; else that form fails."""
import os

import numpy as np
from scipy.optimize import brentq

D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/channel_dns/")
RUNS = {182: "hoyas_jimenez_Re180", 547: "hoyas_jimenez_Re550", 934: "hoyas_jimenez_Re950", 2004: "hoyas_jimenez_Re2000"}
Y = np.array([1., 2, 5, 8, 10, 15, 20, 30, 50])
FORMS = ("no friction", "slow", "turnover")


def vv(y, tau, eps, K0, form, n=(400, 160)):
    """<vv> at distance y, wall units"""
    L, eta = (K0 * tau) ** 1.5 / eps, eps ** -0.25
    x = np.linspace(np.log(1e-3 / max(L, y)), np.log(20 / eta), n[0])
    g, w = np.polynomial.legendre.leggauss(n[1])
    k = np.exp(x)[:, None]
    k2, kh = k * g, k * np.sqrt(1 - g * g)
    kl = k * L
    E = 1.5 * eps ** (2 / 3) * k ** (-5 / 3) * (kl / np.sqrt(kl ** 2 + 6.78)) ** (11 / 3) * np.exp(-5.2 * (((k * eta) ** 4 + 0.4 ** 4) ** 0.25 - 0.4))
    wave, near = np.exp(1j * k2 * y), np.exp(-kh * y)
    if form == "no friction":
        v = wave - near
    elif form == "slow":
        v = wave - (1 + (kh + 1j * k2) * y) * near
    else:
        m = np.sqrt(kh ** 2 + 1j * eps ** (1 / 3) * k ** (2 / 3))
        c = -(kh + 1j * k2) / (m - kh)
        v = wave - (1 - c) * near - c * np.exp(-m * y)
    inner = (0.5 * w * (1 - g * g) * np.abs(v) ** 2).sum(1)
    return float(np.trapezoid(E[:, 0] * inner * k[:, 0], x))


far = 1e7       # far out in a log layer: eps = 1/(0.4 y)
K0 = brentq(lambda q: vv(far, 1.0, 1 / (0.4 * far), q, "no friction", (1600, 160)) - 1.55, 1, 12)
print("K0 = %.3f; <vv> without any wall would be %.3f" % (K0, 2 * K0 / 3))
print("limit at the wall, power of y (exact: 4):", {f: round(float(np.log(vv(.02, 1, .1, K0, f) / vv(.01, 1, .1, K0, f)) / np.log(2)), 2) for f in FORMS})
print("%-34s" % "<vv>, form over simulation;  y+", " ".join("%7g" % q for q in Y))
worst = dict.fromkeys(FORMS, 0.0)
for R, name in RUNS.items():
    p, b = np.loadtxt(D + name + ".prof", comments="%"), np.loadtxt(D + name + ".bal.kbal", comments="%")
    sim, eps, tau = np.interp(Y, p[:, 1], p[:, 4]) ** 2, -np.interp(Y, b[:, 1], b[:, 2]), 1 - Y / R
    print("Re_tau %-27d" % R, " ".join("%7.4f" % q for q in sim), " <- simulation")
    for f in FORMS:
        a = np.array([vv(y, t, e, K0, f) for y, t, e in zip(Y, tau, eps)])
        fine = np.array([vv(y, t, e, K0, f, (800, 320)) for y, t, e in zip(Y, tau, eps)])
        assert np.abs(a / fine - 1).max() < 0.01
        worst[f] = max(worst[f], np.abs(fine / sim - 1)[2:8].max())
        print("   %-31s" % f, " ".join("%7.2f" % q for q in fine / sim))
print("largest miss, y+ 5 to 30:", {f: "%.0f%%" % (100 * v) for f, v in worst.items()})

# Second form, written after the first had failed (assumption named: "no shear acts on the waves"); same line, no new fitted number.
# Exact for a wave in uniform shear S for a time t, no viscosity:  k_2 -> k_2 - S t k_1,  v -> v k^2/k(t)^2.  Chosen: t = 1/(eps^(1/3) k^(2/3)), factor 1.
print("\nsecond form: shear tilts each wave for one turnover, then the wall blocks it (slow)")


def sheared(y, tau, eps, S, K0, n=(240, 80, 48), wall=True):
    L, eta = (K0 * tau) ** 1.5 / eps, eps ** -0.25
    x = np.linspace(np.log(1e-3 / max(L, y)), np.log(20 / eta), n[0])
    g, w = np.polynomial.legendre.leggauss(n[1])
    q, wq = np.polynomial.legendre.leggauss(n[2])
    a, wa = np.pi / 2 * (q + 1) / 2, wq / 2         # quarter turn; the sign of k_1 is covered by g -> -g
    k = np.exp(x)[:, None, None]
    c, s = g[None, :, None], np.sqrt(1 - g * g)[None, :, None]
    kh = k * s
    k2 = k * c - S * k ** (1 / 3) / eps ** (1 / 3) * s * np.cos(a)[None, None, :]
    size = (k ** 2 / (kh ** 2 + k2 ** 2)) ** 2
    if wall:
        size = size * np.abs(np.exp(1j * k2 * y) - (1 + (kh + 1j * k2) * y) * np.exp(-kh * y)) ** 2
    kx = np.exp(x)
    kl = kx * L
    E = 1.5 * eps ** (2 / 3) * kx ** (-5 / 3) * (kl / np.sqrt(kl ** 2 + 6.78)) ** (11 / 3) * np.exp(-5.2 * (((kx * eta) ** 4 + 0.4 ** 4) ** 0.25 - 0.4))
    return float(np.trapezoid(E * kx * np.einsum("ijk,j,k->i", size, 0.5 * w * (1 - g * g), wa), x))


K1 = brentq(lambda z: sheared(far, 1.0, 1 / (0.4 * far), 1 / (0.4 * far), z, (900, 80, 48)) - 1.55, 1, 60)
print("K0 = %.3f" % K1)
miss = 0.0
for R, name in RUNS.items():
    p, b = np.loadtxt(D + name + ".prof", comments="%"), np.loadtxt(D + name + ".bal.kbal", comments="%")
    sim, eps, tau = np.interp(Y, p[:, 1], p[:, 4]) ** 2, -np.interp(Y, b[:, 1], b[:, 2]), 1 - Y / R
    S = tau + np.interp(Y, p[:, 1], p[:, 10])
    a = np.array([sheared(*z, K1) for z in zip(Y, tau, eps, S)])
    fine = np.array([sheared(*z, K1, (360, 140, 80)) for z in zip(Y, tau, eps, S)])
    print("Re_tau %-27d" % R, " ".join("%7.2f" % q for q in fine / sim), "  grids agree to %.1f%%" % (100 * np.abs(a / fine - 1).max()))
    miss = max(miss, np.abs(fine / sim - 1)[2:8].max())
print("largest miss, y+ 5 to 30: %.0f%%" % (100 * miss))
