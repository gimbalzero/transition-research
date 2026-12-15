"""DERIV 9.12 step 5 fixes (judge/lra_t_9_12_step5.md finding 2): a consistent zero-flux A7 operator.
A numerics check, not evidence for any law.

The W-adjoint form of fp77, -W^-1 D^H W nu D - nu, uses the 6th-order D with trapezoid W, which is not a
summation-by-parts (SBP) pair; its edge rows are inconsistent (error grows with n: committed probe in this log).
Replacement G7_sbp: the 2nd-order SBP pair in s (H = trapezoid, Q = central differences, Q + Q^T = diag(-1, 0..0, 1),
D2 = H^-1 Q), mapped to xi: d/dxi = (1/xi) D2, W = H xi.  Flux F = nu (1/xi) D2 f;
    A_sbp f = -W^-1 D_xi^T W F - nu f = (1/xi) [D2 F - H^-1 B F] - nu f,
i.e. the interior divergence plus the weak (SAT) zero-flux condition at both ends; W A_sbp is exactly symmetric
negative definite (nu > 0).
Decision rule (fixed before the run):
 (i)  W-Hermitian part of A_sbp: max generalised eigenvalue < 0 at n = 32, 48, 64;
 (ii) on a smooth f whose flux vanishes at both ends (a Gaussian bump in s), the max relative error over ALL rows
      decreases from n = 32 to 48 to 64 and is <= 1% at n = 64 (the W-adjoint form is printed alongside);
 (iii) max Re eig of L + G7_sbp (projected, reduced basis, as fp77) <= 1e-6 at theta = 0, pi/2 and n = 32, 48, 64.
All three: G7_sbp replaces G7_zf in step 5.  Otherwise step 5 waits for a consistent zero-flux A7.
Outcome of the 2nd-order pair (first run): (i), (iii) met; (ii) missed (2.4% at n = 64).  Added after that run, under
the same rule (SBP4=1): the 4th-order diagonal-norm SBP pair (Mattsson & Nordstrom 2004; H boundary weights 17/48,
59/48, 43/48, 49/48); its SBP identity H D + (H D)^T = diag(-1, 0..0, 1) is checked and printed.
nu from the coarse a'' production (as fp76/fp77).  Prints no kappa, stress, production or energy."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.linalg import eigh
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import nu_subgrid, production_total
from lra_t.solve import sol_basis_smooth
from lra_t.assemble import smooth_projector

HERE = os.path.dirname(os.path.abspath(__file__))
r = np.load(os.path.join(HERE, "states_a6", "coarse.npz"))["r"]
g32 = UniformLog(32, 0.01, 30.0); g32.below = "zero"; Pt = production_total(g32, r, 8)


SBP4 = os.environ.get("SBP4", "0") == "1"


def sbp_pair(n, h):
    if not SBP4:
        Hd = np.full(n, h); Hd[0] = Hd[-1] = h / 2
        Q = 0.5 * (np.eye(n, k=1) - np.eye(n, k=-1)); Q[0, 0] = -0.5; Q[-1, -1] = 0.5
        return Q / Hd[:, None], Hd
    D = np.zeros((n, n))
    for i in range(n):
        for k, c in zip((-2, -1, 1, 2), (1 / 12, -2 / 3, 2 / 3, -1 / 12)):
            if 0 <= i + k < n:
                D[i, i + k] = c
    B = np.array([[-24 / 17, 59 / 34, -4 / 17, -3 / 34, 0, 0], [-1 / 2, 0, 1 / 2, 0, 0, 0],
                  [4 / 43, -59 / 86, 0, 59 / 86, -4 / 43, 0], [3 / 98, 0, -59 / 98, 0, 32 / 49, -4 / 49]])
    D[:4] = 0; D[:4, :6] = B; D[-4:] = 0; D[-4:, -6:] = -B[::-1, ::-1]
    Hd = np.ones(n); Hd[:4] = [17 / 48, 59 / 48, 43 / 48, 49 / 48]; Hd[-4:] = Hd[:4][::-1]
    return D / h, Hd * h


def a7_sbp(g, nu):
    n, h, xi = g.n, g.h, g.xi
    D2, Hd = sbp_pair(n, h); Dxi = D2 / xi[:, None]; Wd = Hd * xi
    return -(Dxi.T * Wd[None, :]) @ (nu[:, None] * Dxi) / Wd[:, None] - np.diag(nu), Wd


def a7_wadj(g, nu):
    D, W = g.D, g.w
    return -(D.conj().T * W[None, :]) @ (nu[:, None] * D) / W[:, None] - np.diag(nu)


ok = {"i": True, "ii": True, "iii": True}; errs = []
_D, _H = sbp_pair(20, 0.1); _E = np.diag(_H) @ _D; _E = _E + _E.T; _B = np.zeros((20, 20)); _B[0, 0], _B[-1, -1] = -1, 1
print(f"pair {'SBP4' if SBP4 else 'SBP2'}: max |H D + (H D)^T - B| = {np.abs(_E - _B).max():.1e}")
for n in (32, 48, 64):
    g = UniformLog(n, 0.01, 30.0); g.below = "zero"; nu = nu_subgrid(g, Pt, 0.256); xi = g.xi
    A, Wd = a7_sbp(g, nu)
    Hs = 0.5 * ((Wd[:, None] * A) + (Wd[:, None] * A).T); lam = eigh(Hs, np.diag(Wd), eigvals_only=True)[-1]
    ok["i"] &= lam < 0
    s_ = np.log(xi); f = np.exp(-0.5 * (s_ / 0.8) ** 2)                    # bump in s centred at xi = 1
    # exact (nu f')' - nu f with nu = c xi:  f' = f_s / xi,  nu f' = c f_s,  (nu f')' = c f_ss / xi
    c = nu[0] / xi[0]; fs = -(s_ / 0.64) * f; fss = (-(1 / 0.64) + (s_ / 0.64) ** 2) * f
    exact = c * fss / xi - nu * f; sc = np.abs(exact).max()
    e_sbp = np.abs(A @ f - exact).max() / sc; e_wadj = np.abs(a7_wadj(g, nu) @ f - exact).max() / sc
    errs.append(e_sbp)
    out = []
    for th in (0.0, np.pi / 2):
        ops = Ops(g, th); P = smooth_projector(g, (np.cos(th), np.sin(th)), None, weighted=True)
        S, Sl = sol_basis_smooth(ops, None, weighted=True)
        mr = np.linalg.eigvals(Sl @ (ops.L + P @ np.kron(np.eye(3), A) @ P) @ S).real.max()
        ok["iii"] &= mr <= 1e-6; out.append(f"{mr:+.4f}")
    print(f"n {n}: (i) W-Hermitian max {lam:+.3e}; (ii) max rel error, all rows: SBP {e_sbp:.2e}, W-adjoint {e_wadj:.2e}; "
          f"(iii) max Re L + G7_sbp at theta 0, pi/2: {', '.join(out)}")
ok["ii"] = errs[0] > errs[1] > errs[2] and errs[2] <= 0.01
print(f"rule: (i) {ok['i']}, (ii) {ok['ii']}, (iii) {ok['iii']} -> "
      f"{'G7_sbp replaces G7_zf in step 5' if all(ok.values()) else 'step 5 waits for a consistent zero-flux A7'}")
