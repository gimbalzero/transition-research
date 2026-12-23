"""SSG/LRR-omega on the sink flow, the supersonic channel and pipe, and the free shear layers.

Equations: reports/turbmom_ops/b1d/baseline_rsm.md sections 3, 6, 9. Nothing tuned. Components: 1 streamwise, 2 across
the layer, 3 spanwise or azimuthal. The model has its exact production; `shear_only` gives the variant that is printed
beside and never scored.

OUTPUT RULE for free shear (b1d/solver_verification_plan.md): no script prints or logs S, a width, or anything S can
be read from.
"""
import numpy as np
from scipy.sparse import csc_matrix, diags
from scipy.sparse.linalg import splu

from .b1d_rsm import centres, faces
from .b1d_ssglrr import CMU, COEF, TINY, stretch_for

GAMMA = 1.4
PR_T = 0.9
SUTH = 0.41


def blended(F1):
    return {key: F1 * v[0] + (1 - F1) * v[1] for key, v in COEF.items()}


def tensor(r11, r22, r33, r12):
    R = np.zeros((r11.size, 3, 3))
    R[:, 0, 0], R[:, 1, 1], R[:, 2, 2] = r11, r22, r33
    R[:, 0, 1] = R[:, 1, 0] = r12
    return R


def local_terms(R, k, omega, dudn, e1, e2, e3, co):
    """(production + pressure-strain - dissipation, P) for the mean velocity gradient [[e1, dudn, 0], [0, e2, 0],
    [0, 0, e3]], trace-free."""
    n = k.size
    G = np.zeros((n, 3, 3))
    G[:, 0, 0], G[:, 1, 1], G[:, 2, 2], G[:, 0, 1] = e1, e2, e3, dudn
    Pij = -(R @ np.swapaxes(G, 1, 2) + G @ np.swapaxes(R, 1, 2))
    P = 0.5 * np.trace(Pij, axis1=1, axis2=2)
    S = 0.5 * (G + np.swapaxes(G, 1, 2))
    W = 0.5 * (G - np.swapaxes(G, 1, 2))
    eye = np.eye(3)
    a = R / np.maximum(k, TINY)[:, None, None] - (2.0 / 3.0) * eye
    eps = CMU * k * omega
    aa = a @ a
    aS = a @ S
    aW = a @ np.swapaxes(W, 1, 2)
    II = np.trace(aa, axis1=1, axis2=2)

    def col(v):
        return (v * np.ones(n))[:, None, None]

    Pi = (-col(co["c1"] * eps + co["c1s"] * P) * a + col(co["c2"] * eps) * (aa - col(II / 3) * eye)
          + col((co["c3"] - co["c3s"] * np.sqrt(np.maximum(II, 0.0) + TINY)) * k) * S
          + col(co["c4"] * k) * (aS + np.swapaxes(aS, 1, 2)
                                 - col((2.0 / 3.0) * np.trace(aS, axis1=1, axis2=2)) * eye)
          + col(co["c5"] * k) * (aW + np.swapaxes(aW, 1, 2)))
    return Pij + Pi - col((2.0 / 3.0) * eps) * eye, P


class Problem:
    """n cells by NV unknowns, plus `g` global unknowns closed by as many constraints. Newton with a pseudo-time step;
    block pentadiagonal Jacobian by coloured differences, bordered."""
    NV = 0

    def __init__(self, n):
        self.n = n
        self.g = np.zeros(0)

    def residual(self, q):
        raise NotImplementedError

    def constraints(self, q):
        return np.zeros(0)

    def scale(self, q):
        raise NotImplementedError

    def limit(self, new, q):
        return new

    def jacobian(self, q, r0, sc):
        n, nv = self.n, self.NV
        h = 1e-7 * np.maximum(np.abs(q), sc)
        data = np.zeros((n, 5, nv, nv))
        for color in range(5):
            cells = np.arange(color, n, 5)
            for v in range(nv):
                p = q.copy()
                p[cells, v] += h[cells, v]
                dr = self.residual(p) - r0
                for off in (-2, -1, 0, 1, 2):
                    rows = cells - off
                    ok = (rows >= 0) & (rows < n)
                    data[rows[ok], off + 2, :, v] = dr[rows[ok]] / h[cells[ok], v][:, None]
        i = np.arange(n)[:, None, None, None]
        off = np.arange(-2, 3)[None, :, None, None]
        rows = np.broadcast_to(i * nv + np.arange(nv)[None, None, :, None], data.shape)
        cols = np.broadcast_to((i + off) * nv + np.arange(nv)[None, None, None, :], data.shape)
        ok = (cols >= 0) & (cols < n * nv) & (data != 0)
        return csc_matrix((data[ok], (rows[ok], cols[ok])), shape=(n * nv, n * nv))

    def borders(self, q, r0, sc):
        """(dR/dg, dC/dq, dC/dg, C)."""
        m = self.g.size
        C0 = self.constraints(q)
        B = np.zeros((q.size, m))
        D = np.zeros((m, m))
        E = np.zeros((m, q.size))
        g0 = self.g.copy()
        for j in range(m):
            h = 1e-7 * max(abs(g0[j]), 1e-3)
            self.g = g0.copy()
            self.g[j] += h
            B[:, j] = ((self.residual(q) - r0) / h).ravel()
            D[:, j] = (self.constraints(q) - C0) / h
        self.g = g0
        if m:
            flat = q.ravel()
            hq = 1e-7 * np.maximum(np.abs(flat), sc.ravel())
            for i in range(flat.size):
                old = flat[i]
                flat[i] = old + hq[i]
                E[:, i] = (self.constraints(q) - C0) / hq[i]
                flat[i] = old
        return B, E, D, C0

    def norm(self, r, q, sc):
        return float(np.sqrt(np.mean((r / (np.abs(q) + sc))**2)))

    def solve(self, q, T=1.0, tol=1e-9, max_iter=800, dt0=0.02, verbose=False):
        """(q, info). T is the flow's time scale (the step is in units of it)."""
        q = np.array(q, float, order="C")
        n, nv = self.n, self.NV
        sc = self.scale(q)
        dt = dt0 * T
        r = self.residual(q)
        rn = self.norm(r, q, sc)
        for it in range(1, max_iter + 1):
            J = self.jacobian(q, r, sc)
            try:
                lu = splu((diags(np.full(n * nv, 1.0 / dt)) - J).tocsc())
            except RuntimeError as exc:
                if "singular" not in str(exc).lower():
                    raise
                dt *= 0.3
                if dt < 1e-12 * T:
                    break
                continue
            dq = lu.solve(r.ravel())
            g_old = self.g.copy()
            dg = np.zeros(g_old.size)
            if g_old.size:
                B, E, D, C0 = self.borders(q, r, sc)
                X = lu.solve(B)
                dg = np.linalg.solve(D + E @ X, -C0 - E @ dq)
                dq = dq + X @ dg
                self.g = g_old + dg
            dq = dq.reshape(n, nv)
            new = self.limit(q + dq, q)
            r_new = self.residual(new)
            rn_new = self.norm(r_new, new, sc)
            if not np.isfinite(rn_new) or rn_new > 3 * rn + 1e-6:
                self.g = g_old
                dt *= 0.3
                if dt < 1e-12 * T:
                    break
                continue
            change = float(np.max(np.abs(dq) / (np.abs(new) + 100 * sc)))
            if g_old.size:
                change = max(change, float(np.max(np.abs(dg) / (np.abs(self.g) + 1e-12))),
                             float(np.max(np.abs(self.constraints(new)))))
            q, r = new, r_new
            if verbose and it % 20 == 0:
                print("  it %3d dt %.1e res %.2e change %.1e" % (it, dt / T, rn_new, change), flush=True)
            if change < tol and dt > 1e4 * T:
                return q, dict(converged=True, iters=it)
            dt = min(dt * min(max(rn / max(rn_new, 1e-300), 1.0) * 1.7, 20.0), 1e12 * T)
            rn = rn_new
        return q, dict(converged=False, iters=it)


def _march(self, q, T=1.0, tol=1e-9, max_iter=1500, dt0=0.01, cap=3.0):
    """Damped pseudo-time march that accepts every step: the path to a state Newton can finish from."""
    q = np.array(q, float, order="C")
    n, nv = self.n, self.NV
    dt = dt0 * T
    for it in range(1, max_iter + 1):
        sc = self.scale(q)
        r = self.residual(q)
        try:
            lu = splu((diags(np.full(n * nv, 1.0 / dt)) - self.jacobian(q, r, sc)).tocsc())
        except RuntimeError as exc:
            if "singular" not in str(exc).lower():
                raise
            dt *= 0.3
            continue
        dq = lu.solve(r.ravel())
        dg = np.zeros(self.g.size)
        if self.g.size:
            B, E, D, C0 = self.borders(q, r, sc)
            X = lu.solve(B)
            dg = np.linalg.solve(D + E @ X, -C0 - E @ dq)
            dq = dq + X @ dg
        dq = dq.reshape(n, nv)
        change = float(np.max(np.abs(dq) / (np.abs(q) + 100 * sc)))
        if not np.isfinite(change):
            dt *= 0.3
            if dt < 1e-12 * T:
                break
            continue
        w = min(1.0, 0.3 / max(change, TINY))
        q = self.limit(q + w * dq, q)
        self.g = self.g + w * dg
        if change < tol and dt > 1e4 * T:
            return q, dict(converged=True, iters=it)
        dt = min(dt * min(max(0.1 / max(change, TINY), 0.7), 3.0), cap * T * max(1.0, (1e-2 / max(change, TINY))**3),
                 1e12 * T)
        dt = max(dt, 1e-4 * T)
    return q, dict(converged=False, iters=max_iter)


def _robust(self, q, tol=1e-9, T=1.0):
    """Newton from q; else march from q and Newton again, with a more cautious march the second time."""
    g0 = self.g.copy()
    out, info = self.solve(q, T=T, tol=tol, max_iter=300)
    if info["converged"]:
        return out, info
    for cap, steps in ((3.0, 600), (0.3, 2000)):
        self.g = g0.copy()
        mq, info = self.march(q, T=T, tol=tol, max_iter=steps, cap=cap)
        if info["converged"]:
            return mq, info
        g1 = self.g.copy()
        out, info = self.solve(mq, T=T, tol=tol, max_iter=300, dt0=0.3)
        if info["converged"]:
            return out, info
        self.g = g1
    return out, info


def _continued(prob, q, tol, nu0):
    """The path for a cold start that fails: a viscosity nu0, solved and halved away to exactly zero."""
    g = prob.g.copy()
    good = q
    for nu in [nu0 * 0.5**k for k in range(10)] + [0.0]:
        prob.nu_path = nu
        g_old = prob.g.copy()
        out, info = prob.robust(good, tol=tol)
        if info["converged"]:
            good = out
        else:
            prob.g = g_old
    prob.nu_path = 0.0
    if not info["converged"]:
        prob.g = g
    return good if info["converged"] else q, info


def free_refine(o, n, tol=1e-9, shear_only=False):
    """The accepted ambient level and domain on n cells per half domain (mixing layers: n cells x 2^doubling), started
    from the coarser solution. (status, S, problem, q). "S" must not be printed."""
    old = o["prob"]
    cells = n * (old.n // o["cells"])
    new = FreeShear(old.flow, cells, o["width"], old.edge, shear_only)
    q = free_move(old, o["q"], new)
    q, info = new.robust(q, tol=tol)
    return ("ok" if info["converged"] else "failed"), (new.measure(q)[0] if info["converged"] else None), new, q


Problem.march = _march
Problem.robust = _robust


class Walled(Problem):
    """Cell-centred grid between a wall at a and, at b, a symmetry plane ("sym"), or prescribed far values ("far"); or
    from a symmetry axis at a to a wall at b."""

    def __init__(self, n, a, b, lo, hi, cyl, stretch):
        super().__init__(n)

        class G:
            pass

        g = G()
        g.a, g.b, g.stretch = a, b, stretch
        g.lo = "wall" if lo == "wall" else "sym"
        g.hi = "wall" if hi == "wall" else "sym"
        self.grid = g
        self.lo, self.hi, self.cyl = lo, hi, cyl
        self.yf, self.yc = faces(g, n), centres(g, n)
        self.dy = np.diff(self.yf)
        self.rf = self.yf if cyl else np.ones(n + 1)
        self.rbar = 0.5 * (self.yf[1:] + self.yf[:-1]) if cyl else np.ones(n)
        lo_x = self.yf[0] if lo == "wall" else 2 * self.yf[0] - self.yc[0]
        hi_x = self.yf[-1] if hi in ("wall", "far") else 2 * self.yf[-1] - self.yc[-1]
        yx = np.concatenate([[lo_x], self.yc, [hi_x]])
        hm, hp = yx[1:-1] - yx[:-2], yx[2:] - yx[1:-1]
        self.gm, self.gp = -hp / (hm * (hm + hp)), hm / (hp * (hm + hp))
        self.g0 = -self.gm - self.gp
        self.t = (self.yf[1:-1] - self.yc[:-1]) / (self.yc[1:] - self.yc[:-1])
        self.dist = self.yc - a if lo == "wall" else b - self.yc

    def ends(self, q, mask_lo, val_lo, mask_hi, val_hi):
        """Ghost points, face gradients and end values; `mask` marks the Dirichlet unknowns of an end."""
        yc, yf = self.yc, self.yf
        x = np.empty((self.n + 2, self.NV))
        x[1:-1] = q
        gf = np.empty((self.n + 1, self.NV))
        gf[1:-1] = (q[1:] - q[:-1]) / (yc[1:] - yc[:-1])[:, None]
        ends = []
        for mask, val, col, i0, i1, face, sign, kind in (
                (mask_lo, val_lo, 0, 0, 1, 0, 1.0, self.lo), (mask_hi, val_hi, -1, -1, -2, -1, -1.0, self.hi)):
            h0, h1 = abs(yc[i0] - yf[face]), abs(yc[i1] - yf[face])
            w = np.where(mask, val, q[i0])
            g = sign * (-(h0 + h1) / (h0 * h1) * w + h1 / (h0 * (h1 - h0)) * q[i0] - h0 / (h1 * (h1 - h0)) * q[i1])
            g = np.where(mask, g, 0.0)
            if kind in ("wall", "far"):
                x[col] = w
            else:
                x[col] = np.where(mask, -q[i0], q[i0])
            gf[face] = g
            ends.append(w)
        return x, gf, ends

    def cell_grad(self, x):
        return self.gm[:, None] * x[:-2] + self.g0[:, None] * x[1:-1] + self.gp[:, None] * x[2:]

    def to_faces(self, v, ends):
        out = np.empty(self.n + 1)
        out[1:-1] = (1 - self.t) * v[:-1] + self.t * v[1:]
        out[0], out[-1] = v[0] if ends[0] is None else ends[0], v[-1] if ends[1] is None else ends[1]
        return out

    def div(self, flux):
        w = self.rf
        return (w[1:] * flux[1:] - w[:-1] * flux[:-1]) / (self.rbar * self.dy)

    def mean_square(self, gf_col):
        t2 = (self.yc - self.yf[:-1]) / self.dy
        return (1 - t2) * gf_col[:-1]**2 + t2 * gf_col[1:]**2

    def face_product(self, a, b):
        w = (self.yc - self.yf[:-1]) / self.dy
        prod = a * b
        return (1 - w) * prod[:-1] + w * prod[1:]

    def blend(self, k, s, kdot, nu, f1_fixed):
        if f1_fixed is not None:
            return blended(np.full(self.n, float(f1_fixed)))
        d = self.dist
        arg = np.maximum(np.sqrt(k) * s**2 / (CMU * d), 500 * nu * s**2 / d**2)
        cd = COEF["sd"][1] * np.maximum(-2 * kdot, 0.0) / s
        with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
            third = np.where(cd > 0, 4 * COEF["sig"][1] * k / (np.maximum(cd, 1e-300) * d**2), np.inf)
        return blended(np.tanh(np.minimum(np.minimum(arg, third), 10.0)**4))


class Sink(Walled):
    """Similarity variables eta = y/x; unknowns f, r11, r22, r33, r12, s."""
    NV = 6
    OUTER = 10.0                        # omega outside, U_e/x
    FLOOR = 1e-7

    def __init__(self, K, n, eta_e, kinf=2.25e-7, shear_only=False, utau=0.05, stretch=None, f1_fixed=None,
                 source=None, far=None, wall=None):
        stretch = stretch or stretch_for(utau * eta_e / K)
        super().__init__(n, 0.0, eta_e, "wall", "far", False, stretch)
        self.K, self.kinf, self.shear_only, self.utau, self.eta_e = K, kinf, shear_only, utau, eta_e
        self.f1_fixed = f1_fixed
        self.src = None if source is None else source(self.yc)
        kk = 2 * kinf / 3
        self.far = np.array([1.0, kk, kk, kk, 0.0, self.OUTER**-0.5]) if far is None else np.asarray(far, float)
        self.wall = np.zeros(6) if wall is None else np.asarray(wall, float)

    def residual(self, q):
        all_ = np.ones(6, bool)
        x, gf, ends = self.ends(q, all_, self.wall, all_, self.far)
        gc = self.cell_grad(x)
        f, r11, r22, r33, r12, s = q.T
        s = np.maximum(np.abs(s), TINY)
        k = np.maximum(0.5 * (r11 + r22 + r33), TINY)
        dkf = 0.5 * (gf[:, 1] + gf[:, 2] + gf[:, 3])
        kdot = self.face_product(dkf, gf[:, 5])
        co = self.blend(k, s, kdot, self.K, self.f1_fixed)
        e = 0.0 * f if self.shear_only else f + self.yc * gc[:, 0]
        src, P = local_terms(tensor(r11, r22, r33, r12), k, s**-2, gc[:, 0], e, -e, 0.0 * e, co)
        res = np.empty_like(q)
        fe = [ends[0], ends[1]]
        r12f = self.to_faces(r12, [fe[0][4], fe[1][4]])
        res[:, 0] = self.div(self.K * gf[:, 0] - r12f) + 1 - f**2
        TRf = self.to_faces(co["d"] / CMU * s**2 * r22,
                            [COEF["d"][0] / CMU * fe[0][5]**2 * fe[0][2], co["d"][-1] / CMU * fe[1][5]**2 * fe[1][2]])
        for col, (i, j) in ((1, (0, 0)), (2, (1, 1)), (3, (2, 2)), (4, (0, 1))):
            res[:, col] = self.div((self.K + TRf) * gf[:, col]) + src[:, i, j] - 2 * f * q[:, col]
        Gam = self.K + co["sig"] * k * s**2
        Gf = self.to_faces(Gam, [self.K, None])
        res[:, 5] = (self.div(Gf * gf[:, 5]) - 3 * Gam * self.mean_square(gf[:, 5]) / s - co["al"] * P * s / (2 * k)
                     + co["be"] / (2 * s) - co["sd"] * s**2 * np.maximum(-kdot, 0.0) + f * s * (1 - self.FLOOR * s**2))
        if self.src is not None:
            res += self.src
        return res

    def scale(self, q):
        u = self.utau
        sc = np.full((self.n, 6), 1e-3 * u**2)
        sc[:, 0] = 1.0
        sc[:, 1:5] = np.maximum(1e-3 * u**2, 0)
        sc[:, 5] = 1e-12
        return sc

    def limit(self, new, q):
        for j in (1, 2, 3):                 # positivity only: a floor would hold the wall cells of fine grids
            new[:, j] = np.maximum(new[:, j], 0.2 * q[:, j])
        new[:, 5] = np.clip(new[:, 5], 0.5 * q[:, 5], 2.0 * q[:, 5])
        lim = np.sqrt(np.abs(new[:, 1] * new[:, 2]))
        new[:, 4] = np.clip(new[:, 4], -lim, lim)
        return new

    def start(self, factor, theta_layer):
        """SPEC section 4: nu_t = factor min(0.41 utau eta, 0.09 utau L), L the layer thickness."""
        eta, ut = self.yc, self.utau
        nut = factor * np.minimum(0.41 * ut * eta, 0.09 * ut * theta_layer)
        nut = np.where(eta < theta_layer, nut, 3 * self.K)
        k = np.full(self.n, ut**2 / 0.3)
        above = nut > self.K
        dk = eta[above].min()
        k = np.where(eta < dk, k * (eta / dk)**2, k)
        out = eta >= theta_layer
        k = np.where(out, self.kinf, k)
        om = np.maximum(k / nut, 6 * self.K / (0.075 * eta**2))
        om = np.where(out, self.OUTER, om)
        q = np.zeros((self.n, 6))
        # a log-law-like profile with the sink's wall friction
        yp = eta * ut / self.K
        up = np.minimum(yp, 2.5 * np.log(1 + 0.4 * yp) + 7.8 * (1 - np.exp(-yp / 11) - yp / 11 * np.exp(-yp / 3)))
        q[:, 0] = np.where(out, 1.0, np.minimum(ut * up, 1.0))
        q[:, 1] = q[:, 2] = q[:, 3] = 2 * k / 3
        du = np.gradient(q[:, 0], eta)
        q[:, 4] = np.clip(-nut * du, -0.6 * k, 0.6 * k)
        q[:, 5] = om**-0.5
        return q

    def outputs(self, q):
        """(Re_theta, H, eta99)."""
        eta = np.concatenate([[0.0], self.yc, [self.eta_e]])
        u = np.concatenate([[0.0], q[:, 0], [1.0]])
        th = float(np.trapezoid(u * (1 - u), eta))
        i = int(np.argmax(u >= 0.99))
        eta99 = float(np.interp(0.99, u[i - 1:i + 1], eta[i - 1:i + 1]))
        return th / self.K, float(np.trapezoid(1 - u, eta)) / th, eta99


def sink_move(old, q, new):
    out = np.stack([np.interp(new.yc, old.yc, q[:, j], right=new.far[j]) for j in range(6)], axis=1)
    low = new.yc < old.yc[0]
    frac = new.yc[low] / old.yc[0]
    out[low, 0] = q[0, 0] * frac
    out[low, 5] = q[0, 5] * frac
    out[low, 1:5] = q[0, 1:5] * (frac**2)[:, None]
    return out


def sink_solve(K, n, factor, delta, shear_only=False, tol=1e-9, kinf=2.25e-7, eta_e=None, q=None, prev=None):
    """(problem, q, converged): the domain at 3 eta99 (settled to 0.1%), one ambient level. A solve that does not
    converge on a domain that is still moving only supplies the next width; the settled domain must converge."""
    eta_e = eta_e or 3 * delta
    converged = False
    for _ in range(12):
        p = Sink(K, n, eta_e, kinf=kinf, shear_only=shear_only)
        q0 = p.start(factor, delta) if q is None else sink_move(prev, q, p)
        q, info = p.solve(q0, tol=tol, max_iter=800 if converged or prev is not None else 200)
        converged = info["converged"]
        prev = p
        want = 3 * p.outputs(q)[2]
        if abs(want / eta_e - 1) < 1e-3:
            return p, q, converged
        eta_e = want
    return p, q, False


def sink_ambient(K, n, factor, delta, shear_only=False, tol=1e-9, limit=2e-4, start=None):
    """SPEC section 4: ambient k reduced tenfold until Re_theta and H stop changing (at most eight times).
    (problem, q, status, ambient level)."""
    kinf = 2.25e-7
    p, q, ok = sink_solve(K, n, factor, delta, shear_only, tol, kinf, *(start or ()))
    if not ok:
        return p, q, "failed", 0
    out = np.array(p.outputs(q)[:2])
    for level in range(1, 9):
        kinf /= 10
        p, q, ok = sink_solve(K, n, factor, delta, shear_only, tol, kinf, p.eta_e, q, p)
        if not ok:
            return p, q, "failed", level
        new = np.array(p.outputs(q)[:2])
        if np.max(np.abs(new / out - 1)) <= limit:
            return p, q, "ok", level
        out = new
    return p, q, "cannot run", 8


class Compressible(Walled):
    """Channel (y from the wall to the centre) or pipe (r from the axis to the wall). Units u_b = rho_b = h = 1,
    theta = T/T_w. Unknowns u, r11, r22, r33, r12, s, theta; globals: the force F and the pressure constant P.
    `stress_pressure` is the printed variant p + rho R_nn (instead of p) in the wall-normal balance."""
    NV = 7

    def __init__(self, Re_b, M, Pr, n, pipe=False, utau=0.06, stretch=None, const_mu=False, stress_pressure=False,
                 f1_fixed=None, source=None, wall=None, shear_only=False):
        stretch = stretch or stretch_for(utau * Re_b / 2)
        lo, hi = ("sym", "wall") if pipe else ("wall", "sym")
        super().__init__(n, 0.0, 1.0, lo, hi, pipe, stretch)
        self.muw, self.M, self.Pr, self.pipe, self.utau = 2.0 / Re_b, M, Pr, pipe, utau
        self.const_mu, self.stress_pressure, self.f1_fixed = const_mu, stress_pressure, f1_fixed
        self.src = None if source is None else source(self.yc)
        self.wall = np.array([0, 0, 0, 0, 0, 0, 1.0]) if wall is None else np.asarray(wall, float)
        self.g = np.array([(2.0 if pipe else 1.0) * utau**2, 1.0])

    def props(self, q):
        th = np.maximum(q[:, 6], 0.05)
        mu = self.muw * np.ones(self.n) if self.const_mu else self.muw * th**1.5 * (1 + SUTH) / (th + SUTH)
        P = self.g[1]
        if not self.stress_pressure:
            return P / th, mu
        gm2 = GAMMA * self.M**2
        rho = P / (th + gm2 * q[:, 2])
        if self.pipe:                               # d(p + rho R_rr)/dr + rho (R_rr - R_tt)/r = 0, from the wall
            for _ in range(3):
                hoop = rho * (q[:, 2] - q[:, 3]) / self.yc
                integral = np.cumsum((hoop * self.dy)[::-1])[::-1] - 0.5 * hoop * self.dy
                rho = (P + gm2 * integral) / (th + gm2 * q[:, 2])
        return rho, mu

    def residual(self, q):
        wall_mask = np.ones(7, bool)
        sym_mask = np.array([False, False, False, False, True, False, False])
        zero = np.zeros(7)
        if self.pipe:
            x, gf, ends = self.ends(q, sym_mask, zero, wall_mask, self.wall)
        else:
            x, gf, ends = self.ends(q, wall_mask, self.wall, sym_mask, zero)
        gc = self.cell_grad(x)
        u, r11, r22, r33, r12, s, th = q.T
        s = np.maximum(np.abs(s), TINY)
        k = np.maximum(0.5 * (r11 + r22 + r33), TINY)
        rho, mu = self.props(q)
        dkf = 0.5 * (gf[:, 1] + gf[:, 2] + gf[:, 3])
        kdot = self.face_product(dkf, gf[:, 5])
        co = self.blend(k, s, kdot, mu / rho, self.f1_fixed)
        src, P = local_terms(tensor(r11, r22, r33, r12), k, s**-2, gc[:, 0], 0 * u, 0 * u, 0 * u, co)
        w = 0 if not self.pipe else 1               # which end is the wall
        i = 0 if w == 0 else -1
        other = -1 if w == 0 else 0

        def faces_of(v, at_wall):
            e = [None, None]
            e[w] = at_wall
            return self.to_faces(v, e)

        muf = faces_of(mu, self.muw if not self.const_mu else self.muw)
        rhof = faces_of(rho, self.g[1] / self.wall[6])
        res = np.empty_like(q)
        r12f = faces_of(r12, ends[w][4])
        if not self.pipe:
            r12f[other] = 0.0
        flux_u = muf * gf[:, 0] - rhof * r12f
        if self.pipe:
            flux_u[0] = 0.0
        res[:, 0] = self.div(flux_u) + self.g[0]
        wv = ends[w]
        TR_wall = COEF["d"][0] / CMU * rhof[i] * wv[5]**2 * wv[2]
        TR = faces_of(co["d"] / CMU * rho * s**2 * r22, TR_wall)
        D = muf + TR
        az = (mu + co["d"] / CMU * rho * s**2 * r33) / self.yc**2 if self.pipe else 0.0
        extra = {1: 0.0, 2: -2 * az * (r22 - r33), 3: 2 * az * (r22 - r33), 4: -az * r12}
        dk_flux = D * dkf
        for col, (a, b) in ((1, (0, 0)), (2, (1, 1)), (3, (2, 2)), (4, (0, 1))):
            flux = D * gf[:, col]
            if self.pipe:
                flux[0] = 0.0
            res[:, col] = self.div(flux) + extra[col] + rho * src[:, a, b]
        Gam = mu + co["sig"] * rho * k * s**2
        Gf = faces_of(Gam, self.muw)
        flux_s = Gf * gf[:, 5]
        if self.pipe:
            flux_s[0] = 0.0
            dk_flux[0] = 0.0
        res[:, 5] = (self.div(flux_s) - 3 * Gam * self.mean_square(gf[:, 5]) / s - co["al"] * rho * P * s / (2 * k)
                     + co["be"] * rho / (2 * s) - co["sd"] * rho * s**2 * np.maximum(-kdot, 0.0))
        heat = mu / self.Pr + rho * k * s**2 / PR_T
        heatf = faces_of(heat, self.muw / self.Pr)
        flux_t = heatf * gf[:, 6]
        if self.pipe:
            flux_t[0] = 0.0
        du = gc[:, 0]
        work = (mu * du - rho * r12) * du
        res[:, 6] = self.div(flux_t) + (GAMMA - 1) * self.M**2 * (self.div(dk_flux) + work)
        if self.src is not None:
            res += self.src
        return res

    def weights(self):
        w = self.dy * self.rbar
        return w / w.sum()

    def constraints(self, q):
        rho, _ = self.props(q)
        w = self.weights()
        return np.array([np.sum(w * rho) - 1.0, np.sum(w * rho * q[:, 0]) - 1.0])

    def scale(self, q):
        sc = np.full((self.n, 7), 1e-3 * self.utau**2)
        sc[:, 0] = 1.0
        sc[:, 5] = 1e-12
        sc[:, 6] = 1.0
        return sc

    def limit(self, new, q):
        for j in (1, 2, 3):
            new[:, j] = np.maximum(new[:, j], 0.2 * q[:, j])
        new[:, 5] = np.clip(new[:, 5], 0.5 * q[:, 5], 2.0 * q[:, 5])
        lim = np.sqrt(np.abs(new[:, 1] * new[:, 2]))
        new[:, 4] = np.clip(new[:, 4], -lim, lim)
        new[:, 6] = np.maximum(new[:, 6], 0.5)
        return new

    def start(self, factor):
        d, ut, nu = self.dist, self.utau, self.muw
        nut = factor * np.minimum(0.41 * ut * d, 0.09 * ut)
        k = np.full(self.n, ut**2 / 0.3)
        above = nut > nu
        dk = d[above].min()
        k = np.where(d < dk, k * (d / dk)**2, k)
        om = np.maximum(k / nut, 6 * nu / (0.075 * d**2))
        yp = d * ut / nu
        up = 2.5 * np.log(1 + 0.4 * yp) + 7.8 * (1 - np.exp(-yp / 11) - yp / 11 * np.exp(-yp / 3))
        q = np.zeros((self.n, 7))
        q[:, 0] = up / np.sum(self.weights() * up)
        q[:, 1] = q[:, 2] = q[:, 3] = 2 * k / 3
        sign = 1.0 if self.pipe else -1.0
        q[:, 4] = sign * np.clip(nut * ut**2 / (nut + nu) * (1 - d) / nut * nut, 0, 0.6 * k)
        q[:, 5] = om**-0.5
        q[:, 6] = 1 + 0.18 * self.M**2 * (1 - (1 - d)**2)
        self.g = np.array([(2.0 if self.pipe else 1.0) * ut**2, float(1.0 / np.sum(self.weights() / q[:, 6]))])
        return q

    def cf(self, q):
        sym_mask = np.array([False, False, False, False, True, False, False])
        zero, wall = np.zeros(7), np.ones(7, bool)
        if self.pipe:
            _, gf, _ = self.ends(q, sym_mask, zero, wall, self.wall)
            return 2 * self.muw * abs(gf[-1, 0])
        _, gf, _ = self.ends(q, wall, self.wall, sym_mask, zero)
        return 2 * self.muw * abs(gf[0, 0])


# ----- free shear layers ----------------------------------------------------------------------------------------------
FREE = {"plane_jet": ("jet", 0, 0.0), "round_jet": ("jet", 1, 0.0), "plane_wake": ("wake", 0, 0.0),
        "round_wake": ("wake", 1, 0.0), "mixing_r03": ("mixing", 0, 0.3), "mixing_r0": ("mixing", 0, 0.0),
        "mixing_r06": ("mixing", 0, 0.6), "mixing_r09": ("mixing", 0, 0.9)}


class FreeShear(Problem):
    """Uniform cells in eta. At cell centres: f, r11, r22, r33, omega; at the upper face of each cell: F and r12 (so that
    the shear stress and the velocity gradient are compact: there is no viscosity to hold odd and even points together).
    Unknown order per cell: f, F, r11, r22, r33, r12, omega. F1 = 0 (no wall). Jets and wakes: half domain from the
    axis; mixing layers: the whole domain, F(0) = 0. `edge` = (omega_e, k_e)."""
    NV = 7

    def __init__(self, flow, n, width, edge, shear_only=False, source=None, values=None):
        n = n + (n % 2)
        super().__init__(n)
        self.flow = flow
        self.kind, self.m, self.r = FREE[flow]
        self.p = (self.m + 1) / 2
        lo = -width if self.kind == "mixing" else 0.0
        self.width, self.h = width, (width - lo) / n
        self.xf = lo + self.h * np.arange(n + 1)
        self.xc = 0.5 * (self.xf[1:] + self.xf[:-1])
        self.edge, self.shear_only = edge, shear_only
        self.lo_f = self.r / (1 - self.r)
        self.hi_f = 1 / (1 - self.r) if self.kind == "mixing" else 0.0
        self.co = blended(0.0)
        self.values = values            # manufactured: callable(eta) -> the seven fields, for the boundary values
        self.src = None if source is None else source(self.xc, self.xf[1:])
        self.g = np.array([1.0]) if self.kind == "wake" else np.zeros(0)
        self.nu_path = 0.0          # a viscosity used on the way only (continuation to 0); the answer has 0

    def edge_state(self):
        we, ke = self.edge
        return 2 * ke / 3, we

    def pad(self, v, lower, upper):
        """Two ghost cells at each end: "even" mirrors; a number is the value on the end face."""
        out = np.empty(self.n + 4)
        out[2:-2] = v
        if lower is None:
            out[1], out[0] = v[0], v[1]
        else:
            out[1], out[0] = (8 * lower - 6 * v[0] + v[1]) / 3, 8 * lower - 9 * v[0] + 2 * v[1]
        out[-2], out[-1] = (8 * upper - 6 * v[-1] + v[-2]) / 3, 8 * upper - 9 * v[-1] + 2 * v[-2]
        return out

    def upwind(self, e, speed):
        """e: values with two ghosts at each end; forward difference where speed > 0."""
        fwd = (-3 * e[2:-2] + 4 * e[3:-1] - e[4:]) / (2 * self.h)
        bwd = (3 * e[2:-2] - 4 * e[1:-3] + e[:-4]) / (2 * self.h)
        return np.where(speed > 0, fwd, bwd)

    def rates(self, eta, f, F, df):
        zero = 0.0 * eta
        if self.shear_only or self.kind == "wake":
            return zero, zero, zero
        if self.kind == "mixing":
            return -eta * df, eta * df, zero
        e1 = -self.p * f - eta * df
        e3 = f - self.p * F / eta**2 if self.m else zero
        return e1, -e1 - e3, e3

    def residual(self, q):
        n, h, m, p = self.n, self.h, self.m, self.p
        mix, jet, wake = self.kind == "mixing", self.kind == "jet", self.kind == "wake"
        xc, xf, co = self.xc, self.xf, self.co
        S = self.g[0] if wake else 0.0
        f, Fu, r11, r22, r33, r12u, om = q.T
        om = np.maximum(om, TINY)
        re, we = self.edge_state()
        lo_vals = [None] * 4 if not mix else [re, re, re, we]
        hi_vals = [re, re, re, we]
        ext_lo, ext_hi = self.values if self.values is not None else (None, None)
        if ext_lo is not None:                              # manufactured: exact end values
            lo_vals = None if not mix else [ext_lo[j] for j in (2, 3, 4, 6)]
            lo_vals = lo_vals or [None] * 4
        if ext_hi is not None:
            hi_vals = [ext_hi[j] for j in (2, 3, 4, 6)]
        p11, p22, p33, pw = (self.pad(v, a, b) for v, a, b in zip((r11, r22, r33, om), lo_vals, hi_vals))
        # ----- face values j = 0..n
        r12 = np.zeros(n + 1)
        r12[1:] = r12u
        r12[-1] = 0.0 if ext_hi is None else ext_hi[5]
        if ext_lo is not None and mix:
            r12[0] = ext_lo[5]

        def face(e):
            return 0.5 * (e[1:-2] + e[2:-1])

        def dface(e):
            return (e[2:-1] - e[1:-2]) / h

        v11, v22, v33, vw = face(p11), face(p22), face(p33), face(pw)
        if ext_hi is None:
            pf = self.pad(f, self.lo_f if mix else None, self.hi_f) if mix else self.pad(f, None, f[-1])
        else:
            pf = self.pad(f, ext_lo[0] if mix else None, ext_hi[0])
        df = dface(pf)
        if not mix:
            df[0], df[-1] = 0.0, 0.0 if ext_hi is None else df[-1]
        ff_ = face(pf)
        F = np.zeros(n + 1)
        F[1:] = Fu
        if mix:
            F[0] = Fu[0] - h * f[0]
        # F at the cell centres, as the F equation integrates it (in a round jet F grows as eta^2 at the axis, where
        # the mean of the two faces is wrong by a factor of two)
        Fc = (F[:-1] + f * (xc**(m + 1) - xf[:-1]**(m + 1)) / (m + 1)) if jet else 0.5 * (F[1:] + F[:-1])
        res = np.empty_like(q)
        # ----- momentum
        vol = (xf[1:]**(m + 1) - xf[:-1]**(m + 1)) / (m + 1)
        if mix:
            flux = -r12 + self.nu_path * df
            res[:, 0] = (flux[1:] - flux[:-1]) / h + Fc * self.upwind(pf, Fc)
        else:
            A = p * F if jet else S * xf**(m + 1)
            carried = np.empty(n + 1)
            carried[1:n - 1] = 1.5 * f[1:n - 1] - 0.5 * f[2:n]
            carried[n - 1] = 0.5 * (f[n - 2] + f[n - 1])
            carried[n] = f[n - 1] if ext_hi is None else ext_hi[0]
            carried[0] = 0.0
            # integrated once from the axis: x^m r12 = A f on every face. It is the equation of the face's r12, and
            # the r12 equation is that of the cell's f: both then push the right way in pseudo-time
            closure = -r12 + self.nu_path * df
            closure[1:] += A[1:] * carried[1:] / xf[1:]**m
        # ----- F
        if wake:
            res[:, 1] = -Fu
        elif mix:
            mid = n // 2
            eq = np.empty(n + 1)
            eq[mid] = -F[mid]
            eq[mid + 1:] = -(F[mid + 1:] - F[mid:-1] - h * f[mid:])
            eq[1:mid] = F[2:mid + 1] - F[1:mid] - h * f[1:mid]
            res[:, 1] = eq[1:]
        else:
            res[:, 1] = -(F[1:] - F[:-1] - vol * f)
        # ----- node quantities
        k = np.maximum(0.5 * (r11 + r22 + r33), TINY)
        rc = 0.5 * (r12[1:] + r12[:-1])
        dfc = 0.5 * (df[1:] + df[:-1])
        e1, e2, e3 = self.rates(xc, f, Fc, dfc)
        src, P = local_terms(tensor(r11, r22, r33, rc), k, om, dfc, e1, e2, e3, co)
        P = P + rc * dfc - 0.5 * (r12[1:] * df[1:] + r12[:-1] * df[:-1])        # mean of the faces' products
        if jet:
            a, ck, cw = p * Fc / xc**m, 2 * p * f, (1 + p) * f
        elif wake:
            a, ck, cw = S * xc, S * 2 * (m + 1) + 0 * xc, S * (m + 2) + 0 * xc
        else:
            a, ck, cw = Fc, 0 * xc, f
        Dc = co["d"] / CMU

        def diffuse(gam_face, e):
            flux = (np.abs(xf)**m if m else 1.0) * (gam_face + self.nu_path) * dface(e)
            if not mix:
                flux[0] = 0.0
            return (flux[1:] - flux[:-1]) / vol

        D = Dc * v22 / np.maximum(vw, TINY)
        az = Dc * r33 / om / xc**2 if m else 0.0 * xc
        extra = {2: 0.0 * xc, 3: -2 * az * (r22 - r33), 4: 2 * az * (r22 - r33)}
        for col, e, (i, j), v in ((2, p11, (0, 0), r11), (3, p22, (1, 1), r22), (4, p33, (2, 2), r33)):
            res[:, col] = diffuse(D, e) + extra[col] + a * self.upwind(e, a) + ck * v + src[:, i, j]
        kp = 0.5 * (p11 + p22 + p33)
        vk = np.maximum(face(kp), TINY)
        cross = dface(kp) * dface(pw)
        if not mix:
            cross[0] = 0.0
        cross = 0.5 * (cross[1:] + cross[:-1])
        res[:, 6] = (diffuse(co["sig"] * vk / np.maximum(vw, TINY), pw) + co["al"] * om * P / k - co["be"] * om**2
                     + co["sd"] * np.maximum(cross, 0.0) / om + a * self.upwind(pw, a) + cw * om)
        # ----- r12 on faces j = 1 .. n-1
        x_ = xf[1:-1]
        ffc, Ff, dff = ff_[1:-1], F[1:-1], df[1:-1]
        R = tensor(v11[1:-1], v22[1:-1], v33[1:-1], r12[1:-1])
        kf = np.maximum(0.5 * (v11 + v22 + v33)[1:-1], TINY)
        e1f, e2f, e3f = self.rates(x_, ffc, Ff, dff)
        srcf, _ = local_terms(R, kf, np.maximum(vw[1:-1], TINY), dff, e1f, e2f, e3f, co)
        Dnode = Dc * r22 / om
        G = (np.abs(xc)**m if m else 1.0) * (Dnode + self.nu_path) * (r12[1:] - r12[:-1]) / h
        d12 = (G[1:] - G[:-1]) / h / (np.abs(x_)**m if m else 1.0)
        a12 = p * Ff / x_**m if jet else (S * x_ if wake else Ff)
        c12 = 2 * p * ffc if jet else (S * 2 * (m + 1) + 0 * x_ if wake else 0 * x_)
        below = -r12[1] if not mix else 3 * r12[0] - 3 * r12[1] + r12[2]                 # odd about the axis
        ext = np.concatenate([[below], r12, [3 * r12[-1] - 3 * r12[-2] + r12[-3]]])              # faces -1 .. n+1
        fwd = (-3 * ext[2:-2] + 4 * ext[3:-1] - ext[4:]) / (2 * h)
        bwd = (3 * ext[2:-2] - 4 * ext[1:-3] + ext[:-4]) / (2 * h)
        d_up = np.where(a12 > 0, fwd, bwd)
        az12 = Dc * (v33 / np.maximum(vw, TINY))[1:-1] * r12[1:-1] / x_**2 if m else 0.0
        shear = d12 - az12 + a12 * d_up + c12 * r12[1:-1] + srcf[:, 0, 1]
        last = (0.0 if ext_hi is None else ext_hi[5]) - r12u[-1]
        if mix:
            res[:-1, 5] = shear
            res[-1, 5] = last
        else:
            res[0, 0] = (1.0 if ext_lo is None else ext_lo[0]) - (9 * f[0] - f[1]) / 8
            res[1:, 0] = shear
            res[:-1, 5] = closure[1:n]
            res[-1, 5] = last
        if self.src is not None:
            res += self.src
        return res

    def constraints(self, q):
        if self.kind != "wake":
            return np.zeros(0)
        x, f = self.xc, q[:, 0]
        j = int(np.clip(np.floor(1.0 / self.h - 0.5), 1, self.n - 2))
        t = (1.0 - x[j]) / self.h
        w = np.array([t * (t - 1) / 2, 1 - t * t, t * (t + 1) / 2])
        return np.array([w @ f[j - 1:j + 2] - 0.5])

    def scale(self, q):
        kmax = max(np.max(q[:, 2] + q[:, 3] + q[:, 4]), 1e-6)
        sc = np.empty((self.n, 7))
        sc[:, 0] = 1.0
        sc[:, 1] = 0.1
        sc[:, 2:6] = 1e-3 * kmax
        sc[:, 6] = self.edge[0]
        return sc

    def limit(self, new, q):
        for j in (2, 3, 4, 6):
            new[:, j] = np.maximum(new[:, j], 0.2 * q[:, j])
        new[:, 6] = np.minimum(new[:, 6], 5 * q[:, 6] + 0.2 * np.max(q[:, 6]))
        up = np.vstack([new[1:], new[-1:]])
        lim = np.sqrt(np.abs((new[:, 2] + up[:, 2]) * (new[:, 3] + up[:, 3]))) / 2      # trial state only: |r12| on a face
        new[:, 5] = np.clip(new[:, 5], -lim, lim)
        return new

    # ----- start, measures -------------------------------------------------------------------------------------------
    def start(self, factor):
        """rows_f7_f5t.md section 3 item 5, stresses from it."""
        mix = self.kind == "mixing"
        L0 = 1.0 if self.kind == "wake" else 0.1
        x, xf = self.xc, self.xf

        def fs(e):
            if mix:
                from math import erf
                return self.lo_f + 0.5 * (1 + np.array([erf(1.8124 * v / L0) for v in e]))
            return np.exp(-np.log(2) * (e / L0)**2)

        re, we = self.edge_state()
        nut = 0.02 * L0 * factor
        inside = np.abs(x) < 2 * L0
        q = np.zeros((self.n, 7))
        q[:, 0] = fs(x)
        vol = (xf[1:]**(self.m + 1) - xf[:-1]**(self.m + 1)) / (self.m + 1)
        F = np.concatenate([[0.0], np.cumsum(q[:, 0] * vol)])
        if mix:
            F -= F[self.n // 2]
        if self.kind != "wake":
            q[:, 1] = F[1:]
        q[:, 2] = q[:, 3] = q[:, 4] = np.where(inside, 2 * 0.01 / 3, re)
        q[:, 6] = np.where(inside, 0.01 / nut, we)
        nu_f = np.where(np.abs(xf) < 2 * L0, nut, 0.0)
        r12 = -nu_f * np.concatenate([[0.0], np.diff(q[:, 0]) / self.h, [0.0]])
        q[:, 5] = r12[1:]
        if self.kind == "wake":
            self.g = np.array([nut * 2 * np.log(2) / L0**2])
        return q

    def measure(self, q):
        """(S, length L, max nu_t). Never printed."""
        f, x = q[:, 0], self.xc
        nut = float(np.max(0.5 * (q[:, 2] + q[:, 3] + q[:, 4]) / q[:, 6]))

        def cross(target, last):
            d = f - target
            idx = np.nonzero(d[:-1] * d[1:] <= 0)[0]
            if not len(idx):
                return float("nan")
            i = idx[-1] if last else idx[0]
            j = min(max(i, 1), len(x) - 2)              # a parabola through three points (linear is not smooth in h)
            c2, c1, c0 = np.polyfit(x[j - 1:j + 2] - x[i], d[j - 1:j + 2], 2)
            roots = [v.real for v in np.roots([c2, c1, c0]) if abs(v.imag) < 1e-12 and -self.h <= v.real <= 2 * self.h]
            if roots:
                return float(x[i] + min(roots, key=lambda v: abs(v - 0.5 * self.h)))
            return float(x[i] - d[i] * (x[i + 1] - x[i]) / (d[i + 1] - d[i]))

        if self.kind == "wake":
            return float(self.g[0]), 1.0, nut
        if self.kind == "jet":
            y = cross(0.5, True)
            return y, y, nut
        w = abs(cross(self.lo_f + 0.1, False) - cross(self.lo_f + 0.9, True))
        return (1 + self.r) / (2 * (1 - self.r)) * w, w, nut

    def one_percent(self, q):
        f, x = q[:, 0], self.xc
        ref = np.where(x < 0, self.lo_f, self.hi_f) if self.kind == "mixing" else 0.0
        away = np.abs(f - ref) > 0.01
        return float(np.max(np.abs(x[away]))) if away.any() else self.width


def free_move(old, q, new):
    re, we = new.edge_state()
    fill = [new.hi_f, None, re, re, re, 0.0, we]
    out = np.empty((new.n, 7))
    for j in range(7):
        xo = old.xf[1:] if j in (1, 5) else old.xc
        xn = new.xf[1:] if j in (1, 5) else new.xc
        out[:, j] = np.interp(xn, xo, q[:, j])
        if fill[j] is not None:
            hi = xn > old.width
            out[hi, j] = fill[j]
            if old.kind == "mixing":
                lo = xn < -old.width
                out[lo, j] = new.lo_f if j == 0 else fill[j]
    if old.kind != "wake":
        vol = (new.xf[1:]**(new.m + 1) - new.xf[:-1]**(new.m + 1)) / (new.m + 1)
        F = np.concatenate([[0.0], np.cumsum(out[:, 0] * vol)])
        if old.kind == "mixing":
            F -= F[new.n // 2]
        out[:, 1] = F[1:]
    new.g = old.g.copy()
    return out


def free_edge(prob, q, level):
    """Ambient values of level j from the current solution (SPEC section 4)."""
    _, L, nut = prob.measure(q)
    we = 10.0**-(2 + level) / L
    return we, 10.0**-(3 + level) * nut * we


def free_run(flow, factor, n=200, limit=2e-4, tol=1e-9, shear_only=False, verbose=False, guess=None):
    """Level 0 with the domain at three times the 1% distance, the ambient sequence, the domain doubled. Returns a dict;
    "S" must not be printed. status: ok, failed (no convergence), cannot run, unconverged (domain), laminar."""
    L0 = 1.0 if FREE[flow][0] == "wake" else 0.1
    width = 6 * L0
    nut0 = 0.02 * L0 * factor
    edge = (1e-2 / L0, 1e-3 * nut0 * 1e-2 / L0)
    prob = FreeShear(flow, n, width, edge, shear_only)
    q = prob.start(factor)
    say = print if verbose else (lambda *a, **k: None)
    out = dict(status="failed", S=None, level=None, stage="level 0", changes=[])
    for trip in range(20):
        q1, info = prob.robust(q, tol=tol)
        if not info["converged"] and trip == 0:
            q1, info = _continued(prob, q, tol, 0.02 * L0)
        q = q1
        say("  level 0 trip", trip, info, flush=True)
        if not info["converged"]:
            return out
        want = 3 * prob.one_percent(q)
        edge = free_edge(prob, q, 0)
        same = abs(want / width - 1) < 0.02
        if not same:
            width = want
        new = FreeShear(flow, n, width, edge, shear_only)
        q, prob = free_move(prob, q, new), new
        if same:
            break
    prev = None
    for level in range(9):
        new = FreeShear(flow, n, width, free_edge(prob, q, level), shear_only)
        q, prob = free_move(prob, q, new), new
        out["stage"] = "ambient %d" % level
        q, info = prob.robust(q, tol=tol)
        if not info["converged"]:
            return out
        s = prob.measure(q)[0]
        if prev is not None:
            out["changes"].append((out["stage"], abs(s / prev - 1)))
            say("  ambient", level, "relative change %.1e" % abs(s / prev - 1), flush=True)
            if abs(s / prev - 1) <= limit:
                break
        prev = s
    else:
        out["status"] = "cannot run"
        return out
    out["level"] = level
    cells = n
    for doubling in range(4):
        new = FreeShear(flow, 2 * cells, 2 * width, prob.edge, shear_only)
        out["stage"] = "domain x%d" % 2**(doubling + 1)
        qn = free_move(prob, q, new)
        qn, info = new.robust(qn, tol=tol)
        if not info["converged"]:
            return out
        sn = new.measure(qn)[0]
        out["changes"].append((out["stage"], abs(sn / s - 1)))
        say("  domain", 2**(doubling + 1), "relative change %.1e" % abs(sn / s - 1), flush=True)
        if abs(sn / s - 1) <= limit:
            break
        cells, width, prob, q, s = 2 * cells, 2 * width, new, qn, sn
    else:
        out["status"] = "unconverged"
        return out
    _, L, nut = prob.measure(q)
    out.update(status="laminar" if nut / L < 1e-4 else "ok", S=prob.measure(q)[0], prob=prob, q=q, width=width,
               cells=n)
    return out
