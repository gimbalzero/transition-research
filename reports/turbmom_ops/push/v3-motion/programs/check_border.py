"""Form C with one eddy, above it (../form_c_whole.md, section 4).  Arithmetic for made-up eddies, no flow.  u* = H = 1.  Of the shift only the
(1-F)^p forms used here hold; the page once quoted a wrong formula for it (judge, finding 2).
Even stress: (1 - F) = nu_e U'.  Below a border b y:  medium A  nu_e = C e^(1/3) (b y)^(4/3), e = U';  medium B  nu_e = C^(3/2) (b y)^2 |strain|."""
import numpy as np

y = np.logspace(-4, 4, 160001)
shares = {"none": 0 * y, "strong, F = 0.9 at y = 1": 0.9 * y * np.exp(1 - y), "wide, F = 0.8": 0.8 * 4 * y / (1 + y) ** 2}
top = np.argmin(abs(y - 1e3))


def Up(F, b, C, medium):
    return ((1 - F) / (C * (b * y) ** (4 / 3))) ** 0.75 if medium == "A" else np.sqrt((1 - F) / (C ** 1.5 * (b * y) ** 2))


for med in "AB":
    for name, F in shares.items():
        k = [1 / (y[top] * Up(F, b, 0.3, med)[top]) for b in (0.1, 0.2)]
        gap = Up(0 * y, 0.1, 0.3, med) - Up(F, 0.1, 0.3, med)
        shift = np.sum(0.5 * (gap[1:] + gap[:-1]) * np.diff(y))
        print(f"medium {med}, eddy {name:26s} at y = 1000 H: kappa/(C^(3/4) b) {k[0] / (0.3**.75 * 0.1):.4f}, border twofold x{k[1] / k[0]:.3f}, speed lost to the eddy, in u*/kappa: {shift * 0.3**.75 * 0.1:.3f}")

x = (np.arange(20000) + 0.5) / 20000 * 2 * np.pi
for eps in (0.0, 0.5, 1.0):                                       # footprint far below: each column has its own stress 1 + eps cos x, mean 1
    print(f"footprint {eps}: far below, medium B, kappa/(C^(3/4) b) = {1 / np.mean(np.sqrt(1 + eps * np.cos(x))):.4f}")
