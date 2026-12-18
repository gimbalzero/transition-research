"""D83 built-in validation (D83 section 5, item V): the componentwise forms with lam = (1, 1, 1) must reproduce D78's
log-layer energy numbers (Phi 0.389767 / 0.318411; kappa_E 0.6243 L_ev0, 0.5643 L_ev1, validation/turbmom_d78_loglayer.log).
Only the scalar multiplier is evaluated here; no non-scalar multiplier and no kappa_S is computed.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_d78_common as C78  # noqa: E402
import turbmom_d83_common as C83  # noqa: E402

print("D83 validation: lam = (1, 1, 1) against D78's energy operator (kappa = 1, beta = 1)\n")
one = (1.0, 1.0, 1.0)
worst = 0.0
for op in ("ev0", "ev1"):
    print(f"operator {op}")
    for N, H in ((80, 200.0), (120, 400.0), (160, 800.0)):
        row, rel = [], []
        for a in (0.0, 0.1, 0.3, 1.0):
            S = C83.setup(a, 1.0, N=N, H=H, op=op)
            r = C83.ratio(S, one)
            r78 = C78.loglayer_energy(a, 1.0, N=N, H=H, op=op)
            row.append(r)
            rel.append(abs(r / r78 - 1))
        worst = max(worst, max(rel))
        print(f"  N {N:3d} H {H:5.0f}: Phi(lam=1) at alpha/beta 0, 0.1, 0.3, 1.0 = " + " ".join(f"{v:.6f}" for v in row)
              + "   max |Phi/Phi_D78 - 1| " + ("< 1e-9" if max(rel) < 1e-9 else f"= {max(rel):.1e}"))
    S = C83.setup(0.0, 1.0, N=120, H=400.0, op=op)
    # sum of componentwise forms against D78's full dissipation on the same fields
    tot = sum(S["Diss"])
    print(f"  kappa_E from componentwise forms = sqrt(Phi(alpha 0)) = {np.sqrt(C83.ratio(S, one)):.4f}")
    for kap in (0.3, 0.6):
        Sk = C83.setup(0.0, 1.0, kappa=kap, N=120, H=400.0, op=op)
        print(f"  scaling: kappa {kap}: kappa^2 * max P/D = {kap**2 * C83.ratio(Sk, one):.6f}")
    print(f"  reduced sum_i Diss_i Hermitian: {np.allclose(tot, tot.conj().T)}\n")
print("validation: max relative difference from D78 over all grids and alpha "
      + ("< 1e-9" if worst < 1e-9 else f"= {worst:.1e}") + f" ({'PASS' if worst < 1e-8 else 'FAIL'} at 1e-8)")
