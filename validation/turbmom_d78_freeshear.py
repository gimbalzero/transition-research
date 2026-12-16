"""D78 part 4: free-shear posing of the conditions (evaluation of committed conditions; no law, no mean-flow solver).
reports/turbmom_derivations.md, D78 sections 0 (M2, M4 posing without a wall), 3 (E-h, E-s) and 5.

Uniform-nu_T similarity profiles (A78.4): plane jet U = sech^2(y) (units b, U_c), plane wake deficit
exp(-ln2 y^2) (units y_1/2, U_s), mixing layer erf(y)/2 (units delta, Delta U).
  M4 (L_ev0 energy): P/D = R * mu1 exactly; a neutral R_T exists only if mu1 is bounded over the wavenumbers.
  M2 (L_ev0 modal, uniform nu_T so L_ev0 = Orr-Sommerfeld at R_T): R_T = Re_c, S = k/Re_c; computed with the
      stability line's committed sketch solver (reports/turbmom_ops/lines/stability/sketches/os_solver.py,
      validated there on Bickley 4.017). This is condition S1; its free-shear numbers were SEEN (D78 section 0).
  Mixing layer: modal growth at small R_T (no neutral state if it stays positive) and the energy ratio as the
      wavelength grows (E-h: unbounded).
The round jet is not evaluated here (D78 section 5 says why). Measured spreading rates are NOT read here.
"""
import sys
from pathlib import Path

import numpy as np

from scipy.special import erf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "reports" / "turbmom_ops" / "lines" / "stability" / "sketches"))
import turbmom_d78_common as C  # noqa: E402
import os_solver as OS  # noqa: E402

LN2 = np.log(2.0)
PROFILES = {
    "plane jet [b, U_c]": (lambda y: 1 / np.cosh(y) ** 2, lambda y: -2 * np.tanh(y) / np.cosh(y) ** 2,
                           4 * np.arccosh(np.sqrt(2))),
    "plane wake [y_1/2, U_s]": (lambda y: -np.exp(-LN2 * y * y), lambda y: 2 * LN2 * y * np.exp(-LN2 * y * y),
                                2 * LN2),
}


def mu_free(dU, alpha, beta, N, L):
    y, D, W = C.full_line(N, L)
    M = N + 1
    pinned = [(k, j) for k in range(3) for j in (0, M - 1)]
    return C.energy_general(y, D, W, np.diag(dU(y)), np.ones(M), np.zeros(M), alpha, beta, pinned)


def safe(f):
    return lambda y: f(np.clip(y, -300, 300))


print("D78 part 4: free-shear posing of M4 (energy) and M2 (modal) with uniform nu_T\n")
print("M4, L_ev0 energy, mu1 = max P/D at R_T = 1 (P/D = R_T mu1 exactly). alpha = 0; the map scale L grows as 1/beta.")
print("If mu1 grows without bound as beta -> 0, no finite R_T is energy-neutral (no M4 state).")
DUM = safe(lambda y: np.exp(-y * y) / np.sqrt(np.pi))
rows = list(PROFILES.items()) + [("mixing layer [delta, dU]", (None, DUM, None))]
for name, (U, dU, k) in rows:
    dU = safe(dU)
    print(f"  {name}")
    prev = None
    for b in (0.4, 0.2, 0.1, 0.05, 0.025):
        m1 = mu_free(dU, 0.0, b, 160, 0.5 / b)
        m2 = mu_free(dU, 0.0, b, 240, 0.5 / b)
        m3 = mu_free(dU, 0.0, b, 240, 1.0 / b)
        ex = "" if prev is None else f"  local exponent d ln mu1 / d ln(1/beta) = {np.log(m2 / prev) / np.log(2):.3f}"
        print(f"    beta {b:6.3f}: mu1 = {m1:.4f} (N 160) {m2:.4f} (N 240) {m3:.4f} (N 240, domain x2){ex}")
        prev = m2
    if k is not None:
        print(f"    lower bound from beta 0.025: R_E <= {1 / m2:.3f}, S_E = k mu1 >= {k * m2:.2f}")
    ma = max(mu_free(dU, a, 0.1, 160, 5.0) for a in (0.02, 0.05, 0.1))
    print(f"    alpha 0.02-0.1 at beta 0.1: best mu1 = {ma:.4f} (alpha = 0 gives {mu_free(dU, 0.0, 0.1, 160, 5.0):.4f})")

print("\nM2, modal with uniform nu_T (= condition S1): R_T = Re_c")
for name, (U, dU, k) in PROFILES.items():
    Rec, ac = OS.critical(lambda a, Re: OS.growth_plane(U, dU, a, Re, N=80), 1.0, 40.0, 0.05, 1.5)
    print(f"  {name:24s} sinuous Re_c = {Rec:.3f} at alpha {ac:.3f}; S = {k / Rec:.4f}")
print("  mixing layer, largest growth over small alpha as R_T falls (no neutral state while positive):")
Um = lambda y: 0.5 * erf(np.clip(y, -30, 30))
for Re in (2.0, 0.5, 0.2):
    best = max((OS.growth_plane(Um, DUM, a, Re, sym="full", N=160, H=40 / a, yi=3.0), a)
               for a in (Re / 40, Re / 20, Re / 10, Re / 5))
    print(f"    R_T {Re:4.1f}: growth {best[0]:+.3e} at alpha {best[1]:.4f}")
