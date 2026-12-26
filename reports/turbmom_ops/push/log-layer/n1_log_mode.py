"""Check of nogo.md, statements 4 to 6, on a made-up linear wave (no closure, no mean flow, no slope constant).
Friction c*y with c = 1:  d/dy(y du/dy) - k^2 y u + f = 0, u(y0) = 0, noise <f f'> = delta(y-y') w(ky), w = z^2 exp(-2z).
Homogeneous solutions I0(ky) -> 1 and K0(ky) -> -ln(ky/2) - gamma.  G = I0(z<) K0(z>) - I0(z0)/K0(z0) K0(z) K0(z').
a = variance per unit ln k at the wall without friction there.  L(y) = ln(y/y0), L_h = ln(h/y0)."""
import numpy as np
from scipy.special import i0, k0, i1, k1

t = np.linspace(-30, 3.2, 3000); z1 = np.exp(t); W = z1**2 * np.exp(-2 * z1) * z1 * (t[1] - t[0])   # z' grid, weights


def R(z, z0):
    """variance of u, variance of y du/dy, at z = ky, with the wall at z0 = k y0 (0: scale-free limit)"""
    below = z1 < z
    G = np.where(below, i0(z1) * k0(z), i0(z) * k0(z1))
    D = z * np.where(below, -i0(z1) * k1(z), i1(z) * k0(z1))
    if z0 > 0:
        r = i0(z0) / k0(z0)
        G, D = G - r * k0(z) * k0(z1), D + r * z * k1(z) * k0(z1)
    on = z1 > z0
    return (G**2 * W)[on].sum(), (D**2 * W)[on].sum()


a = (k0(z1)**2 * W).sum()
print(f"a = {a:.6f}   (scale-free limit at ky = 1e-8: {R(1e-8, 0)[0]:.6f}, gradient part {R(1e-8, 0)[1]:.1e})")
print("\n1. relative change of the variance at ky = 1 by the wall; times ln(1/k y0): tends to a constant if the approach is 1/ln")
for l in (10, 20, 50, 100, 200, 400):
    d = R(1., np.exp(-float(l)))[0] / R(1., 0)[0] - 1
    print(f"   ln(1/k y0) = {l:4d}   change {d:9.5f}   times ln {d * l:8.4f}")
print("\n2. sums over all waves from 1/h up: <uu> against a L(1 - L/Lh), and (y du/dy)^2 of waves with ky < 0.01 against a(1/L - 1/Lh)")
print("    L     Lh      <uu>   a L(1-L/Lh)  difference | gradient   a(1/L'-1/Lh), L' = L + ln 100")
for L, Lh in ((20, 100), (50, 100), (80, 100), (50, 200), (50, 400), (50, 600), (100, 600), (300, 600)):
    s = np.arange(-(Lh - L) + .05, 3, .1)                     # ln(ky); 1/h is ky = exp(-(Lh-L))
    v = np.array([R(np.exp(x), np.exp(x - L)) for x in s]) * .1
    lo = s < np.log(.01); Lp = L + np.log(100)
    p = a * L * (1 - L / Lh); g = a * (1 / Lp - 1 / Lh)
    print(f"  {L:4d}  {Lh:4d}  {v[:, 0].sum():8.4f}  {p:8.4f}   {v[:, 0].sum() - p:8.4f}  | {v[lo, 1].sum():.3e}  {g:.3e}")
