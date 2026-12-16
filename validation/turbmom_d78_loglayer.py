"""D78 part 2: the log-layer energy condition M8 (evaluation of a committed condition; no law, no mean-flow solver).
reports/turbmom_derivations.md, D78 sections 3 (E-d, E-j) and 5.

Pure log layer, U' = u_tau/(kappa y), nu_T = kappa u_tau y (exact mean-balance eddy viscosity, E-d). P/D is exactly
Phi(alpha/beta)/kappa^2 for L_ev0 and L_ev1 (both P and D scale with kappa as stated), so energy neutrality fixes
kappa_E = sqrt(max Phi): one pure number per operator, no family, no Re_tau, no B (E-d).
Measured kappa is NOT read here.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize_scalar

sys.path.insert(0, str(Path(__file__).resolve().parent))
import turbmom_d78_common as C  # noqa: E402

print("D78 part 2: log-layer energy marginality (M8 with the energy criterion)")
print("Phi = kappa^2 max P/D on y in [0, H] (beta sets the scale; v = 0 at the wall, see E-j)\n")
res = {}
for op in ("ev0", "ev1"):
    print(f"operator {op}")
    for N, H, yi in ((80, 200.0, 2.0), (120, 400.0, 2.0), (160, 800.0, 2.0), (120, 400.0, 1.0)):
        row = [C.loglayer_energy(a, 1.0, N=N, H=H, yi=yi, op=op) for a in (0.0, 0.1, 0.3, 1.0)]
        print(f"  N {N:3d} H {H:5.0f} yi {yi:.1f}: Phi at alpha/beta 0, 0.1, 0.3, 1.0 = "
              + " ".join(f"{v:.6f}" for v in row))
    phi2 = C.loglayer_energy(0.0, 2.0, N=120, H=400.0, op=op)
    print(f"  scale invariance: beta 2 (H 400) gives Phi = {phi2:.6f}")
    r = minimize_scalar(lambda a: -C.loglayer_energy(a, 1.0, N=120, H=400.0, op=op), bounds=(0.0, 0.3),
                        method="bounded", options=dict(xatol=1e-4))
    phi = C.loglayer_energy(0.0, 1.0, N=160, H=800.0, op=op)
    print(f"  max over alpha/beta in [0, 0.3]: {-r.fun:.6f} at {r.x:.4f} (alpha = 0 is the optimum)")
    ns = [C.loglayer_energy(0.0, 1.0, N=n, H=400.0, op=op, wall="noslip") for n in (80, 120, 160, 240)]
    print("  with u = w = 0 imposed at the wall, N 80/120/160/240: " + " ".join(f"{v:.4f}" for v in ns)
          + "  (rises slowly toward Phi: the wall layer costs ~ 1/ln N, E-j)")
    res[op] = phi
    print(f"  => kappa_E (log layer, {op}) = sqrt(Phi) = {np.sqrt(phi):.4f}\n")
print(f"summary: kappa_E = {np.sqrt(res['ev0']):.4f} (L_ev0), {np.sqrt(res['ev1']):.4f} (L_ev1); "
      "no other number enters (B, A, Re_tau, outer shape all absent)")
