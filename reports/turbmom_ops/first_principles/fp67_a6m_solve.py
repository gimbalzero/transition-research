"""Rival (a'''): the wall-grid A6 closure with the closure's own memory (DERIV_LRA_T 9.8), uncut, UniformLog, A7 sink.
Same as fp62 except theta: g from the 9.3 response solved self-consistently at each iteration (lra_t/memory.py), so
the outer fixed point runs on R alone.  Blind: prints no kappa, no stress integral, no production and (unless SHOWE=1) no energy, since kappa^2 = (I/E) E (judge 9.8 finding 4).
args: n its relax NR Cs xi_max xi_min [start.npz].  env: NT, NPSI, AAM, ALT=1, OUT, NWORK (as fp62); SHEAR=1 adds the
shear weight of the displacement to the response (DERIV 9.9)."""
import os, sys, time
sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import get_context
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.assemble import smooth_projector
from lra_t.driver import energy, weighted_min_eig
from lra_t.markov import A6Modes, production_total, subgrid_op, subgrid_op_sbp4, nu_subgrid
from lra_t.memory import MemTable, s1_contribs, solve_g, S_GRID
from lra_t.opmem import to_table, theta_min
from lra_t.quad import alpha_quadrature
from lra_t.solve import sol_basis_smooth, s1_quadrature
from scipy.linalg import solve_continuous_lyapunov
n, its, relax, NR, Cs, xmax, xmin = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
Nt = int(os.environ.get('NT', 4)); g = UniformLog(n, xmin, xmax); g.below = "zero"; LAM = xmax / xmin; xi = g.xi; s = g.s
ALT = os.environ.get('ALT', '0') == '1'
SHEAR = os.environ.get('SHEAR', '0') == '1'   # shear weight of the displacement in the response (DERIV 9.9)
NPSI = int(os.environ.get('NPSI', 8)); NW = int(os.environ.get("NWORK", min(4, Nt)))
f = xi / (1 + xi)**2 * np.exp(-xi / 10); K = np.sqrt(f)[:, None] * np.exp(-(s[:, None] - s[None, :])**2 / (2 * 0.36 * (4 if ALT else 1))) * np.sqrt(f)[None, :]
r = []
for j in range(Nt):
    t = np.pi * j / Nt; P = smooth_projector(g, (np.cos(t), np.sin(t)), None, weighted=True)
    R = (1.0 if ALT else 0.1) * P @ np.kron(np.eye(3), K) @ P.conj().T; r.append(0.5 * (R + R.conj().T))
r = np.array(r); Wd = np.tile(g.w, 3); gtab = None
if len(sys.argv) > 8:
    d0 = np.load(sys.argv[8]); r = d0["r"]; gtab = d0["gtab"] if "gtab" in d0 else None
QQ = s1_quadrature(NR, NPSI, 1 / LAM, LAM)
ST = {}


G7F = os.environ.get("G7FORM", "committed")      # "sbp4": zero-flux A7 (9.12 step 5'); default unchanged
LGAL = os.environ.get("LFORM", "committed") == "galerkin"   # Galerkin L (Sl A S, no collocation P; NOTES audit item 4)
sgop = subgrid_op_sbp4 if G7F == "sbp4" else subgrid_op


def rates(j):
    r, nu = ST["r"], ST["nu"]; th = np.pi * j / Nt; modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th)))
    return s1_contribs(modes, th, QQ, sgop(Ops(g, th), K["P"], nu), shear=SHEAR)


def work(j):
    r, nu, mem = ST["r"], ST["nu"], MemTable(ST["gtab"])
    th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th)))
    from lra_t.memory import transfer_mem, transfer_mem2
    Gs = sgop(ops, K["P"], nu)
    if MEMF == "operator2":   # 9.19: two memories, three triad weights
        N, Gam, _ = transfer_mem2(modes, mem, MemTable(ST["gGtab"]), th, alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM))
    else:
        N, Gam, _ = transfer_mem(modes, mem, th, alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM))
    B = Sl @ ((ops.Aadv if LGAL else ops.L) + Gam + Gs) @ S; F = Sl @ (N + N.conj().T) @ Sl.conj().T; F = 0.5 * (F + F.conj().T)
    X = solve_continuous_lyapunov(B, -F); X = 0.5 * (X + X.conj().T)
    R = K["R"]
    tr = np.real(np.sum(Wd * np.diag(N + N.conj().T + Gam @ R + R @ Gam.conj().T)))
    sk = np.real(np.sum(Wd * np.diag(Gs @ R + R @ Gs.conj().T)))
    nzt = np.real(np.sum(Wd * np.diag(N + N.conj().T)))
    return S @ X @ S.conj().T, np.linalg.eigvals(B).real.max(), tr, sk, nzt


MEMF = os.environ.get("MEMFORM", "scalar")      # "operator": rival a5, operator-projected memory (DERIV 9.17);
#                                                 "operator2": a5 with two memories, m and m^G (DERIV 9.19)
TAU5 = np.linspace(0.0, float(os.environ.get("TMAX5", 20.0)), int(os.environ.get("NSTEP5", 1000)) + 1)


def opm(j):
    from lra_t.opmem import operator_memory
    if MEMF == "operator2":   # (m, m^G) from the same propagator; no snapshots
        return operator_memory(g, ST["r"], ST["nu"], QQ, j, Nt, ST["gtab"], S_GRID, TAU5, sgop, galerkin=LGAL, keep=())[:2]
    return operator_memory(g, ST["r"], ST["nu"], QQ, j, Nt, ST["gtab"], S_GRID, TAU5, sgop, galerkin=LGAL)


def ginf(gt):
    """G(phi_q; infinity) / |q| at the S1 nodes (the tau -> infinity time weight)."""
    Gi = np.sum(0.5 * (gt[:, 1:] + gt[:, :-1]) * np.diff(S_GRID), 1); mem = MemTable(Gi[:, None])
    return np.array([mem.ang(Gi[:, None], np.arctan2(q[1], q[0]))[0] / np.hypot(*q) for q in QQ[0]])


t0 = time.time(); AAX, AAF = [], []; AAM = int(os.environ.get('AAM', 0)); it0 = 0; gGtab = None
NPSD = 0                                            # optriad (9.22.3 R2): consecutive non-PSD Picard iterates
EXTRA = lambda: dict(gGtab=gGtab) if MEMF == "operator2" else (dict(npsd=NPSD) if MEMF == "optriad" else {})

# ---- rival a8 (DERIV_LRA_T 9.22): MEMFORM=optriad, the operator triad with LRA legs, cross-form one-time solve ----
if MEMF == "optriad":
    from lra_t.optables import OpTables
    from lra_t.triad_tau import transfer_tau, damp_from, tau_nodes
    from lra_t.crossform import solve_cross, maxre_L, collapse_B, kernel_gram_min
    NTAU = int(os.environ.get("NTAU", 48)); TQ, WQ = tau_nodes(NTAU, float(os.environ.get("TAU_LO", 1e-6)), TAU5[-1])
    SNAP = os.environ.get("OUT", "state") + "_snap"; os.makedirs(SNAP, exist_ok=True)
    NOARPACK = os.environ.get("NOARPACK") == "1"    # skip R1 (code smokes only; the log says so)


def opm_snap(j):
    """a8: the response with all snapshots (9.22.2), written per angle; returns m."""
    from lra_t.opmem import operator_memory
    m, _, rho = operator_memory(g, ST["r"], ST["nu"], QQ, j, Nt, ST["gtab"], S_GRID, TAU5, sgop, galerkin=LGAL,
                                keep=range(len(TAU5)))
    f = os.path.join(SNAP, f"p1_{j}.npy"); np.save(f + ".tmp.npy", rho); os.replace(f + ".tmp.npy", f)
    return m


def optriad_pieces(j, tq, wq):
    """(ops, S, Sl, K, B0, Gh, Hh, F, N, Gam, Gk, Qk) at table angle j on the tau nodes (tq, wq)."""
    r, nu = ST["r"], ST["nu"]; th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    modes = A6Modes(g, r, None); K = modes.mode((np.cos(th), np.sin(th))); Gs = sgop(ops, K["P"], nu)
    OT = OpTables(g, [np.load(os.path.join(SNAP, f"p1_{i}.npy"), mmap_mode="r") for i in range(Nt)], TAU5)
    def legs(m, X):
        G = OT.G(m, X["P"], tq); return G, G @ X["R"][None]
    N, Gam, Gk, Qk = transfer_tau(modes, legs, (np.cos(th), np.sin(th)), alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM), wq)
    B0 = Sl @ ((ops.Aadv if LGAL else ops.L) + Gs) @ S
    Gh = Sl[None] @ Gam @ S[None]; Hh = Sl[None] @ Gk @ S[None]
    F = Sl @ (N + N.conj().T) @ Sl.conj().T; F = 0.5 * (F + F.conj().T)
    return ops, S, Sl, K, B0, Gh, Hh, F, N, Gam, Gk, Qk, Gs, OT


def work_optriad(j, ntau_mult=1):
    tq, wq = (TQ, WQ) if ntau_mult == 1 else tau_nodes(NTAU * ntau_mult, float(os.environ.get("TAU_LO", 1e-6)), TAU5[-1])
    tt = time.time(); ops, S, Sl, K, B0, Gh, Hh, F, N, Gam, Gk, Qk, Gs, OT = optriad_pieces(j, tq, wq)
    print(f"   [a8 angle {j}: transfer {time.time() - tt:.0f} s]", file=sys.stderr, flush=True); tt = time.time()
    R = K["R"]; Xs = Sl @ R @ Sl.conj().T; What = S.conj().T @ (Wd[:, None] * S)
    Bpre, _ = collapse_B(B0, Gh, Hh, Xs @ What)
    X, res, gits_ = solve_cross(B0, Gh, Hh, F, Bpre)
    if res > 1e-10:    # R3: one repeat with a larger restart
        X, res, gits_ = solve_cross(B0, Gh, Hh, F, Bpre, restart=200, maxiter=80, refine=8)
    print(f"   [a8 angle {j}: cross solve {time.time() - tt:.0f} s, residual {res:.1e}]", file=sys.stderr, flush=True); tt = time.time()
    lmax = None if NOARPACK else maxre_L(B0, Gh, Hh)
    print(f"   [a8 angle {j}: R1 {time.time() - tt:.0f} s]", file=sys.stderr, flush=True)
    D = damp_from(Gam, Qk)
    tr = np.real(np.sum(Wd * np.diag(N + N.conj().T + D + D.conj().T)))
    sk = np.real(np.sum(Wd * np.diag(Gs @ R + R @ Gs.conj().T)))
    nzt = np.real(np.sum(Wd * np.diag(N + N.conj().T)))
    ef = np.linalg.eigvalsh(F)
    return S @ X @ S.conj().T, (np.nan if lmax is None else lmax), tr, sk, nzt, res, gits_, ef.min() / np.abs(ef).max(), lmax is None


def work_optriad_x2(j):
    return work_optriad(j, 2)


def r5_kernel(j, delta=0.25, M=64):
    """9.22.3 R5 at table angle j: mu of the block-Toeplitz Gram of Q_k = G_k R_k on M lags a * delta."""
    th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    modes = A6Modes(g, ST["r"], None); K = modes.mode((np.cos(th), np.sin(th)))
    OT = OpTables(g, [np.load(os.path.join(SNAP, f"p1_{i}.npy"), mmap_mode="r") for i in range(Nt)], TAU5)
    Gl = OT.G((np.cos(th), np.sin(th)), K["P"], delta * np.arange(M))
    return kernel_gram_min(Gl, K["R"], S, Sl, Wd)

CKPT = os.environ.get("OUT", "state") + "_ckpt.npz"   # full solver state after each iteration (r, gtab, Anderson history)
if os.environ.get("RESUME") == "1" and os.path.exists(CKPT):   # exact continuation: bit-identical to an uninterrupted run
    c0 = np.load(CKPT); r = c0["r"]; gtab = c0["gtab"]; it0 = int(c0["it"])
    gGtab = c0["gGtab"] if "gGtab" in c0 else None
    NPSD = int(c0["npsd"]) if "npsd" in c0 else 0
    AAX = [x for x in c0["AAX"]]; AAF = [x for x in c0["AAF"]]
    print(f"resumed from {os.path.basename(CKPT)} at it {it0}", flush=True)
for it in range(it0, its):
    nu = nu_subgrid(g, production_total(g, r, Nt), Cs); ST.update(r=r, nu=nu)
    with get_context("fork").Pool(NW) as p:
        ra = p.map(rates, range(Nt))
    A = np.array([o[0] for o in ra]); EA7 = np.array([o[-1] for o in ra]); BS = np.array([o[1] for o in ra]) if SHEAR else None
    if MEMF not in ("operator", "operator2", "optriad") or gtab is None:   # a‴ g (for a5: only the start of the memory table)
        gtab, gits, gdg = solve_g(A, EA7, QQ[0], Nt, g0=gtab, B=BS); ST["gtab"] = gtab
    if MEMF == "operator2":   # 9.19: m and m^G from the response built on the previous m table
        ST["gtab"] = gtab
        with get_context("fork").Pool(NW) as p:
            mm = p.map(opm, range(Nt))
        mt = np.array([o[0] for o in mm]); mgt = np.array([o[1] for o in mm])
        new = np.array([to_table(mt[j], TAU5, S_GRID) for j in range(Nt)])
        gGtab = np.array([to_table(mgt[j], TAU5, S_GRID) for j in range(Nt)]); ST["gGtab"] = gGtab
        gits, gdg = 0, float(np.abs(new - gtab).max()); gtab = new; ST["gtab"] = gtab
        aq = lambda a: alpha_quadrature(a, NPSI, NR, 1 / LAM, LAM)
        print(f"   operator memories: max m {mt.max():.4f}, max m^G {mgt.max():.4f}; max |m(TMAX)| "
              f"{np.abs(mt[:, -1]).max():.1e}, |m^G(TMAX)| {np.abs(mgt[:, -1]).max():.1e}; int m^G / int m per angle "
              f"{np.round(np.trapezoid(mgt, TAU5, axis=1) / np.trapezoid(mt, TAU5, axis=1), 3)}; "
              f"min theta_k transfer nodes {theta_min(gtab, S_GRID, QQ, Nt, quad=aq, mGtab=gGtab):+.2e}", flush=True)
    if MEMF == "operator":   # a5 (DERIV 9.17): m from the response built on the previous table, one response per iteration
        ST["gtab"] = gtab
        with get_context("fork").Pool(NW) as p:
            mt = np.array(p.map(opm, range(Nt)))
        new = np.array([to_table(mt[j], TAU5, S_GRID) for j in range(Nt)])
        gits, gdg = 0, float(np.abs(new - gtab).max()); gtab = new; ST["gtab"] = gtab
        print(f"   operator memory: max m {mt.max():.4f}; max |m(TMAX)| {np.abs(mt[:, -1]).max():.1e}; "
              f"int m per angle {np.round(np.trapezoid(mt, TAU5, axis=1), 3)}; "
              f"min theta S1 nodes {theta_min(gtab, S_GRID, QQ, Nt):+.2e}, transfer nodes "
              f"{theta_min(gtab, S_GRID, QQ, Nt, quad=lambda a: alpha_quadrature(a, NPSI, NR, 1 / LAM, LAM)):+.2e}",
              flush=True)
    if MEMF == "optriad":   # a8 (DERIV 9.22): snapshots and m from the response built on the previous m table
        ST["gtab"] = gtab
        with get_context("fork").Pool(NW) as p:
            mt = np.array(p.map(opm_snap, range(Nt)))
        new = np.array([to_table(mt[j], TAU5, S_GRID) for j in range(Nt)])
        gits, gdg = 0, float(np.abs(new - gtab).max()); gtab = new; ST["gtab"] = gtab
        print(f"   operator memory: max m {mt.max():.4f}; max |m(TMAX)| {np.abs(mt[:, -1]).max():.1e}; "
              f"int m per angle {np.round(np.trapezoid(mt, TAU5, axis=1), 3)}", flush=True)
    with get_context("fork").Pool(NW) as p:
        out = p.map(work_optriad if MEMF == "optriad" else work, range(Nt))
    rn = np.array([o[0] for o in out])
    dr = np.abs(rn - r).max() / np.abs(rn).max()
    if MEMF == "optriad":
        rho_n = min(weighted_min_eig(g, R) for R in rn) / max(np.abs(R).max() for R in rn)
        NPSD = NPSD + 1 if rho_n < -1e-8 else 0
        print(f"   a8: maxRe(L) per angle {['undet' if o[8] else '%+.2e' % o[1] for o in out]}"
              f"{' (R1 skipped: NOARPACK)' if NOARPACK else ''}; GMRES res max {max(o[5] for o in out):.1e} "
              f"(refinements {[o[6] for o in out]}); min eig F / max|eig F| {min(o[7] for o in out):+.2e}; "
              f"Picard iterate min eig {rho_n:+.1e} (non-PSD run {NPSD})", flush=True)
    pk = lambda R: np.concatenate([R.real.ravel(), R.imag.ravel()])
    up = lambda x: (x[:r.size] + 1j * x[r.size:]).reshape(r.shape)
    x, gx = pk(r), pk(rn); fx = gx - x
    AAX.append(x); AAF.append(fx); del AAX[:-AAM - 1], AAF[:-AAM - 1]
    xs = (1 - relax) * x + relax * gx; tag = "picard"
    if AAM > 0 and len(AAF) > 1:
        dF = np.array([AAF[i + 1] - AAF[i] for i in range(len(AAF) - 1)]).T
        dX = np.array([AAX[i + 1] - AAX[i] for i in range(len(AAX) - 1)]).T
        gam = np.linalg.lstsq(dF, fx, rcond=1e-10)[0]
        ra_ = up(x + relax * fx - (dX + relax * dF) @ gam); ra_ = 0.5 * (ra_ + ra_.conj().transpose(0, 2, 1))
        if min(weighted_min_eig(g, R) for R in ra_) / max(np.abs(R).max() for R in ra_) > -1e-8:
            xs = pk(ra_); tag = f"AA{len(AAF) - 1}"
        else:
            AAX[:] = AAX[-1:]; AAF[:] = AAF[-1:]; tag = "picard(AA reset: not PSD)"
    r = up(xs); r = 0.5 * (r + r.conj().transpose(0, 2, 1))
    mins = min(weighted_min_eig(g, R) for R in r) / max(np.abs(R).max() for R in r)
    print(f"   step {tag}; g solve {gits} its (change {gdg:.0e}); g half-life {np.round(MemTable(gtab).half_life(), 3)}; "
          f"g at s_max {gtab[:, -1].max():.1e}; A7 share of eta(inf) {np.round(EA7 / (EA7 + A @ ginf(gtab)), 3)}")
    np.savez(os.environ.get("OUT", "state") + "_run.npz", r=r, gtab=gtab, **EXTRA())
    print(f"it {it:2d}: dr {dr:.2e} maxRe(B) {max(o[1] for o in out):+.2e} min eig {mins:+.1e} "
          f"{('E %.4e ' % energy(g, r)) if os.environ.get('SHOWE') == '1' else ''}T/noise {sum(o[2] for o in out) / sum(o[4] for o in out):+.4f} sink/noise {sum(o[3] for o in out) / sum(o[4] for o in out):+.4f} [{time.time()-t0:.0f}s]", flush=True)
    if os.environ.get("CKPT") == "1":
        np.savez(CKPT + ".tmp.npz", r=r, gtab=gtab, it=it + 1, AAX=np.array(AAX), AAF=np.array(AAF), **EXTRA())
        os.replace(CKPT + ".tmp.npz", CKPT)
    if dr < 1e-5:   # stop rule (the g tables are a function of R, solved to 1e-9 each iteration)
        print("converged"); break
    if MEMF == "optriad" and NPSD >= 5:
        print("a8 R2: Picard iterate not PSD at 5 consecutive iterations -> INVALID"); break
if MEMF == "optriad":   # 9.22.3 status at the stop (R1, R2, R2', R3, R5, R6)
    ST.update(r=r, nu=nu_subgrid(g, production_total(g, r, Nt), Cs))
    st = []
    if NPSD >= 5:
        st.append("INVALID (R2: 5 consecutive non-PSD)")
    if NOARPACK:
        st.append("R1 not evaluated (NOARPACK)")
    elif any(o[8] for o in out):
        st.append("INVALID (R1 undetermined)")
    elif max(o[1] for o in out) >= 0:
        st.append("INVALID (R1)")
    if max(o[5] for o in out) > 1e-10:
        st.append("INVALID (R3)")
    rmin = min(weighted_min_eig(g, R) for R in r) / max(np.abs(R).max() for R in r)
    if rmin < -1e-4:
        st.append(f"INVALID (R2: {rmin:+.1e})")
    elif rmin < -1e-8:     # R2': one solve with NTAU doubled
        with get_context("fork").Pool(NW) as p:
            o2 = p.map(work_optriad_x2, range(Nt))
        r2 = np.array([o[0] for o in o2]); rm2 = min(weighted_min_eig(g, R) for R in r2) / max(np.abs(R).max() for R in r2)
        ok = abs(min(rm2, 0)) <= 0.5 * abs(rmin) and rm2 >= -1e-8
        st.append(f"R2' NTAU x2: {rmin:+.1e} -> {rm2:+.1e}: " + ("quadrature-limited, VALID" if ok else "INVALID (R2')"))
    mus = []
    for j in range(Nt):
        mu = r5_kernel(j)
        if -1e-4 <= mu < -1e-6:
            mu2 = r5_kernel(j, 0.125, 128); mus.append((mu, mu2))
            if not (abs(min(mu2, 0)) <= 0.5 * abs(mu) and mu2 >= -1e-6):
                st.append(f"INVALID (R5, angle {j})")
        else:
            mus.append((mu,))
            if mu < -1e-4:
                st.append(f"INVALID (R5, angle {j})")
    if dr >= 1e-3:
        st.append("UNCONVERGED (R6)")
    print(f"a8 status: R2 min eig {rmin:+.1e}; R5 mu per angle {[tuple(float('%.2e' % v) for v in m) for m in mus]}; "
          f"{'; '.join(st) if st else 'VALID'}", flush=True)
np.savez(os.environ.get("OUT", "state") + ".npz", r=r, gtab=gtab, **EXTRA())
