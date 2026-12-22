"""Stress per energy of turbulence that is supplied, not produced (../v2_supply.md, section 11). Algebra, no flow data.
Return coefficient C1, rapid coefficient C2 (IP form), x = P/eps; supply carries a_s = -uv/k and b_s = vv/k.
a = -uv/k, b = vv/k:  C1 a^2 - a_s (1-x) a - (1-C2) b x = 0;   C1 b = (2/3)(C1 - 1 + C2 x) + b_s (1-x)."""
import numpy as np


def state(x, a_s, b_s, C1=1.8, C2=.6):
    b = (2 / 3 * (C1 - 1 + C2 * x) + b_s * (1 - x)) / C1
    p, q = -a_s * (1 - x) / C1, -(1 - C2) * b * x / C1
    a = -p / 2 + np.sqrt(p * p / 4 - q)
    return a, b


def residual(x, a, b, a_s, b_s, C1=1.8, C2=.6):
    """The two stress equations over eps, written out term by term, with S k/eps = x/a."""
    S = x / a
    r12 = b * S - C2 * b * S - C1 * a + a_s * (1 - x)
    r22 = -C1 * (b - 2 / 3) + C2 * 2 / 3 * x - 2 / 3 + b_s * (1 - x)
    return max(abs(r12), abs(r22))


a1, b1 = state(1, 0, 0)
print(f"P = eps: a {a1:.3f} b {b1:.3f}")
print("x = P/eps | supply without stress | same stress as at P = eps | opposite stress | eddy viscosity a1 sqrt(x)")
for x in (.75, .5, .25, .05):
    r = [state(x, s * a1, b1)[0] for s in (0, 1, -1)]
    e = max(residual(x, state(x, s * a1, b1)[0], state(x, s * a1, b1)[1], s * a1, b1) for s in (0, 1, -1))
    print(f"  {x:4.2f}    | {r[0]:.3f} | {r[1]:.3f} | {r[2]:.3f} | {a1*np.sqrt(x):.3f}     residual {e:.0e}   vv/k {state(x, a1, b1)[1]:.3f}")
print(f"no shear at all: a = a_s/C1 = {a1/1.8:.3f}, that is 1/C1 = {1/1.8:.2f} of what arrives")
print("What the eddy viscosity's deficit depends on: arrivals without stress, a1 sqrt(x) over the stress equations, minus 1, x = .75 .5 .25 .05")
for C1, C2 in ((1.8, .6), (1.5, .4), (1.5, .6), (3., .6)):
    a1, b1 = state(1, 0, 0, C1, C2)
    for nm, bs in (("home-made vv/k", b1), ("vv/k 1", 1.)):
        print(f"  C1 {C1} C2 {C2}, {nm:14s} ({bs:.2f}): " + " ".join(f"{100*(a1*np.sqrt(x)/state(x, 0, bs, C1, C2)[0]-1):+.0f}%" for x in (.75, .5, .25, .05)) + f"   memory 1/C1 {1/C1:.2f}")
