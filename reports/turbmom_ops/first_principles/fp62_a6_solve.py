"""Rival (a"): the Markovianised wall-grid LRA, uncut, on UniformLog, with the A7 sink (DERIV_LRA_T 9.5-9.6). Blind: prints no kappa, no stress integral and no production. Run with OMP_NUM_THREADS=1 and NT set.
args: n its relax NR Cs xi_max xi_min [start.npz].  env: NT (angles), NPSI (psi nodes), AAM (Anderson depth), ALT=1
(alternative start), OUT (state path prefix)."""
import os, sys, time
sys.path.insert(0, os.getcwd())
import numpy as np
from multiprocessing import get_context
from lra_t.grid import UniformLog
from lra_t.ops import Ops
from lra_t.assemble import smooth_projector
from lra_t.driver import energy, weighted_min_eig
from lra_t.markov import MuField, A6Modes, transfer_a6, s1_rate, production_total, subgrid_op, nu_subgrid
from lra_t.quad import alpha_quadrature
from lra_t.solve import sol_basis_smooth, s1_quadrature
from scipy.linalg import solve_continuous_lyapunov
n, its, relax, NR, Cs, xmax, xmin = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6]), float(sys.argv[7])
Nt = int(os.environ.get('NT', 4)); g = UniformLog(n, xmin, xmax); g.below = "zero"; LAM = xmax / xmin; xi = g.xi; s = g.s
ALT = os.environ.get('ALT', '0') == '1'   # alternative start (uniqueness check): amplitude x10, kernel width x2
NPSI = int(os.environ.get('NPSI', 8))
f = xi / (1 + xi)**2 * np.exp(-xi / 10); K = np.sqrt(f)[:, None] * np.exp(-(s[:, None] - s[None, :])**2 / (2 * 0.36 * (4 if ALT else 1))) * np.sqrt(f)[None, :]
r = []
for j in range(Nt):
    t = np.pi * j / Nt; P = smooth_projector(g, (np.cos(t), np.sin(t)), None, weighted=True)
    R = (1.0 if ALT else 0.1) * P @ np.kron(np.eye(3), K) @ P.conj().T; r.append(0.5 * (R + R.conj().T))
r = np.array(r); mu = np.ones(Nt); Wd = np.tile(g.w, 3)
if len(sys.argv) > 8:
    d0 = np.load(sys.argv[8]); r, mu = d0["r"], d0["mu"]
ST = {}
def work(j):
    r, mu, nu = ST["r"], ST["mu"], ST["nu"]
    th = np.pi * j / Nt; ops = Ops(g, th); S, Sl = sol_basis_smooth(ops, None, weighted=True)
    modes = A6Modes(g, r, None); mf = MuField(mu); K = modes.mode((np.cos(th), np.sin(th)))
    Gs = subgrid_op(ops, K["P"], nu)
    eta = s1_rate(modes, mf, th, s1_quadrature(NR, NPSI, 1 / LAM, LAM))
    eta_sub = -np.real(np.sum(Wd * np.diag(Gs @ K["R"]))) / np.real(np.sum(Wd * np.diag(K["R"])))
    N, Gam, _ = transfer_a6(modes, mf, th, alpha_quadrature(th, NPSI, NR, 1 / LAM, LAM), lam=None)
    G = Gam + Gs
    B = Sl @ (ops.L + G) @ S; F = Sl @ (N + N.conj().T) @ Sl.conj().T; F = 0.5 * (F + F.conj().T)
    X = solve_continuous_lyapunov(B, -F); X = 0.5 * (X + X.conj().T)
    R = K["R"]
    tr = np.real(np.sum(Wd * np.diag(N + N.conj().T + Gam @ R + R @ Gam.conj().T)))
    sk = np.real(np.sum(Wd * np.diag(Gs @ R + R @ Gs.conj().T)))
    nzt = np.real(np.sum(Wd * np.diag(N + N.conj().T)))
    return S @ X @ S.conj().T, eta + eta_sub, np.linalg.eigvals(B).real.max(), tr, sk, nzt
t0 = time.time(); HIST = []; AAX, AAF = [], []; AAM = int(os.environ.get('AAM', 0)); it0 = 0
CKPT = os.environ.get("OUT", "state") + "_ckpt.npz"   # full solver state after each iteration (r, mu, Anderson history)
if os.environ.get("RESUME") == "1" and os.path.exists(CKPT):   # exact continuation: bit-identical to an uninterrupted run
    c0 = np.load(CKPT); r, mu = c0["r"], c0["mu"]; it0 = int(c0["it"])
    AAX = [x for x in c0["AAX"]]; AAF = [x for x in c0["AAF"]]
    print(f"resumed from {os.path.basename(CKPT)} at it {it0}", flush=True)
for it in range(it0, its):
    Pt = production_total(g, r, Nt); nu = nu_subgrid(g, Pt, Cs)
    ST.update(r=r, mu=mu, nu=nu)
    with get_context("fork").Pool(int(os.environ.get("NWORK", min(4, Nt)))) as p: out = p.map(work, range(Nt))
    rn = np.array([o[0] for o in out]); eta = np.array([o[1] for o in out])
    dr = np.abs(rn - r).max() / np.abs(rn).max()
    mu_new = np.sqrt(np.maximum(mu * eta, 1e-12)); dmu = np.abs(mu_new - mu).max() / mu_new.max()
    pk = lambda R, M: np.concatenate([R.real.ravel(), R.imag.ravel(), np.log(M)])
    up = lambda x: ((x[:r.size] + 1j * x[r.size:2 * r.size]).reshape(r.shape), np.exp(x[2 * r.size:]))
    x, gx = pk(r, mu), pk(rn, mu_new); f = gx - x
    AAX.append(x); AAF.append(f); del AAX[:-AAM - 1], AAF[:-AAM - 1]
    xs = (1 - relax) * x + relax * gx; tag = "picard"
    if AAM > 0 and len(AAF) > 1:
        dF = np.array([AAF[i + 1] - AAF[i] for i in range(len(AAF) - 1)]).T
        dX = np.array([AAX[i + 1] - AAX[i] for i in range(len(AAX) - 1)]).T
        gam = np.linalg.lstsq(dF, f, rcond=1e-10)[0]
        xa = x + relax * f - (dX + relax * dF) @ gam
        ra, ma = up(xa); ra = 0.5 * (ra + ra.conj().transpose(0, 2, 1))
        if min(weighted_min_eig(g, R) for R in ra) / max(np.abs(R).max() for R in ra) > -1e-8:
            xs = pk(ra, ma); tag = f"AA{len(AAF) - 1}"
        else:
            AAX[:] = AAX[-1:]; AAF[:] = AAF[-1:]; tag = "picard(AA reset: not PSD)"
    r, mu = up(xs); r = 0.5 * (r + r.conj().transpose(0, 2, 1))
    print("   step", tag)
    mins = min(weighted_min_eig(g, R) for R in r) / max(np.abs(R).max() for R in r)
    c = 2 * np.pi / Nt
    dg = np.real(np.diagonal(r, axis1=1, axis2=2)).reshape(Nt, 3, n); print(f"   bottom diag uu,ww per angle: {np.round(dg[:, 0, 0], 3)} {np.round(dg[:, 2, 0], 3)}; min diag {dg.min():+.2e}")
    np.savez(os.environ.get("OUT", "state") + "_run.npz", r=r, mu=mu)
    print(f"it {it:2d}: dr {dr:.2e} dmu {dmu:.2e} mu {np.round(mu, 3)} maxRe(B) {max(o[2] for o in out):+.2e} min eig {mins:+.1e} "
          f"E {energy(g, r):.4e} T/noise {sum(o[3] for o in out) / sum(o[5] for o in out):+.4f} sink/noise {sum(o[4] for o in out) / sum(o[5] for o in out):+.4f} [{time.time()-t0:.0f}s]", flush=True)
    if os.environ.get("CKPT") == "1":
        np.savez(CKPT + ".tmp.npz", r=r, mu=mu, it=it + 1, AAX=np.array(AAX), AAF=np.array(AAF)); os.replace(CKPT + ".tmp.npz", CKPT)
    if dr < 1e-5 and dmu < 1e-5:   # stop rule; the validity condition is dr < 1e-3 (DERIV 9.6)
        print("converged"); break
np.savez(os.environ.get("OUT", "state") + ".npz", r=r, mu=mu)

