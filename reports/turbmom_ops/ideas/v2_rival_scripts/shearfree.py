"""Decay exponent n (velocity scale as y^-n, length as y) of published models in a steady shear-free layer, far from walls
and viscosity. Power laws put into the models' own equations; see ../v2_supply.md. Constants as published, from memory."""
import numpy as np


def positive(a, b, c):
    return [x.real for x in np.roots([a, b, c]) if abs(x.imag) < 1e-12 and x.real > 0]


def k_omega(sk, sw, sd, beta, bstar):
    """(n+1)(2n+1) sw + 2n(n+1) sd = 6 n^2 sk beta/bstar"""
    return positive(2 * sw + 2 * sd - 6 * sk * beta / bstar, 3 * sw + 2 * sd, sw)


def k_eps(sk, se, c2):
    """(3n+1)(4n+1)/se = 6 n^2 c2/sk"""
    return positive(12 - 6 * c2 * se / sk, 7, 1)


print("k-omega 2006 (sk .6, sw .5, sd 1/8, beta .0708, beta* .09): n", np.round(k_omega(.6, .5, .125, .0708, .09), 3))
print("SST away from walls (1, .856, 2 x .856, .0828, .09): n", np.round(k_omega(1, .856, 1.712, .0828, .09), 2))
print("standard k-eps (1, 1.3, 1.92): n", np.round(k_eps(1, 1.3, 1.92), 3), "(the repository's search summary gives models a range up to 2.5)")
m = 1 / (2 + .622)                                  # v v'' + (1 + cb2) v'^2 = 0
print(f"S-A, no wall: only diffusion is left, viscosity as y^{m:.3f}; with a length as y this is n {1-m:.3f}, and nothing is lost")
y = np.geomspace(1, 1.5, 4001)
d = lambda f: np.gradient(f, y, edge_order=2)
v = y**m
print(f"   residual S-A {abs(d(v*d(v)) + .622*d(v)**2)[9:-9].max():.1e}")
for name, (sk, sw, sd, be, bs) in {"k-omega": (.6, .5, .125, .0708, .09), "SST": (1, .856, 1.712, .0828, .09)}.items():
    n = k_omega(sk, sw, sd, be, bs)[0]
    k, w = y**(-2 * n), np.sqrt(6 * n * n * sk / bs) * y**(-n - 1)
    a = d(sk * k / w * d(k)) - bs * k * w
    b = d(sw * k / w * d(w)) + sd / w * d(k) * d(w) - be * w * w
    print(f"   residual {name}: k {abs(a/(bs*k*w))[9:-9].max():.1e}, omega {abs(b/(be*w*w))[9:-9].max():.1e}")
for n in (1, 1.35, 1.5):
    print(f"law L: n {n} needs sigma/beta^2 = {6*n*n:.2f}")
