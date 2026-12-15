"""fp92 (DERIV_LRA_T 9.21.5), check C0 only: screen of A8 (Markovian legs) on a converged a5 state.  SKETCH GRADE.
Assumption test, not evidence for any law.  Prints no kappa, stress integral, production or energy.

Per table angle j, the a5 one-time operator is rebuilt exactly as fp67 work() builds it (MEMFORM=operator settings:
SBP4 zero-flux A7, Galerkin L, theta from the state's memory table m):
    B_j = Sl (Aadv + Gam_j + G7_j) S.
The Markovian (RMC) leg of mode k is e^{B_j tau}; its energy-weighted label-frame projection is
    m_M(tau) = Re tr(W D_tau S e^{B_j tau} Sl R_j) / tr(W R_j),   D_tau = diag e^{i c U tau}
(the same projection opmem.operator_memory applies to the LRA response).  Compared with the state's m (table gtab):
    ratio_j = int_0^TMAX5 m_M / int_0^TMAX5 m.
Rule (9.21.5 C0, committed before this script): any angle with ratio < 0.5 or > 2 -> a7 is not coded (9.21.6);
every angle within [0.9, 1.1] -> proceed; otherwise proceed only with the coordinator's agreement.
Caveat: B is a5's (theta from m), not a self-consistent a7 B.  Information: half-lives, max Re eig(B), |m_M(TMAX5)|,
and theta_M / theta_m (scalar triple products of the two tables) on 20 transfer-quadrature triads at phi = 0.
env: STATE (default states_a6/smoke_a5_n48_run.npz), XMIN, XMAX (0.01, 30), NR, NPSI (96, 8), TMAX5, NSTEP5 (40, 2000),
NWORK (4)."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from multiprocessing import get_context
from scipy.linalg import expm
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, nu_subgrid, production_total, subgrid_op_sbp4
from lra_t.memory import MemTable, S_GRID, transfer_mem
from lra_t.opmem import to_table
from lra_t.quad import alpha_quadrature
from lra_t.solve import sol_basis_smooth

STATE = os.environ.get("STATE", os.path.join(HERE, "states_a6", "smoke_a5_n48_run.npz"))
d0 = np.load(STATE); r = d0["r"]; gtab = d0["gtab"]
Nt = r.shape[0]; n = r.shape[1] // 3
XMIN, XMAX = float(os.environ.get("XMIN", 0.01)), float(os.environ.get("XMAX", 30.0))
NR, NPSI, Cs = int(os.environ.get("NR", 96)), int(os.environ.get("NPSI", 8)), 0.256
g = UniformLog(n, XMIN, XMAX); g.below = "zero"; LAM = XMAX / XMIN
TAU5 = np.linspace(0.0, float(os.environ.get("TMAX5", 40.0)), int(os.environ.get("NSTEP5", 2000)) + 1)
NW = int(os.environ.get("NWORK", 4))
nu = nu_subgrid(g, production_total(g, r, Nt), Cs)
Wd = np.tile(g.w, 3)


def leg(j):
    t0 = time.time()
    th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th)))
    Gs = subgrid_op_sbp4(ops, K["P"], nu)
    _, Gam, _ = transfer_mem(modes, MemTable(gtab), th, alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM))
    B = Sl @ (ops.Aadv + Gam + Gs) @ S
    R = K["R"]; den = np.real(np.sum(Wd * np.diag(R))); X = Sl @ R; U = np.tile(ops.lnxi, 3)
    E = expm(B * (TAU5[1] - TAU5[0])); rho = np.eye(B.shape[0], dtype=complex); m = []
    for t in TAU5:
        m.append(np.real(np.sum(Wd * np.exp(1j * ops.c * U * t) * np.sum((S @ rho) * X.T, axis=1))) / den)
        rho = E @ rho
    print(f"   [angle {j} done in {time.time() - t0:.0f} s]", file=sys.stderr, flush=True)
    return np.array(m), float(np.linalg.eigvals(B).real.max())


def half(s, row):
    i = np.argmax(row < 0.5)
    return np.nan if row[i] >= 0.5 else s[i - 1] + (0.5 - row[i - 1]) * (s[i] - s[i - 1]) / (row[i] - row[i - 1])


if __name__ == "__main__":
    print(f"fp92 C0 (SKETCH GRADE): A8 screen, Markovian leg e^(B tau) of the a5 one-time operator against the state's m; "
          f"state {os.path.basename(STATE)}, n {n}, Nt {Nt}, window [{XMIN:g}, {XMAX:g}], NR {NR}, NPSI {NPSI}, "
          f"TMAX5 {TAU5[-1]:g}, NSTEP5 {len(TAU5) - 1}")
    with get_context("fork").Pool(NW) as p:
        out = p.map(leg, range(Nt))
    mM = np.array([o[0] for o in out])
    mS = np.array([np.interp(TAU5, S_GRID, gtab[j]) for j in range(Nt)])     # the state's m on the same grid
    print("per angle: int m_M / int m on [0, TMAX5]; half-lives (m_M, m); |m_M(TMAX5)|; max Re eig B")
    ratios = []
    for j in range(Nt):
        iM, iS = np.trapezoid(mM[j], TAU5), np.trapezoid(mS[j], TAU5); ratios.append(iM / iS)
        print(f"   phi = {np.pi * j / Nt:.3f}: ratio {iM / iS:.4f}; half-life {half(TAU5, mM[j]):.3f} vs {half(TAU5, mS[j]):.3f}; "
              f"|m_M(TMAX5)| {abs(mM[j][-1]):.2e}; max Re eig B {out[j][1]:+.3e}")
    tM = MemTable(np.array([to_table(mM[j], TAU5, S_GRID) for j in range(Nt)])); tS = MemTable(gtab)
    P, Wq = alpha_quadrature(0.0, NPSI, NR, 1 / LAM, LAM); k = (1.0, 0.0)
    idx = np.linspace(0, len(P) - 1, 20).round().astype(int)
    th = [tM.theta(k, tuple(P[i]), (k[0] - P[i][0], k[1] - P[i][1])) / tS.theta(k, tuple(P[i]), (k[0] - P[i][0], k[1] - P[i][1]))
          for i in idx]
    print(f"theta_M / theta_m on 20 transfer triads at phi = 0: median {np.median(th):.4f}, min {np.min(th):.4f}, max {np.max(th):.4f}")
    lo, hi = min(ratios), max(ratios)
    if lo < 0.5 or hi > 2.0:
        verdict = "FAIL: some angle outside [0.5, 2]; a7 is not coded (DERIV 9.21.6)"
    elif lo >= 0.9 and hi <= 1.1:
        verdict = "PASS: every angle within [0.9, 1.1]; proceed to a7 code"
    else:
        verdict = "MARGINAL: inside [0.5, 2] but not all within [0.9, 1.1]; proceed only with the coordinator's agreement"
    print(f"C0 ratio range [{lo:.4f}, {hi:.4f}] -> {verdict}")
    print("DONE fp92")
