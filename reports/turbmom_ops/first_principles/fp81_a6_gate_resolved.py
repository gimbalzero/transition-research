"""DERIV_LRA_T 9.12 step 5: the 9.9 F5 A6 gate on a resolved edge.  A diagnostic, not evidence for any law.
Copy of fp72 with two defect fixes:
- G7_zf, the zero-flux A7 operator in SBP4 form (fp82), in the response generator and in the A7 rate of
  the g solve;
- the background R (STATE, n0 = 32, the a‴ coarse smoke) interpolated in s to the grid N (interp_matrix, order 6)
  and re-projected with the dealiased projector of that grid (as fp80); the a‴ g re-solved there.
Env: N (48 or 64), TMAX (20), NSTEP (4000 or 8000), NWORK.  Reading fixed in 9.12 step 5 before any run.
Prints no kappa, stress integral, production or energy."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import get_context
from scipy.linalg import expm
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, subgrid_op, nu_subgrid, production_total
from lra_t.memory import MemTable, s1_contribs, solve_g, S_GRID, _trap_cum
from lra_t.response import s1_operator
from lra_t.solve import s1_quadrature, sol_basis_smooth
from lra_t.driver import lag_from_eul
from lra_t.assemble import smooth_projector

HERE = os.path.dirname(os.path.abspath(__file__))
st = os.environ.get("STATE", os.path.join(HERE, "states_a6", "smoke_a3_coarse.npz"))
r0 = np.load(st)["r"]; n0 = int(os.environ.get("N0", 32))
n, xmin = int(os.environ.get("N", 48)), float(os.environ.get("XMIN", 0.01))
NR, NPSI, Cs, Nt = 96, 8, 0.256, r0.shape[0]
g0 = UniformLog(n0, xmin, 30.0); g0.below = "zero"
g = UniformLog(n, xmin, 30.0); g.below = "zero"; LAM = 30.0 / xmin
_M = np.kron(np.eye(3), g0.interp_matrix(g.xi)); r = []
for _j in range(Nt):
    _th = np.pi * _j / Nt; _P = smooth_projector(g, (np.cos(_th), np.sin(_th)), None, weighted=True)
    _R = _P @ _M @ r0[_j] @ _M.conj().T @ _P.conj().T; r.append(0.5 * (_R + _R.conj().T))
r = np.array(r)
_W, _D = g.w, g.D


def _sbp4(n, h):
    """4th-order diagonal-norm SBP first derivative and norm (Mattsson & Nordstrom 2004), as fp82 (SBP4=1)."""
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


_D4, _H4 = _sbp4(n, g.h); _Dxi = _D4 / g.xi[:, None]; _Wd = _H4 * g.xi


def g7zf(ops, P, nu):
    """zero-flux A7 operator, SBP4 form (fp82): P [-Wd^-1 Dxi^T Wd nu Dxi - nu] P on each component; the natural
    condition nu f' = 0 is imposed weakly at both window ends (A7 boundary choice, 9.12 step 5')."""
    A = -(_Dxi.T * _Wd[None, :]) @ (nu[:, None] * _Dxi) / _Wd[:, None] - np.diag(nu)
    return P @ np.kron(np.eye(3), A) @ P


nu = nu_subgrid(g, production_total(g, r, Nt), Cs); QQ = s1_quadrature(NR, NPSI, 1 / LAM, LAM)
s = S_GRID; Wd = np.tile(g.w, 3)
TAU = np.linspace(0.0, float(os.environ.get("TMAX", 20.0)), int(os.environ.get("NSTEP", 4000)) + 1)   # frame |k| = 1;
# g < 1e-3 by s = 3 at the a'' state (fp66); at the a''' smoke state g(10) is up to 1e-2, so TMAX=20 there (9.12 step 3 answers)


def contribs(j):
    th = np.pi * j / Nt; modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th)))
    return s1_contribs(modes, th, QQ, g7zf(Ops(g, th), K["P"], nu), shear=True)


def response(j):
    gt = ST["gt"]; th = np.pi * j / Nt; ops = Ops(g, th); modes = A6Modes(g, r, None); k = (np.cos(th), np.sin(th))
    K = modes.mode(k); Gs = g7zf(ops, K["P"], nu); S, Sl = sol_basis_smooth(ops, None, weighted=True); P = S @ Sl
    Q = np.array(QQ[0]); qm = np.hypot(*Q.T); qa = np.arctan2(Q[:, 1], Q[:, 0]) % np.pi
    mem = MemTable(gt, s); Gt = _trap_cum(gt, s); Ht = _trap_cum(gt * s[None, :], s)
    Gq = np.array([np.interp(qm[i] * TAU, s, mem.ang(Gt, qa[i]), right=mem.ang(Gt, qa[i])[-1]) / qm[i] for i in range(len(Q))])
    Hq = np.array([np.interp(qm[i] * TAU, s, mem.ang(Ht, qa[i]), right=mem.ang(Ht, qa[i])[-1]) / qm[i] ** 2 for i in range(len(Q))])
    inv = np.where(g.xi > 0, 1 / np.where(g.xi > 0, g.xi, 1.0), 0.0)
    SA = np.zeros((len(Q), 3 * n, 3 * n), complex); SB = np.zeros_like(SA)
    for i, (q, w) in enumerate(zip(*QQ)):
        C = modes.mode(q)["R"].T; Csh = np.zeros_like(C); Csh[0:n, :] = inv[:, None] * C[n:2 * n, :]
        SA[i] = s1_operator(g.D, k, [q], np.array([w]), [C]); SB[i] = s1_operator(g.D, k, [q], np.array([w]), [Csh])
    # reduced solenoidal basis, as the Lyapunov solve of fp62/fp67: generator Sl (L + G7 + S1(tau)) S, G = S rho Sl
    sw = float(os.environ.get("SHEARW", "1"))          # 0: no shear weight in the operator S1 (8.10: A1 fails there)
    S1t = lambda l: Sl @ (np.tensordot(Gq[:, l], SA, 1) + sw * np.tensordot(Hq[:, l], SB, 1)) @ S
    if os.environ.get("LIFTUP", "1") == "1":
        Lr = ops.L
    else:   # LIFTUP=0 (split check): mean advection kept, the lift-up term -U' v e_1 removed from the response
        _A = ops.Aadv.copy(); _A[0:n, n:2 * n] = 0.0; Lr = ops.P @ _A
    B0 = Sl @ (Lr + Gs) @ S
    # m(tau) accumulated step by step (memory O(n^2), not O(NSTEP n^2)); identical to lag_from_eul + trace (fp81 check)
    R = K["R"] if os.environ.get("WEIGHT", "R") == "R" else K["P"]   # WEIGHT=P: the R-independent response projection m^G (A6‴, 9.17 answers)
    den = np.real(np.sum(Wd * np.diag(R))); X = Sl @ R; U = np.tile(ops.lnxi, 3)
    mval = lambda rh, t: np.real(np.sum(Wd * np.exp(1j * ops.c * U * t) * np.sum((S @ rh) * X.T, axis=1))) / den
    rho = np.eye(B0.shape[0], dtype=complex); S1p = S1t(0); m = [mval(rho, TAU[0])]
    for l in range(len(TAU) - 1):
        S1n = S1t(l + 1); h = TAU[l + 1] - TAU[l]
        rho = expm((B0 + 0.5 * (S1p + S1n)) * h) @ rho; S1p = S1n; m.append(mval(rho, TAU[l + 1]))
    m = np.array(m)
    return m


NW = int(os.environ.get("NWORK", 1))
with get_context("fork").Pool(NW) as p:
    out = p.map(contribs, range(Nt))
A = np.array([o[0] for o in out]); B = np.array([o[1] for o in out]); EA7 = np.array([o[2] for o in out])
gt, its, dg = solve_g(A, EA7, QQ[0], Nt, s=s, B=B)
print("LIFTUP=0 (lift-up removed from the response) " if os.environ.get("LIFTUP", "1") != "1" else "", end=""); print("WEIGHT=P (response projection m^G) " if os.environ.get("WEIGHT", "R") != "R" else "", end=""); print(f"N={n} NSTEP={len(TAU) - 1} TMAX={TAU[-1]:g} G7=zero-flux SHEARW={os.environ.get('SHEARW', '1')}; state {os.path.basename(st)} (n0 {n0}, interpolated); a''' g solve {its} its (change {dg:.1e}), g(s_max) {gt[:, -1].max():.1e}")
ST = {"gt": gt}
# per-angle checkpoint (CKPT=1): each finished angle's m(tau) is saved; a rerun with the same settings loads it and
# computes only the missing angles.  Each angle is computed independently and deterministically, so the output is
# identical to an uninterrupted run (fp81_ckpt_check.log).
CKD = os.environ.get("CKPTDIR", os.path.join(HERE, "states_a6", f"fp81_ckpt_{os.path.basename(st)[:-4]}_N{n}_S{len(TAU) - 1}_T{TAU[-1]:g}" + ("_noliftup" if os.environ.get("LIFTUP", "1") != "1" else "") + ("_wP" if os.environ.get("WEIGHT", "R") != "R" else "")))
USECK = os.environ.get("CKPT") == "1"; done = {}
if USECK:
    os.makedirs(CKD, exist_ok=True)
    done = {j: np.load(os.path.join(CKD, f"m_{j}.npy")) for j in range(Nt) if os.path.exists(os.path.join(CKD, f"m_{j}.npy"))}
    if done:
        print(f"resumed: angles {sorted(done)} loaded from {os.path.basename(CKD)}", flush=True)


def response_ck(j):
    m = response(j)
    if USECK:
        np.save(os.path.join(CKD, f"m_{j}.tmp.npy"), m); os.replace(os.path.join(CKD, f"m_{j}.tmp.npy"), os.path.join(CKD, f"m_{j}.npy"))
    return j, m


todo = [j for j in range(Nt) if j not in done]
if todo:
    with get_context("fork").Pool(NW) as p:
        done.update(dict(p.imap_unordered(response_ck, todo)))
ms = [done[j] for j in range(Nt)]
mem = MemTable(gt, s); worst = 0.0
for j, m in enumerate(ms):
    gs = np.interp(TAU, s, gt[j]); Im, Ig = np.trapezoid(m, TAU), np.trapezoid(gs, TAU)
    hm = TAU[np.argmax(m < 0.5)] if (m < 0.5).any() else float("nan")
    worst = max(worst, abs(Im / Ig - 1))
    print(f"phi {np.pi * j / Nt:.3f}: m at tau 0.25, 0.5, 1, 2: {np.round(np.interp([0.25, 0.5, 1, 2], TAU, m), 3)}  "
          f"g: {np.round(np.interp([0.25, 0.5, 1, 2], TAU, gs), 3)}  max m {m.max():.3f}  m({TAU[-1]:g}) {m[-1]:+.3f}  "
          f"int m / int g {Im / Ig:.3f}  half-life m {hm:.3f} g {mem.half_life()[j]:.3f}")
print(f"largest memory-time difference {worst:.3f}; max m over angles {max(m.max() for m in ms):.4f}; max |m(TMAX)| {max(abs(m[-1]) for m in ms):.2e} (reading: DERIV 9.12 step 5')")
