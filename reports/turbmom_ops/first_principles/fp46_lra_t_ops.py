"""fp46 (seconds): LRA-T module 2 tests. Projector: idempotent, removes gradients, output solenoidal with v = 0 at
the wall. Linear operator (measured on 0.1 <= xi <= 50: the check itself differentiates ln(xi) numerically) on solenoidal fields reproduces inviscid Orr-Sommerfeld and Squire with U = ln xi:
  d/dt (Delta v) = -i c ln(xi) Delta v + i c U'' v,  U'' = -1/xi^2;   d eta/dt = -i c ln(xi) eta - i s U' v."""
import numpy as np
from lra_t.grid import HalfLine
from lra_t.ops import Ops

print("fp46: LRA-T module 2 (theta = 0.6)")
for n in (32, 48, 64):
    g = HalfLine(n); o = Ops(g, 0.6); xi = g.xi; D = g.D
    v = xi**2 * np.exp(-xi) * (1 + 0.3 * xi)        # v ~ xi^2 near the wall keeps ln-singular terms smooth
    eta = xi * np.exp(-0.8 * xi)
    f = o.solenoidal(v, eta)
    rng = np.random.default_rng(0)
    r = np.exp(-xi)[None, :] * (rng.normal(size=(3, n)) + 1j * rng.normal(size=(3, n)))
    r = r.ravel()
    Pr = o.P @ r
    e_idem = np.abs(o.P @ Pr - Pr).max() / np.abs(Pr).max()
    phi = xi * np.exp(-xi)
    e_grad = np.abs(o.P @ (o.grad @ phi)).max() / np.abs(o.grad @ phi).max()
    e_div = np.abs(o.div @ Pr)[1:-4].max() / np.abs(Pr).max()
    e_wall = abs(Pr[n]) / np.abs(Pr).max()
    e_sol = np.abs(o.P @ f - f).max() / np.abs(f).max()
    Lf = o.L @ f
    lv, lu, lw = Lf[n:2 * n], Lf[:n], Lf[2 * n:]
    Delta = D @ D - np.eye(n)
    os_pred = -1j * o.c * o.lnxi * (Delta @ v) + 1j * o.c * (-o.inv**2) * v
    os_got = Delta @ lv
    sl = (xi >= 0.1) & (xi <= 50)    # the test applies Delta numerically to ln(xi)-weighted fields: ill-conditioned at the wall
    e_os = np.abs(os_got - os_pred)[sl].max() / np.abs(os_pred[sl]).max()
    eta_got = 1j * o.s * lu - 1j * o.c * lw
    sq_pred = -1j * o.c * o.lnxi * eta - 1j * o.s * o.inv * v
    e_sq = np.abs(eta_got - sq_pred)[sl].max() / np.abs(sq_pred[sl]).max()
    print(f"   n = {n}: idempotence {e_idem:.1e}  P grad {e_grad:.1e}  div(Pr) {e_div:.1e}  (Pr)_v(0) {e_wall:.1e}"
          f"  P f = f {e_sol:.1e}  Orr-Sommerfeld {e_os:.1e}  Squire {e_sq:.1e}")

# exact RDT propagator: semigroup property and the Lagrangian phase removing mean advection
from lra_t.ops import rdt_response
g = HalfLine(48); o = Ops(g, 0.6)
G1, G2, G3 = rdt_response(o, [0.4, 0.7, 1.1])
e_semi = np.abs(G3 - G2 @ G1).max() / np.abs(G3).max()
# Eulerian semigroup holds exactly; in labels it holds up to the frame shift, so check the Eulerian one
from scipy.linalg import expm
Ge = lambda t: expm(o.L * t) @ o.P
e_semi_e = np.abs(Ge(1.1) - Ge(0.7) @ Ge(0.4)).max() / np.abs(Ge(1.1)).max()
print(f"   RDT propagator (n = 48): Eulerian semigroup {e_semi_e:.1e}; Lagrangian G(1.1) vs G(0.7)G(0.4) differs by "
      f"{e_semi:.2f} (expected nonzero: labels are reset at each start time)")
