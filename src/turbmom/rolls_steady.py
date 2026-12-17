"""Steady nonlinear streamwise-invariant (2D-3C) solutions with src/turbmom/rolls.py's residual: solver
infrastructure for D81 K2b. No rule lives here, and no default path of the package uses this module.

The residual is rolls.Problem.residual on a (y, z) grid: nz points over one spanwise period 2 pi / beta (spectral
in z), the same discretisation as K2a, checked by validation/turbmom_rolls_{operator,manufactured}_check.py.

Method: pseudo-transient continuation (PTC). Each step solves (B/dt - J) dq = r(q) - s, with B = 1 on the
dynamic rows (rolls.Problem.dyn) and 0 on the algebraic rows, J the finite-difference Jacobian (central
differences, steps rolls.Problem._step, columns coloured in y with rolls.STRIDE and attributed to rows within
rolls.RADIUS, one z point at a time because the z derivatives are global), and s an optional source (used by the
manufactured-steady check only). dt grows by switched evolution relaxation: dt <- dt * clip(res_old/res, 1.2, DT_GROW) (DT_GROW below RES_FLOOR).
J is refreshed every REFRESH steps, and whenever the residual rises. Unknown ordering: y-major, then z, then
field, so J is banded in y (bandwidth about RADIUS * nz * nf); LU by scipy.sparse.linalg.splu.
After each update: k >= 0 and om >= OM_MIN * max(om) (positivity, numerical).
Converged: max over fields of max |dq| / scale <= TOL (scale = |q| + 1 for u, psi, Om; max|k| for k; |om| for om)
and (dt >= DT_DONE or the update is at round-off, UPD_FLOOR).  Not converged in MAXSTEP steps: RuntimeError (the caller's VOID).

Plane Couette at a fixed mean wall shear (the benchmark compares drag at fixed Re_tau): couette_fixed_tau runs
a secant iteration on the wall speed U_w (walls 0 and U_w) until the z- and wall-averaged total wall shear is 1.
"""
from __future__ import annotations

import os

import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla

from . import rolls

DT0 = 10.0
DT_GROW = 4.0
DT_DONE = 1e10
REFRESH = 6
TOL = 1e-9
MAXSTEP = 400
OM_MIN = 1e-10
DT_CUT = 4.0        # dt divisor after a rejected step (reject option only)
UPD_FLOOR = 1e-13     # an update at round-off ends the march at any dt
RES_FLOOR = 1e-12     # a rise of the equilibrated residual below this is round-off and does not hold dt


def _order(nf, ny, nz):
    """Permutation from q.ravel() (field, y, z) to the y-major unknown vector (y, z, field)."""
    return np.arange(nf * ny * nz).reshape(nf, ny, nz).transpose(1, 2, 0).ravel()


def jacobian(pr, Q, beta):
    """Sparse J = dr/dq at the full field Q (nf, ny, nz), y-major ordering (rows and columns)."""
    nf, ny, nz = Q.shape
    perm = _order(nf, ny, nz)
    inv = np.empty_like(perm); inv[perm] = np.arange(perm.size)        # (field, y, z) flat index -> y-major
    rows, cols, vals = [], [], []
    groups = [np.arange(c, ny, rolls.STRIDE) for c in range(rolls.STRIDE)]
    flat = lambda f, j, m: (f * ny + j) * nz + m
    for f in range(nf):
        eps = pr._step(Q[:, :, 0] * 0 + Q.mean(axis=2), f, rolls.EPS_REL)       # per-node scale from the z-mean
        for js in groups:
            for m in range(nz):
                dq = np.zeros_like(Q); dq[f, js, m] = eps[js]
                resp = pr.residual(Q + dq, beta) - pr.residual(Q - dq, beta)
                for j in js:
                    lo, hi = max(0, j - rolls.RADIUS), min(ny, j + rolls.RADIUS + 1)
                    blk = resp[:, lo:hi, :] / (2 * eps[j])                   # (nf, hi-lo, nz)
                    nzm = blk != 0
                    if not nzm.any():
                        continue
                    fr, ii, mm = np.nonzero(nzm)
                    rows.append(inv[flat(fr, ii + lo, mm)]); cols.append(np.full(fr.size, inv[flat(f, j, m)]))
                    vals.append(blk[nzm])
    N = nf * ny * nz
    return sps.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N))


def _scales(pr, Q):
    sc = np.empty_like(Q)
    for f in range(Q.shape[0]):
        a = np.abs(Q[f])
        sc[f] = a + 1.0 if f <= 2 else (np.full_like(a, max(a.max(), 1e-300)) if f == 3 else np.maximum(a, 1e-300))
    return sc


class Interrupted(Exception):
    """Raised by ptc when _abort_at is reached (used only by the resume check to simulate a killed process)."""


def _save(path, **a):
    tmp = str(path) + ".tmp.npz"
    np.savez(tmp, **a)
    os.replace(tmp, path)


def ptc(pr, Q0, beta, source=None, verbose=False, dt_max=None, maxstep=MAXSTEP, dt0=DT0, ckpt=None, _abort_at=None,
        reject=None):
    """Steady state of pr on the (y, z) grid. Returns (Q, info dict).

    dt_max (capped march): dt never exceeds dt_max, and convergence is upd <= TOL alone. With dt_max < 1/lambda for
    every real unstable eigenvalue lambda of a root, each step amplifies that mode (1/(1 - lambda dt) > 1), so the
    march cannot converge onto that root; it follows the linearly implicit Euler dynamics instead (D81 section 9.1,
    validation/turbmom_rolls_saturation_check.py). Without dt_max, dt grows to Newton and an unstable root (e.g. the
    1D base) attracts the iteration.
    info: steps, hist, res (final equilibrated max residual), clipped (nodes changed by the positivity clip at the
    last step).
    ckpt (path of a .npz): the full march state is written atomically after every step (Q, dt, rn_old, age, the step
    count, hist, and the state at which the lagged Jacobian was built); if the file exists the march resumes from it.
    J, its row scaling and the LU are rebuilt from that state, so a resumed march equals an uninterrupted one bit
    for bit (validation/turbmom_rolls_resume_check.py).
    reject (factor > 1, or None = off): a step whose equilibrated residual is not finite, or exceeds reject times the
    previous step's, is undone; dt is divided by DT_CUT and the Jacobian is rebuilt at the restored state. info
    reports the number of rejected steps. Rejected steps count towards maxstep."""
    nf, ny, nz = Q0.shape
    perm = _order(nf, ny, nz)
    B = np.repeat(pr.dyn[:, :, None], nz, axis=2).astype(float).ravel()[perm]
    Q = Q0.copy()
    s = 0.0 if source is None else source
    res = lambda Q: (pr.residual(Q, beta) - s)
    dt = dt0
    rn_old = None
    lu = None; age = REFRESH
    hist = []
    start = 0; QJ = None; nrej = 0
    if ckpt is not None and os.path.exists(ckpt):
        c = np.load(ckpt)
        Q = c["Q"].copy(); dt = float(c["dt"]); rn_old = None if np.isnan(c["rn_old"]) else float(c["rn_old"])
        age = int(c["age"]); start = int(c["step"]); nrej = int(c["nrej"]) if "nrej" in c else 0
        hist = [(int(h[0]), h[1], h[2], h[3]) for h in c["hist"].tolist()]
        if c["QJ"].size:
            QJ = c["QJ"].copy()
            J = jacobian(pr, QJ, beta)
            rs = 1.0 / np.maximum(abs(J).max(axis=1).toarray().ravel(), 1e-300)
            Jl = J; dt_at = None; lu = True
        if verbose:
            print(f"  resumed from {ckpt} at step {start}", flush=True)
    r = res(Q)
    for step in range(start, maxstep):
        if _abort_at is not None and step == _abort_at:
            raise Interrupted(step)
        if lu is None or age >= REFRESH:
            J = jacobian(pr, Q, beta); QJ = Q.copy()
            rs = 1.0 / np.maximum(abs(J).max(axis=1).toarray().ravel(), 1e-300)
            Jl = J; age = 0; dt_at = None
        if dt_at != dt:
            A = sps.diags(B / dt) - Jl
            lu = spla.splu(sps.diags(rs) @ A.tocsc()); dt_at = dt
        rv = r.ravel()[perm]
        dqv = lu.solve(rs * rv)
        dq = np.empty(nf * ny * nz); dq[perm] = dqv; dq = dq.reshape(nf, ny, nz)
        Q_prev, r_prev = Q, r
        Q = Q + dq
        clipped = 0
        if pr.turb:
            kq = np.maximum(Q[3], 0.0); wq = np.maximum(Q[4], OM_MIN * Q[4].max())
            clipped = int(np.sum(kq != Q[3]) + np.sum(wq != Q[4]))
            Q[3] = kq; Q[4] = wq
        r = res(Q)
        rn = float(np.max(np.abs(rs * r.ravel()[perm])))
        if reject is not None and (not np.isfinite(rn) or (rn_old is not None and rn > reject * rn_old)):
            Q, r = Q_prev, r_prev
            dt = dt / DT_CUT; age = REFRESH; nrej += 1
            hist.append((step, dt, np.inf, np.inf))
            if ckpt is not None:
                _save(ckpt, Q=Q, dt=dt, rn_old=np.nan if rn_old is None else rn_old, age=age, step=step + 1,
                      hist=np.array(hist, float), QJ=np.zeros(0) if QJ is None else QJ, nrej=nrej)
            continue
        upd = float(np.max(np.abs(dq) / _scales(pr, Q)))
        hist.append((step, dt, rn, upd))
        if verbose:
            print(f"  step {step:3d} dt {dt:.1e} res {rn:.2e} upd {upd:.2e}", flush=True)
        if upd <= TOL and (dt_max is not None or dt >= DT_DONE or upd <= UPD_FLOOR):
            return Q, dict(steps=step + 1, hist=hist, res=rn, clipped=clipped, rejected=nrej)
        if rn_old is not None and rn > rn_old and rn > RES_FLOOR:
            age = REFRESH                      # residual rose: refresh J next step, hold dt
        else:
            grow = DT_GROW if (rn_old is None or rn <= RES_FLOOR) else max(1.2, min(DT_GROW, rn_old / rn))
            dt = min(dt * grow, 1e14 if dt_max is None else dt_max)
            age += 1
        rn_old = rn
        if ckpt is not None:
            _save(ckpt, Q=Q, dt=dt, rn_old=np.nan if rn_old is None else rn_old, age=age, step=step + 1,
                  hist=np.array(hist, float), QJ=np.zeros(0) if QJ is None else QJ, nrej=nrej)
    raise RuntimeError(f"ptc VOID: not converged in {maxstep} steps (last res {hist[-1][2]:.2e}, upd {hist[-1][3]:.2e})")


def mean_wall_shear(pr, Q):
    """z- and wall-averaged total wall shear |dU/dy| at the walls (nut = 0 there)."""
    dU = pr.g.Dy @ Q[0]
    return 0.5 * float(np.mean(np.abs(dU[0])) + np.mean(np.abs(dU[-1])))


def roll_amplitude(pr, Q, beta):
    """max |v| and max |w| of the cross-plane velocity (wall units)."""
    v = rolls.dz(Q[1], beta); w = -pr.g.dy(Q[1])
    return float(np.max(np.abs(v))), float(np.max(np.abs(w)))


def couette_fixed_tau(make_problem, Q0, Uw0, beta, tol=1e-7, maxit=12, verbose=False, ckpt_dir=None, _abort=None,
                      **ptc_kw):
    """Secant on the wall speed so that mean_wall_shear = 1. make_problem(Uw) -> rolls.Problem.
    Returns (Q, Uw, problem, info).
    ckpt_dir: each inner march i checkpoints to ckpt_dir/solve{i}.npz and, once finished, stores its result in
    ckpt_dir/solve{i}_done.npz; on a rerun finished marches are loaded and the unfinished one resumes, so the secant
    replays exactly. _abort = (i, step): interrupt march i at that step (resume check only)."""
    count = [0]

    def solve(Uw, Qs):
        i = count[0]; count[0] += 1
        pr = make_problem(Uw)
        done = None if ckpt_dir is None else os.path.join(ckpt_dir, f"solve{i}_done.npz")
        if done is not None and os.path.exists(done):
            c = np.load(done)
            info = dict(steps=int(c["steps"]), res=float(c["res"]), clipped=int(c["clipped"]))
            return c["Q"].copy(), pr, mean_wall_shear(pr, c["Q"]) - 1.0, info
        Qs = Qs.copy(); Qs[0] = Qs[0] * (Uw / max(Qs[0][-1].mean(), 1e-300))   # rescale u to the new wall speed
        Qs[0, -1, :] = Uw; Qs[0, 0, :] = 0.0
        kw = dict(ptc_kw)
        if ckpt_dir is not None:
            kw["ckpt"] = os.path.join(ckpt_dir, f"solve{i}.npz")
        if _abort is not None and _abort[0] == i:
            kw["_abort_at"] = _abort[1]
        Q, info = ptc(pr, Qs, beta, verbose=verbose, **kw)
        if done is not None:
            _save(done, Q=Q, steps=info["steps"], res=info["res"], clipped=info["clipped"])
        return Q, pr, mean_wall_shear(pr, Q) - 1.0, info
    U1 = Uw0; Q1, p1, f1, i1 = solve(U1, Q0)
    if abs(f1) <= tol:
        return Q1, U1, p1, dict(outer=1, inner=[i1["steps"]], res=i1["res"], clipped=i1["clipped"])
    U2 = U1 / np.sqrt(1 + f1)                      # tau ~ U^2 near the answer
    Q2, p2, f2, i2 = solve(U2, Q1)
    inner = [i1["steps"], i2["steps"]]; i_last = i2
    for it in range(maxit):
        if abs(f2) <= tol:
            return Q2, U2, p2, dict(outer=it + 2, inner=inner, res=i_last["res"], clipped=i_last["clipped"])
        U3 = U2 - f2 * (U2 - U1) / (f2 - f1)
        U1, f1 = U2, f2
        Q2, p2, f2, i3 = solve(U3, Q2); U2 = U3; inner.append(i3["steps"]); i_last = i3
    raise RuntimeError(f"couette_fixed_tau VOID: |mean tau_w - 1| = {abs(f2):.1e} after {maxit} secant steps")
