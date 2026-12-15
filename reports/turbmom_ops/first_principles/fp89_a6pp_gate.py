"""fp89 (DERIV_LRA_T 9.17 answers items 3 and 5, 9.18 answers): the sizes of A6‴ and A6″ on a solved state.
Assumption tests, not evidence for any law.  Prints no kappa, stress integral, production or energy.
STATE: an fp67 state (r, gtab; gGtab for a6); n is read from r; XMIN, XMAX (0.01, 30); NR, NPSI (96, 8, as fp67/fp81); Cs 0.256;
A7 = SBP4 zero-flux, L Galerkin (the a5 settings).  TMAX5, NSTEP5 (20, 1000) as fp67.  NTAU (48): the tau quadrature
of the triad (Gauss-Legendre in ln tau on [TAU_LO, TMAX5], TAU_LO 1e-6).  ANGLES: table angles to do (default all).
Phase 1, per table angle j: opmem.operator_memory(keep=all) gives m, m^G and the reduced propagators rho(tau).
  A6‴ size: int m^G / int m on [0, TMAX5] (threshold |. - 1| <= 0.10 at every angle).
Phase 2, per table angle: the one-time transfer at k = e_theta with the fp67 alpha quadrature, three ways:
  sc  the a5 closure as solved: memory.transfer_mem with the state's table;
  sn  scalar legs m(phi_m; |m| tau) P_m, Q_m = m R_m, through the tau quadrature (checks the code and the quadrature
      against sc: it must agree to well under the 10% threshold);
  op  operator legs G_m(tau) = P_m E_m(tau) S_a G_L(phi_m; a tau) S_{1/a} P_m, Q_m = G_m R_m, a = |m|,
      E_m = diag e^{-i m_x U tau} (the advection phase, output side, as assemble.ModeCache), G_L linear in angle
      between table angles (G(-m) = G(m)^*) and in tau between steps.  Every member's leg is a function of (m, tau)
      alone, so the third moment is shared (9.18 answers item 3); phase 0 checks it.
  damp = sum_t Gam_t Q_k(t)^+ (= Gam R G_k^+ when Q = G R; on an a6 state Q_k = m_k R_k), F = noise + noise^+.
  Metric (Reading A, 9.18 answers item 5): relative
  W-weighted Frobenius differences of damp + damp^+ and of F, op against sc; threshold 10% each at every angle.
  Information: min eigenvalue of W^1/2 F_op W^1/2 over the max |eigenvalue| of W^1/2 F_sc W^1/2.
Phase 0: the fp49-type energy residual of the operator triad (k = e_0.4, p = (0.6, -0.5)), physical tau nodes.
Checkpoints: CKPTDIR (one file per angle and phase); resume with tools/run_resumable.sh."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import get_context
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.markov import A6Modes, nu_subgrid, production_total, subgrid_op_sbp4
from lra_t.memory import MemTable, S_GRID, transfer_mem   # transfer_mem: the sc equality test (TEST=1)
from lra_t.transfer import triad_ops
from lra_t.quad import alpha_quadrature
from lra_t.solve import s1_quadrature, sol_basis_smooth
from lra_t.opmem import operator_memory

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.environ["STATE"]; d0 = np.load(STATE); r = d0["r"]; gtab = d0["gtab"]
gGtab = d0["gGtab"] if "gGtab" in d0 else None     # a6 state (9.19): response legs carry m^G; sc and sn follow it
Nt = r.shape[0]; n = r.shape[1] // 3
XMIN, XMAX = float(os.environ.get("XMIN", 0.01)), float(os.environ.get("XMAX", 30.0))
NR, NPSI, Cs = int(os.environ.get("NR", 96)), int(os.environ.get("NPSI", 8)), 0.256
g = UniformLog(n, XMIN, XMAX); g.below = "zero"; LAM = XMAX / XMIN
TAU5 = np.linspace(0.0, float(os.environ.get("TMAX5", 20.0)), int(os.environ.get("NSTEP5", 1000)) + 1)
NTAU, TLO = int(os.environ.get("NTAU", 48)), float(os.environ.get("TAU_LO", 1e-6))
ANG = [int(a) for a in os.environ.get("ANGLES", ",".join(str(j) for j in range(Nt))).split(",")]
NW = int(os.environ.get("NWORK", 1))
tag = os.path.splitext(os.path.basename(STATE))[0]
CK = os.environ.get("CKPTDIR", os.path.join(HERE, "states_a6", f"fp89_ckpt_{tag}_S{len(TAU5) - 1}_T{TAU5[-1]:g}"))
os.makedirs(CK, exist_ok=True)
nu = nu_subgrid(g, production_total(g, r, Nt), Cs); QQ = s1_quadrature(NR, NPSI, 1 / LAM, LAM)
Wd = np.tile(g.w, 3); Wh = np.sqrt(Wd)
u, wu = np.polynomial.legendre.leggauss(NTAU); a_, b_ = np.log(TLO), np.log(TAU5[-1])
TQ = np.exp(0.5 * (b_ - a_) * u + 0.5 * (b_ + a_)); WQ = 0.5 * (b_ - a_) * wu * TQ        # d tau = tau d ln tau
U3 = np.tile(Ops(g, 0.0).lnxi, 3)


def phase1(j):
    f = os.path.join(CK, f"p1_{j}.npz")
    if os.path.exists(f):
        return f
    m, mG, rho = operator_memory(g, r, nu, QQ, j, Nt, gtab, S_GRID, TAU5, subgrid_op_sbp4, galerkin=True,
                                 keep=range(len(TAU5)))
    np.savez(f + ".tmp.npz", m=m, mG=mG, rho=rho); os.replace(f + ".tmp.npz", f)
    return f


class OpTables:
    """G_L(phi_j; tau) = D_tau S_j rho_j(tau) Sl_j from the phase-1 files, read lazily (memory-mapped)."""
    def __init__(self):
        self.rho = [np.load(os.path.join(CK, f"p1_{j}.npz"), mmap_mode="r")["rho"] for j in range(Nt)]
        self.SS = []
        for j in range(Nt):
            ops = Ops(g, np.pi * j / Nt); S, Sl = sol_basis_smooth(ops, None, weighted=True); self.SS.append((S, Sl, ops.c))
        self.h = TAU5[1] - TAU5[0]; self._sc = {}

    def gl(self, j, cj, s):
        """G_L at table angle j (conjugated if cj) and lag s >= 0 (zero beyond TMAX5)."""
        if s >= TAU5[-1]:
            return np.zeros((3 * n, 3 * n), complex)
        x = s / self.h; l = int(np.floor(x)); f = x - l
        rh = (1 - f) * self.rho[j][l] + f * self.rho[j][l + 1]
        S, Sl, c = self.SS[j]; G = np.exp(1j * c * U3 * s)[:, None] * (S @ rh @ Sl)
        return G.conj() if cj else G

    def scale(self, c):
        key = round(float(c), 13)
        if key not in self._sc:
            self._sc[key] = np.kron(np.eye(3), g.scale_matrix(c))
        return self._sc[key]

    def G(self, m, P, taus):
        """Eulerian operator legs of mode m (P its projector) at the lags taus, frame |k| = 1."""
        a = np.hypot(*m); phi = np.arctan2(m[1], m[0]) % (2 * np.pi)
        x = phi / (np.pi / Nt); i0 = int(np.floor(x)) % (2 * Nt); fr = x - np.floor(x); i1 = (i0 + 1) % (2 * Nt)
        Sa, Si = self.scale(a), self.scale(1.0 / a); out = []
        for t in taus:
            GL = (1 - fr) * self.gl(i0 % Nt, i0 >= Nt, a * t) + fr * self.gl(i1 % Nt, i1 >= Nt, a * t)
            Ge = np.exp(-1j * m[0] * U3 * t)[:, None] * (Sa @ GL @ Si)
            out.append(P @ Ge @ P)
        return np.array(out)


def legs_scalar(mem, m, P, R, taus):
    """(G, Q) legs: Q = m R; G = m P, or m^G P on an a6 state."""
    a = np.hypot(*m); t = np.asarray(taus); cut = a * t < TAU5[-1]
    gm = np.where(cut, mem.leg(m, t), 0.0)
    gG = gm if gGtab is None else np.where(cut, MemTable(gGtab).leg(m, t), 0.0)
    return gG[:, None, None] * P[None], gm[:, None, None] * R[None]


def rates(modes, OT, mem, k, quad, kind):
    """(noise, damp) at k, summed over the alpha nodes and both orders.  kind 'sc': the calls of memory.transfer_mem
    (one lag, weight theta_kpq from the table); 'sn' scalar legs and 'op' operator legs on the tau quadrature.  The
    mode cache is emptied node by node (transfer_mem keeps every mode: about 2 GB at n48, 5.6 GB at n80)."""
    K = modes.mode(k); keep = set(modes._c); N = np.zeros((3 * n, 3 * n), complex); Dm = np.zeros_like(N)
    if kind == "op":
        Gk = OT.G(k, K["P"], TQ); Qk = Gk @ K["R"][None]
    elif kind == "sn":
        Gk, Qk = legs_scalar(mem, k, K["P"], K["R"], TQ)
    for p, w in zip(*quad):
        p = (p[0], p[1]); q = (k[0] - p[0], k[1] - p[1])
        if kind == "sc":
            if gGtab is None:
                thn = thd = {p: mem.theta(k, p, q), q: mem.theta(k, p, q)}
            else:                  # memory.transfer_mem2: noise theta_k, damping theta_y (response at y)
                mG, sg = MemTable(gGtab), mem.s; tr = lambda f: float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(sg)))
                lk, lp, lq = mem.leg(k, sg), mem.leg(p, sg), mem.leg(q, sg); tk = tr(mG.leg(k, sg) * lp * lq)
                thn = {p: tk, q: tk}; thd = {p: tr(lk * lp * mG.leg(q, sg)), q: tr(lk * mG.leg(p, sg) * lq)}
            for x in (p, q):
                y = (k[0] - x[0], k[1] - x[1]); A, B = modes.mode(x), modes.mode(y)
                nz, gm = triad_ops(n, K["D"], K["P"], K["P"][None], A["D"], A["R"][None], B["D"], B["P"], B["P"][None],
                                   B["R"][None], np.array([w]))
                N += thn[x] * nz; Dm += thd[x] * gm[0] @ K["R"]
        else:
            legs = {}
            for x in (p, q):
                X = modes.mode(x)
                if kind == "op":
                    Gx = OT.G(x, X["P"], TQ); legs[x] = (Gx, Gx @ X["R"][None])
                else:
                    legs[x] = legs_scalar(mem, x, X["P"], X["R"], TQ)
            for x, y in ((p, q), (q, p)):
                A, B = modes.mode(x), modes.mode(y)
                nz, Gam = triad_ops(n, K["D"], K["P"], Gk, A["D"], legs[x][1], B["D"], B["P"], legs[y][0], legs[y][1],
                                    w * WQ)
                N += nz; Dm += np.einsum("tab,tcb->ac", Gam, Qk.conj())     # damp = sum_t Gam_t Q_k(t)^+
        for key in set(modes._c) - keep:
            del modes._c[key]
    return N, Dm


def wnorm(X):
    return np.linalg.norm(Wh[:, None] * X * Wh[None, :])


def phase2(j):
    f = os.path.join(CK, f"p2_{j}_NT{NTAU}.npz")
    if os.path.exists(f):
        return f
    th = np.pi * j / Nt; k = (np.cos(th), np.sin(th)); quad = alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM)
    modes = A6Modes(g, r, None); mem = MemTable(gtab); OT = OpTables()
    Nsc, Dsc = rates(modes, OT, mem, k, quad, "sc")
    Nsn, Dsn = rates(modes, OT, mem, k, quad, "sn")
    Nop, Dop = rates(modes, OT, mem, k, quad, "op")
    np.savez(f + ".tmp.npz", Nsc=Nsc, Dsc=Dsc, Nsn=Nsn, Dsn=Dsn, Nop=Nop, Dop=Dop); os.replace(f + ".tmp.npz", f)
    return f


def energy_check(kind="op"):
    """fp49 type: the six ordered rates of one triad, each member at its own scale, the same physical tau nodes.
    kind 'sn': scalar legs, the same test for the scalar closure (separates the grid's share)."""
    modes = A6Modes(g, r, None); OT = OpTables(); mem = MemTable(gtab); neg = lambda m: (-m[0], -m[1])
    k = (np.cos(0.4), np.sin(0.4)); p = (0.6, -0.5); q = (k[0] - p[0], k[1] - p[1]); tot = mag = 0.0
    for out, x, y in ((k, p, q), (k, q, p), (p, k, neg(q)), (p, neg(q), k), (q, k, neg(p)), (q, neg(p), k)):
        O, A, B = modes.mode(out), modes.mode(x), modes.mode(y)
        if kind == "op":
            Go, Gx, Gy = OT.G(out, O["P"], TQ), OT.G(x, A["P"], TQ), OT.G(y, B["P"], TQ); Qo = Go @ O["R"][None]
            Qx, Qy = Gx @ A["R"][None], Gy @ B["R"][None]
        else:
            Go, Qo = legs_scalar(mem, out, O["P"], O["R"], TQ); Gx, Qx = legs_scalar(mem, x, A["P"], A["R"], TQ)
            Gy, Qy = legs_scalar(mem, y, B["P"], B["R"], TQ)
        nz, Gam = triad_ops(n, O["D"], O["P"], Go, A["D"], Qx, B["D"], B["P"], Gy, Qy, WQ)
        T = nz + np.einsum("tab,tcb->ac", Gam, Qo.conj())
        tot += np.real(np.sum(Wd * np.diag(T + T.conj().T))); mag += np.sum(Wd * np.abs(np.diag(T)))
    return tot / mag


if __name__ == "__main__":
    print(f"fp89: A6‴ and A6″ sizes; state {tag}, n {n}, Nt {Nt}, window [{XMIN:g}, {XMAX:g}], NR {NR}, NPSI {NPSI}, "
          f"TMAX5 {TAU5[-1]:g}, NSTEP5 {len(TAU5) - 1}, NTAU {NTAU}, angles {ANG}", flush=True)
    ctx = get_context("fork")
    with ctx.Pool(NW) as pool:
        pool.map(phase1, range(Nt))          # all angles: the operator legs need every table angle
    print("phase 1 (A6‴): per angle int m^G / int m on [0, TMAX5], max m, |m(TMAX5)|", flush=True)
    for j in range(Nt):
        d = np.load(os.path.join(CK, f"p1_{j}.npz")); im = np.trapezoid(d["m"], TAU5); iG = np.trapezoid(d["mG"], TAU5)
        print(f"   phi = {np.pi * j / Nt:.3f}: ratio {iG / im:.4f}  (|r - 1| = {abs(iG / im - 1):.3f}); "
              f"max m {d['m'].max():.4f}; |m(TMAX5)| {abs(d['m'][-1]):.2e}", flush=True)
    print(f"phase 0: energy residual / scale, one triad: operator legs {energy_check('op'):.1e}, "
          f"scalar legs {energy_check('sn'):.1e}", flush=True)
    with ctx.Pool(NW) as pool:
        files = pool.map(phase2, ANG)
    print("phase 2 (A6″, Reading A): relative W-Frobenius differences; sn = scalar legs through the tau quadrature", flush=True)
    for j, f in zip(ANG, files):
        d = np.load(f); H = lambda X: X + X.conj().T
        Fsc, Fsn, Fop = H(d["Nsc"]), H(d["Nsn"]), H(d["Nop"]); Dsc, Dsn, Dop = H(d["Dsc"]), H(d["Dsn"]), H(d["Dop"])
        ev = np.linalg.eigvalsh(Wh[:, None] * Fop * Wh[None, :]); es = np.linalg.eigvalsh(Wh[:, None] * Fsc * Wh[None, :])
        print(f"   phi = {np.pi * j / Nt:.3f}: check sn/sc  damp {wnorm(Dsn - Dsc) / wnorm(Dsc):.4f}  "
              f"F {wnorm(Fsn - Fsc) / wnorm(Fsc):.4f} | A6″ op/sc  damp {wnorm(Dop - Dsc) / wnorm(Dsc):.4f}  "
              f"F {wnorm(Fop - Fsc) / wnorm(Fsc):.4f} | min eig F_op / max|eig F_sc| {ev.min() / np.abs(es).max():.2e}",
              flush=True)
    print("DONE fp89", flush=True)
