"""SSG/LRR-RSM-w2012 in similarity forms (free shear layers, sink flow) and in supersonic channel and pipe.

Companion of b1d_ssglrr_tmr.py, same sources: the NASA TMR page's text, b1d/SPEC.md section 4, rows_f7_f5t.md
sections 2 and 4, b1d/solver_equations.md sections 5 and 7.

Similarity forms. Every production term the similarity form keeps is used, in Pi as well (only dV/dx is dropped);
mean momentum keeps the shear stress only; diffusion is across the layer (with the curvature terms of the tensor in
round flows). With m = 1 round, m = 0 plane, p = (m+1)/2, gradients as (U_x, U_y, V_y, V/r) and s = R_xy:
  jet     eta = y/x, R = Us^2 r(eta), om = (Us/x) w
          (-p f - eta f', f', (1-p) f + eta f' + p m F/eta^(m+1), f - p F/eta^2), F = int eta^m f
          conv R = -2p f R - p F R'/eta^m,  conv om = -(1+p) f w - p F w'/eta^m,  s = p F f/eta^m
  wake    eta = y/delta, small deficit: (0, -f', 0, 0)
          conv R = -S (2(m+1) R + eta R'), conv om = -S ((m+2) w + eta w'),  s = -S eta f,  f(1) = 1/2
  mixing  eta = y/x, F' = f, F(0) = 0: (-eta f', f', eta f', 0)
          conv R = -F R', conv om = -f w - F w',  s' = F f'
  sink    eta = y/L, U = Ue f: (f + eta f', f', -(f + eta f'), 0)
          conv R = 2 f R, conv om = 2 f (w - 1e-7),  ((K f' - s))' + 1 - f^2 = 0
Free shear has no wall: d is infinite, so F1 = 0 (all outer coefficients) and nu = 0. The free-shear part is
unfinished and unverified: it has not been made to settle for all five layers, and nothing from it is a result.

Discretisation: unknowns ln k, a_xx, a_yy, ln(om g^2), f, F at nodes and, at faces, a_xy (free shear) or R_xy over a
fixed scale (sink). Convection: second-order upwind differences of k and om (into the ln k and ln om
equations) and of the anisotropies a_ij (the convective part of the a_ij equations); unknowns at faces (g = eta at the sink-flow
wall, 1 in free shear), so that the shear-stress equation sees the compact difference of f. Second order, central.
Pseudo-transient Newton, coloured finite-difference Jacobian.

Supersonic: fully developed, uniform pressure, rho = p/theta, Sutherland mu, uniform force per volume. Stresses are
per unit mass: 0 = rho (P + Pi - eps I) + div[(mu I + D rho R/(Cmu om)) grad R]. Energy (TMR form):
  div[(mu/Pr + mu_t/Pr_t) grad theta] + (gamma-1) M^2 (tau du/dy + (1/2) tr D_ij) = 0,  mu_t = rho k/om,
tau = mu du/dy - rho R_xy the total shear stress.
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

from .b1d_ssglrr_tmr import CMU, IN, OUT, I3, Case, comm

LIMIT = 2e-4          # step-2 limit used for S, Re_theta and H


class NoConvergence(RuntimeError):
    pass


def stencil_jacobian(res, q, nblk, nv, ng, h, rows_g):
    """Coloured finite differences (stencil of two blocks each side), global columns, given global rows."""
    nloc = nblk * nv
    F0 = res(q)
    rows, cols, vals = [], [], []
    for col in range(5):
        nodes = np.arange(col, nblk, 5)
        for v in range(nv):
            qp = q.copy()
            qp[nodes * nv + v] += h[nodes, v]
            dF = (res(qp) - F0)[:nloc].reshape(nblk, nv)
            for off in (-2, -1, 0, 1, 2):
                nb = nodes + off
                ok = (nb >= 0) & (nb < nblk)
                src = nodes[ok]
                rows.append((nb[ok][:, None] * nv + np.arange(nv)).ravel())
                cols.append(np.repeat(src * nv + v, nv))
                vals.append((dF[nb[ok]] / h[src, v][:, None]).ravel())
    for j in range(ng):
        qp = q.copy()
        dg = 1e-7 * max(abs(q[nloc + j]), 1e-6)
        qp[nloc + j] += dg
        dF = (res(qp) - F0) / dg
        nz = np.nonzero(dF)[0]
        nz = nz[nz < nloc]
        rows.append(nz)
        cols.append(np.full(len(nz), nloc + j))
        vals.append(dF[nz])
    for j, row in enumerate(rows_g):          # derivatives of the global residuals
        nz = np.nonzero(row)[0]
        rows.append(np.full(len(nz), nloc + j))
        cols.append(nz)
        vals.append(row[nz])
    rows, cols, vals = map(np.concatenate, (rows, cols, vals))
    keep = vals != 0
    return sp.csc_matrix((vals[keep], (rows[keep], cols[keep])), shape=(nloc + ng, nloc + ng))


def ptc(system, q, cap, tol=1e-8, maxit=4000, dt0=1e-3):
    """Pseudo-transient Newton. system: residual(q), jacobian(q), mass, accept(q, qn), watch(q)."""
    F = system.residual(q)
    dt, hist, old = dt0, 0, None
    M = system.mass
    clip = getattr(system, "clip", None)
    for _ in range(maxit):
        J = system.jacobian(q)
        while True:
            dq = splu((sp.diags(M / dt) - J).tocsc()).solve(F)
            limited = False
            if clip is not None:                    # step limiting instead of refusal
                qn, limited = clip(q, dq)
                ok = np.all(np.isfinite(qn))
            else:
                qn = q + dq
                ok = np.all(np.isfinite(qn)) and system.accept(q, qn)
            if ok:
                Fn = system.residual(qn)
                ok = np.all(np.isfinite(Fn))
            if ok:
                break
            dt /= 3
            if dt < 1e-10:
                raise NoConvergence("pseudo-time step collapsed")
        if limited:
            dt = max(dt / 2.6, 1e-6)              # the common growth below makes this a halving
        q, F = qn, Fn
        out = system.watch(q)
        change = np.inf if old is None else np.max(np.abs(out - old) / np.maximum(np.abs(out), 1e-12))
        old = out
        step = system.stepsize(q, dq)
        hist = hist + 1 if (change < tol and step < 1e-7 and dt >= 0.99 * cap) else 0
        if hist >= 2:
            return q
        dt = min(dt * 1.3, cap)
    err = NoConvergence("iteration limit")
    err.q = q
    raise err


def cubic(x, y, x0):
    """Value and weights of the four-point Lagrange interpolant of y at x0."""
    i = int(np.clip(np.searchsorted(x, x0) - 2, 0, len(x) - 4))
    w = np.ones(4)
    for a in range(4):
        for b in range(4):
            if a != b:
                w[a] *= (x0 - x[i + b]) / (x[i + a] - x[i + b])
    return float(np.dot(w, y[i:i + 4])), i, w


def crossing(x, y, level):
    """Abscissa where y first crosses level (cubic)."""
    s = np.sign(y - level)
    i = int(np.nonzero(s[1:] != s[:-1])[0][0])
    a, b = x[i], x[i + 1]
    fa = y[i] - level
    for _ in range(50):
        c = 0.5 * (a + b)
        fc = cubic(x, y, c)[0] - level
        if (fc > 0) == (fa > 0):
            a, fa = c, fc
        else:
            b = c
    return 0.5 * (a + b)


class Sim:
    NV = 7                                  # lnk, a_xx, a_yy, ln W, f, F, R_xy(face)/sref
    FLOWS = ("plane_jet", "round_jet", "plane_wake", "round_wake", "mixing_r03", "sink")

    def __init__(self, flow, x, K=0.0, exact=True, r=0.3):
        self.flow, self.x = flow, x
        self.kind = "jet" if "jet" in flow else "wake" if "wake" in flow else "mixing" if "mix" in flow else "sink"
        self.m = 1 if flow.startswith("round") else 0
        self.p = (self.m + 1) / 2
        self.nu, self.exact, self.r = K, exact, r
        self.sref = 1e-3 if flow == "sink" else 1e-2        # scale of the shear-stress unknown
        n = len(x) - 1
        self.n = n
        self.nblk = n + 1
        self.ng = 1 if self.kind == "wake" else 0
        self.axis = self.kind in ("jet", "wake")
        self.wall = self.kind == "sink"
        self.h = np.diff(x)
        self.xf = 0.5 * (x[1:] + x[:-1])
        self.g = x.copy() if self.wall else np.ones_like(x)
        self.g1 = np.ones_like(x) if self.wall else np.zeros_like(x)
        self.amb = (1e-8, 10.0)             # edge (k, om), set by the caller
        self.frozen = None                  # ambient values held during a Jacobian
        if self.kind == "mixing":
            self.ic = n // 2
            self.f_lo, self.f_hi = r / (1 - r), 1 / (1 - r)
        M = np.zeros((self.nblk, self.NV))
        M[1:-1, [0, 1, 2, 3]] = 1
        M[:-1, 6] = 1
        if self.axis:
            M[0, [0, 1, 3]] = 1
            M[0, 2] = 0 if self.m else 1
        M[1:-1, 4] = 1          # f: momentum, marched in pseudo-time
        self.mass = np.concatenate([M.ravel(), np.zeros(self.ng)])

    # -------------------------------------------------------------- state
    def unpack(self, q):
        Y = q[:self.nblk * self.NV].reshape(self.nblk, self.NV)
        S = q[-1] if self.ng else 0.0
        return Y, S

    def edge_values(self, q):
        """Ambient (k, om) at the free edges. Free shear: levels j set from the current solution (SPEC section 4)."""
        if self.kind == "sink":
            return self.amb
        Y, _ = self.unpack(q)
        j = self.level
        L = self.length(q)
        om = 10.0 ** -(2 + j) / L
        nt = np.exp(Y[1:-1, 0] - Y[1:-1, 3])
        return 10.0 ** -(3 + j) * nt.max() * om, om

    def length(self, q):
        Y, _ = self.unpack(q)
        f = Y[:, 4]
        if self.kind == "wake":
            return 1.0
        if self.kind == "jet":
            return crossing(self.x, f, 0.5)
        lo = self.f_lo
        return abs(crossing(self.x, f, lo + 0.9) - crossing(self.x, f, lo + 0.1))

    def S(self, q):
        if self.kind == "wake":
            return float(q[-1])
        if self.kind == "jet":
            return self.length(q)
        return (1 + self.r) / (2 * (1 - self.r)) * self.length(q)

    def sink_outputs(self, q):
        Y, _ = self.unpack(q)
        f, x = Y[:, 4], self.x
        a = np.trapezoid(f * (1 - f), x)
        return {"Re_theta": a / self.nu, "H": np.trapezoid(1 - f, x) / a}

    def watch(self, q):
        if self.kind == "sink":
            return np.array(list(self.sink_outputs(q).values()))
        return np.array([self.S(q)])

    def weighted(self, q, d):
        """Changes by variable, the anisotropies counted down where k is negligible (below 1e-6 of its maximum)."""
        d = np.abs(d[:self.nblk * self.NV]).reshape(self.nblk, self.NV)
        k = np.exp(q[:self.nblk * self.NV].reshape(self.nblk, self.NV)[:, 0])
        d[:, [1, 2]] *= np.minimum(1.0, k / (1e-6 * k[1:-1].max()))[:, None]
        return d

    def stepsize(self, q, dq):
        return self.weighted(q, dq).max()

    def clip(self, q, dq):
        """q + dq with each change bounded; limited is True where a bound acted on a node that matters."""
        n = self.nblk * self.NV
        bound = np.array([1.0, 0.3, 0.3, 1.0, 0.3, np.inf, 0.3])
        d = dq[:n].reshape(self.nblk, self.NV)
        big = self.weighted(q, dq) > bound
        big[[0, self.n]] = False
        out = q.copy()
        out[:n] += np.clip(d, -bound, bound).ravel()
        out[n:] += dq[n:]
        return out, bool(big.any())

    def upwind(self, u, vel, parity):
        """du/d(eta) on the uniform free-shear grid second order, biased to where the information
        comes from: information coming from larger eta where vel > 0. parity: mirror at eta = 0 of a nodal (1) or a face
        (2 even, -1 odd) field; 0 none. Central where the one-sided stencil leaves the grid."""
        h = self.h[0]
        if parity == 1:                                        # nodal, even
            e = np.concatenate([[u[2], u[1]], u, [u[-1], u[-1]]])
        elif parity == 2:                                      # faces, even
            e = np.concatenate([[u[1], u[0]], u, [u[-1], u[-1]]])
        elif parity == -1:                                     # faces, odd
            e = np.concatenate([[-u[1], -u[0]], u, [-u[-1], -u[-2]]])
        else:
            e = np.concatenate([[u[0], u[0]], u, [u[-1], u[-1]]])
        c = e[2:-2]
        forward = (-3 * c + 4 * e[3:-1] - e[4:]) / (2 * h)
        backward = (3 * c - 4 * e[1:-3] + e[:-4]) / (2 * h)
        central = (e[3:-1] - e[1:-3]) / (2 * h)
        forward[-2:] = central[-2:]
        if not self.axis:
            backward[:2] = central[:2]
        return np.where(vel > 0, forward, backward)

    # -------------------------------------------------------------- tensors
    def gradients(self, eta, f, fp, F):
        """Velocity gradient G_ij (x, y or r, z or theta) at points eta."""
        G = np.zeros((len(eta), 3, 3))
        m, p = self.m, self.p
        kind = self.kind
        if kind == "jet":
            on = eta > 0
            Fe = np.where(on, F / np.where(on, eta, 1.0) ** (m + 1), f / (m + 1))
            G[:, 0, 0] = -p * f - eta * fp
            G[:, 0, 1] = fp
            G[:, 1, 1] = (1 - p) * f + eta * fp + p * m * Fe
            if m:
                G[:, 2, 2] = f - p * Fe
        elif kind == "wake":
            G[:, 0, 1] = -fp
        else:
            G[:, 0, 1] = fp
            if kind == "mixing":
                G[:, 0, 0], G[:, 1, 1] = -eta * fp, eta * fp
            elif self.exact:
                G[:, 0, 0], G[:, 1, 1] = f + eta * fp, -(f + eta * fp)
        return G

    def sources(self, R, k, om, G, c):
        """P + Pi - (2/3) eps I, and P_kk/2."""
        kk = k[:, None, None]
        eps = CMU * kk * om[:, None, None]
        P = -(R @ np.swapaxes(G, 1, 2) + G @ R)
        Pk = 0.5 * np.trace(P, axis1=1, axis2=2)
        S = 0.5 * (G + np.swapaxes(G, 1, 2))
        W = 0.5 * (G - np.swapaxes(G, 1, 2))
        a = R / kk - 2.0 / 3 * I3
        aa = a @ a
        a2 = np.trace(aa, axis1=1, axis2=2)[:, None, None]
        aS = np.sum(a * S, axis=(1, 2))[:, None, None]
        v = {key: np.broadcast_to(val, k.shape)[:, None, None] for key, val in c.items()}
        Pi = (-(v["C1"] * eps + v["C1s"] * Pk[:, None, None]) * a + v["C2"] * eps * (aa - a2 / 3 * I3)
              + (v["C3"] - v["C3s"] * np.sqrt(a2)) * kk * S
              + v["C4"] * kk * (a @ S + S @ a - 2.0 / 3 * aS * I3)
              + v["C5"] * kk * (a @ np.swapaxes(W, 1, 2) + W @ np.swapaxes(a, 1, 2)))
        return P + Pi - 2.0 / 3 * eps * I3, Pk

    # -------------------------------------------------------------- residual
    def residual(self, q):
        Y, S = self.unpack(q)
        x, h, xf, n, m, p, nu = self.x, self.h, self.xf, self.n, self.m, self.p, self.nu
        kind = self.kind
        ke, we = self.frozen if self.frozen is not None else self.edge_values(q)
        lnk, axx, ayy, L, f, F, b = Y.T.copy()
        k = np.exp(lnk)
        g, g1 = self.g, self.g1
        dirichlet = [n] + ([] if self.axis else [0])
        for i in dirichlet:
            if self.wall and i == 0:
                k[0], axx[0], ayy[0], L[0] = 0.0, 0.0, 0.0, np.log(6 * nu / IN["be"])
            else:
                k[i], axx[i], ayy[i], L[i] = ke, 0.0, 0.0, np.log(we * g[i] ** 2)
        om = np.zeros(n + 1)
        om[g > 0] = np.exp(L[g > 0]) / g[g > 0] ** 2
        kf = 0.5 * (k[1:] + k[:-1])
        kg = np.sqrt(k[1:] * k[:-1])                 # face k (geometric)
        sf = b[:n] * (self.sref if self.wall else kg)
        sn = np.zeros(n + 1)
        sn[1:-1] = 0.5 * (sf[1:] + sf[:-1])
        R = np.zeros((n + 1, 3, 3))
        R[:, 0, 0] = k * (axx + 2.0 / 3)
        R[:, 1, 1] = k * (ayy + 2.0 / 3)
        R[:, 2, 2] = k * (2.0 / 3 - axx - ayy)
        R[:, 0, 1] = R[:, 1, 0] = sn

        def central(u, parity=1):
            """Nodal derivative; at an axis node by parity, at end nodes zero (not used)."""
            out = np.zeros(n + 1)
            hm, hp = h[:-1], h[1:]
            out[1:-1] = (hm ** 2 * u[2:] - hp ** 2 * u[:-2] + (hp ** 2 - hm ** 2) * u[1:-1]) / (hm * hp * (hm + hp))
            if self.axis and parity < 0:
                out[0] = u[1] / h[0]
            return out

        fp = central(f)
        dk = central(k)
        dL = central(L)
        # blending
        F1 = np.zeros(n + 1)
        cross = np.zeros(n + 1)                  # g max(k' (g (ln om)'), 0)
        i = np.arange(1, n)
        q1g = g[i] * dL[i] - 2 * g1[i]
        cross[i] = np.maximum(dk[i] * q1g, 0.0) * g[i]
        if self.wall:
            d = x[i]
            grad = np.maximum(dk[i] * q1g / g[i], 0.0)
            kk = k[i]
            a1 = np.maximum(np.sqrt(kk) / (CMU * om[i] * d), 500 * nu / (om[i] * d ** 2))
            CD = OUT["sd"] * grad                                # (sd/om) max(k' om'), grad = max(k' (ln om)')
            with np.errstate(divide="ignore", invalid="ignore"):
                a2 = np.where(CD > 0, 4 * OUT["sig"] * kk / (CD * d ** 2), np.inf)
            F1[i] = np.tanh(np.minimum(a1, a2) ** 4)
            F1[0] = 1.0
        c = {key: F1 * IN[key] + (1 - F1) * OUT[key] for key in IN}
        inv = np.where(om > 0, 1.0 / np.where(om > 0, om, 1.0), 0.0)
        Gam = [nu + c["D"] / CMU * R[:, j, j] * inv for j in (1, 2)]
        Gy, Gz = Gam
        mu = nu + c["sig"] * k * inv
        # nodes 0..n-1 (node 0 only used where it is an unknown)
        j = np.arange(0, n)
        first = 0 if self.axis else 1
        area = xf ** m
        vol = np.empty(n)
        vol[1:] = (xf[1:] ** (m + 1) - xf[:-1] ** (m + 1)) / (m + 1)
        vol[0] = xf[0] ** (m + 1) / (m + 1)

        def diverge(u, gam):
            flux = area * 0.5 * (gam[1:] + gam[:-1]) * np.diff(u, axis=0) / h
            return (flux - np.concatenate([[0.0], flux[:-1]])) / vol

        Df = np.zeros((n, 3, 3))
        for c_ in range(3):
            Df[:, c_, c_] = diverge(R[:, c_, c_], Gy)
        if m:
            on = x[j] > 0
            curv = np.where(on, Gz[j] * (R[j, 1, 1] - R[j, 2, 2]) / np.where(on, x[j], 1.0) ** 2, 0.0)
            Df[:, 1, 1] -= 2 * curv
            Df[:, 2, 2] += 2 * curv
        G = self.gradients(x, f, fp, F)
        src = np.zeros((n, 3, 3))
        Pk = np.zeros(n)
        cj = {key: val[first:n] for key, val in c.items()}
        src[first:], Pk[first:] = self.sources(R[first:n], k[first:n], om[first:n], G[first:n], cj)
        xm = np.where(x > 0, x, 1.0) ** m
        qL = dL - 2 * np.where(g > 0, g1 / np.where(g > 0, g, 1.0), 0.0)     # (ln om)'
        FR = np.stack([src[:, c_, c_] + Df[:, c_, c_] for c_ in range(3)], axis=1)
        # convection, as added to d(ln k)/dt and d(a_ij)/dt: vel * d/d(eta) plus a source in the k equation
        if kind == "jet":
            vel, ksrc = p * F / xm, 2 * p * f
        elif kind == "wake":
            vel, ksrc = S * x, S * 2 * (m + 1) * np.ones(n + 1)
        elif kind == "mixing":
            vel, ksrc = F, np.zeros(n + 1)
        else:
            vel, ksrc = np.zeros(n + 1), -2 * f
        if not self.wall:
            up_lnk = self.upwind(k, vel, 1) / k                          # k'/k from differences of k itself
            up_axx, up_ayy = self.upwind(axx, vel, 1), self.upwind(ayy, vel, 1)
            up_q = self.upwind(om, vel, 1) / om
        else:
            up_lnk = up_axx = up_ayy = up_q = np.zeros(n + 1)
        if kind == "jet":
            convw = -(1 + p) * f - vel * up_q
        elif kind == "wake":
            convw = -S * (m + 2) - vel * up_q
        elif kind == "mixing":
            convw = -f - vel * up_q
        else:
            convw = 2 * f * (1 - 1e-7 * inv)
        Res = np.zeros((n + 1, self.NV))
        rk = np.where(k > 0, k, 1.0)
        Fk = 0.5 * FR.sum(axis=1)
        Tk = Fk / rk[:n]                                                    # k equation without convection
        Res[:n, 0] = Tk + ksrc[:n] + vel[:n] * up_lnk[:n]
        Res[:n, 1] = (FR[:, 0] - (axx[:n] + 2.0 / 3) * Fk) / rk[:n] + vel[:n] * up_axx[:n]
        Res[:n, 2] = (FR[:, 1] - (ayy[:n] + 2.0 / 3) * Fk) / rk[:n] + vel[:n] * up_ayy[:n]
        if self.axis and m:
            Res[0, 2] = -(ayy[0] + 0.5 * axx[0])
        # omega equation divided by om, times g^2
        mup = central(mu)
        dif = np.zeros(n)
        dif[:] = diverge(L, mu)
        g2n = g[:n] ** 2
        geo = m * np.where(x[:n] > 0, 1.0 / np.where(x[:n] > 0, x[:n], 1.0), 0.0) * g[:n] * g1[:n]
        om_n = om[:n]
        rhs = (c["al"][:n] * Pk / rk[:n] - c["be"][:n] * om_n - convw[:n])
        visc = (g2n * dif - 2 * (mup[:n] * g1[:n] * g[:n] - mu[:n] * g1[:n] ** 2 + mu[:n] * geo)
                + mu[:n] * (g[:n] * dL[:n] - 2 * g1[:n]) ** 2)
        cr = c["sd"][:n] * cross[:n] / np.where(om_n > 0, om_n * g2n, 1.0)           # over ln-W = om g^2
        sel = slice(first, n)
        Res[sel, 3] = rhs[sel] + visc[sel] / g2n[sel] + cr[sel]
        # shear stress at faces
        Ff = 0.5 * (F[1:] + F[:-1])
        ff = 0.5 * (f[1:] + f[:-1])
        fpf = np.diff(f) / h
        Rf = 0.5 * (R[1:] + R[:-1])
        Rf[:, 0, 1] = Rf[:, 1, 0] = sf
        Lf = 0.5 * (L[1:] + L[:-1])
        gf = xf if self.wall else np.ones(n)
        omf = np.exp(Lf) / gf ** 2
        cf = {key: 0.5 * (val[1:] + val[:-1]) for key, val in c.items()}
        Gf = self.gradients(xf, ff, fpf, Ff)
        srcf, _ = self.sources(Rf, kf, omf, Gf, cf)
        sgl, sgr = -sf[0], -sf[-1]
        s_all = np.concatenate([[sgl], sf, [sgr]])
        xf_all = np.concatenate([[-xf[0] if self.axis else 2 * x[0] - xf[0]], xf, [2 * x[-1] - xf[-1]]])
        flux = x ** m * Gy * np.diff(s_all) / np.diff(xf_all)          # at nodes 0..n
        Ds = np.diff(flux) / (xf ** m * h)
        if m:
            Ds -= 0.5 * (Gz[1:] + Gz[:-1]) * sf / xf ** 2
        if self.wall:
            Res[:n, 6] = (srcf[:, 0, 1] + Ds - 2 * ff * sf) / self.sref
        else:
            velf = 0.5 * (vel[1:] + vel[:-1])
            up_b = self.upwind(b[:n], velf, -1 if self.axis else 0)
            Tkn = np.zeros(n + 1)
            Tkn[first:n] = Tk[first:]
            Tkn[n] = Tkn[n - 1]
            if not self.axis:
                Tkn[0] = Tkn[1]
            Res[:n, 6] = (srcf[:, 0, 1] + Ds) / kf - b[:n] * 0.5 * (Tkn[1:] + Tkn[:-1]) + velf * up_b
        Res[n, 6] = -b[n]
        # Dirichlet rows of the turbulence variables
        for i_ in dirichlet:
            Res[i_, 0] = (0.0 if self.wall and i_ == 0 else np.log(ke)) - lnk[i_]
            Res[i_, 1] = -Y[i_, 1]
            Res[i_, 2] = -Y[i_, 2]
            Res[i_, 3] = (np.log(6 * nu / IN["be"]) if self.wall and i_ == 0 else np.log(we * g[i_] ** 2)) - Y[i_, 3]
        # mean momentum and F
        if kind in ("jet", "wake"):
            # differential form of s = p F f / eta^m (jet) and s = -S eta f (wake); f = 0 and s = 0 at the edge
            # fix the constant of integration
            ff_ = 0.5 * (f[1:] + f[:-1])
            if kind == "jet":
                flux = p * 0.5 * (F[1:] + F[:-1]) * ff_ - xf ** m * sf
            else:
                flux = xf ** m * sf + S * xf ** (m + 1) * ff_
            Res[1:-1, 4] = (flux[1:] - flux[:-1]) / (x[1:-1] ** m * 0.5 * (h[1:] + h[:-1]))
            Res[0, 4], Res[n, 4] = 1 - f[0], -f[n]
        elif kind == "mixing":
            hc = 0.5 * (h[1:] + h[:-1])
            Res[1:-1, 4] = F[1:-1] * fp[1:-1] - (sf[1:] - sf[:-1]) / hc
            Res[0, 4], Res[n, 4] = self.f_lo - f[0], self.f_hi - f[n]
        else:
            hc = 0.5 * (h[1:] + h[:-1])
            tau = nu * fpf - sf
            Res[1:-1, 4] = (tau[1:] - tau[:-1]) / hc + 1 - f[1:-1] ** 2
            Res[0, 4], Res[n, 4] = -f[0], 1 - f[n]
        # F
        step = F[1:] - F[:-1] - h * 0.5 * (x[1:] ** m * f[1:] + x[:-1] ** m * f[:-1])
        if kind == "jet":
            Res[0, 5] = -F[0]
            Res[1:, 5] = -step
        elif kind == "mixing":
            ic = self.ic
            Res[ic, 5] = -F[ic]
            Res[ic + 1:, 5] = -step[ic:]
            Res[:ic, 5] = step[:ic]
        else:
            Res[:, 5] = -F
        out = Res.ravel()
        if self.ng:
            v, _, _ = cubic(x, f, 1.0)
            out = np.concatenate([out, [0.5 - v]])
        return out

    def jacobian(self, q):
        nloc = self.nblk * self.NV
        rows = []
        if self.ng:                                  # residual 0.5 - f(1): derivative -weights
            Y, _ = self.unpack(q)
            _, i, w = cubic(self.x, Y[:, 4], 1.0)
            row = np.zeros(nloc + 1)
            row[(i + np.arange(4)) * self.NV + 4] = -w
            rows.append(row)
        h = np.full((self.nblk, self.NV), 1e-7)
        self.frozen = self.edge_values(q)
        try:
            return stencil_jacobian(self.residual, q, self.nblk, self.NV, self.ng, h, rows)
        finally:
            self.frozen = None

    # -------------------------------------------------------------- starts
    def start(self, factor, L0):
        x = self.x
        n = self.n
        Y = np.zeros((n + 1, self.NV))
        if self.kind == "mixing":
            from scipy.special import erf
            f = self.f_lo + (1 + erf(1.8124 * x / L0)) / 2
            fp = 1.8124 / (L0 * np.sqrt(np.pi)) * np.exp(-(1.8124 * x / L0) ** 2)
        else:
            f = np.exp(-np.log(2) * (x / L0) ** 2)
            fp = -2 * np.log(2) * x / L0 ** 2 * f
        k_in, nt = 0.01, factor * 0.02 * L0
        om_e = 10.0 ** -(2 + self.level) / (1.0 if self.kind == "wake" else L0)
        k_e = 10.0 ** -(3 + self.level) * nt * om_e
        inside = 0.5 * (1 - np.tanh((np.abs(x) - 2 * L0) / (0.25 * L0)))
        k = np.exp(inside * np.log(k_in) + (1 - inside) * np.log(k_e))
        om = np.exp(inside * np.log(k_in / nt) + (1 - inside) * np.log(om_e))
        Y[:, 0], Y[:, 3], Y[:, 4] = np.log(k), np.log(om), f
        sign = -1.0 if self.kind == "wake" else 1.0
        ntf = 0.5 * (k[1:] / om[1:] + k[:-1] / om[:-1])
        kf = np.sqrt(k[1:] * k[:-1])
        Y[:-1, 6] = np.clip(-ntf * sign * 0.5 * (fp[1:] + fp[:-1]) / kf, -0.6, 0.6)
        F = np.concatenate([[0], np.cumsum(np.diff(x) * 0.5 * (x[1:] ** self.m * f[1:] + x[:-1] ** self.m * f[:-1]))])
        if self.kind == "mixing":
            F -= F[self.ic]
        if self.kind in ("jet", "mixing"):
            Y[:, 5] = F
        q = Y.ravel()
        if self.ng:
            q = np.concatenate([q, [0.1]])
        return q

    def interpolate(self, q, old):
        """State of another grid of the same flow on this one (ambient values beyond its ends)."""
        Yo, S = old.unpack(q)
        Y = np.empty((self.nblk, self.NV))
        for v in range(self.NV):
            xo, x = (old.xf, self.xf) if v == 6 else (old.x, self.x)
            col = Yo[:old.n, v] if v == 6 else Yo[:, v]
            out = np.interp(x, xo, col)
            if v == 5:
                above, below = x > xo[-1], x < xo[0]
                slope_hi = old.x[-1] ** old.m * Yo[-1, 4]
                out[above] += slope_hi * (x[above] - xo[-1])
                if self.kind == "mixing":
                    out[below] += Yo[0, 4] * (x[below] - xo[0])
            if v == 6:
                Y[:-1, v], Y[-1, v] = out, 0.0
            else:
                Y[:, v] = out
        out = Y.ravel()
        if self.ng:
            out = np.concatenate([out, [S]])
        return self.set_edges(out)

    def relevel(self, q, level):
        """Change the ambient level of free shear, moving the ambient part of k and om with the edge values."""
        k0, w0 = self.edge_values(q)
        self.level = level
        k1, w1 = self.edge_values(q)
        q = q.copy()
        Z = q[:self.nblk * self.NV].reshape(self.nblk, self.NV)
        Z[:, 0] = np.log(np.maximum(np.exp(Z[:, 0]) - 0.9 * k0 + 0.9 * k1, 0.5 * k1))
        Z[:, 3] = np.log(np.maximum(np.exp(Z[:, 3]) - 0.9 * w0 + 0.9 * w1, 0.5 * w1))
        return self.set_edges(q)

    def set_edges(self, q):
        """A copy of q with the edge nodes at their Dirichlet values (the step limiter would refuse the jump)."""
        q = q.copy()
        ke, we = self.edge_values(q)
        Z = q[:self.nblk * self.NV].reshape(self.nblk, self.NV)
        for i in [self.n] + ([0] if self.kind == "mixing" else []):
            Z[i, :4] = np.log(ke), 0.0, 0.0, np.log(we * self.g[i] ** 2)
        return q


# ------------------------------------------------------------------ free shear
FREE = {"plane_jet": (0.1, 0.45), "round_jet": (0.1, 0.45), "plane_wake": (1.0, 6.0), "round_wake": (1.0, 6.0),
        "mixing_r03": (0.1, 0.4)}               # L0, first trial domain (set from the solution afterwards)
CAP = {"jet": 20.0, "wake": 20.0, "mixing": 3.0}


def _grid(flow, edge, n):
    return np.linspace(-edge, edge, n + 1) if flow.startswith("mixing") else np.linspace(0, edge, n + 1)


def _solve(system, q):
    """Pseudo-time stages, each continuing from the last state: a large step bound, then a small one where the
    cross-diffusion switch at a front makes the large steps cycle, then the large one again."""
    cap = CAP[system.kind]
    q = system.set_edges(q)
    stages = [(1.0, 1500), (1 / 100, 4000), (1.0, 1000), (1 / 500, 8000), (1 / 10, 2000), (1.0, 1500)]
    for i, (scale, maxit) in enumerate(stages):
        try:
            return ptc(system, q, cap * scale, maxit=maxit)
        except NoConvergence as err:
            if i == len(stages) - 1:
                raise
            q = getattr(err, "q", q)


def _extent(system, q):
    """Largest distance from eta = 0 at which |U - U_edge| is 1% of Us."""
    Y, _ = system.unpack(q)
    f, x = Y[:, 4], system.x
    if system.kind == "mixing":
        far = (np.abs(f - system.f_lo) > 0.01) & (np.abs(f - system.f_hi) > 0.01)
    else:
        far = np.abs(f) > 0.01
    return np.abs(x[far]).max()


def free_solve(flow, factor=1.0, n=200):
    """Procedure of SPEC section 4, "Free shear", on a grid of n intervals over the level-0 domain.

    Returns (status, S, info); S is None unless a solution was reached. Nothing is printed. info holds the last
    ambient level and the number of domain doublings."""
    L0, edge = FREE[flow]
    info = {"level": 0, "doublings": 0}
    try:
        with np.errstate(all="ignore"):
            s = Sim(flow, _grid(flow, edge, n))
            s.level = 0
            q = _solve(s, s.start(factor, L0))
            for _ in range(12):                      # domain: three times the 1% distance at level 0
                want = 3 * _extent(s, q)
                if abs(want / edge - 1) < 0.02:
                    break
                edge = min(max(want, edge / 1.6), edge * 1.6)
                s2 = Sim(flow, _grid(flow, edge, n))
                s2.level = 0
                q = _solve(s2, s2.interpolate(q, s))
                s = s2
            else:
                return "unconverged", None, info
            S = s.S(q)
            for level in range(1, 9):
                q = _solve(s, s.relevel(q, level))
                S, prev = s.S(q), S
                info["level"] = level
                if abs(S / prev - 1) < LIMIT:
                    break
            else:
                return "cannot run", S, info
            for doubling in range(1, 4):
                s2 = Sim(flow, _grid(flow, 2 * edge, 2 * s.n))
                s2.level = s.level
                q2 = _solve(s2, s2.interpolate(q, s))
                info["doublings"] = doubling
                changed = abs(s2.S(q2) / S - 1) >= LIMIT
                if not changed:
                    break
                s, q, S, edge = s2, q2, s2.S(q2), 2 * edge
            else:
                return "unconverged", S, info
            Y, _ = s.unpack(q)
            nt = np.exp(Y[1:-1, 0] - Y[1:-1, 3]).max()
            if nt / s.length(q) < 1e-4:
                return "laminar", S, info
    except NoConvergence:
        return "unconverged", None, info
    except (IndexError, ValueError, RuntimeError):      # profile left the domain, or a singular matrix
        return "unconverged", None, info
    return "ok", float(S), info


# ------------------------------------------------------------------ sink flow
def _sink_grid(edge, n, beta=5.0):
    return edge * np.expm1(beta * np.arange(n + 1) / n) / np.expm1(beta)


class _SinkSim(Sim):
    def start(self, factor, L0=None):
        x, nu = self.x, self.nu
        n = self.n
        ut = 0.04
        delta = x[-1] / 3
        Y = np.zeros((n + 1, self.NV))
        yp = x * ut / nu
        f = np.minimum(1.0, (x / delta) ** (1.0 / 7)) * (1 - np.exp(-yp / 10)) if n else x
        f = np.minimum(f, yp * ut)
        f[-1] = 1.0
        d = np.minimum(x, delta)
        nt = factor * np.minimum(0.41 * ut * d, 0.09 * ut * delta)
        k = ut ** 2 / 0.3 * np.minimum(1.0, (x / max(x[nt > nu].min(), 1e-12)) ** 2)
        om = np.maximum(k / np.maximum(nt, 1e-30), 6 * nu / (IN["be"] * np.maximum(x, 1e-30) ** 2))
        out = 0.5 * (1 - np.tanh((x - delta) / (0.15 * delta)))
        k = np.exp(out * np.log(np.maximum(k, 1e-30)) + (1 - out) * np.log(self.amb[0]))
        om = np.exp(out * np.log(om) + (1 - out) * np.log(1e-2))
        Y[1:, 0] = np.log(k[1:])
        Y[:, 3] = np.log(np.maximum(om * x ** 2, 1e-30))
        Y[0, 3] = np.log(6 * nu / IN["be"])
        Y[n, 0], Y[n, 3] = np.log(self.amb[0]), np.log(10 * x[n] ** 2)        # the edge values themselves
        Y[:, 4] = f
        ff = np.diff(f) / np.diff(x)
        ntf = np.minimum(0.41 * ut * self.xf, 0.09 * ut * delta) * (self.xf < delta)
        kf = 0.5 * (k[1:] + k[:-1])
        Y[:-1, 6] = np.clip(-ntf * ff, -0.35 * kf, 0.35 * kf) / self.sref
        return Y.ravel()


def _sink_solve(s, q):
    q = s.set_edges(q)
    for cap in (3.0, 0.5, 0.1):
        try:
            return ptc(s, q, cap, dt0=1e-3, maxit=4000)
        except NoConvergence:
            if cap == 0.1:
                raise


def sink(n=200, factor=1.0, K=2e-6, exact=True):
    """SPEC section 4 "Sink flow" for the stress model: ambient k reduced tenfold until Re_theta and H settle, domain
    three times eta99 and then doubled. Returns (status, outputs, info)."""
    edge = 0.06
    info = {"reductions": 0, "domain change": None}

    def make(edge_, n_, amb, beta=5.0):
        s_ = _SinkSim("sink", _sink_grid(edge_, n_, beta), K=K, exact=exact)
        s_.amb = amb
        return s_

    try:
        with np.errstate(all="ignore"):
            amb = (2.25e-7, 10.0)
            s = make(edge, n, amb)
            q = _sink_solve(s, s.start(factor))
            for _ in range(10):
                f = s.unpack(q)[0][:, 4]
                want = 3 * s.x[np.nonzero(f < 0.99)[0].max() + 1]
                if abs(want / edge - 1) < 0.03:
                    break
                edge = min(max(want, edge / 2), edge * 2)
                s = make(edge, n, amb)
                q = _sink_solve(s, s.start(factor))        # from the start: a re-gridded state can wander
            out = s.sink_outputs(q)
            for red in range(1, 9):
                s.amb = (s.amb[0] / 10, 10.0)
                q = _sink_solve(s, q)
                out, prev = s.sink_outputs(q), out
                info["reductions"] = red
                if max(abs(out[k] / prev[k] - 1) for k in out) < LIMIT:
                    break
            else:
                return "cannot run", out, info
            # doubled domain, the same nodes inside the first one plus as many again outside
            beta2 = np.log(1 + 2 * np.expm1(5.0))
            n2 = int(round(n * beta2 / 5.0))
            s2 = make(2 * edge, n2, s.amb, beta2)
            try:
                q2 = _sink_solve(s2, s2.interpolate(q, s))
            except NoConvergence:
                q2 = _sink_solve(s2, s2.start(factor))
            out2 = s2.sink_outputs(q2)
            info["domain change"] = max(abs(out2[k] / out[k] - 1) for k in out)
            if info["domain change"] >= LIMIT:
                return "unconverged", out, info
            Y = s.unpack(q)[0]
            if np.max(np.exp(Y[1:, 0] - Y[1:, 3]) * s.x[1:] ** 2) / K < 1:
                return "laminar", out, info
    except (NoConvergence, IndexError, ValueError, RuntimeError):
        return "unconverged", None, info
    return "ok", out, info


def sink_laminar(n=400, K=2e-6):
    """The sink mean-flow discretisation with zero stresses, against f = 3 tanh^2(eta/sqrt(2K) + atanh sqrt(2/3)) - 2."""
    edge = 20 * np.sqrt(K)
    x = _sink_grid(edge, n)
    h = np.diff(x)
    hc = 0.5 * (h[1:] + h[:-1])

    def exact(y):
        return 3 * np.tanh(y / np.sqrt(2 * K) + np.arctanh(np.sqrt(2.0 / 3))) ** 2 - 2

    f = 1 - np.exp(-x / np.sqrt(K))
    f[-1] = 1
    for _ in range(50):
        tau = K * np.diff(f) / h
        F = (tau[1:] - tau[:-1]) / hc + 1 - f[1:-1] ** 2
        lo, hi = K / (h[:-1] * hc), K / (h[1:] * hc)
        A = sp.diags([lo[1:], -lo - hi - 2 * f[1:-1], hi[:-1]], [-1, 0, 1]).tocsc()
        df = splu(A).solve(-F)
        f[1:-1] += df
        if np.abs(df).max() < 1e-13:
            break
    fine = np.linspace(0, edge, 400001)
    fe = exact(fine)

    def out(y, u):
        a = np.trapezoid(u * (1 - u), y)
        return np.array([a / K, np.trapezoid(1 - u, y) / a])

    return np.max(np.abs(out(x, f) / out(fine, fe) - 1))


# ------------------------------------------------------------------ supersonic
class Comp(Case):
    """Fully developed supersonic channel or pipe. Unknowns per node: stresses, ln W, theta, u; globals force, p."""

    def __init__(self, flow, n, M, Re_b, Pr, beta=3.5, turb=True):
        base = {"channel": dict(Re_tau=Re_b / 2 / 15), "pipe": dict(Re_b=Re_b)}[flow]
        super().__init__(flow, n, beta=beta, utau=0.06, **base)
        self.M, self.mu_w, self.Pr, self.Re_b = M, 2.0 / Re_b, Pr, Re_b
        self.nv = len(self.comps) + 3
        self.turbulent = turb
        m = self.m
        vol = self.w * (self.x if self.cyl else 1.0)
        if self.cyl:
            vol[0] += self.x[0] / 2 * self.x[0]
        self.vol = vol / (0.5 if self.cyl else 1.0)        # weights of a volume mean (sum 1)
        self.mass = np.zeros(m * self.nv + 2)
        Mm = self.mass[:m * self.nv].reshape(m, self.nv)
        nc = len(self.comps)
        Mm[:, :nc + 2] = 1                                  # stresses, ln W, theta
        if self.top == "sym":
            Mm[-1, self.comps.index((0, 1))] = 1

    def mu_of(self, th):
        s = 0.41
        return self.mu_w * th ** 1.5 * (1 + s) / (th + s)

    def split(self, q):
        m, nv = self.m, self.nv
        Y = q[:m * nv].reshape(m, nv)
        N = len(self.x)
        R = np.zeros((N, 3, 3))
        th, u = np.ones(N), np.zeros(N)
        force, pres = q[-2], q[-1]
        L = np.full(N, np.log(6 * self.mu_w / pres / IN["be"]))       # wall: rho_w = p
        i = slice(self.i0, self.i1)
        for c, (a, b) in enumerate(self.comps):
            R[i, a, b] = Y[:, c]
            R[i, b, a] = Y[:, c]
        nc = len(self.comps)
        L[i], th[i], u[i] = Y[:, nc], Y[:, nc + 1], Y[:, nc + 2]
        return R, L, th, u, force, pres

    def residual(self, q):
        R, L, th, u, force, pres = self.split(q)
        x, cyl, g, g1, g2, d = self.x, self.cyl, self.g, self.g1, self.g2, self.d
        N = len(x)
        i = slice(self.i0, self.i1)
        rho = pres / th
        mu = self.mu_of(th)
        k = 0.5 * np.trace(R, axis1=1, axis2=2)
        dk = self.der(self.ext(k))
        dL = self.der(self.ext(L))
        W = np.exp(L)
        om = W / np.where(g > 0, g, 1.0) ** 2
        # blending
        F1 = np.ones(N)
        cross = np.zeros(N)
        inner = np.ones(N, bool)
        inner[self.walls] = False
        gi = g[inner]
        q1g = gi * dL[inner] - 2 * g1[inner]
        cross[inner] = np.maximum(dk[inner] * q1g, 0.0) * gi
        grad = np.maximum(dk[inner] * q1g / gi, 0.0)
        kk = np.maximum(k[inner], 0.0)
        oi, di = om[inner], d[inner]
        a = np.maximum(np.sqrt(kk) / (CMU * oi * di), 500 * mu[inner] / (rho[inner] * oi * di ** 2))
        CD = OUT["sd"] * grad                                    # grad = max(k' (ln om)')
        with np.errstate(divide="ignore", invalid="ignore"):
            b = np.where(CD > 0, 4 * OUT["sig"] * kk / (CD * di ** 2), np.inf)
        F1[inner] = np.tanh(np.minimum(a, b) ** 4)
        c = {key: F1 * IN[key] + (1 - F1) * OUT[key] for key in IN}
        # velocity gradient from the integrated momentum equation
        tau = -force * x / 2 if cyl else force * (1 - x)
        du = (tau + rho * R[:, 0, 1]) / mu
        G = np.zeros((N, 3, 3))
        G[:, 0, 1] = du
        Ri, Gi = R[i], G[i]
        ki = np.maximum(k[i], 1e-30)[:, None, None]
        oi = om[i][:, None, None]
        eps = CMU * ki * oi
        P = -(Ri @ np.swapaxes(Gi, 1, 2) + Gi @ Ri)
        Pk = 0.5 * np.trace(P, axis1=1, axis2=2)[:, None, None]
        S = 0.5 * (Gi + np.swapaxes(Gi, 1, 2))
        Wm = 0.5 * (Gi - np.swapaxes(Gi, 1, 2))
        a = Ri / ki - 2.0 / 3 * I3
        aa = a @ a
        a2 = np.trace(aa, axis1=1, axis2=2)[:, None, None]
        aS = np.sum(a * S, axis=(1, 2))[:, None, None]
        v = {key: val[i][:, None, None] for key, val in c.items()}
        Pi = (-(v["C1"] * eps + v["C1s"] * Pk) * a + v["C2"] * eps * (aa - a2 / 3 * I3)
              + (v["C3"] - v["C3s"] * np.sqrt(a2)) * ki * S
              + v["C4"] * ki * (a @ S + S @ a - 2.0 / 3 * aS * I3)
              + v["C5"] * ki * (a @ np.swapaxes(Wm, 1, 2) + Wm @ np.swapaxes(a, 1, 2)))
        inv = np.where(g > 0, 1.0 / om, 0.0)
        Gam = mu[:, None, None] * I3 + (c["D"] / CMU * rho * inv)[:, None, None] * R
        Df = self.diffuse(R, Gam)
        FR = rho[i][:, None, None] * (P + Pi - 2.0 / 3 * eps * I3) + Df
        # omega: divided by om, times g^2
        xe, ilo = self.xe, self.ilo
        h = np.diff(xe)
        hc = 0.5 * (xe[2:] - xe[:-2])
        xf = 0.5 * (xe[1:] + xe[:-1])
        lo = self.i0 + ilo - 1
        xm = xf if cyl else np.ones_like(xf)
        r = x[i] if cyl else 1.0

        def scalar_div(coef, field):
            ce, fe = self.ext(coef), self.ext(field)
            fl = xm * 0.5 * (ce[1:] + ce[:-1]) * np.diff(fe) / h
            return ((fl[1:] - fl[:-1]) / hc)[lo:lo + self.m] / r

        muw = mu + c["sig"] * rho * k * inv
        dmu = self.der(self.ext(muw))[i]
        gi, g1i, g2i, mui, dLi = g[i], g1[i], g2[i], muw[i], dL[i]
        curv = g1i * gi / x[i] if cyl else 0.0
        ri = rho[i]
        Fw = (c["al"][i] * ri * (Pk / ki)[:, 0, 0] * gi ** 2 - c["be"][i] * ri * W[i]
              + gi ** 2 * scalar_div(muw, L)
              - 2 * (dmu * g1i * gi + mui * (g2i * gi - g1i ** 2 + curv))
              + mui * (gi * dLi - 2 * g1i) ** 2
              + c["sd"][i] * ri * cross[i] * gi ** 2 / W[i]) / gi ** 2
        # energy
        mut = rho * k * inv
        cond = mu / self.Pr + mut / 0.9
        total = mu * du - rho * R[:, 0, 1]
        Dk = 0.5 * np.trace(Df, axis1=1, axis2=2)
        Ft = scalar_div(cond, th) + 0.4 * self.M ** 2 * (total[i] * du[i] + Dk)
        # velocity: trapezoidal integral of du from the wall
        hx = np.diff(x)
        step = u[1:] - u[:-1] - hx * 0.5 * (du[1:] + du[:-1])
        if cyl:                                     # wall at the far end: u_i from u_{i+1}
            Fu = step[self.i0:self.i1]
        else:                                       # wall at the near end: u_i from u_{i-1}
            Fu = -step[self.i0 - 1:self.i1 - 1]
        nc = len(self.comps)
        Res = np.empty((self.m, self.nv))
        for n_, (a_, b_) in enumerate(self.comps):
            Res[:, n_] = FR[:, a_, b_]
        Res[:, nc], Res[:, nc + 1], Res[:, nc + 2] = Fw / ri, Ft, Fu
        if self.top == "sym":
            Res[-1, self.comps.index((0, 1))] = -Ri[-1, 0, 1] / self.mu_w
        if not self.turbulent:
            Res[:, :nc] = -Ri[:, [c_[0] for c_ in self.comps], [c_[1] for c_ in self.comps]]
            Res[:, nc] = -(L[i] - np.log(6 * self.mu_w / IN["be"]))     # om plays no part; hold ln W
        # u_b = 1 (mass weighted, rho_b = 1) and rho_b = 1
        r1 = 1.0 - np.sum(self.vol * rho * u)
        r2 = 1.0 - np.sum(self.vol * rho)
        return np.concatenate([Res.ravel(), [r1, r2]])

    def jacobian(self, q):
        R, L, th, u, force, pres = self.split(q)
        m, nv = self.m, self.nv
        nloc = m * nv
        nc = len(self.comps)
        k = 0.5 * np.trace(R, axis1=1, axis2=2)[self.i0:self.i1]
        h = np.full((m, nv), 1e-7)
        h[:, :nc] = 1e-7 * (k[:, None] + 1e-6 * k.max() + 1e-12)
        i = slice(self.i0, self.i1)
        rho = pres / th
        r1, r2 = np.zeros(nloc + 2), np.zeros(nloc + 2)
        w = self.vol[i]
        r1[nc + 2:nloc:nv] = -w * rho[i]
        r1[nc + 1:nloc:nv] = w * rho[i] * u[i] / th[i]
        r1[-1] = -np.sum(self.vol * u / th)
        r2[nc + 1:nloc:nv] = w * rho[i] / th[i]
        r2[-1] = -np.sum(self.vol / th)
        return stencil_jacobian(self.residual, q, m, nv, 2, h, [r1, r2])

    def stepsize(self, q, dq):
        Y = np.abs(dq[:self.m * self.nv]).reshape(self.m, self.nv)
        nc = len(self.comps)
        kmax = 0.5 * np.trace(self.split(q)[0], axis1=1, axis2=2).max()
        return max(Y[:, nc:].max(), Y[:, :nc].max() / kmax if self.turbulent else 0.0)

    def accept(self, q, qn):
        Ra, La, ta = self.split(q)[:3]
        Rb, Lb, tb = self.split(qn)[:3]
        if qn[-1] <= 0 or np.abs(tb - ta).max() > 0.2 or np.abs(Lb - La).max() > 1:
            return False
        if not self.turbulent:
            return True
        ka = 0.5 * np.trace(Ra, axis1=1, axis2=2)[self.i0:self.i1]
        kb = 0.5 * np.trace(Rb, axis1=1, axis2=2)[self.i0:self.i1]
        return bool(np.all(kb > 0.2 * ka) and kb.max() < 3 * ka.max() + 1e-12)

    def cf(self, q):
        force = q[-2]
        return float(force if self.cyl else 2 * force)

    def watch(self, q):
        return np.array([self.cf(q)])

    def start_comp(self, factor=1.0):
        nc = len(self.comps)
        nv, self.nv, self.nu = self.nv, nc + 1, self.mu_w     # the incompressible start of the parent class
        self.Gp = 0.06 ** 2                                    # its channel shear stress starts from this
        base = Case.start(self, factor)
        self.nv = nv
        Yb = base[:self.m * (nc + 1)].reshape(self.m, nc + 1)
        x = self.x[self.i0:self.i1]
        wall = 1 - x if self.cyl else x
        Y = np.zeros((self.m, self.nv))
        Y[:, :nc + 1] = Yb
        Tc = 1 + 0.15 * self.M ** 2
        Y[:, nc + 1] = 1 + (Tc - 1) * (1 - (1 - wall) ** 4)
        Y[:, nc + 2] = 1.2 * np.minimum(1, wall) ** (1.0 / 7)
        ut = 0.06
        force = ut ** 2 * (2 if self.cyl else 1)
        if not self.turbulent:
            Y[:, :nc] = 0.0
            force = self.mu_w * (8 if self.cyl else 3)
        return np.concatenate([Y.ravel(), [force, Tc * 0.95]])

    def solve_comp(self, factor=1.0, tol=1e-9):
        ut = 0.06
        for cap in (0.5, 0.2, 0.05):
            try:
                return ptc(self, self.start_comp(factor), cap / ut, tol=tol, dt0=1e-4 / ut)
            except NoConvergence:
                if cap == 0.05:
                    raise
