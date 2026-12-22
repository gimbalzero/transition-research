"""SPEC section 4 for the SSG/LRR-omega yardstick on the six wall flows: two starts, grid pairs, the tighter tolerance,
the finer grids and the held-row correction, as raw numbers in the format of reports/turbmom_ops/b1d/scoring.md.

The equations are b1d_ssglrr.py's. No status is decided here and nothing is compared with a centre or a band. The only
numbers of a row that are read are those rows_map reads for every column (inputs, the reference friction velocity of the
starting guess, the limit of the grid test).

Held rows (SPEC section 4): the correction J^-1 R of a converged solve, J by central differences, no damping and no
pseudo-time term, the drive as an unknown with its constraint. Scales: omega^(-1/2) against its local value (no floor);
every stress against the local k with a floor of 1e-6 of its maximum; velocities against the field's maximum.
Prescribed wall values are not unknowns of the cell-centred grid, so none has to be left out.
"""
import math

import numpy as np
from scipy.sparse import bmat, csc_matrix
from scipy.sparse.linalg import splu

from . import b1d_ssglrr as m

FLOWS = ("channel", "pipe", "couette", "rotating_channel", "rotating_pipe", "curved_channel")
N0, NMAX, FINE_N, TOL, HELD = 100, 25600, 3200, 1e-7, 1e-5
FINER_FAILED, FINER_MOVED = "finer grid failed", "finer grid moved more than the limit"


def build(case):
    """A case of rows_map (flow, inputs, utau) as a case of the solver."""
    f, ut = case["flow"], case["utau"]
    if f == "channel":
        return m.channel(case["Re_tau"])
    if f == "pipe":
        return m.pipe(case["Re_b"], ut)
    if f == "couette":
        return m.couette(case["Re_c"], ut)
    if f == "rotating_channel":
        return m.rotating_channel(case["Re_b"], case["Ro"], ut if np.isscalar(ut) else ut[0])
    if f == "rotating_pipe":
        return m.rotating_pipe(case["Re_b"], case["N"], ut)
    if f == "curved_channel":
        return m.curved_channel(case["Re_b"], case["R"], ut if np.isscalar(ut) else float(np.sqrt(np.mean(np.square(ut)))))
    raise ValueError(f)


def outputs(flow, sol, q):
    """{quantity key: value}."""
    v = m.output(sol, q, flow)
    if flow == "channel":
        return {"Ub_plus": v[0]}
    if flow == "pipe":
        return {"lambda": v[0], "Ub_plus": math.sqrt(8 / v[0])}
    if flow == "couette":
        return {"Cf": v[0]}
    if flow == "rotating_pipe":
        return {"lambda": v[0]}
    if flow == "rotating_channel":
        return {"Retau_unstable": v[0], "Retau_stable": v[1]}
    return {"Cf_convex": v[0], "Cf_concave": v[1]}


def laminar_values(flow, case, n):
    """The laminar solution of the case on the same grid: momentum alone (linear), two solves where the drive is an
    unknown."""
    sol = m.Solver(case, n)
    zero = np.zeros((n, m.NV))
    zero[:, m.S] = 1e-3
    if case.constraint is None:
        return outputs(flow, sol, sol.momentum(zero, nu_t=np.zeros(n)))
    got = []
    for v in (0.0, 1.0):
        sol.set_drive(v)
        u = sol.momentum(zero, nu_t=np.zeros(n))
        got.append((sol.measure(u)[0], u))
    w = (case.constraint[2] - got[0][0]) / (got[1][0] - got[0][0])
    sol.set_drive(w)
    return outputs(flow, sol, (1 - w) * got[0][1] + w * got[1][1])


def _number(x):
    x = float(x)
    return x if math.isfinite(x) else None


def failed_record(flow, sol, q, new_case, start, n, stage):
    """What a failed solve leaves behind (none of it is a result): the largest k, both viscosity ratios, the distance of
    each quantity from the laminar solution and the last residual. A failed solve is never described without these."""
    sc = sol.scales()
    with np.errstate(all="ignore"):
        r = sol.residual(q)
        res = np.abs(r) / (np.abs(q) + np.where(np.arange(m.NV) == m.S, m.TINY, sc))
        value = outputs(flow, sol, q)
        lam = laminar_values(flow, new_case(), n)
        return dict(start=start, grid=n, stage=stage, k_max=_number(0.5 * q[:, 2:5].sum(1).max()),
                    ratio_k_omega=_number(sol.k_omega_ratio(q)), ratio_shear=_number(sol.max_nut_ratio(q)),
                    from_laminar={k: _number(value[k] / lam[k] - 1) for k in value},
                    last_residual=_number(res.max()))


def solve_on(case, n, factor, q=None, n_from=None, tol=TOL):
    """One grid of one start: Newton from the coarser field (else the SPEC start), then the march and Newton."""
    sol = m.Solver(case, n)
    q0 = sol.start(factor) if q is None else m.interpolate(case, q, n_from, n)
    out, info = sol.solve(q0, tol=tol, max_iter=200)
    if not info["converged"]:
        mq, _ = sol.march(q0, max_iter=600)
        out, info = sol.solve(mq, tol=tol, max_iter=200)
    return sol, out, bool(info["converged"])


def correction(sol, q):
    """(largest scaled correction, the field with the full correction added once, the drive's correction)."""
    c, n = sol.case, sol.n
    nv = m.NV
    sc = sol.scales()
    h = 1e-6 * np.maximum(np.abs(q), sc)
    data = np.zeros((n, 5, nv, nv))
    for color in range(5):
        cells = np.arange(color, n, 5)
        for v in range(nv):
            up, dn = q.copy(), q.copy()
            up[cells, v] += h[cells, v]
            dn[cells, v] -= h[cells, v]
            dr = 0.5 * (sol.residual(up) - sol.residual(dn))
            for off in (-2, -1, 0, 1, 2):
                rows = cells - off
                ok = (rows >= 0) & (rows < n)
                data[rows[ok], off + 2, :, v] = dr[rows[ok]] / h[cells[ok], v][:, None]
    i = np.arange(n)[:, None, None, None]
    off = np.arange(-2, 3)[None, :, None, None]
    rows = np.broadcast_to(i * nv + np.arange(nv)[None, None, :, None], data.shape)
    cols = np.broadcast_to((i + off) * nv + np.arange(nv)[None, None, None, :], data.shape)
    ok = (cols >= 0) & (cols < n * nv) & (data != 0)
    J = csc_matrix((data[ok], (rows[ok], cols[ok])), shape=(n * nv, n * nv))
    r = sol.residual(q)
    # an unknown a flow does not have (a velocity or stress identically zero) has an empty row: left as it is
    empty = np.asarray(abs(J).sum(axis=1)).ravel() == 0
    J = J - csc_matrix((empty.astype(float), (np.arange(n * nv), np.arange(n * nv))), shape=J.shape)
    drive_step = 0.0
    try:
        if c.constraint is None:
            dq = -splu(J.tocsc()).solve(r.ravel())
        else:
            value, grad = sol.measure(q)
            col = sol.drive_column(q, r).ravel()
            A = bmat([[J, col[:, None]], [csc_matrix(grad.ravel()[None, :]), None]]).tocsc()
            full = splu(A).solve(-np.r_[r.ravel(), value - c.constraint[2]])
            dq, drive_step = full[:-1], float(full[-1])
    except RuntimeError as exc:
        if "singular" not in str(exc).lower():
            raise
        return math.inf, None, 0.0
    dq = dq.reshape(n, nv)
    k = 0.5 * (q[:, 2] + q[:, 3] + q[:, 4])
    scale = np.ones((n, nv))
    scale[:, :2] = max(np.abs(q[:, :2]).max(), 1e-30)
    scale[:, 2:8] = np.maximum(k, 1e-6 * k.max())[:, None]
    scale[:, m.S] = np.maximum(np.abs(q[:, m.S]), 1e-300)
    worst = float(np.max(np.abs(dq) / scale))
    return (worst if math.isfinite(worst) else math.inf), q + dq, drive_step


def _corrected_change(sol, q, flow, q1, drive_step, value):
    old = sol.get_drive()
    sol.set_drive(old + drive_step)
    new = outputs(flow, sol, q1)
    sol.set_drive(old)
    return {k: abs(new[k] - value[k]) for k in value}


def start_run(flow, case_dict, factor, limits, gap=False, n0=N0, nmax=NMAX, fine=FINE_N, tol=TOL, log=None):
    """One start of one case. limits: {quantity: limit(value)}. Returns ({quantity: start record}, {quantity: finer},
    {quantity: correction}, {quantity: shift}, failed check lines)."""
    start = 1 if factor == 1 else 2
    say = log or (lambda *a: None)

    def new_case():
        c = build(case_dict)
        if gap:
            c.constraint = ("gap", c.constraint[1], c.constraint[2])
        return c

    levels, done, attempts, failed = [], {}, [], []
    broken = []                       # one failed_record per failed solve
    q_last, n_last, n = None, None, n0
    worst, moved = 0.0, {k: 0.0 for k in limits}

    def measure(sol, q, value):
        nonlocal worst
        c, q1, dstep = correction(sol, q)
        worst = max(worst, c)
        if c > HELD:
            if q1 is None:
                for key in limits:
                    moved[key] = math.inf
            else:
                for key, change in _corrected_change(sol, q, flow, q1, dstep, value).items():
                    if key in limits:
                        moved[key] = max(moved[key], change / limits[key](value[key]))

    def level(n):
        nonlocal q_last, n_last
        sol, q, ok = solve_on(new_case(), n, factor, q_last, n_last, tol)
        value = outputs(flow, sol, q) if ok else None
        nut = sol.k_omega_ratio(q) if ok else None              # the laminar test's measure (SPEC section 4)
        if ok:
            q_last, n_last = q, n
        else:
            broken.append(failed_record(flow, sol, q, new_case, start, n, "grid"))
        levels.append(dict(n=n, ok=ok, out=value, sol=sol, q=q, nut=nut,
                           shear=sol.max_nut_ratio(q) if ok else None))
        say("start %d n %5d %s" % (start, n, "ok" if ok else "FAILED"))
        return levels[-1]

    while n <= nmax and len(done) < len(limits):
        lv = level(n)
        if not lv["ok"]:
            attempts.append("%d intervals: iteration did not converge" % n)
        elif len(levels) > 1 and levels[-2]["ok"]:
            a = levels[-2]
            agree = [k for k, lim in limits.items() if k not in done and abs(lv["out"][k] - a["out"][k]) <= lim(lv["out"][k])]
            if agree:
                tight_case = new_case()
                tight_case.f, tight_case.K, tight_case.Uhi = lv["sol"].case.f, lv["sol"].case.K, lv["sol"].case.Uhi
                tsol = m.Solver(tight_case, n)
                tq, info = tsol.solve(lv["q"], tol=tol / 10, max_iter=200)
                if info["converged"]:
                    tight = outputs(flow, tsol, tq)
                    for k in agree:
                        done[k] = (a, lv, tight[k])
                    for x in (a, lv):
                        if "measured" not in x:
                            measure(x["sol"], x["q"], x["out"])
                            x["measured"] = True
                    measure(tsol, tq, tight)
                else:
                    broken.append(failed_record(flow, tsol, tq, new_case, start, n, "tighter tolerance"))
                    failed.append("start %d: tighter tolerance failed to iterate, check of the grid of %d intervals"
                                  % (start, n))
        n *= 2
    finer = {}
    if done:
        n = levels[-1]["n"]
        while n < min(fine, nmax):
            n *= 2
            lv = level(n)
        for lv in levels:
            if lv["ok"] and "measured" not in lv and lv["n"] >= min(done[k][0]["n"] for k in done):
                measure(lv["sol"], lv["q"], lv["out"])
                lv["measured"] = True
    else:
        for lv in levels:
            if lv["ok"]:
                measure(lv["sol"], lv["q"], lv["out"])
    records, shear = {}, {}
    for k, lim in limits.items():
        r = dict(start=start, iteration_converged=True, tol=tol, tol_tight=tol / 10)
        if k in done:
            a, b, tight = done[k]
            r.update(grids=[a["n"], b["n"]], values=[a["out"][k], b["out"][k]], nut_max=b["nut"], value_tight=tight)
            shear[k] = _number(b["shear"])
            later = [lv["out"][k] if lv["ok"] else None for lv in levels if lv["n"] > b["n"]]
            labels = ([FINER_FAILED] if any(v is None for v in later) else []) + (
                [FINER_MOVED] if any(v is not None and abs(v - b["out"][k]) > lim(v) for v in later) else [])
            finer[k] = dict(start=start, grids=[lv["n"] for lv in levels],
                            values=[lv["out"][k] if lv["ok"] else None for lv in levels], labels=labels)
        elif len(levels) > 1 and levels[-1]["ok"] and levels[-2]["ok"]:         # step 2 not met on the finest grid
            a, b = levels[-2], levels[-1]
            r.update(grids=[a["n"], b["n"]], values=[a["out"][k], b["out"][k]], nut_max=b["nut"])
            shear[k] = _number(b["shear"])
        else:
            r.update(iteration_converged=False, grid=levels[-1]["n"],
                     attempts=attempts + failed or ["no two successive grids converged"])
        records[k] = r
    return records, finer, {k: worst for k in limits}, moved, failed, dict(shear=shear, broken=broken)


def run_case(case_dict, rows, limits, quantity_key, log=None, **kw):
    """{row_id: {"solves", "finer_grids", "newton_correction", "newton_shift", "failed_checks", "shear_ratio",
    "failed_solves"[, "gap_mean"]}}."""
    flow = case_dict["flow"]
    runs = [start_run(flow, case_dict, factor, limits, log=log, **kw) for factor in (1, 10)]
    out = {}
    for row in rows:
        k = quantity_key(row)
        rec = dict(solves=dict(main=dict(starts=[r[0][k] for r in runs])),
                   newton_correction=dict(main=max(r[2][k] for r in runs)),
                   newton_shift=dict(main=max(r[3][k] for r in runs)),
                   failed_checks=runs[0][4] + runs[1][4],
                   shear_ratio=[r[5]["shear"].get(k) for r in runs],          # per start, None without a value
                   failed_solves=runs[0][5]["broken"] + runs[1][5]["broken"])
        if all(k in r[1] for r in runs):
            rec["finer_grids"] = dict(main=[r[1][k] for r in runs])
        for key in ("newton_correction", "newton_shift"):
            rec[key] = {s: v if math.isfinite(v) else "inf" for s, v in rec[key].items()}
        if flow == "curved_channel":                    # the plain gap mean, printed beside and never scored
            first = runs[0][0][k]
            if "grids" not in first:
                rec["gap_mean_failed"] = "no accepted pair"
            else:
                sol = q = None
                n_from = None
                for n in (first["grids"][0], first["grids"][1]):
                    c = build(case_dict)
                    c.constraint = ("gap", c.constraint[1], c.constraint[2])
                    sol, q, ok = solve_on(c, n, 1, q, n_from)
                    n_from = n
                if ok:
                    rec["gap_mean"] = outputs(flow, sol, q)[k]
                else:
                    rec["gap_mean_failed"] = "iteration did not converge"
        out[row["row_id"]] = rec
    return out
