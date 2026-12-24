"""Independent second 1-D code for the Launder-Sharma k-epsilon model (code-to-code verification).

Written from reports/turbmom_ops/b1d/baseline_ke.md, solver_equations.md and rows_f7_f5t.md section 2 only.
Mesh, assembly and iteration are subclassed from the second code b1d_second.py (spectral elements).

Representation
  * walls: k = s^2 exp(lk), eps = s exp(le), s(y) the smooth wall function of b1d_second (s ~ distance). This holds
    the near-wall behaviour of the exact solution (k ~ y^2, eps ~ y, both zero at a wall), keeps both positive and
    makes D = 2 mu exp(lk) (s' + s lk'/2)^2 regular. The k equation is tested with v (its wall flux vanishes), the
    eps equation with v*s (eps' is not zero at a wall);
  * E needs u'' (and w''): the field g = du/dy is an extra unknown, the L2 projection of u', and u'' = g';
  * free mixing layer: unknowns k and eps themselves (both are smooth at the edge of the turbulent region, where
    their logarithms are not); F is an unknown with F' = f (weakly) and F(0) = 0.

solve(case, model="ke") -> dict (names of solver_equations.md section 6, plus converged, change, settled, ...).
solve_free() -> dict with S (mixing layer r = 0.3).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import math

import numpy as np

try:
    from turbmom import b1d_second as sem
except ImportError:  # run from a path that holds the module itself
    import b1d_second as sem

CMU, C1, C2, SK, SE = 0.09, 1.44, 1.92, 1.0, 1.3
W_INF = 10.0            # sink outer edge: eps = Cmu kap_inf w_inf
SINK_K_FLOOR = 1e-12    # baseline_ke.md section 10
STARTS = (1.0, 10.0, 0.1)


def damping(re_t):
    """f_mu, f_2"""
    return np.exp(-3.4 / (1 + re_t / 50) ** 2), 1 - 0.3 * np.exp(-re_t * re_t)


# --------------------------------------------------------------------------- wall-bounded and sink flows
class KEProblem(sem.Problem):
    def __init__(self, case, start_mult=1.0, kap_inf=2.25e-7, domain=1.0):
        if case["flow"].startswith("rough"):
            raise ValueError("cannot run: the model has no rough-wall condition")
        super().__init__(case, "lam", kap_inf=kap_inf, start_mult=start_mult)
        self.model = "ke"
        self.domain = domain  # sink: eta_e = 3 domain eta99
        self.k_floor, self.w_floor = SINK_K_FLOOR, sem.SINK_OMEGA_FLOOR
        self.outer_from = 1 / (3 * domain)
        self.fields = ["u"] + (["th"] if self.comp else []) + ["lk", "le", "g"]

    def mesh(self, n, P):
        if self.sink and self.domain != 1.0:
            x9 = 1 / (3 * self.domain)
            inner = sem.graded(x9, min(3 * self.nu / self.ut0 / (self.ee0 * self.domain), 10.0), n)
            s = np.linspace(0, 1, int(1.5 * n * self.domain) + 1)
            outer = x9 + (1 - x9) * (0.6 * s + 0.4 * np.sin(0.5 * np.pi * s))
            outer[-1] = 1.0
            return sem.Mesh(np.concatenate([inner, outer[1:]]), P)
        return super().mesh(n, P)

    def point(self, y, v, dv, g):
        x = y
        if self.sink:
            ee = g["ee"]
            y = ee * x
            dv = {n: dv[n] / ee for n in dv}
        th = v.get("th", 1.0)
        rho, mu = self.props(th, g)
        rm = x if self.m == 1 else 1.0
        u, du, gu, dg = v["u"], dv["u"], v["g"], dv["g"]
        shear = du - u / y if self.azim else du
        s, ds = self.sfun(x, g.get("ee"))
        lk, le, dlk, dle = v["lk"], v["le"], dv["lk"], dv["le"]
        ek, ee_ = np.exp(lk), np.exp(le)
        k, eps = s * s * ek, s * ee_
        dk = ek * s * (2 * ds + s * dlk)
        deps = ee_ * (ds + s * dle)
        re_t = rho * s ** 3 * np.exp(2 * lk - le) / mu
        fmu, f2 = damping(re_t)
        mut = rho * CMU * fmu * s ** 3 * np.exp(2 * lk - le)
        S2 = shear * shear
        D = 2 * mu * ek * (ds + 0.5 * s * dlk) ** 2
        E = 2 * mu * mut / rho * dg * dg            # g' = u'' (w'' on the curved channel)
        ksrc = mut * S2 - rho * eps - D
        esrc = C1 * CMU * rho * fmu * k * S2 - C2 * f2 * rho * np.exp(2 * le - lk) + E
        if self.sink:
            # decay, with the floors of baseline_ke.md section 10: k to 1e-12 U_e^2, eps/(Cmu k) to 1e-7 U_e/L
            ksrc = ksrc - 2 * u * (k - self.k_floor)
            esrc = esrc - 4 * u * eps + 2 * u * CMU * k * self.w_floor
        Dk, De = mu + mut / SK, mu + mut / SE
        V = self.V
        A, B, M = {}, {}, {}
        A["lk"] = -rm * Dk * dk
        B["lk"] = rm * (ksrc - rho * V * dk)
        M["lk"] = rm * rho * k
        A["le"] = -rm * De * deps * s
        B["le"] = -rm * De * deps * ds + rm * s * (esrc - rho * V * deps)
        M["le"] = rm * rho * eps * s
        # g = u'
        A["g"] = 0 * u
        B["g"] = gu - du
        M["g"] = 0 * u
        G = g.get("G", self.G)
        mueff = mu + mut
        if self.azim:
            A["u"] = -y ** 2 * mueff * shear
            B["u"] = G * y
            M["u"] = y ** 2
        elif self.sink:
            A["u"] = -mueff * du
            B["u"] = 1 - u * u
            M["u"] = 1.0 + 0 * y
        else:
            A["u"] = -rm * mueff * du
            B["u"] = rm * (G - rho * V * du)
            M["u"] = rm * rho
        if self.comp:
            A["th"] = -rm * (mu / self.Pr + mut / sem.PRT) * dv["th"]
            B["th"] = rm * (sem.GAMMA - 1) * self.M ** 2 * mueff * du ** 2
            M["th"] = rm * rho / th
        if self.sink:  # integrate in x: d(eta) = ee dx, v_eta = v_x / ee
            B = {n: B[n] * ee for n in B}
            M = {n: M[n] * ee for n in M}
        return A, B, M, mut / mu


class KESystem(sem.System):
    def __init__(self, prob, n, P):
        super().__init__(prob, n, P)
        if prob.sink:
            nn = self.nn
            top = nn - 1
            self.bc.append((self.F.index("lk") * nn + top,
                            lambda g: np.log(prob.kap_inf / prob.sfun(1.0, g["ee"])[0] ** 2)))
            self.bc.append((self.F.index("le") * nn + top,
                            lambda g: np.log(CMU * prob.kap_inf * W_INF / prob.sfun(1.0, g["ee"])[0])))
            self.bcdofs = np.array([b[0] for b in self.bc], dtype=int)

    def field(self, U, f):
        i = self.F.index(f)
        return U[i * self.nn:(i + 1) * self.nn]

    def linear_solve(self, J, R, active):
        if not (np.isfinite(J.data).all() and np.isfinite(R).all()):
            raise RuntimeError("non-finite system")
        return super().linear_solve(J, R, active)

    def project_gradient(self, U):
        act = np.zeros(self.N, bool)
        i = self.F.index("g")
        act[i * self.nn:(i + 1) * self.nn] = True
        R, J, _ = self.assemble(U, None)
        return U + self.linear_solve(J, R, act)

    def initial(self):
        p, m = self.p, self.mesh
        nn = self.nn
        U = np.zeros(self.N)
        for i, n in enumerate(p.gnames):
            U[self.nf * nn + i] = p.glob[n]
        g = self.split(U)[1]
        y = m.nodes
        u = self.field(U, "u")
        ut, nu = p.ut0, p.nu
        if p.sink:
            eta = y * g["ee"]
            d, L = eta, p.c["delta"]
            u[:] = np.clip(eta / L, 0, 1) ** (1 / 7)
        else:
            d, L = p.dist(y), p.L
        d1 = nu / (0.41 * ut)                     # where the mixing-length nu_t equals nu
        dd = np.maximum(d, d1)
        nut = p.start_mult * np.minimum(0.41 * ut * dd, 0.09 * ut * L)
        k = ut ** 2 / 0.3 * np.minimum(1, (d / d1) ** 2)
        k1 = ut ** 2 / 0.3
        eps = np.where(d >= d1, CMU * k ** 2 / nut, CMU * k1 ** 2 / (p.start_mult * 0.41 * ut * d1) * d / d1)
        s, ds = p.sfun(y, g.get("ee"))
        small = s < 1e-12
        sdiv = np.where(small, 1.0, s)
        # at a wall: k = (ut^2/0.3) (s/d1)^2, eps linear
        lk = np.where(small, np.log(k1 / d1 ** 2), np.log(np.maximum(k, 1e-300) / sdiv ** 2))
        le = np.where(small, np.log(CMU * k1 ** 2 / (p.start_mult * 0.41 * ut * d1) / d1),
                      np.log(np.maximum(eps, 1e-300) / sdiv))
        if p.sink:
            blend = np.clip((1.5 * p.c["delta"] - d) / (0.7 * p.c["delta"]), 0, 1)
            kk = np.maximum(np.where(small, 0, k) * blend, p.kap_inf)
            om = np.where(small, 1.0, eps / np.maximum(CMU * k, 1e-300))
            om = om * blend + W_INF * (1 - blend)
            lk = np.where(small, lk, np.log(kk / sdiv ** 2))
            le = np.where(small, le, np.log(CMU * kk * om / sdiv))
        self.field(U, "lk")[:] = lk
        self.field(U, "le")[:] = le
        if p.flow == "cp_cheng":  # the flow-rate constraint has zero gradient at u = 0
            u[:] = y * (2 - y / 2) / 1.5
        if "th" in self.F:
            self.field(U, "th")[:] = 1.0
        for dof, fn in self.bc:
            U[dof] = fn(g)
        U = self.project_gradient(U)
        # momentum with the guessed eddy viscosity
        act = np.zeros(self.N, bool)
        act[:nn] = True
        if "G" in p.gnames:
            act[self.nf * nn + p.gnames.index("G")] = True
        for it in range(30 if p.sink else 1):
            R, J, _ = self.assemble(U, None)
            dU = self.linear_solve(J, R, act)
            if not p.sink:
                U = U + dU
            else:
                U = U + min(1.0, 0.5 / max(np.abs(dU[:nn]).max(), 1e-12)) * dU
                if np.abs(dU[:nn]).max() < 1e-8:
                    break
        return self.project_gradient(U)

    def bounds(self, U):
        """sink layer, outer part: lower bounds on lk and le far below the floors of the equations (a hundredth of the
        k floor and of the omega floor), a guard of the iteration only: without it a single node can run towards k = 0,
        where the Jacobian is degenerate and nu_t spurious. guard_active counts the nodes left on a bound"""
        p = self.p
        if not p.sink:
            return None
        x = self.mesh.nodes
        outer = x > 1.001 * p.outer_from
        s, _ = p.sfun(x[outer], U[self.nf * self.nn + p.gnames.index("ee")])
        kl = 1e-2 * min(p.kap_inf, p.k_floor)
        return outer, {"lk": np.log(kl / s ** 2), "le": np.log(CMU * kl * p.w_floor / s)}

    def guard_active(self, U):
        b = self.bounds(U)
        if b is None:
            return 0
        outer, low = b
        return int(sum(np.sum(self.field(U, f)[outer] <= lo + 1e-6) for f, lo in low.items()))

    def step_factor(self, U, dU):
        nn = self.nn
        alpha = 1.0
        b = self.bounds(U)
        if b is not None:
            outer, low = b
            for f, lo in low.items():
                u, d = self.field(U, f), self.field(dU, f)
                d[outer] = np.maximum(d[outer], lo - u[outer])
        for f in self.F:
            u, d = self.field(U, f), self.field(dU, f)
            amax = np.abs(d).max()
            if amax == 0:
                continue
            if f in ("lk", "le"):
                lim = 1.0 / amax
            elif f == "th":
                lim = 0.3 / amax
            elif f == "F":
                lim = 0.5 * max(np.abs(u).max(), 0.05) / amax
            else:
                lim = 0.5 * max(np.abs(u).max(), 0.05) / amax
            alpha = min(alpha, lim)
        for i, n in enumerate(self.p.gnames):
            j = self.nf * nn + i
            if n in ("p", "ee") and dU[j] != 0:
                alpha = min(alpha, 0.2 * abs(U[j]) / abs(dU[j]))
        return alpha

    def update_norm(self, U, dU):
        r = 0.0
        for f in self.F:
            u, d = self.field(U, f), self.field(dU, f)
            scale = 1.0 if f in ("lk", "le", "th") else max(np.abs(u).max(), 1e-12)
            r = max(r, np.abs(d).max() / scale)
        for i in range(self.ng):
            j = self.nf * self.nn + i
            r = max(r, abs(dU[j]) / max(abs(U[j]), 1e-12))
        return r

    def solve(self, U, dt0=None, maxit=600, tol=1e-9, verbose=False):
        """sink layer: the domain length eta_e = 3 domain eta99 is iterated around the Newton solve"""
        if not self.p.sink:
            return self._newton(U, dt0, maxit, tol, verbose)
        ie = self.nf * self.nn + self.p.gnames.index("ee")
        factor = 3 * self.p.domain
        total = 0
        for outer in range(60):
            U, ok, mr, it = self._newton(U, dt0, maxit, tol, verbose)
            total += it
            if not ok:
                return U, False, mr, total
            fac = factor * self.eta99(U)
            if abs(fac - 1) < 1e-8:
                return U, True, mr, total
            old = U.copy()
            x = np.minimum(self.mesh.nodes * fac, 1.0)
            for i in range(self.nf):
                U[i * self.nn:(i + 1) * self.nn] = self.mesh.eval(old[i * self.nn:(i + 1) * self.nn], x)
            U[ie] = old[ie] * fac
            g = self.split(U)[1]
            for dof, fn in self.bc:
                U[dof] = fn(g)
            dt0 = 1e3 * self.p.c["delta"]
        return U, False, mr, total


def settled(out, change, ok, mr):
    return bool(ok and change < 2e-4 and mr >= 1.0)


def big_step(prob):
    return 1e8 * (prob.c["delta"] if prob.sink else prob.L / prob.ut0)


def refine(case, levels, P, tol, verbose, pkw, warm=None):
    prev = None
    src = warm  # (system, U)
    hist = []
    change = np.inf
    for n in levels:
        prob = KEProblem(case, **pkw)
        S = KESystem(prob, n, P)
        if src is None:
            U, ok, mr, it = S.solve(S.initial(), verbose=verbose, maxit=3000)
        else:
            U, ok, mr, it = S.solve(sem.transfer(src[0], src[1], S), dt0=big_step(prob), verbose=verbose, maxit=1500)
        src = (S, U)
        out = sem.outputs(S, U)
        hist.append((n, out, bool(ok), int(it)))
        if len(hist) > 1 and not ok and not hist[-2][2]:
            break      # two meshes in a row without a converged iteration: unconverged
        if verbose:
            print(f"  n={n} ok={ok} it={it} mut/mu={mr:.3g} {out}", flush=True)
        if prev is not None:
            change = sem.change_between(out, prev)
            if ok and change < tol:
                break
        prev = out
    return dict(out=out, change=float(change), ok=bool(ok), mr=float(mr), S=src[0], U=src[1], hist=hist)


def solve_sink(case, levels, P, tol, verbose, mult):
    """SPEC's ambient sequence kap_inf = 2.25e-7, /10, ... at the second level, then refinement and the doubled
    domain. The first solve is entered through larger floors, stepped down to the page's (solutions only at the
    page's floors are used): from the SPEC fields Newton does not converge with the floors at their final size"""
    kap = 2.25e-7
    pkw = dict(start_mult=mult, kap_inf=kap)
    src = None
    for kf, wf in ((2.25e-7, 1.0), (1e-8, 0.1), (1e-9, 1e-2), (1e-10, 1e-3), (1e-11, 1e-5),
                   (SINK_K_FLOOR, sem.SINK_OMEGA_FLOOR)):
        prob = KEProblem(case, **pkw)
        prob.k_floor, prob.w_floor = kf, wf
        S = KESystem(prob, levels[0], P)
        if src is None:
            U, ok, mr, it = S.solve(S.initial(), verbose=verbose, maxit=1000)
        else:
            U, ok, mr, it = S.solve(sem.transfer(src[0], src[1], S), dt0=1.0, verbose=verbose, maxit=600)
        src = (S, U)
    first = refine(case, levels[1:2], P, tol, verbose, pkw, warm=src)
    src, prev = (first["S"], first["U"]), first["out"]
    trail = [(kap, prev, first["ok"])]
    kap_change = np.inf
    for red in range(10):
        kap /= 10
        r = refine(case, levels[1:2], P, tol, verbose, dict(pkw, kap_inf=kap), warm=src)
        src = (r["S"], r["U"])
        trail.append((kap, r["out"], r["ok"]))
        kap_change = sem.change_between(r["out"], prev)
        prev = r["out"]
        if r["ok"] and kap_change < 2e-5:
            break
    res = refine(case, levels, P, tol, verbose, dict(pkw, kap_inf=kap), warm=src)
    wide = refine(case, levels[1:3], P, tol, verbose, dict(pkw, kap_inf=kap, domain=2.0),
                  warm=(res["S"], res["U"]))
    res.update(kap_inf=kap, kap_change=float(kap_change), kap_trail=trail,
               domain_change=float(sem.change_between(wide["out"], res["out"])), domain_ok=wide["ok"])
    return res


def solve(case, model="ke", P=None, levels=None, tol=2e-5, verbose=False, starts=STARTS):
    """the two SPEC starts (nu_t and ten times it) are both solved; a third (a tenth) only if one does not settle.
    The first settled one is returned; any other settled value more than 0.1 % away is listed in other_states."""
    if model != "ke":
        raise ValueError("this code has the model 'ke' only")
    fl = case["flow"]
    if fl.startswith("rough"):
        return {"status": "cannot run", "converged": False, "settled": False}
    sink = fl == "sink"
    if P is None:
        P = 4 if sink else 5
    if levels is None:
        levels = [24, 48, 96, 192] if sink else [20, 40, 80, 160]
    tried = []
    for i, mult in enumerate(starts):
        if i >= 2 and all(t[2] for t in tried):
            break
        try:
            if sink:
                r = solve_sink(case, levels, P, tol, verbose, mult)
                good = settled(r["out"], r["change"], r["ok"], r["mr"]) and r["kap_change"] < 2e-4 \
                    and r["domain_ok"] and r["domain_change"] < 2e-4
            else:
                r = refine(case, levels, P, tol, verbose, dict(start_mult=mult))
                good = settled(r["out"], r["change"], r["ok"], r["mr"])
        except (RuntimeError, FloatingPointError, np.linalg.LinAlgError) as exc:
            r, good = {"error": repr(exc)}, False
        tried.append((mult, r, good))
    done = [t for t in tried if "out" in t[1]]
    if not done:
        return {"converged": False, "settled": False, "error": tried[0][1]["error"]}
    mult, r, good = next((t for t in tried if t[2]), done[0])
    res = dict(r["out"])
    res.update(converged=r["ok"], change=r["change"], settled=bool(good), max_mut_ratio=r["mr"],
               elements=int(r["hist"][-1][0]), start=mult,
               starts={m: (bool(g), t.get("mr", 0.0), t.get("out")) for m, t, g in tried},
               other_states=[(m, t["out"]) for m, t, g in tried if g and m != mult and
                             any(abs(t["out"][k] / r["out"][k] - 1) > 1e-3 for k in r["out"])])
    for key in ("kap_inf", "kap_change", "domain_change"):
        if key in r:
            res[key] = r[key]
    return res


# --------------------------------------------------------------------------- free mixing layer
RATIO = 0.3
K_FLOOR, E_FLOOR, W_FLOOR = 0.5, 0.5, 0.3   # guards, as fractions of the edge k, eps and eps/k


class MixProblem:
    """similarity mixing layer on eta in (-half, half); fields f (named u), F, k, e (= eps)"""
    model, sink, comp, ks, m, azim = "ke", False, False, 0.0, 0, False

    def __init__(self, half, nte, om_e, r=RATIO, start_mult=1.0):
        self.half, self.r, self.start_mult = half, r, start_mult
        self.om_e = om_e
        self.ke = nte * om_e
        self.ee = CMU * self.ke * om_e
        self.fields = ["u", "F", "k", "e"]
        self.gnames, self.glob = [], {}
        self.walls = (False, False)
        self.nu = 1.0
        self.c, self.L, self.ut0 = {}, 1.0, 1.0

    def mesh(self, n, P):
        return sem.Mesh(np.linspace(-self.half, self.half, 2 * n + 1), P)

    def guarded(self, k, e):
        """k and eps as they enter the coefficients. The floors lie below the edge values and keep nu_t = Cmu k^2/eps
        finite where a discrete overshoot would take eps to zero; guard_active counts the points they act on"""
        kp = sem.cmax(k, K_FLOOR * self.ke)
        ep = sem.cmax(e, sem.cmax(E_FLOOR * self.ee, W_FLOOR * kp * self.ee / self.ke))
        return kp, ep

    def point(self, y, v, dv, g):
        f, F, k, e = v["u"], v["F"], v["k"], v["e"]
        df, dk, de = dv["u"], dv["k"], dv["e"]
        kp, ep = self.guarded(k, e)
        nt = CMU * kp * kp / ep
        A, B, M = {}, {}, {}
        A["u"], B["u"], M["u"] = -nt * df, F * df, 1.0 + 0 * f
        A["F"], B["F"], M["F"] = dv["F"] - f, 0 * f, 0 * f
        A["k"] = -nt / SK * dk
        B["k"] = F * dk + nt * df * df - e
        M["k"] = 1.0 + 0 * f
        A["e"] = -nt / SE * de
        B["e"] = F * de + f * e + C1 * CMU * kp * df * df - C2 * ep * e / kp
        M["e"] = 1.0 + 0 * f
        return A, B, M, nt


class MixSystem(KESystem):
    def __init__(self, prob, n, P):
        self.p = prob
        mesh = self.mesh = prob.mesh(n, P)
        self.F = prob.fields
        self.nf, self.nn, self.ng = 4, mesh.nn, 0
        self.N = self.nf * self.nn
        self.cons = []
        conn = mesh.conn
        nl = mesh.P + 1
        self.rows = np.repeat(conn, nl, axis=1).ravel()
        self.cols = np.tile(conn, (1, nl)).ravel()
        nn = self.nn
        mid = (mesh.nn - 1) // 2
        U1, U2 = 1 / (1 - prob.r), prob.r / (1 - prob.r)
        self.bc = [(0, lambda g: U2), (nn - 1, lambda g: U1), (nn + mid, lambda g: 0.0)]
        for end in (0, nn - 1):
            self.bc.append((2 * nn + end, lambda g: prob.ke))
            self.bc.append((3 * nn + end, lambda g: prob.ee))
        self.bcdofs = np.array([b[0] for b in self.bc], dtype=int)

    def bounds(self, U):
        return None

    def guard_active(self, U):
        val, _, _ = self.quad(U)
        kp, ep = self.p.guarded(val["k"], val["e"])
        return int(np.sum((kp > val["k"]) | (ep > val["e"])))

    def step_factor(self, U, dU):
        alpha = 1.0
        for f in self.F:
            u, d = self.field(U, f), self.field(dU, f)
            amax = np.abs(d).max()
            if amax == 0:
                continue
            if f in ("k", "e"):
                top = np.abs(u).max()
                allow = np.maximum(0.7 * np.abs(u), 0.03 * top)
                lim = 1 / max(np.where(d < 0, -d / allow, 0).max(), d.max() / (0.5 * top), 1e-30)
            else:
                lim = 0.5 * max(np.abs(u).max(), 0.05) / amax
            alpha = min(alpha, lim)
        return alpha

    def update_norm(self, U, dU):
        return max(np.abs(self.field(dU, f)).max() / max(np.abs(self.field(U, f)).max(), 1e-12) for f in self.F)

    def initial(self):
        """SPEC start: f, and nu_t = 0.02 U_s L0 (times start_mult), k = (0.1 U_s)^2 inside |eta| < 2 L0"""
        p, y = self.p, self.mesh.nodes
        L0 = 0.1
        U = np.zeros(self.N)
        f = p.r / (1 - p.r) + 0.5 * (1 + np.vectorize(math.erf)(1.8124 * y / L0))
        k, nt = 0.01, p.start_mult * 0.02 * L0
        inside = 0.5 * (1 - np.tanh((np.abs(y) - 2 * L0) / (0.2 * L0)))
        self.field(U, "u")[:] = f
        F = np.concatenate([[0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(y))])
        self.field(U, "F")[:] = F - F[(self.nn - 1) // 2]
        self.field(U, "k")[:] = k ** inside * p.ke ** (1 - inside)
        self.field(U, "e")[:] = (CMU * k * k / nt) ** inside * p.ee ** (1 - inside)
        for dof, fn in self.bc:
            U[dof] = fn({})
        return U


def crossing(S, U, level, last=False):
    """eta at which f = level"""
    f, y = S.field(U, "u"), S.mesh.nodes
    idx = np.flatnonzero((f[:-1] - level) * (f[1:] - level) <= 0)
    i = idx[-1] if last else idx[0]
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


def mix_measures(S, U):
    r = S.p.r
    U2 = r / (1 - r)
    lo, hi = crossing(S, U, U2 + 0.1), crossing(S, U, U2 + 0.9)
    one = max(abs(crossing(S, U, U2 + 0.01)), abs(crossing(S, U, U2 + 0.99, last=True)))
    val, _, _ = S.quad(U)
    kp, ep = S.p.guarded(val["k"], val["e"])
    return dict(S=float((1 + r) / (2 * (1 - r)) * (hi - lo)), width=float(hi - lo), one=float(one),
                nt_max=float(np.max(CMU * kp * kp / ep)))


def mix_solve(src, half, amb, n, P, mult, verbose, depth=0):
    """solve at half width `half` and ambient amb = (nu_t,e, omega_e), from src = (system, U). If Newton fails, the
    ambient is approached from the source's in two geometric halves (up to 2^4 pieces)"""
    prob = MixProblem(half, amb[0], amb[1], start_mult=mult)
    S = MixSystem(prob, n, P)
    if src is None:
        U0 = S.initial()
        dt0 = 0.05
    else:
        S0, U = src
        x = np.clip(S.mesh.nodes, S0.mesh.nodes[0], S0.mesh.nodes[-1])
        U0 = np.concatenate([S0.mesh.eval(S0.field(U, f), x) for f in S0.F])
        F, u = U0[S.nn:2 * S.nn], U0[:S.nn]
        F += u * (S.mesh.nodes - x)          # F stays linear outside the old domain
        for dof, fn in S.bc:
            U0[dof] = fn({})
        dt0 = 10.0
    # a large pseudo-time step first; after a mesh change the interpolated front may need a small one
    for first, maxit in ((dt0, 300),) if src is None else ((10.0, 100), (0.3, 600), (0.01, 2000)):
        U, ok, mr, it = S._newton(U0.copy(), first, maxit, 1e-9, verbose)
        if ok:
            break
    if not ok and src is not None and depth < 4:
        old = (src[0].p.ke / src[0].p.om_e, src[0].p.om_e)
        mid = (np.sqrt(old[0] * amb[0]), np.sqrt(old[1] * amb[1]))
        Sm, Um, okm = mix_solve(src, half, mid, n, P, mult, verbose, depth + 1)
        if okm:
            return mix_solve((Sm, Um), half, amb, n, P, mult, verbose, depth + 1)
    return S, U, bool(ok)


def enter(half, amb, n, P, mult, steps, verbose):
    """continuation in the ambient from (nu_t,e = 0.1 nu_t of the start, omega_e = 10) to amb = (nu_t,e, omega_e),
    in equal geometric steps; returns (last converged (system, U) or None, reached amb)"""
    a = (0.1 * 0.02 * 0.1, 10.0)
    src = None
    for x in np.linspace(0, 1, steps):
        here = (a[0] ** (1 - x) * amb[0] ** x, a[1] ** (1 - x) * amb[1] ** x)
        S, U, ok = mix_solve(src, half, here, n, P, mult, verbose)
        if not ok:
            return src, False
        src = (S, U)
    return src, True


def solve_free(n=120, P=3, tol=1e-4, verbose=False, starts=(1.0, 10.0)):
    """S of the mixing layer r = 0.3, SPEC section 4 'Free shear'; n = elements per half domain.
    Level 0 is entered from a larger ambient (nu_t,e = 0.1 nu_t, omega_e = 10) in five geometric steps."""
    results = []
    for mult in starts:
        half, width, ntmax = 0.25, 0.08, 0.001

        def ambient(j, width, ntmax):
            return 10.0 ** -(3 + j) * ntmax, 10.0 ** -(2 + j) / width

        nt0 = 0.02 * 0.1
        src = None
        for x in np.linspace(0, 1, 6):
            a, b = (0.1 * nt0, 10.0), ambient(0, width, ntmax)
            amb = (a[0] ** (1 - x) * b[0] ** x, a[1] ** (1 - x) * b[1] ** x)
            S, U, ok = mix_solve(src, half, amb, n, P, mult, verbose)
            q = mix_measures(S, U)
            if verbose:
                print("  entry", x, ok, q, flush=True)
            if not ok:
                break
            src = (S, U)
            if x == 0:
                width, ntmax = q["width"], q["nt_max"]
        trail = []
        # level 0, with the domain at 3 times the 1 % distance
        for it in range(25):
            S, U, ok = mix_solve(src, half, ambient(0, width, ntmax), n, P, mult, verbose)
            q = mix_measures(S, U)
            if verbose:
                print("  level0", it, half, ok, q, flush=True)
            if not ok:
                break
            src = (S, U)
            new_half = 3 * q["one"]
            moved = max(abs(new_half / half - 1), abs(q["width"] / width - 1), abs(q["nt_max"] / ntmax - 1))
            half, width, ntmax = new_half, q["width"], q["nt_max"]
            if moved < 1e-4:
                break
        prev = q["S"]
        level_change, domain_change, j = np.inf, np.inf, 0
        trail.append((0, half, q["S"], ok))
        for j in range(1, 9):
            S, U, ok = mix_solve(src, half, ambient(j, width, ntmax), n, P, mult, verbose)
            q = mix_measures(S, U)
            trail.append((j, half, q["S"], ok))
            if verbose:
                print("  level", j, ok, q, flush=True)
            if not ok:
                break
            src = (S, U)
            width, ntmax = q["width"], q["nt_max"]
            level_change = abs(q["S"] / prev - 1)
            prev = q["S"]
            if level_change < tol:
                break
        amb = (src[0].p.ke / src[0].p.om_e, src[0].p.om_e)     # the last converged level
        level = j if ok else j - 1
        m = n
        for doubling in range(1, 4):
            S2, U2, ok2 = mix_solve(src, 2 * half, amb, 2 * m, P, mult, verbose)
            q2 = mix_measures(S2, U2)
            domain_change = abs(q2["S"] / prev - 1)
            trail.append((level, 2 * half, q2["S"], ok2))
            if verbose:
                print("  domain", ok2, q2, flush=True)
            if ok2 and domain_change < tol:
                break
            if not ok2:
                break
            half, src, prev, m = 2 * half, (S2, U2), q2["S"], 2 * m
        # refinement at the last level and domain
        # refinement check: the mesh with half the elements, on its own path from the larger ambient (a solution
        # interpolated between meshes is a poor start at the edge of the turbulent region). S does not depend on the
        # ambient at this level, so the last converged step counts if it is at or below the level-0 ambient
        coarse, reached = enter(half, amb, m // 2, P, mult, 11, verbose)
        change, coarse_s, coarse_nte = np.inf, None, None
        if coarse is not None:
            coarse_nte = coarse[0].p.ke / coarse[0].p.om_e
            if coarse_nte <= 1.05 * ambient(0, width, ntmax)[0]:
                coarse_s = mix_measures(*coarse)["S"]
                change = abs(coarse_s / prev - 1)
        last = prev
        ok3 = bool(np.isfinite(change))
        q = mix_measures(*src)
        laminar = q["nt_max"] / q["width"] < 1e-4
        good = bool(ok3 and level_change < tol and domain_change < tol and change < 2e-4 and not laminar)
        results.append(dict(S=last, settled=good, converged=bool(ok3), change=float(change), level=level,
                            level_change=float(level_change), domain_change=float(domain_change),
                            half=float(half), elements=2 * m, degree=P, coarse_S=coarse_s, coarse_nte=coarse_nte,
                            coarse_reached=bool(reached), nte=float(amb[0]), nt_max_over_width=q["nt_max"] / q["width"],
                            guard_points=src[0].guard_active(src[1]), start=mult, trail=trail))
    res = dict(results[0])
    res["starts"] = {t["start"]: (t["settled"], t["S"]) for t in results}
    res["settled"] = bool(all(t["settled"] for t in results) and
                          max(abs(t["S"] / res["S"] - 1) for t in results) < 2e-4)
    return res
