"""fp93f (DERIV_LRA_T 9.22.7, check D7): cost of one a8 angle at full quadrature (NR 96, NPSI 8) on the converged a5
n48 state, phi = pi/2, with the snapshots of fp93d.  Times only (lines carry the word "elapsed", which verify_logs
ignores); no kappa, I, P_tot or E.  Rule: the measured times replace the 9.22.5 estimates (no pass/fail threshold;
D7 is a measurement).  NTAU from env (default 16, as D6 decides)."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("STATE", os.path.join(HERE, "states_a6", "smoke_a5_n48_run.npz"))
os.environ.setdefault("TMAX5", "40"); os.environ.setdefault("NSTEP5", "2000")
os.environ.setdefault("CKPTDIR", os.path.join(HERE, "states_a6", "fp89_ckpt_a5n48"))
import numpy as np
import fp89_a6pp_gate as f89
from lra_t.optables import OpTables
from lra_t.triad_tau import transfer_tau, tau_nodes
from lra_t.crossform import solve_cross, maxre_L, collapse_B
from lra_t.ops import Ops
from lra_t.markov import A6Modes, subgrid_op_sbp4
from lra_t.quad import alpha_quadrature
from lra_t.solve import sol_basis_smooth

g, r, Nt, TAU5, LAM, nu = f89.g, f89.r, f89.Nt, f89.TAU5, f89.LAM, f89.nu
NTAU = int(os.environ.get("NTAU", 16)); TQ, WQ = tau_nodes(NTAU, 1e-6, TAU5[-1]); Wd = np.tile(g.w, 3)
OT = OpTables(g, f89.OpTables().rho, TAU5)
j = Nt // 2; th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
modes = A6Modes(g, r, None); k = (np.cos(th), np.sin(th)); K = modes.mode(k); Gs = subgrid_op_sbp4(ops, K["P"], nu)
quad = alpha_quadrature(th, 8, 96, 1 / LAM, LAM)
print(f"fp93f: n {g.n}, phi {th:.3f}, NR 96, NPSI 8, alpha nodes {len(quad[0])}, NTAU {NTAU}")
t = time.time()
N, Gam, Gk, Qk = transfer_tau(modes, lambda m, X: (lambda G: (G, G @ X["R"][None]))(OT.G(m, X["P"], TQ)), k, quad, WQ)
print(f"   transfer (operator legs): elapsed {time.time() - t:.0f}", flush=True); t = time.time()
B0 = Sl @ (ops.Aadv + Gs) @ S; Gh = Sl[None] @ Gam @ S[None]; Hh = Sl[None] @ Gk @ S[None]
F = Sl @ (N + N.conj().T) @ Sl.conj().T; F = 0.5 * (F + F.conj().T); X0 = Sl @ K["R"] @ Sl.conj().T
Bpre, _ = collapse_B(B0, Gh, Hh, X0 @ (S.conj().T @ (Wd[:, None] * S)))
X, res, its = solve_cross(B0, Gh, Hh, F, Bpre)
print(f"   cross solve: elapsed {time.time() - t:.0f} (residual below 1e-10: {res <= 1e-10})", flush=True); t = time.time()
lam = maxre_L(B0, Gh, Hh)
print(f"   R1 ARPACK: elapsed {time.time() - t:.0f} (converged: {lam is not None})", flush=True)
