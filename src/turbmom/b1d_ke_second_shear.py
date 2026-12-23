"""Second k-epsilon code, free shear: plane jet, round jet, plane wake and the mixing layer r = 0.3.

Written from reports/turbmom_ops/b1d/baseline_ke.md section 5, rows_f7_f5t.md sections 2 to 4 and SPEC.md section 4
"Free shear" only. b1d_ke_second.py (the earlier mixing-layer path) is left as it was.

Unknowns: f (velocity), F = int f eta^m (jets, mixing), lk = ln k, le = ln eps. So k and eps are positive everywhere by
construction: no floor, clip or guard acts on any state. The k and eps equations are divided by k and eps. The mesh is
spectral elements (b1d_second.Mesh), moved towards the steep edge of the turbulent region.

Jets and wakes, and mixing layers other than r = 0.3, are frozen benchmark cases: they are refused unless the constants
are exactly those of the ALTERED model (validation/turbmom_b1d_ke_free_altered.json), which is not Launder-Sharma.
"""
import json
import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np

try:
    from turbmom import b1d_second as sem
except ImportError:
    import b1d_second as sem

PUBLISHED = dict(CMU=0.09, C1=1.44, C2=1.92, SK=1.0, SE=1.3)
ALTERED_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "validation",
                            "turbmom_b1d_ke_free_altered.json")
FLOWS = {"plane_jet": ("jet", 0), "round_jet": ("jet", 1), "plane_wake": ("wake", 0), "mixing_r03": ("mix", 0),
         "mixing_r0": ("mix", 0), "mixing_r06": ("mix", 0)}
MIX_R = {"mixing_r03": 0.3, "mixing_r0": 0.0, "mixing_r06": 0.6}     # velocity ratio of the two streams
SEALED = False          # set only by tools/b1d_ke_second_compare.py, after its permission check: published constants
                        # on a frozen case


def altered():
    with open(ALTERED_FILE) as fh:
        a = json.load(fh)
    return dict(PUBLISHED, CMU=a["CMU"], C2=a["C2"])


def check_allowed(flow, const):
    if flow not in FLOWS:
        raise ValueError(f"unknown free-shear flow {flow!r}")
    if flow != "mixing_r03" and const != altered() and not (SEALED and const == PUBLISHED):
        raise ValueError(f"refused: {flow} is a frozen case, solved here with the ALTERED constants only")


class Shear:
    """problem definition in the form b1d_second.System.assemble reads"""
    sink, comp, ks, azim, model = False, False, 0.0, False, "ke"
    L, ut0 = 1.0, 1.0

    def __init__(self, flow, const, edges, P, g_e, w_e):
        check_allowed(flow, const)
        self.flow, self.c_ = flow, const
        self.kind, self.m = FLOWS[flow]
        self.r = MIX_R.get(flow)
        self.edges, self.P = edges, P
        self.g_e, self.w_e = g_e, w_e
        self.k_e = g_e * w_e
        self.e_e = const["CMU"] * self.k_e * w_e
        self.fields = ["u", "lk", "le"] if self.kind == "wake" else ["u", "F", "lk", "le"]
        self.gnames = ["S"] if self.kind == "wake" else []
        self.walls = (False, False)

    def mesh(self):
        return sem.Mesh(self.edges, self.P)

    def point(self, y, v, dv, g):
        c, m = self.c_, self.m
        f, lk, le = v["u"], v["lk"], v["le"]
        df, dk, de = dv["u"], dv["lk"], dv["le"]
        nt = c["CMU"] * np.exp(2 * lk - le)
        Dk, De = nt / c["SK"], nt / c["SE"]
        prod = c["CMU"] * np.exp(lk - le) * df * df      # P / k
        rate = np.exp(le - lk)                           # eps / k
        ym = y ** m
        A, B, M = {}, {}, {}
        if self.kind == "jet":
            p = 0.5 * (m + 1)
            F = v["F"]
            A["u"], B["u"] = -(ym * nt * df + p * F * f), 0 * f
            A["F"], B["F"] = dv["F"] - ym * f, 0 * f
            conv_k = 2 * p * f * ym + p * F * dk
            conv_e = (3 * p + 1) * f * ym + p * F * de
        elif self.kind == "wake":
            S = g["S"]
            A["u"], B["u"] = -(ym * nt * df + S * ym * y * f), 0 * f
            conv_k = S * ym * (2 * (m + 1) + y * dk)
            conv_e = S * ym * ((3 * m + 4) + y * de)
        else:                                            # mixing layer
            F = v["F"]
            A["u"], B["u"] = -nt * df, F * df
            A["F"], B["F"] = dv["F"] - f, 0 * f
            conv_k = F * dk
            conv_e = f + F * de
        A["lk"] = -ym * Dk * dk
        B["lk"] = ym * (Dk * dk * dk + prod - rate) + conv_k
        A["le"] = -ym * De * de
        B["le"] = ym * (De * de * de + c["C1"] * prod - c["C2"] * rate) + conv_e
        M["u"], M["lk"], M["le"] = ym, ym, ym
        if "F" in v:
            M["F"] = 0 * f
        return A, B, M, nt


class ShearSystem(sem.System):
    def __init__(self, prob):
        self.p = prob
        mesh = self.mesh = prob.mesh()
        self.F = prob.fields
        self.nf, self.nn, self.ng = len(self.F), mesh.nn, len(prob.gnames)
        nn = self.nn
        self.N = self.nf * nn + self.ng
        conn, nl = mesh.conn, mesh.P + 1
        self.rows = np.repeat(conn, nl, axis=1).ravel()
        self.cols = np.tile(conn, (1, nl)).ravel()
        at = {f: i * nn for i, f in enumerate(self.F)}
        self.cons = []
        self.bc = [(at["lk"] + nn - 1, lambda g: math.log(prob.k_e)),
                   (at["le"] + nn - 1, lambda g: math.log(prob.e_e))]
        if prob.kind == "mix":
            U1, U2 = 1 / (1 - prob.r), prob.r / (1 - prob.r)
            mid = int(np.argmin(np.abs(mesh.nodes)))
            self.bc += [(at["u"], lambda g: U2), (at["u"] + nn - 1, lambda g: U1), (at["F"] + mid, lambda g: 0.0),
                        (at["lk"], lambda g: math.log(prob.k_e)), (at["le"], lambda g: math.log(prob.e_e))]
        else:
            self.bc.append((at["u"], lambda g: 1.0))
        if prob.kind == "jet":
            self.bc.append((at["F"], lambda g: 0.0))
        if prob.kind == "wake":                          # f(1) = 1/2 fixes S
            r = np.zeros(nn)
            e = int(np.clip(np.searchsorted(mesh.edges, 1.0, side="right") - 1, 0, mesh.ne - 1))
            xi = 2 * (1.0 - mesh.edges[e]) / (mesh.edges[e + 1] - mesh.edges[e]) - 1
            r[mesh.conn[e]] = sem.lagrange(mesh.ref, np.array([xi]))[0][0]
            self.cons = [([], [("u", r)], lambda I, P, g: P[0] - 0.5)]
        self.bcdofs = np.array([b[0] for b in self.bc], dtype=int)

    def field(self, U, f):
        i = self.F.index(f)
        return U[i * self.nn:(i + 1) * self.nn]

    def linear_solve(self, J, R, active):
        if not (np.isfinite(J.data).all() and np.isfinite(R).all()):
            return np.full(self.N, np.nan)
        return super().linear_solve(J, R, active)

    def step_factor(self, U, dU):
        """iteration only: each node's change of lk and le is limited to 1 (in place), so that a moving edge does not
        stall the whole step; a step that was limited does not count as a full one. Converged states are unaffected"""
        alpha = 1.0
        for f in self.F:
            u, d = self.field(U, f), self.field(dU, f)
            amax = np.abs(d).max()
            if amax == 0:
                continue
            if f in ("lk", "le"):
                if amax > 1:
                    np.clip(d, -1.0, 1.0, out=d)
                    alpha = min(alpha, max(0.3, 2.0 / (1 + amax)))
            else:
                alpha = min(alpha, 0.5 * max(np.abs(u).max(), 0.05) / amax)
        if self.ng:
            j = self.nf * self.nn
            if dU[j] != 0:
                alpha = min(alpha, 0.2 * abs(U[j]) / abs(dU[j]))
        return alpha

    def update_norm(self, U, dU):
        r = max(np.abs(self.field(dU, f)).max() / (1.0 if f in ("lk", "le") else max(np.abs(self.field(U, f)).max(),
                                                                                     1e-12)) for f in self.F)
        if self.ng:
            j = self.nf * self.nn
            r = max(r, abs(dU[j]) / max(abs(U[j]), 1e-12))
        return r


# --------------------------------------------------------------------------- states, meshes, measures
def start_state(S, mult):
    """SPEC section 4, step 5"""
    p, y = S.p, S.mesh.nodes
    cmu = p.c_["CMU"]
    L0 = 1.0 if p.kind == "wake" else 0.1
    inside = 0.5 * (1 - np.tanh((np.abs(y) - 2 * L0) / (0.2 * L0)))
    k, nt = 0.01, mult * 0.02 * L0
    U = np.zeros(S.N)
    if p.kind == "mix":
        f = p.r / (1 - p.r) + 0.5 * (1 + np.vectorize(math.erf)(1.8124 * y / L0))
    else:
        f = np.exp(-math.log(2) * (y / L0) ** 2)
    S.field(U, "u")[:] = f
    if "F" in S.F:
        h = f * y ** p.m
        F = np.concatenate([[0], np.cumsum(0.5 * (h[1:] + h[:-1]) * np.diff(y))])
        S.field(U, "F")[:] = F - F[int(np.argmin(np.abs(y)))]
    S.field(U, "lk")[:] = inside * math.log(k) + (1 - inside) * math.log(p.k_e)
    S.field(U, "le")[:] = inside * math.log(cmu * k * k / nt) + (1 - inside) * math.log(p.e_e)
    if p.kind == "wake":
        U[-1] = 2 * math.log(2) * nt
    for dof, fn in S.bc:
        U[dof] = fn({"S": U[-1]})
    return U


def carry(S0, U0, S1):
    x = np.clip(S1.mesh.nodes, S0.mesh.nodes[0], S0.mesh.nodes[-1])
    U1 = np.zeros(S1.N)
    for f in S1.F:
        S1.field(U1, f)[:] = S0.mesh.eval(S0.field(U0, f), x)
    if S1.p.kind == "mix":                              # F stays linear outside the old domain
        S1.field(U1, "F")[:] += S1.field(U1, "u") * (S1.mesh.nodes - x)
    if S1.ng:
        U1[-1] = U0[-1]
    for dof, fn in S1.bc:
        U1[dof] = fn({"S": U1[-1]})
    return U1


def fronts(S, U):
    """the outermost points, on each side that has an edge, where k is above ten times the ambient. In the wake the
    ambient itself decays outwards, as eta^-2 from its value at the domain's end"""
    val, _, _ = S.quad(U)
    decay = 2 * np.log(S.mesh.edges[-1] / S.mesh.x) if S.p.kind == "wake" else 0.0
    cut = np.minimum(math.log(10 * S.p.k_e) + decay, val["lk"].max() + math.log(0.1))
    x = S.mesh.x[val["lk"] > cut]
    return [float(x.min()), float(x.max())] if S.p.kind == "mix" else [float(x.max())]


def graded_edges(lo, hi, front, h_min, h_max, grow):
    """element edges with size h = min(h_max, h_min + grow * distance to the nearest front)"""
    reach = h_max / grow
    pts = [np.linspace(lo, hi, 4001)]
    for f in front:
        d = np.concatenate([[0.0], np.geomspace(1e-2 * h_min, reach, 1500)])
        pts.append(np.clip(np.concatenate([f - d, f + d]), lo, hi))
    x = np.unique(np.concatenate(pts))
    h = np.full(x.shape, h_max)
    for f in front:
        h = np.minimum(h, h_min + grow * np.abs(x - f))
    inv = 1 / h
    part = np.concatenate([[0], np.cumsum(0.5 * (inv[1:] + inv[:-1]) * np.diff(x))])
    e = np.interp(np.linspace(0, part[-1], int(math.ceil(part[-1])) + 1), part, x)
    e[0], e[-1] = lo, hi
    return e


def crossing(S, U, level, first=True):
    """eta where f = level; for the half domains the only one, for the mixing layer the first or the last"""
    f, y = S.field(U, "u"), S.mesh.nodes
    idx = np.flatnonzero((f[:-1] - level) * (f[1:] - level) <= 0)
    i = idx[0] if first else idx[-1]
    a, b = y[i], y[i + 1]
    fa = f[i] - level
    for _ in range(60):
        c = 0.5 * (a + b)
        fc = S.mesh.eval(f, np.array([c]))[0] - level
        if fc * fa > 0:
            a, fa = c, fc
        else:
            b = c
    return 0.5 * (a + b)


def measures(S, U):
    p = S.p
    val, _, _ = S.quad(U)
    nt = float(np.max(p.c_["CMU"] * np.exp(2 * val["lk"] - val["le"])))
    if p.kind == "mix":
        U2 = p.r / (1 - p.r)
        lo, hi = crossing(S, U, U2 + 0.1), crossing(S, U, U2 + 0.9)
        one = max(abs(crossing(S, U, U2 + 0.01)), abs(crossing(S, U, U2 + 0.99, first=False)))
        width = hi - lo
        s = (1 + p.r) / (2 * (1 - p.r)) * width
    else:
        one = crossing(S, U, 0.01)
        s = float(U[-1]) if p.kind == "wake" else crossing(S, U, 0.5)
        width = 1.0 if p.kind == "wake" else s
    return dict(S=float(s), width=float(width), one=float(one), nt_max=nt,
                k_min_over_edge=float(np.exp(val["lk"].min()) / p.k_e),
                eps_min_over_edge=float(np.exp(val["le"].min()) / p.e_e))


# --------------------------------------------------------------------------- solution procedure
class Case:
    def __init__(self, flow, const, P=2, verbose=False):
        check_allowed(flow, const)
        self.flow, self.const, self.P, self.verbose = flow, const, P, verbose
        self.kind = FLOWS[flow][0]

    def domain(self, half):
        return (-half if self.kind == "mix" else 0.0), half

    def system(self, edges, amb):
        return ShearSystem(Shear(self.flow, self.const, edges, self.P, amb[0], amb[1]))

    def step(self, src, edges, amb, depth=0):
        """one solve from src = (system, U); if Newton fails the ambient is approached in geometric halves"""
        S = self.system(edges, amb)
        U0 = carry(src[0], src[1], S)
        for dt0, maxit in ((10.0, 80), (0.3, 300), (0.01, 1500)):
            U, ok, mr, it = S._newton(U0.copy(), dt0, maxit, 1e-9, False)
            if ok:
                return S, U, True
        old = (src[0].p.g_e, src[0].p.w_e)
        if depth < 4 and not np.allclose(old, amb, rtol=1e-3):
            mid = (math.sqrt(old[0] * amb[0]), math.sqrt(old[1] * amb[1]))
            Sm, Um, okm = self.step(src, edges, mid, depth + 1)
            if okm:
                return self.step((Sm, Um), edges, amb, depth + 1)
        return S, U, False

    def edges(self, src, half, amb, res):
        """mesh fitted to the source's fronts for the ambient amb = (nu_t,e, omega_e); res scales the resolution"""
        S0, U0 = src
        q = measures(S0, U0)
        width = q["width"]
        front = fronts(S0, U0)
        layer = width * amb[0] / q["nt_max"]            # thickness over which nu_t falls to its ambient value
        h_min = max(min(0.1 * layer / res, 0.02 * width / res), 1e-9)
        lo, hi = self.domain(half)
        return graded_edges(lo, hi, front, h_min, 0.08 * width / res, 0.15 / res), front, h_min

    def adapted(self, src, half, amb, res, passes=5):
        """solve on a mesh fitted to the source's fronts, again until the fronts stay put"""
        was, solved = None, False
        for _ in range(passes):
            edges, front, h_min = self.edges(src, half, amb, res)
            if was is not None and max(abs(a - b) for a, b in zip(front, was)) < 4 * h_min:
                break
            S, U, ok = self.step(src, edges, amb)
            if not ok:
                return src, solved          # an earlier pass at this ambient still stands
            src, was, solved = (S, U), front, True
        return src, True

    def ambient(self, j, width, ntmax):
        """SPEC step 2: (nu_t,e, omega_e)"""
        return 10.0 ** -(3 + j) * ntmax, 10.0 ** -(2 + j) / width

    def run(self, mult, res=1.0, tol=1e-4):
        """the whole sequence for one start at mesh resolution res"""
        half, width = {"jet": (0.6, 0.1), "wake": (6.0, 1.0), "mix": (0.25, 0.08)}[self.kind]
        ne = 120 if self.kind == "mix" else 60          # elements of the first, uniform mesh
        entry = (0.1 * 0.02 * (1.0 if self.kind == "wake" else 0.1), 10.0 if self.kind != "wake" else 1.0)
        lo, hi = self.domain(half)
        S = self.system(np.linspace(lo, hi, ne + 1), entry)
        for dt0 in (0.05, 0.5, 0.005):                  # first pseudo-time step; only the path depends on it
            U, ok, mr, it = S._newton(start_state(S, mult), dt0, 4000, 1e-9, False)
            if ok:
                break
        if not ok:
            raise RuntimeError("the entry solve did not converge")
        src, ok = self.adapted((S, U), half, entry, res)
        q = measures(*src)
        ntmax, width = q["nt_max"], q["width"]
        # down to the level-0 ambient
        for x in np.linspace(0, 1, 6)[1:]:
            b = self.ambient(0, width, ntmax)
            amb = (entry[0] ** (1 - x) * b[0] ** x, entry[1] ** (1 - x) * b[1] ** x)
            src, ok = self.adapted(src, half, amb, res)
            if not ok:
                raise RuntimeError(f"ambient entry failed at {x}")
        # level 0 with the domain at 3 times the 1 % distance
        for it in range(40):
            q = measures(*src)
            new_half = 3 * q["one"]
            moved = max(abs(new_half / half - 1), abs(q["width"] / width - 1), abs(q["nt_max"] / ntmax - 1))
            if self.verbose:
                print("  level0", it, half, q, flush=True)
            if moved < 1e-4:
                break
            was = half
            half, width, ntmax = new_half, q["width"], q["nt_max"]
            trial, ok = self.adapted(src, half, self.ambient(0, width, ntmax), res)
            if not ok:
                # the loop only places the domain.  Where a re-mesh does not converge and the domain has moved by less
                # than 2 % (the first code's own tolerance here), the last converged state and its domain stand
                if it > 0 and moved < 0.02:
                    half = was
                    break
                raise RuntimeError("level 0 failed")
            src = trial
        prev, level, level_change = q["S"], 0, np.inf
        trail = [(0, half, q["S"])]
        for j in range(1, 9):
            trial, ok = self.adapted(src, half, self.ambient(j, width, ntmax), res)
            if not ok:
                break
            src, q, level = trial, measures(*trial), j
            width, ntmax = q["width"], q["nt_max"]
            level_change, prev = abs(q["S"] / prev - 1), q["S"]
            trail.append((j, half, q["S"]))
            if self.verbose:
                print("  level", j, q, flush=True)
            if level_change < tol:
                break
        amb = (src[0].p.g_e, src[0].p.w_e)
        # doubled domain
        domain_change = np.inf
        for doubling in range(3):
            wide, ok = self.adapted(src, 2 * half, amb, res)
            if not ok:
                break
            q2 = measures(*wide)
            domain_change = abs(q2["S"] / prev - 1)
            trail.append((level, 2 * half, q2["S"]))
            if self.verbose:
                print("  domain", q2, flush=True)
            if domain_change < tol:
                break
            half, src, prev = 2 * half, wide, q2["S"]
        # mesh refinement at the accepted level and domain
        fine, ok = self.adapted(src, half, amb, 2 * res)
        refine_change, fine_q = np.inf, None
        if ok:
            fine_q = measures(*fine)
            refine_change = abs(prev / fine_q["S"] - 1)
        best = fine if ok else src
        q = measures(*best)
        val, _, _ = best[0].quad(best[1])
        nonpos = int(np.sum(~(np.exp(val["lk"]) > 0)) + np.sum(~(np.exp(val["le"]) > 0)))
        laminar = q["nt_max"] / q["width"] < 1e-4
        return dict(S=q["S"], S_coarser=float(prev), start=mult, level=level, level_change=float(level_change),
                    domain_change=float(domain_change), refine_change=float(refine_change), half=float(half),
                    elements=best[0].mesh.ne, degree=self.P, converged=bool(ok), trail=trail,
                    nt_e=float(amb[0]), omega_e=float(amb[1]), non_positive_points=nonpos, guard_points=0,
                    k_min_over_edge=q["k_min_over_edge"], eps_min_over_edge=q["eps_min_over_edge"],
                    settled=bool(ok and not laminar and level_change < tol and domain_change < tol
                                 and refine_change < 2e-4))


def solve(flow, const, res=1.0, P=2, starts=(1.0, 10.0), verbose=False):
    """flow: plane_jet, round_jet, plane_wake or mixing_r03; const: dict of CMU, C1, C2, SK, SE"""
    case = Case(flow, const, P, verbose)
    out = []
    for mult in starts:
        try:
            out.append(case.run(mult, res))
        except (RuntimeError, FloatingPointError, np.linalg.LinAlgError, IndexError) as exc:
            out.append(dict(S=float("nan"), start=mult, settled=False, converged=False, error=repr(exc)))
    res = dict(out[0])
    res["starts"] = {t["start"]: t for t in out}
    res["settled"] = bool(all(t["settled"] for t in out) and max(abs(t["S"] / res["S"] - 1) for t in out) < 2e-4)
    return res
