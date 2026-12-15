"""Operator audit items 4-5 (NOTES 2026-12-15): does the discrete L carry only the lift-up energy exchange?
A numerics check, not evidence for any law.

[EXACT, continuum] For solenoidal f with f_v = 0 at the wall row, the energy form of L f = P[-i c ln(xi) f - (1/xi) f_v e_1]
is Re <f, L f>_W = -Re int (1/xi) f_u* f_v dxi: advection (anti-Hermitian) and pressure (gradient, orthogonal to
solenoidal f) exchange no energy.  Discretely, in the reduced solenoidal basis S (W-orthogonal left inverse Sl,
energy metric Wh = S^H W S): Herm_W(X) = (Wh X + X^H Wh)/2 for X = Sl M S.
Measured: e = ||Herm_W(Sl L S) - Herm_W(Sl Lift S)|| / ||Herm_W(Sl Lift S)|| (2-norm), Lift = -(1/xi) f_v e_1 unprojected,
at n = 32, 48, 64, theta = 0, pi/4, pi/2; and the same for the advection part alone, ||Herm_W(Sl Adv S)|| / ||Herm_W(Sl Lift S)||.
Decision rule (fixed before the run): CLEAN if e <= 1e-3 at every n and angle, or e decreases with n and is <= 1e-3
at n = 64.  DEFECT otherwise; then the residue's location (xi of the largest eigenvector of the difference) is
printed and the defect goes on the audit list.  Prints no kappa, stress, production or energy of any state."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.linalg import eigh
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.solve import sol_basis_smooth

res = {}
for n in (32, 48, 64):
    g = UniformLog(n, 0.01, 30.0); g.below = "zero"; W = np.tile(g.w, 3)
    for th in (0.0, np.pi / 4, np.pi / 2):
        ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True); Wh = S.conj().T @ (W[:, None] * S)
        inv = 1 / g.xi; Lift = np.zeros((3 * n, 3 * n), complex); Lift[0:n, n:2 * n] = np.diag(-inv)
        Adv = np.kron(np.eye(3), np.diag(-1j * np.cos(th) * ops.lnxi))
        H = lambda M: 0.5 * (Wh @ (Sl @ M @ S) + (Wh @ (Sl @ M @ S)).conj().T)
        HL, HLift, HAdv = H(ops.L), H(Lift), H(Adv)
        nl = np.linalg.norm(HLift, 2); e = np.linalg.norm(HL - HLift, 2) / nl; ea = np.linalg.norm(HAdv, 2) / nl
        lam, U = eigh(HL - HLift, Wh); v = S @ U[:, np.argmax(np.abs(lam))]; amp = np.abs(v.reshape(3, n)).sum(0)
        res[(n, th)] = e
        print(f"n {n} theta {th:.2f}: e(L vs lift-up) {e:.2e} (residue peaks at xi {g.xi[np.argmax(amp)]:.3g}); "
              f"advection Hermitian part / lift-up {ea:.2e}")
clean = all(res[(n, th)] <= 1e-3 for n in (32, 48, 64) for th in (0.0, np.pi / 4, np.pi / 2)) or \
    all(res[(32, th)] > res[(48, th)] > res[(64, th)] and res[(64, th)] <= 1e-3 for th in (0.0, np.pi / 4, np.pi / 2))
print("CLEAN" if clean else "DEFECT")
