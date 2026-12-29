"""Form C with one eddy (../form_c_whole.md): the slope away from the eddy, for made-up eddy shares F(y/H).  Arithmetic only, no flow.
Even stress: (1 - F) u*^2 = nu_e U'.  u* = H = 1.  Two media below a border b y: A  nu_e = C e^(1/3) (b y)^(4/3) with e = U';  B  nu_e = C^(3/2) (b y)^2 |U'|."""
import numpy as np

y = np.logspace(-4, 4, 160001)
shares = {"none": 0 * y, "strong, F = 0.9 at y = 1": 0.9 * y * np.exp(1 - y), "wide, F = 0.8": 0.8 * 4 * y / (1 + y) ** 2}


def slope(F, b, C, medium):
    if medium == "A":                                                # C U'^(1/3) (b y)^(4/3) U' = 1 - F
        Up = ((1 - F) / (C * (b * y) ** (4 / 3))) ** 0.75
    else:
        Up = np.sqrt((1 - F) / (C ** 1.5 * (b * y) ** 2))
    return 1 / (y * Up), np.sum(0.5 * (Up[1:] + Up[:-1]) * np.diff(y))


for C in (0.1, 1.0):
    for med in "AB":
        for name, F in shares.items():
            k1, r1 = slope(F, 0.1, C, med)
            k2, _ = slope(F, 0.2, C, med)
            lo, hi = np.argmin(abs(y - 1e-3)), np.argmin(abs(y - 1e3))
            print(f"C {C} medium {med}, eddy {name:26s} kappa far below {k1[lo]:.4f} far above {k1[hi]:.4f}  C^(3/4) b = {C**.75*.1:.4f}"
                  f"  border twofold: x{k2[lo]/k1[lo]:.3f} x{k2[hi]/k1[hi]:.3f}  speed gain against no eddy {r1/slope(0*y, .1, C, med)[1]:.3f}")
