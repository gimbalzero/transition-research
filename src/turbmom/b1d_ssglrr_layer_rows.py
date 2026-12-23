"""SPEC section 4 for the SSG/LRR-omega sink flow and supersonic channel and pipe: two starts, grid pairs, the tighter
tolerance, the sink's ambient sequence and doubled domain, the finer grids and the held-row correction, as raw numbers
in the format of reports/turbmom_ops/b1d/scoring.md (the procedure of b1d.py's `records`, with this model's solvers).

The equations are b1d_ssglrr_layers.py's. No status is decided here and nothing is compared with a centre or a band.
Held correction: J^-1 R of a converged solve, J by central differences, no pseudo-time term, global unknowns bordered in.
Scales: omega^(-1/2) against its local value; every stress against the local k with a floor of 1e-6 of its maximum;
u, f and theta against the field's maximum; the global unknowns against themselves.
"""
import math

import numpy as np
from scipy.sparse import bmat, csc_matrix
from scipy.sparse.linalg import splu

from . import b1d_ssglrr_layers as L

FLOWS = ("sink_flow", "compressible_channel", "compressible_pipe")
N0, NMAX, FINE_N, TOL, HELD = 100, 25600, 3200, 1e-7, 1e-5
LEVELS = 8                                        # reductions of the ambient k (SPEC section 4, sink flow)
FINER_FAILED, FINER_MOVED = "finer grid failed", "finer grid moved more than the limit"


def _number(x):
    x = float(x)
    return x if math.isfinite(x) else "inf"


class Solve:
    """one converged or failed solve: the problem, its field, its quantities."""

    def __init__(self, prob, q, ok):
        self.prob, self.q, self.ok = prob, q, bool(ok) and bool(np.all(np.isfinite(q)))
        self.g = prob.g.copy()
        self.out = outputs(prob, q) if self.ok else None
        self.width = getattr(prob, "eta_e", None)


def outputs(prob, q):
    if isinstance(prob, L.Sink):
        re_theta, shape, _ = prob.outputs(q)
        return {"Re_theta": float(re_theta), "H": float(shape)}
    return {"Cf": float(prob.cf(q))}


def ratios(prob, q):
    """(largest k/(omega nu): the laminar test, largest |shear stress|/(nu |strain|): printed beside)."""
    if isinstance(prob, L.Sink):
        nu = np.full(prob.n, prob.K)
        rho = 1.0
        k, s, r12, u = 0.5 * q[:, 1:4].sum(1), q[:, 5], q[:, 4], q[:, 0]
        du = np.gradient(u, prob.yc)
    else:
        rho, mu = prob.props(q)
        nu = mu / rho
        k, s, r12, u = 0.5 * q[:, 1:4].sum(1), q[:, 5], q[:, 4], q[:, 0]
        du = np.gradient(u, prob.yc)
    strain = np.abs(du)
    use = strain > 1e-6 * strain.max()
    return float(np.max(k * s**2 / nu)), float(np.max(np.abs(r12[use]) / (nu[use] * strain[use])))


def _move(old, q, new):
    """a field on a new grid: the wall values at the wall, the end value towards the symmetry."""
    wall = new.wall
    out = np.empty((new.n, q.shape[1]))
    for j in range(q.shape[1]):
        if old.pipe:
            out[:, j] = np.interp(new.yc, np.r_[old.yc, 1.0], np.r_[q[:, j], wall[j]])
        else:
            out[:, j] = np.interp(new.yc, np.r_[0.0, old.yc], np.r_[wall[j], q[:, j]])
    new.g = old.g.copy()
    return out


class Runner:
    """one case, one start."""

    def __init__(self, case, factor, limits, tol=TOL, variant=False):
        """`variant`: the form printed beside and never scored (baseline_rsm.md): the sink with shear-only production,
        the supersonic flows with p + rho R_nn uniform instead of p."""
        self.case, self.factor, self.limits, self.tol, self.variant = case, factor, limits, tol, variant
        self.sink = case["flow"] == "sink"
        self.last = None                            # the last converged solve, continued from
        self.kinf, self.settled, self.ambient, self.cannot_run = 2.25e-7, False, [], False
        self.ambient_solves = []

    def limit(self, key):
        return self.limits.get(key, next(iter(self.limits.values())))

    def compressible(self, n, start, tol):
        c = self.case
        pipe = c["flow"] == "compressible_pipe"
        ut = c["utau"] if np.isscalar(c["utau"]) else c["utau"][0]
        p = L.Compressible(c["Re_b"], c["M"], c["Pr"], n, pipe=pipe, utau=ut, stress_pressure=self.variant)
        q0 = p.start(self.factor) if start is None else _move(start.prob, start.q, p)
        if start is not None:
            p.g = start.g.copy()
        q, info = p.robust(q0, tol=tol)
        return Solve(p, q, info["converged"])

    def sink_fixed(self, n, width, kinf, start, tol):
        """one domain."""
        c = self.case
        p = L.Sink(c["K"], n, width, kinf=kinf, utau=c["utau"], shear_only=self.variant)
        q0 = p.start(self.factor, c["delta"]) if start is None else L.sink_move(start.prob, start.q, p)
        q, info = p.robust(q0, tol=tol)
        return Solve(p, q, info["converged"])

    def sink_at(self, n, kinf, start):
        """the domain at three times the thickness at which U = 0.99 U_e."""
        width = start.width if start is not None else 3 * self.case["delta"]
        for _ in range(12):
            s = self.sink_fixed(n, width, kinf, start, self.tol)
            want = 3 * s.prob.outputs(s.q)[2]
            if not np.isfinite(want) or want <= 0:
                s.ok = False
                return s
            if abs(want / width - 1) < 1e-3:
                return s
            width, start = want, s                 # a solve on a domain still moving supplies the next width
        s.ok = False
        return s

    def grid(self, n):
        """the solve of one grid: (Solve, ambient step that failed or None)."""
        if not self.sink:
            s = self.compressible(n, self.last, self.tol)
            if s.ok:
                self.last = s
            return s, None
        if not self.settled:
            self.kinf = 2.25e-7
        s = self.sink_at(n, self.kinf, self.last)
        if not s.ok:
            return s, None if self.settled else 0
        if self.settled:
            self.last = s
            return s, None
        self.ambient, self.ambient_solves = [dict(s.out)], [s]
        for level in range(1, LEVELS + 1):
            new = self.sink_at(n, self.kinf / 10, s)
            self.kinf /= 10
            if not new.ok:
                return new, level
            self.ambient.append(dict(new.out))
            self.ambient_solves.append(new)
            if all(abs(new.out[k] - s.out[k]) <= self.limit(k)(new.out[k]) for k in new.out):
                self.settled = True
                self.last = new
                return new, None
            s = new
        self.cannot_run = True
        self.last = s
        return s, None

    def checks(self, b, n):
        """the tighter tolerance and, for the sink, the doubled domain of the accepted grid's solve."""
        if not self.sink:
            return self.compressible(n, b, self.tol / 10), None
        tight = self.sink_fixed(n, b.width, self.kinf, b, self.tol / 10)
        wide = self.sink_fixed(2 * n, 2 * b.width, self.kinf, b, self.tol)
        return tight, wide


def correction(solve):
    """(largest scaled correction, field and globals with the correction added once)."""
    p, q = solve.prob, solve.q.copy()
    p.g = solve.g.copy()
    n, nv = p.n, p.NV
    k = np.maximum(0.5 * q[:, 1:4].sum(1), 0)
    sc = np.empty_like(q)
    for j in range(nv):
        sc[:, j] = np.abs(q[:, j]).max()
    for j in (1, 2, 3, 4):
        sc[:, j] = np.maximum(k, 1e-6 * k.max())
    sc[:, 5] = np.abs(q[:, 5])
    sc = np.maximum(sc, 1e-300)
    h = 1e-6 * np.maximum(np.abs(q), 1e-3 * sc)
    r = p.residual(q)
    data = np.zeros((n, 5, nv, nv))
    for color in range(5):
        cells = np.arange(color, n, 5)
        for v in range(nv):
            a, b = q.copy(), q.copy()
            a[cells, v] += h[cells, v]
            b[cells, v] -= h[cells, v]
            dr = p.residual(a) - p.residual(b)
            for off in (-2, -1, 0, 1, 2):
                rows = cells - off
                ok = (rows >= 0) & (rows < n)
                data[rows[ok], off + 2, :, v] = dr[rows[ok]] / (2 * h[cells[ok], v][:, None])
    i = np.arange(n)[:, None, None, None]
    off = np.arange(-2, 3)[None, :, None, None]
    rows = np.broadcast_to(i * nv + np.arange(nv)[None, None, :, None], data.shape)
    cols = np.broadcast_to((i + off) * nv + np.arange(nv)[None, None, None, :], data.shape)
    ok = (cols >= 0) & (cols < n * nv) & (data != 0)
    J = csc_matrix((data[ok], (rows[ok], cols[ok])), shape=(n * nv, n * nv))
    m = p.g.size
    g0 = p.g.copy()
    rhs = -r.ravel()
    try:
        if m:
            B, D = np.zeros((n * nv, m)), np.zeros((m, m))
            E = np.zeros((m, n * nv))
            for j in range(m):
                hg = 1e-6 * max(abs(g0[j]), 1e-3)
                out = []
                for sign in (1, -1):
                    p.g = g0.copy()
                    p.g[j] += sign * hg
                    out.append((p.residual(q).ravel(), p.constraints(q)))
                B[:, j] = (out[0][0] - out[1][0]) / (2 * hg)
                D[:, j] = (out[0][1] - out[1][1]) / (2 * hg)
            p.g = g0.copy()
            C = p.constraints(q)
            for c in range(n * nv):
                cell, v = divmod(c, nv)
                a, b = q.copy(), q.copy()
                a[cell, v] += h[cell, v]
                b[cell, v] -= h[cell, v]
                E[:, c] = (p.constraints(a) - p.constraints(b)) / (2 * h[cell, v])
            full = bmat([[J, csc_matrix(B)], [csc_matrix(E), csc_matrix(D)]], format="csc")
            d = splu(full).solve(np.r_[rhs, -C])
        else:
            d = splu(J).solve(rhs)
    except RuntimeError as exc:
        if "singular" not in str(exc).lower():
            raise
        return math.inf, None, None
    finally:
        p.g = g0.copy()
    dq, dg = d[:n * nv].reshape(n, nv), d[n * nv:]
    size = float(np.max(np.abs(dq) / sc))
    if m:
        size = max(size, float(np.max(np.abs(dg) / np.maximum(np.abs(g0), 1e-300))))
    if not math.isfinite(size):
        return math.inf, None, None
    return size, q + dq, g0 + dg


def corrected_change(solve):
    """(correction, {quantity: change on adding it once, or inf}); the change only above the held line."""
    size, q, g = correction(solve)
    if not size > HELD:
        return size, {}
    if q is None:
        return size, {k: math.inf for k in solve.out}
    p = solve.prob
    keep, p.g = p.g, g
    try:
        new = outputs(p, q)
    finally:
        p.g = keep
    return size, {k: abs(new[k] - v) if math.isfinite(new[k]) else math.inf for k, v in solve.out.items()}


def start_run(case, factor, limits, tol=TOL, n0=N0, nmax=NMAX, fine=FINE_N, log=None):
    say = log or (lambda line: None)
    start = 1 if factor == 1 else 2
    run = Runner(case, factor, limits, tol)
    levels, done, checks, attempts, failed, broken = [], {}, {}, [], [], []

    def note_broken(solve, n, stage):
        k = 0.5 * solve.q[:, 1:4].sum(1)
        with np.errstate(all="ignore"):
            komega, shear = ratios(solve.prob, solve.q)
        broken.append(dict(start=start, grid=n, stage=stage, k_max=_number(k.max()), ratio_k_omega=_number(komega),
                           ratio_shear=_number(shear), from_laminar={}, last_residual=_number(
                               np.abs(solve.prob.residual(solve.q)).max())))

    def level(n):
        s, step = run.grid(n)
        if step is not None:
            failed.append(f"start {start}: ambient step {step} failed to iterate at {n} intervals")
        lv = dict(n=n, ok=s.ok and not run.cannot_run, solve=s, coarse=True, rejected=False)
        if not s.ok:
            attempts.append(f"{n} intervals: iteration did not converge")
            note_broken(s, n, "grid")
        levels.append(lv)
        say("start %d n %5d %s" % (start, n, "ok" if s.ok else "FAILED"))
        return lv

    n = n0
    while n <= nmax and len(done) < len(limits):
        lv = level(n)
        if run.cannot_run:
            break
        if len(levels) > 1 and lv["ok"] and levels[-2]["ok"] and levels[-2]["coarse"]:
            a = levels[-2]
            agree = [k for k, lim in limits.items() if k not in done
                     and abs(lv["solve"].out[k] - a["solve"].out[k]) <= lim(lv["solve"].out[k])]
            if agree:
                tight, wide = run.checks(lv["solve"], n)
                bad = [(what, x) for what, x in (("tighter tolerance", tight), ("doubled domain", wide))
                       if x is not None and not x.ok]
                if bad:
                    for what, x in bad:
                        failed.append(f"start {start}: {what} failed to iterate, check of the grid of {n} intervals")
                        note_broken(x, n, what)
                    lv["rejected"] = True
                    lv["coarse"] = all(what == "tighter tolerance" for what, _ in bad)
                    if run.sink:
                        run.settled = False
                else:
                    checks[n] = (tight, wide, list(run.ambient_solves))
                    for k in agree:
                        done[k] = (a, lv)
        n *= 2

    if done and not run.cannot_run:
        n = levels[-1]["n"]
        while n < min(fine, nmax):
            n *= 2
            level(n)

    worst, moved = 0.0, {k: 0.0 for k in limits}
    if done:
        first = min(a["n"] for a, _ in done.values())
        solves = [lv["solve"] for lv in levels if lv["n"] >= first and lv["solve"].ok]
    else:
        solves = [lv["solve"] for lv in levels if lv["solve"].ok]
    for tight, wide, ambient in checks.values():
        solves += [x for x in (tight, wide) if x is not None] + ambient
    for s in {id(x): x for x in solves}.values():
        size, change = corrected_change(s)
        worst = max(worst, size)
        for k, d in change.items():
            if k in limits:
                moved[k] = max(moved[k], d / limits[k](s.out[k]) if math.isfinite(d) else math.inf)

    records, finer, shear = {}, {}, {}
    for k, lim in limits.items():
        r = dict(start=start, iteration_converged=True, tol=tol, tol_tight=tol / 10)
        if run.sink:
            r["ambient_sequence"] = run.ambient if len(run.ambient) > 1 else None
        records[k] = r
        if run.cannot_run:
            continue
        if run.sink and r["ambient_sequence"] is None:
            r.pop("ambient_sequence")
        if k in done:
            a, b = done[k]
            tight, wide, _ = checks[b["n"]]
            r.update(grids=[a["n"], b["n"]], values=[a["solve"].out[k], b["solve"].out[k]],
                     nut_max=ratios(b["solve"].prob, b["solve"].q)[0], value_tight=tight.out[k])
            shear[k] = _number(ratios(b["solve"].prob, b["solve"].q)[1])
            if run.sink:
                r["domain_sequence"] = [dict(b["solve"].out), dict(wide.out)]
            values = [lv["solve"].out[k] if lv["ok"] else None for lv in levels]
            later = [v for lv, v in zip(levels, values) if lv["n"] > b["n"]]
            labels = ([FINER_FAILED] if any(v is None for v in later) else []) + (
                [FINER_MOVED] if any(v is not None and abs(v - b["solve"].out[k]) > lim(v) for v in later) else [])
            finer[k] = dict(start=start, grids=[lv["n"] for lv in levels], values=values, labels=labels)
        elif (len(levels) > 1 and levels[-1]["ok"] and not levels[-1]["rejected"] and levels[-2]["ok"]
              and levels[-2]["coarse"]):                                        # step 2 not met on the finest grid
            a, b = levels[-2], levels[-1]
            r.update(grids=[a["n"], b["n"]], values=[a["solve"].out[k], b["solve"].out[k]],
                     nut_max=ratios(b["solve"].prob, b["solve"].q)[0])
            shear[k] = _number(ratios(b["solve"].prob, b["solve"].q)[1])
        else:
            r.update(iteration_converged=False, grid=levels[-1]["n"],
                     attempts=(attempts + failed) or ["no two successive grids converged"])
    return records, finer, {k: worst for k in limits}, moved, failed, dict(shear=shear, broken=broken)


def beside(case, limits, grids):
    """the variant of start 1 on the two grids of the accepted pair: ({quantity: value} on the finer, or None)."""
    run = Runner(case, 1, limits, variant=True)
    for n in grids:
        s, _ = run.grid(n)
        if not s.ok or run.cannot_run:
            return None
    return s.out


def run_case(case, rows, limits, quantity_key, log=None, **kw):
    """the row records, in the shape of b1d_ssglrr_rows.run_case."""
    runs = [start_run(case, factor, limits, log=log, **kw) for factor in (1, 10)]
    out, other = {}, {}
    for row in rows:
        k = quantity_key(row)
        rec = dict(solves=dict(main=dict(starts=[r[0][k] for r in runs])),
                   newton_correction=dict(main=_number(max(r[2][k] for r in runs))),
                   newton_shift=dict(main=_number(max(r[3][k] for r in runs))),
                   failed_checks=runs[0][4] + runs[1][4],
                   shear_ratio=[r[5]["shear"].get(k) for r in runs],
                   failed_solves=runs[0][5]["broken"] + runs[1][5]["broken"])
        if all(k in r[1] for r in runs):
            rec["finer_grids"] = dict(main=[r[1][k] for r in runs])
        first = runs[0][0][k]
        if "grids" not in first:
            rec["beside_failed"] = "no accepted pair"
        else:
            grids = tuple(first["grids"])
            if grids not in other:
                other[grids] = beside(case, limits, grids)
            if other[grids] is None:
                rec["beside_failed"] = "did not converge"
            else:
                rec["beside"] = other[grids][k]
        out[row["row_id"]] = rec
    return out
