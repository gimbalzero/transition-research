"""fp95 (DERIV_LRA_T 9.23.5 E0, for variant 2a; SKETCH GRADE; rule committed before the run): the response of 2a, whose
damping is the triad's own per-lag damping kernel, against the LRA memory m, on the converged a5 n48 state
(states_a6/smoke_a5_n48_run.npz; snapshots states_a6/fp89_ckpt_a5n48 as fp93d).
Per angle phi = 0 and pi/2:
  1. Gam_t from lra_t.triad_tau with the a8 (LRA operator) legs, full quadrature NR 96, NPSI 8, NTAU 16 (D6);
     the damping density K(tau_t) = Sl Gam_t S / WQ_t, linear in tau between nodes, zero beyond TMAX5 = 40.
  2. The Volterra response dG/dtau = B0 G + int_0^tau K(s) G(tau - s) ds, B0 = Sl (Aadv + G7) S, G(0) = I, by an
     exponential (Lie) step: G_{l+1} = e^{B0 h} (G_l + h M_l), M_l = trapezoid sum of K(tau_l - tau_i) G_i.
     Steps h = 0.02 and 0.01.
  3. m_2a(tau) = Re tr(W D_tau S G Sl R) / tr(W R) (the label-frame energy projection used for m), against the state's m.
Rule: ratio = int_0^40 m_2a / int_0^40 m.  Void if h and h/2 differ by more than 2% at an angle.  Any angle outside
[0.5, 2]: 2a stops (A13 too large; DERIV 9.23).  Every angle within [0.9, 1.1]: 2a proceeds to E1.  Otherwise: the
coordinator decides.  Caveat (as C0): K uses the a8 LRA legs at the a5 state, not self-consistent 2a legs.
No kappa, I, P_tot or E."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("STATE", os.path.join(HERE, "states_a6", "smoke_a5_n48_run.npz"))
os.environ.setdefault("TMAX5", "40"); os.environ.setdefault("NSTEP5", "2000")
os.environ.setdefault("CKPTDIR", os.path.join(HERE, "states_a6", "fp89_ckpt_a5n48"))
import numpy as np
from multiprocessing import get_context
from scipy.linalg import expm
import fp89_a6pp_gate as f89
from lra_t.optables import OpTables
from lra_t.triad_tau import transfer_tau, tau_nodes
from lra_t.ops import Ops
from lra_t.markov import A6Modes, subgrid_op_sbp4
from lra_t.memory import S_GRID
from lra_t.quad import alpha_quadrature
from lra_t.solve import sol_basis_smooth

g, r, gtab, Nt, TAU5, LAM, nu = f89.g, f89.r, f89.gtab, f89.Nt, f89.TAU5, f89.LAM, f89.nu
TQ, WQ = tau_nodes(16, 1e-6, TAU5[-1]); Wd = np.tile(g.w, 3)
if not all(os.path.exists(os.path.join(f89.CK, f"p1_{j}.npz")) for j in range(Nt)):
    with get_context("fork").Pool(2) as p:
        p.map(f89.phase1, range(Nt))
RHO = f89.OpTables().rho


def one(j):
    t0 = time.time(); OT = OpTables(g, RHO, TAU5)
    th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    modes = A6Modes(g, r, None); k = (np.cos(th), np.sin(th)); K = modes.mode(k); Gs = subgrid_op_sbp4(ops, K["P"], nu)
    legs = lambda m, X: (lambda G: (G, G @ X["R"][None]))(OT.G(m, X["P"], TQ))
    _, Gam, _, _ = transfer_tau(modes, legs, k, alpha_quadrature(th, 8, 96, 1 / LAM, LAM), WQ)
    Kd = np.array([Sl @ G @ S for G in Gam]) / WQ[:, None, None]
    B0 = Sl @ (ops.Aadv + Gs) @ S; R = K["R"]; den = np.real(np.sum(Wd * np.diag(R))); X = Sl @ R
    U = np.tile(ops.lnxi, 3)
    print(f"   [angle {j}: transfer {time.time() - t0:.0f} s]", file=sys.stderr, flush=True)
    out = {}
    for h in (0.02, 0.01):
        tau = np.arange(0, 40 + h / 2, h); L = len(tau)
        Ku = np.empty((L,) + Kd.shape[1:], complex)              # K on the uniform grid, linear in tau between nodes
        for a in range(Kd.shape[1]):
            for b in range(Kd.shape[2]):
                Ku[:, a, b] = np.interp(tau, TQ, Kd[:, a, b].real, left=Kd[0, a, b].real, right=0.0) + \
                    1j * np.interp(tau, TQ, Kd[:, a, b].imag, left=Kd[0, a, b].imag, right=0.0)
        E = expm(B0 * h); G = np.zeros((L,) + B0.shape, complex); G[0] = np.eye(len(B0)); m = np.empty(L)
        for l in range(L):
            m[l] = np.real(np.sum(Wd * np.exp(1j * ops.c * U * tau[l]) * np.sum((S @ G[l]) * X.T, axis=1))) / den
            if l == L - 1:
                break
            w = np.full(l + 1, h); w[0] *= 0.5; w[-1] *= 0.5
            M = np.einsum("i,iab,ibc->ac", w, Ku[l::-1][:l + 1], G[:l + 1]) if l > 0 else np.zeros_like(B0)
            G[l + 1] = E @ (G[l] + h * M)
        out[h] = (np.sum(0.5 * (m[1:] + m[:-1])) * h, np.abs(m).max())
    ms = np.interp(np.arange(0, 40.001, 0.01), S_GRID, gtab[j]); im = np.sum(0.5 * (ms[1:] + ms[:-1])) * 0.01
    print(f"   [angle {j}: done {time.time() - t0:.0f} s]", file=sys.stderr, flush=True)
    return th, out, im


if __name__ == "__main__":
    print("fp95 E0 (SKETCH GRADE): 2a response (triad damping kernel, Volterra) against the LRA m; a5 n48 state")
    with get_context("fork").Pool(2) as p:
        res = p.map(one, (0, Nt // 2))
    ratios, void = [], False
    for th, out, im in res:
        r1, r2 = out[0.02][0] / im, out[0.01][0] / im; ratios.append(r2); void |= abs(r1 / r2 - 1) > 0.02
        print(f"   phi = {th:.3f}: int m_2a / int m = {r1:.4f} (h 0.02), {r2:.4f} (h 0.01); max |m_2a| {out[0.01][1]:.3f}")
    lo, hi = min(ratios), max(ratios)
    v = ("VOID (h not converged)" if void else "FAIL: outside [0.5, 2]; 2a stops" if (lo < 0.5 or hi > 2) else
         "PASS: within [0.9, 1.1]; 2a proceeds to E1" if (lo >= 0.9 and hi <= 1.1) else "MARGINAL: coordinator decides")
    print(f"E0 ratio range [{lo:.4f}, {hi:.4f}] -> {v}")
