"""fp45 (seconds): LRA-T module 1 tests (half-line grid). Exactness of derivative, quadrature, interpolation and
self-similar rescaling on smooth decaying functions, at two resolutions."""
import numpy as np
from lra_t.grid import HalfLine

f = lambda x: x * np.exp(-x) / (1 + x)          # vanishes at the wall like a velocity component
df = lambda x: np.exp(-x) * (1 / (1 + x) - x / (1 + x) - x / (1 + x) ** 2)
F_int = 0.403652637676806                      # int_0^inf x e^-x/(1+x) dx = 1 - e E1(1)
from scipy.special import exp1
F_int = 1 - np.e * exp1(1)
print("fp45: half-line grid, xi = L(1+x)/(1-x)")
for n in (24, 32, 48):
    g = HalfLine(n, L=1.0)
    ed = np.abs(g.D @ f(g.xi) - df(g.xi)).max()
    eq = abs(g.w @ f(g.xi) - F_int)
    xs = np.array([0.013, 0.37, 2.9, 17.0])
    ei = np.abs(g.interp_matrix(xs) @ f(g.xi) - f(xs)).max()
    es = max(np.abs(g.scale_matrix(c) @ f(g.xi) - f(c * g.xi)).max() for c in (0.3, 1.7, 4.0))
    print(f"   n = {n}: derivative {ed:.1e}  quadrature {eq:.1e}  interpolation {ei:.1e}  rescaling {es:.1e}"
          f"   (nodes {g.xi[1]:.1e} .. {g.xi[-1]:.1e})")
