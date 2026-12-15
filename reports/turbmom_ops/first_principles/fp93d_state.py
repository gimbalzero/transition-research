"""fp93d (DERIV_LRA_T 9.22.7, checks D1 (n48), D3, D4, D6, D8, D9 on the converged a5 n48 state).  No kappa, I, P_tot or E.
State states_a6/smoke_a5_n48_run.npz; LRA response snapshots from fp89's committed phase 1 (TMAX5 40, NSTEP5 2000),
written to states_a6/fp89_ckpt_a5n48 (recomputed if absent, about 5 min on 4 workers).  Identity checks (D3, D4, D6,
D8, D9) use a reduced alpha quadrature (NR 16, NPSI 4): every identity holds node by node.  Rules, committed before
the run (from 9.22.7):
  D1  phase-0 triad (k = e_0.4, p = (0.6, -0.5)) through the new code: op-leg residual 3.5e-3 and scalar-leg 3.7e-3
      (fp89_a5_n48h.log) reproduced within 1% relative (the log prints two digits: the reference interval is used).
  D3  phi = 0, pi/2, scalar legs m P, m R: (a) N and D from transfer_tau against memory.transfer_mem: relative
      W-Frobenius <= 1e-3; (b) the cross solve against the Lyapunov solve built from the same pieces (B0 + sum m_t Gh_t):
      <= 1e-6.  Reported, not gated: the cross X against fp67 work()'s a5 X (differs by the tau quadrature of theta).
  D4  phi = pi/2, operator legs: R1, R2, R3 quantities printed; planted F -> -I flagged by R2 (< -1e-8); planted
      B0 + 5I flagged by R1 (max Re > 0).
  D6  phi = pi/2, operator legs: N + N^+ and D + D^+ at NTAU 16 against 48 within 1% (relative W-Frobenius); else
      NTAU 48 is kept.  Information: the phase-0 residual at NTAU 16.
  D8  phi = 0, pi/2, operator legs: fp89 rates(kind "op") against the new path: Sl(D+D^+)Sl^+ against the damping part
      of crossform.apply_L_general at the state's X, and Sl(N+N^+)Sl^+ against F: relative <= 1e-10.
  D9  phi = 0, pi/2: R5 mu with operator legs (information); planted G_k e^{+0.5 tau} must give mu < -1e-4."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
os.environ.setdefault("STATE", os.path.join(HERE, "states_a6", "smoke_a5_n48_run.npz"))
os.environ.setdefault("TMAX5", "40"); os.environ.setdefault("NSTEP5", "2000")
os.environ.setdefault("CKPTDIR", os.path.join(HERE, "states_a6", "fp89_ckpt_a5n48"))
import numpy as np
from multiprocessing import get_context
from scipy.linalg import solve_continuous_lyapunov
import fp89_a6pp_gate as f89
from lra_t.optables import OpTables
from lra_t.triad_tau import transfer_tau, damp_from, tau_nodes
from lra_t.crossform import apply_L_general, solve_cross, maxre_L, collapse_B, kernel_gram_min
from lra_t.transfer import triad_ops
from lra_t.ops import Ops
from lra_t.markov import A6Modes, subgrid_op_sbp4
from lra_t.memory import MemTable, transfer_mem
from lra_t.quad import alpha_quadrature
from lra_t.solve import sol_basis_smooth
from lra_t.driver import weighted_min_eig

g, r, gtab, Nt, n, nu, TAU5, LAM = f89.g, f89.r, f89.gtab, f89.Nt, f89.n, f89.nu, f89.TAU5, f89.LAM
Wd = np.tile(g.w, 3); Wh = np.sqrt(Wd)
if not all(os.path.exists(os.path.join(f89.CK, f"p1_{j}.npz")) for j in range(Nt)):
    with get_context("fork").Pool(4) as p:
        p.map(f89.phase1, range(Nt))
OTold = f89.OpTables(); OT = OpTables(g, OTold.rho, TAU5); mem = MemTable(gtab)
TQ, WQ = tau_nodes(48, 1e-6, TAU5[-1]); NRr, NPr = 16, 4
wn = lambda X: np.linalg.norm(Wh[:, None] * X * Wh[None, :])
rel = lambda A, B: np.linalg.norm(A - B) / np.linalg.norm(B)
H = lambda X: X + X.conj().T
ok = {}


def legs_op(m, X, tq=TQ):
    G = OT.G(m, X["P"], tq); return G, G @ X["R"][None]


def legs_sc(m, X, tq=TQ):
    a = np.hypot(*m); t = np.asarray(tq); gm = np.where(a * t < TAU5[-1], mem.leg(m, t), 0.0)
    return gm[:, None, None] * X["P"][None], gm[:, None, None] * X["R"][None]


def phase0(legs, tq, wq):
    modes = A6Modes(g, r, None); neg = lambda m: (-m[0], -m[1])
    k = (np.cos(0.4), np.sin(0.4)); p = (0.6, -0.5); q = (k[0] - p[0], k[1] - p[1]); tot = mag = 0.0; rates = []
    for out, x, y in ((k, p, q), (k, q, p), (p, k, neg(q)), (p, neg(q), k), (q, k, neg(p)), (q, neg(p), k)):
        O, A, B = modes.mode(out), modes.mode(x), modes.mode(y)
        Go, Qo = legs(out, O, tq); Gx, Qx = legs(x, A, tq); Gy, Qy = legs(y, B, tq)
        nz, Gam = triad_ops(n, O["D"], O["P"], Go, A["D"], Qx, B["D"], B["P"], Gy, Qy, wq)
        T = nz + damp_from(Gam, Qo); v = np.real(np.sum(Wd * np.diag(H(T))))
        tot += v; mag += np.sum(Wd * np.abs(np.diag(T))); rates.append(v)
    return tot / mag, np.array(rates)


def angle_setup(j):
    th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    modes = A6Modes(g, r, None); k = (np.cos(th), np.sin(th)); K = modes.mode(k)
    Gs = subgrid_op_sbp4(ops, K["P"], nu); B0 = Sl @ (ops.Aadv + Gs) @ S
    return th, ops, S, Sl, modes, k, K, Gs, B0


t0 = time.time()
print(f"fp93d on {os.path.basename(os.environ['STATE'])}: n {n}, Nt {Nt}, TMAX5 {TAU5[-1]:g}, NSTEP5 {len(TAU5) - 1}; "
      f"identity checks with NR {NRr}, NPSI {NPr}")
# D1
rop, _ = phase0(legs_op, TQ, WQ); rsn, _ = phase0(legs_sc, TQ, WQ)
ok["D1"] = 3.45e-3 * 0.99 <= rop <= 3.55e-3 * 1.01 and 3.65e-3 * 0.99 <= rsn <= 3.75e-3 * 1.01
print(f"D1 n48 phase-0 residual/scale: op {rop:.3e} (ref 3.5e-3), scalar {rsn:.3e} (ref 3.7e-3) -> {'PASS' if ok['D1'] else 'FAIL'}")
# D3
d3 = True
for j in (0, Nt // 2):
    th, ops, S, Sl, modes, k, K, Gs, B0 = angle_setup(j); quad = alpha_quadrature(th, NPr, NRr, 1 / LAM, LAM)
    N, Gam, Gk, Qk = transfer_tau(modes, legs_sc, k, quad, WQ); D = damp_from(Gam, Qk)
    Nm, Gm, _ = transfer_mem(A6Modes(g, r, None), mem, th, quad); Dm = Gm @ K["R"]
    eN, eD = wn(H(N) - H(Nm)) / wn(H(Nm)), wn(H(D) - H(Dm)) / wn(H(Dm))
    Gh = Sl[None] @ Gam @ S[None]; Hh = Sl[None] @ Gk @ S[None]; F = Sl @ H(N) @ Sl.conj().T; F = 0.5 * H(F)
    mk = np.array([np.real(np.trace(Sl @ G @ S)) / Sl.shape[0] for G in Gk])
    Bc = B0 + np.tensordot(mk, Gh, 1)
    Xc, res, _ = solve_cross(B0, Gh, Hh, F, Bc); Xl = solve_continuous_lyapunov(Bc, -F)
    Ba = Sl @ (ops.Aadv + Gm + Gs) @ S; Fa = Sl @ H(Nm) @ Sl.conj().T; Xa = solve_continuous_lyapunov(Ba, -0.5 * H(Fa))
    ex, ea = rel(Xc, Xl), rel(Xc, Xa); d3 &= eN <= 1e-3 and eD <= 1e-3 and ex <= 1e-6
    print(f"D3 phi = {th:.3f}: N {eN:.1e}, D {eD:.1e} vs transfer_mem; cross vs Lyapunov (same pieces) {ex:.1e} "
          f"(residual {res:.1e}); [reported] cross vs a5 work() X {ea:.1e}")
ok["D3"] = d3; print(f"D3 -> {'PASS' if d3 else 'FAIL'}")
# D8 and D9 and D4/D6 on operator legs
d8 = True; d9 = True
for j in (0, Nt // 2):
    th, ops, S, Sl, modes, k, K, Gs, B0 = angle_setup(j); quad = alpha_quadrature(th, NPr, NRr, 1 / LAM, LAM)
    N, Gam, Gk, Qk = transfer_tau(modes, legs_op, k, quad, WQ); D = damp_from(Gam, Qk)
    No, Do = f89.rates(A6Modes(g, r, None), OTold, mem, k, quad, "op")
    Gh = Sl[None] @ Gam @ S[None]; Hh = Sl[None] @ Gk @ S[None]; X = Sl @ K["R"] @ Sl.conj().T
    dampL = apply_L_general(X, B0, Gh, Hh) - (B0 @ X + X @ B0.conj().T)
    e1 = rel(dampL, Sl @ H(Do) @ Sl.conj().T); e2 = rel(Sl @ H(N) @ Sl.conj().T, Sl @ H(No) @ Sl.conj().T)
    d8 &= e1 <= 1e-10 and e2 <= 1e-10
    print(f"D8 phi = {th:.3f}: damping (apply_L vs fp89 op) {e1:.1e}; noise F {e2:.1e}")
    lags = 0.25 * np.arange(64); Gl = OT.G(k, K["P"], lags)
    mu = kernel_gram_min(Gl, K["R"], S, Sl, Wd); mup = kernel_gram_min(Gl * np.exp(0.5 * lags)[:, None, None], K["R"], S, Sl, Wd)
    d9 &= mup < -1e-4
    print(f"D9 phi = {th:.3f}: R5 mu {mu:+.2e} (information); planted e^(+0.5 tau): {mup:+.2e}")
    if j == Nt // 2:
        F = 0.5 * H(Sl @ H(N) @ Sl.conj().T); What = S.conj().T @ (Wd[:, None] * S)
        Bpre, _ = collapse_B(B0, Gh, Hh, X @ What)
        Xs, res, its = solve_cross(B0, Gh, Hh, F, Bpre); lam = maxre_L(B0, Gh, Hh)
        Rn = S @ Xs @ S.conj().T; rho2 = weighted_min_eig(g, Rn) / np.abs(Rn).max()
        print(f"D4 phi = {th:.3f}: R1 max Re(L) {lam:+.3e}; R2 min eig {rho2:+.2e}; R3 residual {res:.1e} ({its} refinements)")
        Xb, _, _ = solve_cross(B0, Gh, Hh, -np.eye(len(F)), Bpre); Rb = S @ Xb @ S.conj().T
        rb = weighted_min_eig(g, Rb) / np.abs(Rb).max(); lb = maxre_L(B0 + 5 * np.eye(len(B0)), Gh, Hh)
        ok["D4"] = lam is not None and res <= 1e-10 and rb < -1e-8 and lb is not None and lb > 0
        print(f"D4 planted F -> -I: min eig {rb:+.2e} (flagged {rb < -1e-8}); planted B0 + 5I: max Re(L) {lb:+.3e} "
              f"(flagged {lb is not None and lb > 0}) -> {'PASS' if ok['D4'] else 'FAIL'}")
        T16, W16 = tau_nodes(16, 1e-6, TAU5[-1])
        N16, G16, Gk16, Qk16 = transfer_tau(modes, lambda m, Xm: legs_op(m, Xm, T16), k, quad, W16); D16 = damp_from(G16, Qk16)
        eN, eD = wn(H(N16) - H(N)) / wn(H(N)), wn(H(D16) - H(D)) / wn(H(D)); r16, _ = phase0(legs_op, T16, W16)
        ok["D6"] = eN <= 0.01 and eD <= 0.01
        print(f"D6 NTAU 16 vs 48: N {eN:.2e}, D {eD:.2e}; phase-0 residual at 16 {r16:.3e} -> "
              f"{'PASS (NTAU 16 admissible)' if ok['D6'] else 'FAIL (keep NTAU 48)'}")
ok["D8"] = d8; ok["D9"] = d9
print(f"D8 -> {'PASS' if d8 else 'FAIL'}; D9 planted -> {'PASS' if d9 else 'FAIL'}")
print("fp93d summary: " + ", ".join(f"{k} {'PASS' if v else 'FAIL'}" for k, v in ok.items()))
print(f"   [fp93d {time.time() - t0:.0f} s]", file=sys.stderr)
