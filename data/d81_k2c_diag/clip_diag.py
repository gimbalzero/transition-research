"""D81 K2c clip diagnosis (assumption test, screen-grade; not evidence for any law).

Loads a final K2c channel checkpoint (data/d81_k2c_diag/<job>.npz) without the 1D base solve, steps it NSTEPS times
with the momentum step of the solver and a line-for-line copy of flow3d_rans.Solver.komega_step (the solver is not
edited), and records, for every node where the new k is clipped (kn < 0), its y, z, the old k, every term of the k
equation at the old state, the right-hand side of the column solve, the column result k_col and the result after the
hz_imp correction kn. Variants (argv[2]) switch one ingredient off in this copy only:
  base      the solver's step (must reproduce its own clip count: checked against S.nclip_k of a plain S.step copy)
  nohz      no hz_imp correction (k only; om keeps it)
  noadv     no k advection
  nodxz     no explicit x-z diffusion of k
  advimp    k advection implicit: v d/dy in the column operator, w d/dz kept explicit
  nohz_advimp  both
  hzrow     hz_imp correction with a per-row a = dt max_z Gamma(y) instead of the global dt max Gamma
Realizability: min eigenvalue of R/2k = b + I/3 at clipped nodes and over the interior.

    OMP_NUM_THREADS=1 python3 data/d81_k2c_diag/clip_diag.py <job> <variant> <nsteps> [<check steps> [<dt factor>]]
"""
import ast
import dataclasses
import json
import sys
import time

import numpy as np

sys.path.insert(0, "src")
from turbmom import flow3d as F  # noqa: E402
from turbmom import flow3d_rans as FR  # noqa: E402

np.seterr(over="ignore", invalid="ignore")
name, var, nsteps = sys.argv[1], sys.argv[2], int(sys.argv[3])
d = np.load(f"data/d81_k2c_diag/{name}.npz", allow_pickle=False)
meta = dict(ast.literal_eval(str(d["meta"])))
fields = {f.name for f in dataclasses.fields(FR.RansParams)}
p = FR.RansParams(**{k: v for k, v in meta.items() if k in fields})
S = FR.Solver(p)
S.set_nu_imp(float(d["nu_imp"]))
DTF = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0      # dt factor (nohz is stable only at a small dt)
if DTF != 1.0:
    S.set_dt(p.dt * DTF)
st = {k[2:]: d[k].copy() for k in d.files if k.startswith("s_")}
s = FR.RState(st["v"], st["phi"], st["eta"], st["U"], st["W"], float(d["t"]), int(d["step"]), meta, st["k"], st["om"])
y, N = S.y, S.N
HZ = var in ("base", "noadv", "nodxz", "advimp")
HZROW = var == "hzrow"
ADV = var not in ("noadv",)
DXZ = var != "nodxz"
AIMP = var in ("advimp", "nohz_advimp")
print(f"loaded {name} t {s.t:.3f} N {N} nzp {S.nzp} dt {S.dt} nu_imp {S.p.nu_imp:.5f} variant {var}", flush=True)


def kstep(s):
    """Copy of Solver.komega_step with the variant switches; returns the record of clipped k nodes."""
    dt = S.dt
    _, vel, A = S.gradients(s)
    T = S.kw_terms(s, vel, A)
    k = s.k
    zero = np.zeros_like(k)
    pc = T["pc"]
    adv = T["k_adv"]
    c1 = T["k_Gy"]
    if AIMP:                                   # -v k_y into the column operator (c1 D), -w k_z stays explicit
        u, v, w = vel
        adv = -(w * S.ddz(k))
        c1 = c1 - v
    E = (adv if ADV else 0.0) + (T["k_dxz"] if DXZ else 0.0)
    rhs = k / dt + np.maximum(pc, 0.0) * k + E
    dg = 1.0 / dt + p.beta_s * s.om + np.maximum(-pc, 0.0)
    kcol = S._columns(dg, T["k_G"], c1, zero, rhs, S.k_rows, 0.0)
    L, G, Gy = T["lam"], T["om_G"], T["om_Gy"]
    r1, r2, im = S.r1[:, None, None], S.r2[:, None, None], S.im[:, None, None]
    mPw = S.m[:, None, None] * T["Pw"]
    rl = L / dt + p.beta * L**2 * im + np.maximum(mPw, 0.0) + T["lam_adv"] + T["lam_dxz"]
    Ls = np.where(L > 0, L, 1.0)
    dl = 1.0 / dt + 2.0 * p.beta * L * im + np.maximum(-mPw, 0.0) / Ls
    Ln = S._columns(dl, G, Gy - 2.0 * G * r1, G * (2.0 * r1**2 - r2) - Gy * r1, rl, S.om_rows, S.lam_rows)
    if HZROW:                                  # hz with a per y-row a = dt max_z Gamma(y) (still >= dt Gamma)
        a = dt * T["k_G"].max(axis=(1, 2))
        H = np.fft.rfftn(kcol - k, axes=(1, 2)) / (1.0 + a[:, None, None] * (S.kzp2[:, None] + S.kxp2[None, :]))
        kn = k + np.fft.irfftn(H, s=(S.nzp, S.nxp), axes=(1, 2))
    else:
        kn = k + S._hz(kcol - k, dt * float(np.max(T["k_G"]))) if HZ else kcol
    Ln = L + S._hz(Ln - L, dt * float(np.max(G)))
    on = Ln * im
    on[[0, N]] = S.om_wall
    on[S.om_rows] = S.om_wall
    ck, co = kn < 0.0, on < p.om_floor
    _, b = S._stress(A, k, s.om)                                    # R/2k = b + I/3 (independent of k)
    lam_min = np.linalg.eigvalsh(b + np.eye(3) / 3)[..., 0]
    rec = []
    for i in np.argwhere(ck):
        i = tuple(i)
        rec.append([y[i[0]], i[0], i[1], k[i], T["k_adv"][i], T["k_dxz"][i], T["k_dyy"][i], pc[i] * k[i],
                    -p.beta_s * k[i] * s.om[i], rhs[i] * dt, kcol[i], kn[i], lam_min[i], s.om[i], vel[1][i]])
    s.k = np.where(ck, 0.0, kn)
    s.om = np.where(co, p.om_floor, on)
    return rec, int(co.sum()), lam_min, int((kcol < 0).sum())


if var == "base" and len(sys.argv) > 4 and int(sys.argv[4]) > 0:        # identity check of the copy against the solver's own step
    s2 = s.copy(); s1 = s.copy(); S2 = FR.Solver(p); S2.set_nu_imp(float(d["nu_imp"]))
    for n in range(int(sys.argv[4])):
        S2.step(s2); F.Solver.step(S, s1); kstep(s1)
    print("copy vs solver after %s steps: max|dk| %.3e max|dom| %.3e, solver clips %d"
          % (sys.argv[4], np.abs(s1.k - s2.k).max(), np.abs(s1.om - s2.om).max(), S2.nclip_k))
rows, nco, ncol = [], 0, 0
lmin_all, lmin_at, nneg_lam = np.inf, None, 0
t0 = time.time()
blew = None
for n in range(nsteps):
    try:
        F.Solver.step(S, s)
        r, c, lm, kc = kstep(s)
    except np.linalg.LinAlgError as e:
        blew = n; print(f"step {n}: {e} (blow-up); stopping"); break
    if n % 10 == 0:
        print(f"  step {n}: k clips so far {len(rows) + len(r)}, max k {np.nanmax(s.k):.3e}", flush=True)
    if not (np.isfinite(s.k).all() and np.nanmax(s.k) < 1e3):
        rows += r; blew = n; print(f"step {n}: k not finite or > 1e3 (blow-up); stopping"); break
    rows += r; nco += c; ncol += kc
    if float(lm[1:-1].min()) < lmin_all:
        lmin_all = float(lm[1:-1].min())
        jl = np.unravel_index(np.argmin(lm[1:-1]), lm[1:-1].shape)
        lmin_at = (n, float(y[jl[0] + 1]), int(jl[1]), float(s.k[jl[0] + 1][jl[1:]]))
    nneg_lam += int((lm[1:-1] < 0).sum())
h = np.array(rows).reshape(-1, 15)
print(f"{nsteps} steps in {time.time() - t0:.0f}s: k clips {len(h)} (k_col < 0 before hz: {ncol}), om clips {nco}")
out = dict(name=name, variant=var, nsteps=nsteps, blew_up_at=blew, clips=len(h), kcol_neg=ncol, om_clips=nco, lam_min_all=lmin_all)
if len(h):
    ay = 1.0 - np.abs(h[:, 0])                                    # distance to the nearer wall
    jw = np.minimum(h[:, 1], N - h[:, 1]).astype(int)            # node index from the nearer wall
    yp = ay * p.Re
    print("distance to wall d: min %.3e median %.3e max %.3e  (d+ = d Re_tau: median %.1f)"
          % (ay.min(), np.median(ay), ay.max(), np.median(yp)))
    print("node index from wall: counts for j = 1..6:", [int((jw == j).sum()) for j in range(1, 7)],
          " j > 6:", int((jw > 6).sum()))
    print("hist of d over [0,.001,.01,.1,.5,.9,1]:", np.histogram(ay, [0, .001, .01, .1, .5, .9, 1.0001])[0].tolist())
    print("distinct z indices %d of %d; distinct (j,z) nodes %d" % (len(np.unique(h[:, 2])), S.nzp,
                                                                    len({(a, b) for a, b in h[:, 1:3]})))
    nm = ["k_old", "k_adv", "k_dxz", "k_dyy(expl)", "P=pc k", "dest", "rhs*dt", "k_col", "kn", "lam_min(R/2k)",
          "om", "v"]
    for j, m in zip(range(3, 15), nm):
        print(f"  {m:14s} median {np.median(h[:, j]):+.3e}  min {h[:, j].min():+.3e}  max {h[:, j].max():+.3e}")
    print("fraction with k_col < 0 (column solve itself negative): %.3f" % np.mean(h[:, 10] < 0))
    print("fraction with rhs < 0 (explicit k/dt + P+ + E negative): %.3f" % np.mean(h[:, 9] < 0))
    print("fraction with (adv+dxz)*dt < -k_old: %.3f" % np.mean((h[:, 4] + h[:, 5]) * S.dt < -h[:, 3]))
    print("|adv| > |dxz| in %.3f of clips" % np.mean(np.abs(h[:, 4]) > np.abs(h[:, 5])))
    print("lam_min(R/2k) at clipped nodes: min %.3e, fraction < 0: %.3f" % (h[:, 12].min(), np.mean(h[:, 12] < 0)))
    out.update(d_median=float(np.median(ay)), j_counts=[int((jw == j).sum()) for j in range(1, 7)],
               frac_kcol_neg=float(np.mean(h[:, 10] < 0)), frac_rhs_neg=float(np.mean(h[:, 9] < 0)),
               lam_min_clip=float(h[:, 12].min()))
print("lam_min(R/2k) over the interior, all steps: %.3e at (step, y, z index, k) %s; node-steps with lam_min < 0: %d"
      % (lmin_all, lmin_at, nneg_lam))
out.update(lam_min_at=lmin_at, n_lam_neg=nneg_lam)
kk = s.k[1:-1]
print("k range interior at end: min %.3e max %.3e; nodes with k = 0: %d" % (kk.min(), kk.max(), int((kk == 0).sum())))
print("RESULT " + json.dumps(out))
