"""Do the equations hold at the accepted states?  On every accepted solve, off the rows: (1), (2) the residual over the
size of its own terms, with no Jacobian; (3) the size of one full correction from a central-difference Jacobian
(solver_verification_plan.md, "direct residual of converged solves"; written before the run).  S-A and SST here; k-omega
in turbmom_b1d_solver_free_residual_kw.py.  No S is printed."""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "tools")]
from b1d_free_tag import tag  # noqa: E402
from turbmom import b1d_splu_guard  # noqa: E402
from turbmom import b1d_free as free  # noqa: E402

b1d_splu_guard.install(free)       # SuperLU's breakdowns are a singular matrix (judge/b1d_splu_guard_gate.md)
MADE = tag()
EPS = np.finfo(float).eps
TOL = 1e-4
TOL_CORRECTION = 1e-5
LIMIT = 2e-4
CHANGED = {"sa": ("CB1", 0.12), "kw": ("CLIM", 0.92), "sst": ("BE2", 0.09)}
ROUNDOFF = 1e-7                      # printed floor of the largest values: 100 times under the tightest limit
FLOWS = ("mixing_r03", "plane_jet", "round_jet", "plane_wake", "round_wake")


def equations(L, U, g):
    """{unknown: (terms, gross, extra size, rows that hold a differential equation, their nodes)}"""
    x, h, m, n, p = L.x, L.h, L.m, L.n, L.p
    f, F, S = U["f"], U.get("F"), g.get("S", 0.0)
    jet, wake, mix = L.kind == "jet", L.kind == "wake", L.kind == "mixing"
    df, nut = L.central(f), L.eddy(U, L.central(f))
    xm = np.where(x != 0, x, 1.0) ** m
    a = p * np.where(x != 0, F / xm, 0.0) if jet else (S * x if wake else F.copy())
    conv = lambda q: a * L.upwind(q, a)

    def conv_gross(q):
        s = np.abs(q)
        near = np.maximum.reduce([s, np.r_[s[1:], s[-1]], np.r_[s[2:], s[-1], s[-1]], np.r_[s[0], s[:-1]],
                                  np.r_[s[0], s[0], s[:-2]]])
        return np.abs(a) * 8 * near / (2 * h)

    def diff_gross(gam, q):
        xf = 0.5 * (x[1:] + x[:-1])
        face = (np.abs(xf) if m else 1.0) * 0.5 * np.abs(gam[1:] + gam[:-1]) * (np.abs(q[1:]) + np.abs(q[:-1])) / h
        out = np.zeros(n)
        out[1:-1] = (face[1:] + face[:-1]) / h / (np.abs(x[1:-1]) ** m if m else 1.0)
        if not mix:
            out[0] = (m + 1) * np.abs(gam[0] + gam[1]) * (np.abs(q[0]) + np.abs(q[1])) / h**2
        return out

    inner = np.arange(1, n - 1) if mix else np.arange(0, n - 1)        # nodes that carry k, w, nt equations
    eq = {}
    if mix:
        D, C = L.diffusion(nut, f), conv(f)
        eq["f"] = ([D, C], diff_gross(nut, f) + conv_gross(f), np.abs(D), inner, inner)
    else:                                                   # control-volume balance of node i - 1 stands in row i
        xf = 0.5 * (x[1:] + x[:-1])
        ff = np.r_[1.5 * f[1:-1] - 0.5 * f[2:], 0.5 * (f[-1] + f[-2])]
        if jet:
            x0, d = x[:-1], np.diff(f)
            half = (f[:-1] * (x0 * h / 2 + h * h / 8) + d / h * (x0 * h * h / 8 + h**3 / 24) if m
                    else f[:-1] * h / 2 + d * h / 8)
            A = p * (F[:-1] + half)
        else:
            A = S * xf ** (m + 1)
        vol = x[:-1] ** m * h
        vol[0] = (h / 2) ** (m + 1) / (m + 1)
        qd = xf**m * 0.5 * (nut[1:] + nut[:-1]) * np.diff(f) / h
        qc = A * ff
        through = lambda q: np.r_[0.0, (np.maximum(np.abs(q), np.abs(np.r_[0.0, q[:-1]]))) / vol]
        T = [np.r_[0.0, np.diff(np.r_[0.0, q]) / vol] for q in (qd, qc)]
        gd = xf**m * 0.5 * np.abs(nut[1:] + nut[:-1]) * (np.abs(f[1:]) + np.abs(f[:-1])) / h + np.abs(qc) * 2
        gross = np.r_[0.0, (gd + np.r_[0.0, gd[:-1]]) / vol]
        rows = np.arange(1, n)
        eq["f"] = (T, gross, np.maximum(through(qd), through(qc)), rows, rows - 1)
    if F is not None:
        w = (np.abs(x) ** m if m else 1.0) * f
        cell = 0.5 * (w[1:] + w[:-1]) * h
        if m:
            cell = h * (f[:-1] * (2 * x[:-1] + x[1:]) + f[1:] * (x[:-1] + 2 * x[1:])) / 6
        T1, T2 = np.zeros(n), np.zeros(n)
        gross = np.zeros(n)
        j = L.mid
        for i in range(n):
            if i == j:
                continue
            k = i - 1 if i > j else i                        # the cell of this row
            sign = -1.0 if i > j else 1.0
            T1[i], T2[i] = sign * (F[k + 1] - F[k]), -sign * cell[k]
            gross[i] = abs(F[k + 1]) + abs(F[k]) + abs(cell[k])
        rows = np.delete(np.arange(n), j)
        eq["F"] = ([T1, T2], gross, np.zeros(n), rows, rows)
    zero = np.zeros(n)
    if L.model == "sa":
        nt = U["nt"]
        decay = -(1 - p) * f if jet else (S * m + 0 * x if wake else -f)
        T = [L.diffusion(nt, nt) / free.SIG, free.CB1 * np.abs(df) * nt, free.CB2 * L.central(nt) ** 2 / free.SIG,
             decay * nt, conv(nt)]
        gross = diff_gross(nt, nt) / free.SIG + sum(np.abs(t) for t in T[1:4]) + conv_gross(nt)
        eq["nt"] = (T, gross, zero, inner, inner)
    else:
        k, w = U["k"], np.maximum(U["w"], 1e-30)
        dk, dw = L.central(k), L.central(w)
        Pk = np.minimum(nut * df**2, 20 * free.BSTAR * w * k)
        if L.model == "kw":
            gk, gw = 0.6 * k / w, 0.5 * k / w
            Pw = 13.0 / 25.0 * df**2 * w / np.maximum(w, free.CLIM * np.abs(df) / np.sqrt(free.BSTAR))
            beta = 0.0708 * np.ones(n)
            if jet and m == 1:
                v = f - p * np.where(x != 0, F / np.where(x != 0, x, 1.0) ** 2, 0.5 * f)
                chi = np.abs(0.25 * df**2 * v / (free.BSTAR * w) ** 3)
                beta = beta * (1 + 85 * chi) / (1 + 100 * chi)
            X = 0.125 * np.maximum(dk * dw, 0.0) / w
        else:
            gk, gw = k / w, free.SW2 * k / w
            Pw = free.AL2 * df**2
            beta = free.BE2 * np.ones(n)
            X = 2 * free.SW2 * dk * dw / w
        ck = 2 * p * f if jet else (S * 2 * (m + 1) + 0 * x if wake else zero)
        cw = (1 + p) * f if jet else (S * (m + 2) + 0 * x if wake else f)
        for name, q, gam, src in (("k", k, gk, [Pk, -free.BSTAR * w * k, ck * k]),
                                  ("w", w, gw, [Pw, -beta * w**2, X, cw * w])):
            T = [L.diffusion(gam, q), *src, conv(q)]
            gross = diff_gross(gam, q) + sum(np.abs(t) for t in src) + conv_gross(q)
            eq[name] = (T, gross, zero, inner, inner)
    return eq


def measure(L, U, g, edge):
    """{unknown: ((1), node), ((2), node)}"""
    R = L.residual(U, g, edge)
    out = {}
    for name, (T, gross, size, rows, node) in equations(L, U, g).items():
        r = R[rows, L.names.index(name)]
        total = sum(T)[rows]
        scale = sum(np.abs(t) for t in T)[rows] + size[rows] + gross[rows] * EPS * 1e6 + 1e-300
        if not np.all(np.abs(total - r) / scale < 1e-9):
            raise AssertionError(f"the terms of {name} do not add up to the residual: {np.max(np.abs(total - r) / scale):.1e}")
        big = np.maximum(np.max(np.abs(np.stack(T)), axis=0), size)[rows]
        excess = np.maximum(np.abs(r) - 100 * EPS * gross[rows], 0.0)
        one = np.where(excess > 0, excess / (big + 1e-300), 0.0)
        two = excess / (np.max(big) + 1e-300)
        i, j = int(np.argmax(one)), int(np.argmax(two))
        out[name] = ((float(one[i]), int(node[i])), (float(two[j]), int(node[j])))
        fixed = np.setdiff1d(np.arange(L.n), rows)                  # prescribed rows
        value = np.abs(R[fixed, L.names.index(name)]) / np.maximum(np.abs(U[name][fixed]), 1.0 if name in "fF" else 1e-300)
        if value.size and value.max() > out[name][0][0]:
            out[name] = ((float(value.max()), int(fixed[np.argmax(value)])), out[name][1])
    return out


def correction(L, U, g, edge):
    """(size of J^-1 R, where; shift of S in units of LIMIT), J by central differences, step from the node's own value."""
    n, nv = L.n, len(L.names)
    N, M = n * nv, n * nv + len(L.gnames)
    idx = np.arange(n)
    R = L.residual(U, g, edge)
    rows, cols, vals = [], [], []
    for v, name in enumerate(L.names):
        f = U[name]
        h = 1e-6 * (np.abs(f) + (1.0 if name in ("f", "F") else 0.0)) + 1e-30
        for c in range(7):
            sel = idx[c::7]
            f1, f2 = f.copy(), f.copy()
            f1[sel] += h[sel]
            f2[sel] -= h[sel]
            dR = L.residual(dict(U, **{name: f1}), g, edge) - L.residual(dict(U, **{name: f2}), g, edge)
            width = f1 - f2
            for off in (-3, -2, -1, 0, 1, 2, 3):
                i = sel + off
                ok = (i >= 0) & (i < n)
                i, j = i[ok], sel[ok]
                for w in range(nv):
                    rows.append(i * nv + w)
                    cols.append(j * nv + v)
                    vals.append(dR[i, w] / width[j])
    b = R.ravel()
    if L.gnames:
        c, j, wts = L.constraint(U, g)
        col = (L.residual(U, {"S": g["S"] + 1e-7}, edge) - R).ravel() / 1e-7
        nz = np.nonzero(col)[0]
        rows += [nz, np.full(3, N)]
        cols += [np.full(nz.size, N), np.arange(j - 1, j + 2) * nv]
        vals += [col[nz], wts]
        b = np.r_[b, c]
    J = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(M, M))
    d = splu(-J).solve(b)
    amb = dict(f=1.0, F=1.0, nt=edge.nt, k=edge.k, w=edge.omega)
    rel = np.abs(d[:N].reshape(n, nv)) / np.stack([np.abs(U[v]) + amb[v] for v in L.names], axis=1)
    i, v = np.unravel_index(np.argmax(rel), rel.shape)
    size, where = float(rel[i, v]), f"{L.names[v]} at node {i}/{n - 1}"
    for k, name in enumerate(L.gnames):
        if abs(d[N + k]) / abs(g[name]) > size:
            size, where = float(abs(d[N + k]) / abs(g[name])), name
    new = {name: U[name] + d[:N].reshape(n, nv)[:, v] for v, name in enumerate(L.names)}
    before = g["S"] if L.kind == "wake" else L.measure(U)[0]
    after = g["S"] + d[N] if L.kind == "wake" else L.measure(new)[0]
    return size, where, float(abs(after / before - 1) / LIMIT)


def shown(value, where):
    """a largest value and where it sits.  Below ROUNDOFF the place is rounding noise (it moves between processors), so
    neither it nor the digits are printed.  Printing only: the limits and the counts above them are as before."""
    return f"below {ROUNDOFF:.0e}" if value < ROUNDOFF else f"{value:.1e} {where}"


def one(job):
    flow, model, mult = job
    if flow not in ("mixing_r03", "round_wake"):
        setattr(free, *CHANGED[model])
    worst, count, above = {1: (0.0, ""), 2: (0.0, ""), 3: (0.0, ""), 4: (0.0, "")}, [0], [0, 0, 0]
    orig = free.FreeRun.solve

    def solve(self, layer, U, g, edge, cold=False):
        ok = orig(self, layer, U, g, edge, cold)
        if ok:
            count[0] += 1
            res = measure(layer, U, g, edge)
            above[0] += max(v[0][0] for v in res.values()) > TOL
            above[1] += max(v[1][0] for v in res.values()) > TOL
            size, where, shift = correction(layer, U, g, edge)
            above[2] += not size <= TOL_CORRECTION
            at = f"grid {layer.n - 1}, {self.stage}"
            for k, value, text in ((3, size, where), (4, shift, "")):
                if not value <= worst[k][0] or not worst[k][1]:
                    worst[k] = (value, f"{text} {at}".strip())
            for name, v in res.items():
                for k in (1, 2):
                    value, node = v[k - 1]
                    if value > worst[k][0] or not worst[k][1]:
                        worst[k] = (value, f"{name} at node {node}/{layer.n - 1} (eta {layer.x[node]:+.3g}), {self.stage}")
        return ok

    free.FreeRun.solve = solve
    run = free.FreeRun(flow, model, mult, lambda s: 2e-4 * abs(s))
    run.run().refine()
    free.FreeRun.solve = orig
    changed = "" if flow in ("mixing_r03", "round_wake") else " " + "={}".join([CHANGED[model][0], ""]).format(CHANGED[model][1])
    head = f"{flow:11s} {model:3s} start x{mult:<2g}{changed}: run {run.status}; {count[0]} accepted solves"
    if not count[0]:
        return head + ", nothing to evaluate", True
    good = not any(above)
    maxima = "".join(f"    ({k}) max {shown(*worst[k])}\n" for k in (1, 2, 3))
    return (head + f"; above the limit: (1) {above[0]}, (2) {above[1]}, (3) {above[2]}\n" + maxima +
            f"    S moved by at most {worst[4][0]:.1e} of the limit"), good


def main(models):
    jobs = [(f, m, mult) for f in FLOWS for m in models for mult in (1.0, 10.0)]
    order = sorted(jobs, key=lambda j: j[0] == "round_wake" and j[1] == "kw")
    with Pool(2, maxtasksperchild=1) as pool:
        done = {}
        for job, res in zip(order, pool.imap(one, order)):
            done[job] = res
            print("#", res[0], file=sys.stderr, flush=True)
    print(f"B1D free shear, residual and correction of accepted solves; (1), (2) <= {TOL:g}, (3) <= {TOL_CORRECTION:g}{MADE}")
    for job in jobs:
        print(done[job][0])
    print("all accepted solves solved" if all(v[1] for v in done.values()) else "SOME ACCEPTED SOLVES ARE ABOVE THE CRITERION")


if __name__ == "__main__":
    main(("sa", "sst"))
