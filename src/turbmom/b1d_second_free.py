"""Second, independent solver for the 1-D free-shear similarity equations (B1D).

Written from reports/turbmom_ops/b1d/solver_equations_free.md (and the model constants of solver_equations.md,
sections 2-4) only. It exists to check another code.

Method
  * Vertex-centred finite volumes on a graded (non-uniform) mesh; diffusion central, advection second-order
    upwind (upstream is the outer side) with a slope-ratio bound, cross-derivatives from three-point central
    differences, strain from the momentum equation's own stencil.
  * Momentum in its once-integrated form, marched from the centre with a BDF2 stencil:
    jets  g f' + p F f / eta^m = 0;  wakes  g f' + S eta f = 0;  mixing  g f' = q, q' + F f' = 0.
  * All unknowns (k, w or n~, f, F, q, wake eigenvalue) are coupled in one sparse Newton system with a
    complex-step Jacobian, driven by pseudo-time (backward Euler, mass = local streamwise velocity).

Note on the jet and wake conditions: the once-integrated form carries the symmetry condition and f(0) = 1, so
f(eta_e) = 0 is not imposed separately (the second-order problem would be over-determined by one condition).

The geometry index m of a FLOWS entry may be any number in [0, 1] (jets and wakes; extend FLOWS at run time).
The round-jet f_beta of k-omega is applied to the flow named "round_jet" only, as the sheet says.
"""

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import time

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

FLOWS = {
    "plane_jet": ("jet", 0, None),
    "round_jet": ("jet", 1, None),
    "plane_wake": ("wake", 0, None),
    "round_wake": ("wake", 1, None),
    "mixing_r0": ("mix", 0, 0.0),
    "mixing_r03": ("mix", 0, 0.3),
    "mixing_r06": ("mix", 0, 0.6),
    "mixing_r09": ("mix", 0, 0.9),
}
NTURB = {"lam": 0, "sa": 1, "kw": 2, "sst": 2}
LAMINAR = 1e-4
DT_MIN = 1e-5  # smallest pseudo-time step; below it a damped step is taken


# ---------------------------------------------------------------- complex-step safe helpers
def _abs(z):
    return np.where(z.real >= 0, z, -z)


def _max(a, b):
    return np.where(np.real(a) >= np.real(b), a, b)


def _min(a, b):
    return np.where(np.real(a) <= np.real(b), a, b)


# ---------------------------------------------------------------- mesh
def _central(x):
    """Three-point first-derivative weights (left, centre, right) at the interior nodes of x."""
    hl, hr = x[1:-1] - x[:-2], x[2:] - x[1:-1]
    return -hr / (hl * (hl + hr)), (hr - hl) / (hl * hr), hl / (hr * (hl + hr))


def _onesided(x, i, j, k):
    """Weights of the derivative at x[i] of the parabola through x[i], x[j], x[k]."""
    a, b = x[j] - x[i], x[k] - x[i]
    return -(a + b) / (a * b), b / (a * (b - a)), -a / (b * (b - a))


class Mesh:
    def __init__(self, eta, m):
        eta = np.asarray(eta, float)
        self.eta, self.m = eta, m
        n = self.nn = len(eta)
        self.h = np.diff(eta)
        mid = 0.5 * (eta[1:] + eta[:-1])
        self.area = np.abs(mid) ** m
        # weights of int |eta|^m f over each interval: F[i+1] - F[i] = wl f[i] + wr f[i+1]
        a, b = np.abs(eta[:-1]), np.abs(eta[1:])
        if m in (0, 1):  # trapezoidal rule on eta^m f
            self.wl, self.wr = 0.5 * self.h * a ** m, 0.5 * self.h * b ** m
        else:  # eta^m integrated exactly against piecewise-linear f (eta^m is not smooth at the axis)
            lo, hi = np.minimum(a, b), np.maximum(a, b)
            i0 = (hi ** (m + 1) - lo ** (m + 1)) / (m + 1)
            i1 = (hi ** (m + 2) - lo ** (m + 2)) / (m + 2)
            at_lo, at_hi = (hi * i0 - i1) / (hi - lo), (i1 - lo * i0) / (hi - lo)
            self.wl, self.wr = np.where(a <= b, at_lo, at_hi), np.where(a <= b, at_hi, at_lo)
        faces = np.concatenate(([eta[0]], mid, [eta[-1]]))
        prim = faces * np.abs(faces) ** m / (m + 1)
        self.vol = np.diff(prim)
        cl, cc, cr = _central(eta)
        self.cw = (np.r_[0, cl, 0], np.r_[0, cc, 0], np.r_[0, cr, 0])

        # one-sided stencils towards the outer side (advection) and the centre side (momentum march)
        self.centre = int(np.argmin(np.abs(eta)))
        sign = np.where(np.arange(n) >= self.centre, 1, -1)
        self.up_idx, self.up_w = np.zeros((n, 3), int), np.zeros((n, 3))
        self.in_idx, self.in_w = np.zeros((n, 3), int), np.zeros((n, 3))
        for i in range(n):
            for idx, wt, d in ((self.up_idx, self.up_w, sign[i]), (self.in_idx, self.in_w, -sign[i])):
                j, k = i + d, i + 2 * d
                idx[i] = i
                if idx is self.up_idx and i == self.centre:
                    continue  # the advective velocity vanishes there
                if not 0 <= j < n:
                    continue
                crosses = idx is self.in_idx and (i - self.centre) * (k - self.centre) < 0
                if 0 <= k < n and not crosses:
                    idx[i] = (i, j, k)
                    wt[i] = _onesided(eta, i, j, k)
                else:
                    idx[i] = (i, j, i)
                    wt[i] = (-1 / (eta[j] - eta[i]), 1 / (eta[j] - eta[i]), 0)

    def central(self, u):
        d = np.zeros_like(u)
        cl, cc, cr = self.cw
        d[1:-1] = cl[1:-1] * u[:-2] + cc[1:-1] * u[1:-1] + cr[1:-1] * u[2:]
        e = self.eta
        for i, j, k in ((0, 1, 2), (self.nn - 1, self.nn - 2, self.nn - 3)):
            a, b, c = _onesided(e, i, j, k)
            d[i] = a * u[i] + b * u[j] + c * u[k]
        if self.centre == 0:
            d[0] = 0  # symmetry
        return d

    def upwind(self, u):
        return self._biased(u, self.up_idx)

    def inward(self, u, bounded=True):
        if bounded:
            return self._biased(u, self.in_idx)
        return np.sum(self.in_w * u[self.in_idx], axis=1)

    def _biased(self, u, idx):
        """Second-order upwind derivative with a slope-ratio bound (a monotone scheme: no undershoot at fronts).

        s1, s2 are the slopes of the first and second upstream intervals; D = s1 (1 + c (1 - R)), R = s2/s1 held
        in [0, 2], so D keeps the sign of s1. Smooth data: R is near 1 and D is the three-point formula.
        """
        i, j, k = idx.T
        e = self.eta
        two = k != i  # three distinct nodes
        h1 = np.where(j != i, e[j] - e[i], 1.0)
        s1 = (u[j] - u[i]) / h1
        h2 = np.where(two, e[k] - e[j], 1.0)
        s2 = np.where(two, (u[k] - u[j]) / h2, 0)
        nz = np.abs(s1) > 1e-250
        R = np.where(nz, s2 / np.where(nz, s1, 1.0), 1.0)
        R = _min(_max(R, 0 * R), 2 + 0 * R)
        c = np.where(two, h1 / (h1 + np.where(two, h2, 0)), 0)
        return s1 * (1 + c * (1 - R))

    def diffuse(self, gam, phi):
        """(1/eta^m) (eta^m gam phi')' on the control volumes (zero flux through the domain ends)."""
        flux = self.area * 0.5 * (gam[1:] + gam[:-1]) * (phi[1:] - phi[:-1]) / self.h
        out = np.zeros_like(phi)
        out[:-1] += flux
        out[1:] -= flux
        return out / self.vol

    def interp(self, u, pts):
        return np.interp(np.atleast_1d(pts), self.eta, u)

    def crossing(self, u, level, last=False):
        """eta where u crosses level (first or last crossing, scanning outwards in eta)."""
        d = u - level
        idx = np.nonzero(np.signbit(d[:-1]) != np.signbit(d[1:]))[0]
        if len(idx) == 0:
            return None
        i = idx[-1] if last else idx[0]
        # parabola through the two bracketing nodes and a neighbour
        k = i - 1 if i > 0 else i + 2
        c = np.polyfit(self.eta[[i, i + 1, k]] - self.eta[i], d[[i, i + 1, k]], 2)
        lin = d[i] / (d[i] - d[i + 1]) * self.h[i]
        roots = [r.real for r in np.roots(c) if abs(r.imag) < 1e-14 and -1e-12 <= r.real <= self.h[i] + 1e-12]
        return self.eta[i] + (min(roots, key=lambda r: abs(r - lin)) if roots else lin)


def _segments(points, counts):
    """Node coordinates with piecewise linearly varying density between the given points."""
    out = [np.array([points[0]])]
    for a, b, n in zip(points[:-1], points[1:], counts):
        out.append(np.linspace(a, b, n + 1)[1:])
    return np.concatenate(out)


def make_nodes(kind, eta_e, n):
    """About n intervals per half domain, three quarters of them inside 0.65 eta_e, spacing smoothly varying."""
    s = np.linspace(0.0, 1.0, n + 1)
    # spacing grows smoothly from the core outwards
    d0, d1 = 0.65 / 0.75, 0.35 / 0.25
    dens = d0 + (d1 - d0) * 0.5 * (1 + np.tanh((s - 0.75) / 0.08))
    x = np.concatenate(([0.0], np.cumsum(0.5 * (dens[1:] + dens[:-1]))))
    eta = eta_e * x / x[-1]
    if kind == "wake":  # put a node on eta = 1
        i = int(np.argmin(np.abs(eta - 1.0)))
        i = min(max(i, 1), n - 1)
        eta = np.where(eta <= eta[i], eta / eta[i], 1.0 + (eta - eta[i]) * (eta_e - 1.0) / (eta_e - eta[i]))
        eta[i] = 1.0
    if kind == "mix":
        eta = np.concatenate((-eta[::-1], eta[1:]))
    return eta


# ---------------------------------------------------------------- the coupled discrete problem
class Problem:
    def __init__(self, flow, model, mesh, constant_g=None):
        self.kind, self.m, self.r = FLOWS[flow]
        self.flow, self.model, self.mesh, self.g_const = flow, model, mesh, constant_g
        self.p_ = 0.5 * (self.m + 1)
        self.secant = False  # Jacobian option for the k-omega stress limiter, see residual()
        self.nt = NTURB[model]
        self.i_f, self.i_F = self.nt, self.nt + 1
        self.i_q = self.nt + 2 if self.kind == "mix" else None
        self.nv = self.nt + (3 if self.kind == "mix" else 2)
        self.extra = 1 if self.kind == "wake" else 0
        self.N = mesh.nn * self.nv + self.extra
        nn = mesh.nn
        self.centre = mesh.centre
        if self.kind == "mix":
            self.fb = (self.r / (1 - self.r), 1.0 / (1 - self.r))
        if self.kind == "wake":
            self.i_one = int(np.argmin(np.abs(mesh.eta - 1.0)))
            assert abs(mesh.eta[self.i_one] - 1.0) < 1e-12
        self.edges = [nn - 1] + ([0] if self.kind == "mix" else [])
        self._colour()

    def _colour(self):
        nv, nn = self.nv, self.mesh.nn
        rows, cols = [], []
        node = np.arange(nn)
        for off in (-2, -1, 0, 1, 2):
            i = node[(node + off >= 0) & (node + off < nn)]
            for a in range(nv):
                for b in range(nv):
                    rows.append(i * nv + a)
                    cols.append((i + off) * nv + b)
        rows, cols = np.concatenate(rows), np.concatenate(cols)
        if self.kind == "mix":
            c = self.centre
            rows = np.concatenate((rows, [c * nv + self.i_f, c * nv + self.i_q]))
            cols = np.concatenate((cols, [self.i_f, (nn - 1) * nv + self.i_f]))
        if self.extra:
            s = nn * nv
            rows = np.concatenate((rows, np.arange(self.N), [s]))
            cols = np.concatenate((cols, np.full(self.N, s), [self.i_one * nv + self.i_f]))
        pat = sp.csc_matrix((np.ones(len(rows)), (rows, cols)), shape=(self.N, self.N))
        pat.sum_duplicates()
        self.pat_rows = pat.indices.copy()
        self.pat_cols = np.repeat(np.arange(self.N), np.diff(pat.indptr))
        colour = ((node % 5)[:, None] * nv + np.arange(nv)[None, :]).ravel()
        ncol = 5 * nv
        if self.kind == "mix":  # columns with a far row get their own colour
            for i in (0, nn - 1):
                colour[i * nv + self.i_f] = ncol
                ncol += 1
        if self.kind == "wake":
            colour = np.concatenate((colour, [ncol]))
            ncol += 1
        self.colour, self.ncol = colour, ncol

    # ---- residual
    def residual(self, u, edge):
        mesh, m, nv, p_ = self.mesh, self.m, self.nv, self.p_
        nn = mesh.nn
        U = u[: nn * nv].reshape(nn, nv)
        S = u[-1] if self.extra else None
        R = np.zeros((nn, nv), u.dtype)
        f, F = U[:, self.i_f], U[:, self.i_F]
        eta = mesh.eta
        ae = np.abs(eta)
        Fm = np.where(ae > 0, F / np.where(ae > 0, ae ** m, 1.0), 0)

        if self.model == "lam":
            g = self.g_const * np.ones(nn, u.dtype)
        else:
            sm = _abs(mesh.inward(f, bounded=self.kind != "mix"))  # |f'|, the momentum equation's stencil
            if self.model == "sa":
                g = U[:, 0]
            else:
                kap, w = U[:, 0], U[:, 1]
                g = kap / (_max(w, (0.875 / 0.3) * sm) if self.model == "kw" else w)

        # ---- momentum (from the centre outwards) and F = int_0 eta^m f (trapezoidal)
        c = self.centre
        dF = (F[1:] - F[:-1] - mesh.wl * f[:-1] - mesh.wr * f[1:]) / mesh.h
        R[c + 1:, self.i_F] = dF[c:]
        R[:c, self.i_F] = dF[:c]
        R[c, self.i_F] = F[c]
        df = mesh.inward(f)
        gm = g
        if self.secant and self.model == "kw":
            # same value, but the complex step does not see |f'| inside the limiter. Where the limiter is active the
            # shear stress g f' = +-0.3 k is flat in f', so the true Jacobian lets Newton jump between the two signs.
            gm = kap / _max(w, (0.875 / 0.3) * np.real(sm))
        if self.kind == "jet":
            R[:, self.i_f] = gm * df + p_ * Fm * f
        elif self.kind == "wake":
            R[:, self.i_f] = gm * df + S * eta * f
        else:
            q = U[:, self.i_q]
            df_q = mesh.inward(q)
            R[:, self.i_f] = g * mesh.inward(f, bounded=False) - q
            R[:, self.i_q] = df_q + F * mesh.inward(f, bounded=False)
        if self.kind == "mix":
            R[c, self.i_f] = f[0] - self.fb[0]
            R[c, self.i_q] = f[nn - 1] - self.fb[1]
        else:
            R[0, self.i_f] = f[0] - 1.0

        # ---- turbulence
        if self.nt:
            An = p_ * Fm if self.kind == "jet" else (S * eta if self.kind == "wake" else F)
        if self.model == "sa":
            cb1, cb2, sig = 0.1355, 0.622, 2.0 / 3.0
            n = U[:, 0]
            dn = mesh.central(n)
            adv = An * mesh.upwind(n)
            if self.kind == "jet":
                adv = adv - (1 - p_) * f * n
            elif self.kind == "wake":
                adv = adv + S * m * n
            else:
                adv = adv - f * n
            R[:, 0] = mesh.diffuse(n / sig, n) + cb1 * sm * n + cb2 / sig * dn * dn + adv
        elif self.nt == 2:
            dk, dw = mesh.central(kap), mesh.central(w)
            advk, advw = An * mesh.upwind(kap), An * mesh.upwind(w)
            if self.kind == "jet":
                advk = advk + 2 * p_ * f * kap
                advw = advw + (1 + p_) * f * w
            elif self.kind == "wake":
                advk = advk + S * 2 * (m + 1) * kap
                advw = advw + S * (m + 2) * w
            else:
                advw = advw + f * w
            prod = _min(g * sm ** 2, 20 * 0.09 * w * kap)
            if self.model == "kw":
                beta = 0.0708
                if self.flow == "round_jet":
                    e2 = np.where(ae > 0, eta ** 2, 1.0)
                    stretch = np.where(ae > 0, f - p_ * F / e2, 0.5 * f)
                    chi = _abs(0.25 * sm ** 2 * stretch / (0.09 * w) ** 3)
                    beta = 0.0708 * (1 + 85 * chi) / (1 + 100 * chi)
                wh = _max(w, (0.875 / 0.3) * sm)
                cross = dk * dw
                srcw = (13.0 / 25.0) * sm ** 2 * w / wh - beta * w ** 2 + 0.125 * _max(cross, 0 * cross) / w
                Gk, Gw = 0.6 * kap / w, 0.5 * kap / w
            else:
                al2 = 0.0828 / 0.09 - 0.856 * 0.41 ** 2 / 0.3
                srcw = al2 * sm ** 2 - 0.0828 * w ** 2 + 2 * 0.856 * dk * dw / w
                Gk, Gw = 1.0 * g, 0.856 * g
            R[:, 0] = mesh.diffuse(Gk, kap) + prod - 0.09 * w * kap + advk
            R[:, 1] = mesh.diffuse(Gw, w) + srcw + advw

        for k in range(self.nt):
            for node in self.edges:
                R[node, k] = U[node, k] - edge[k]
        out = R.ravel()
        if self.extra:
            out = np.concatenate((out, [f[self.i_one] - 0.5]))
        return out

    def jacobian(self, u, edge):
        h = 1e-30
        data = np.zeros(len(self.pat_rows))
        uc = u.astype(complex)
        col_of_entry = self.colour[self.pat_cols]
        for c in range(self.ncol):
            sel = col_of_entry == c
            if not sel.any():
                continue
            v = uc.copy()
            v[self.colour == c] += 1j * h
            r = self.residual(v, edge).imag / h
            data[sel] = r[self.pat_rows[sel]]
        return sp.csc_matrix((data, (self.pat_rows, self.pat_cols)), shape=(self.N, self.N))

    # ---- functionals
    def fields(self, u):
        U = u[: self.mesh.nn * self.nv].reshape(self.mesh.nn, self.nv)
        return U

    def eddy(self, u):
        U = self.fields(u)
        if self.model == "lam":
            return self.g_const * np.ones(self.mesh.nn)
        if self.model == "sa":
            return U[:, 0]
        kap, w = U[:, 0], U[:, 1]
        if self.model == "sst":
            return kap / w
        # k-omega: with the stress limiter
        df = self.mesh.inward(U[:, self.i_f], bounded=self.kind != "mix")
        return kap / np.maximum(w, (0.875 / 0.3) * np.abs(df))

    def length(self, u):
        if self.kind == "wake":
            return 1.0
        f = self.fields(u)[:, self.i_f]
        if self.kind == "jet":
            return self.mesh.crossing(f, 0.5)
        lo = self.r / (1 - self.r)
        a = self.mesh.crossing(f, lo + 0.1)
        b = self.mesh.crossing(f, lo + 0.9, last=True)
        return None if a is None or b is None else abs(b - a)

    def S_value(self, u):
        if self.kind == "wake":
            return float(u[-1])
        L = self.length(u)
        if L is None:
            return None
        if self.kind == "jet":
            return float(L)
        return float((1 + self.r) / (2 * (1 - self.r)) * L)

    def eta01(self, u):
        """largest |eta| with |f - f_edge| = 0.01, or None if the domain is too small."""
        f = self.fields(u)[:, self.i_f]
        e = self.mesh.eta
        if self.kind != "mix":
            if f[-1] >= 0.01:
                return None
            return self.mesh.crossing(f, 0.01, last=True)
        a = self.mesh.crossing(f, self.fb[0] + 0.01)
        b = self.mesh.crossing(f, self.fb[1] - 0.01, last=True)
        if a is None or b is None:
            return None
        v = max(abs(a), abs(b))
        return None if v > 0.98 * e[-1] else v

    def edge_values(self, u, level):
        if not self.nt:
            return []
        L = self.length(u)
        if L is None or not L > 0:
            L = self.mesh.eta[-1] / 6
        gmax = float(np.max(self.eddy(u)))
        if self.model == "sa":
            return [10.0 ** -(3 + level) * gmax]
        we = 10.0 ** -(2 + level) / L
        ge = 10.0 ** -(3 + level) * gmax
        return [ge * we, we]


# ---------------------------------------------------------------- initial state and marching
def initial_state(pb, start):
    mesh = pb.mesh
    eta = mesh.eta
    L0 = 1.0 if pb.kind == "wake" else 0.1
    U = np.zeros((mesh.nn, pb.nv))
    if pb.kind == "mix":
        from scipy.special import erf

        f = pb.fb[0] + 0.5 * (1 + erf(1.8124 * eta / L0))
    else:
        f = np.exp(-np.log(2) * (eta / L0) ** 2)
    U[:, pb.i_f] = f
    # F = int_0^eta s^m f
    cum = np.concatenate(([0.0], np.cumsum(mesh.wl * f[:-1] + mesh.wr * f[1:])))
    U[:, pb.i_F] = cum - cum[pb.centre]
    g_in = 0.02 * L0 * (10.0 if start == 2 else 1.0)
    if pb.model != "lam":
        inside = 0.5 * (1 - np.tanh((np.abs(eta) - 2 * L0) / (0.25 * L0)))
        L = {"wake": 1.0, "jet": L0, "mix": L0}[pb.kind]
        we, ge = 1e-2 / L, 1e-3 * g_in
        if pb.model == "sa":
            U[:, 0] = inside * g_in + (1 - inside) * ge
        else:
            U[:, 0] = inside * 0.01 + (1 - inside) * ge * we
            U[:, 1] = inside * 0.01 / g_in + (1 - inside) * we
    if pb.kind == "mix":
        g = pb.g_const if pb.model == "lam" else g_in
        U[:, pb.i_q] = g * 1.8124 / L0 / np.sqrt(np.pi) * np.exp(-(1.8124 * eta / L0) ** 2)
    u = U.ravel()
    if pb.extra:
        g = pb.g_const if pb.model == "lam" else g_in
        u = np.concatenate((u, [2 * g * np.log(2)]))
    return u


def march(pb, u, level, budget, tol=1e-6, maxit=3000, verbose=False, dt0=None, dt_scale=1e-4):
    """Pseudo-time / Newton iteration. Returns (u, status, dt).

    Step control measures changes relative to phi + ambient + dt_scale * max(phi).
    At most ``maxit`` pseudo-time steps; ``budget`` = [steps left on this path] is counted down.
    """
    nn, nv, nt = pb.mesh.nn, pb.nv, pb.nt
    dt = dt0 if dt0 else (0.05 if nt else 1e30)
    if pb.kind == "wake" and nt and not dt0:
        dt = 0.5
    fails = 0
    for it in range(maxit):
        if budget[0] <= 0:
            return u, "step limit", dt
        budget[0] -= 1
        edge = pb.edge_values(u, level)
        R = pb.residual(u, edge)
        J = pb.jacobian(u, edge)
        if nt:
            f = pb.fields(u)[:, pb.i_f]
            vel = np.ones(nn) if pb.kind == "wake" else np.maximum(f, 0) + 0.05
            d = np.zeros(pb.N)
            for k in range(nt):
                dd = vel / dt
                dd[pb.edges] = 0
                d[k: nn * nv: nv] = dd
            J = J - sp.diags(d, format="csc")
        try:
            du = -splu(J.tocsc()).solve(R)
        except RuntimeError as exc:
            if "singular" not in str(exc).lower():      # SPEC section 4: only a named numerical failure is a status
                raise
            du = np.full(pb.N, np.nan)
        ok = np.all(np.isfinite(du))
        dth = dmom = conv = np.inf
        if ok:
            D = du[: nn * nv].reshape(nn, nv)
            dmom = np.max(np.abs(D[:, pb.i_f]))
            if nt:
                phi = pb.fields(u)[:, :nt]
                top = np.max(phi, axis=0)
                dth = np.max(np.abs(D[:, :nt]) / (phi + np.asarray(edge) + dt_scale * top))
                conv = np.max(np.abs(D[:, :nt]) / (phi + np.asarray(edge)))
        if verbose and ok and (it % 20 == 0):
            where = ""
            if nt:
                i, k = divmod(int(np.argmax(np.abs(D[:, :nt]) / (phi + np.asarray(edge)))), nt)
                where = f" var {k} node {i}/{nn}"
            print(f"   it {it} dt {dt:.1e} dth {dth:.1e} conv {conv:.1e} df {dmom:.1e}{where}", flush=True)
        if not ok or (nt and (dth > 3 or dmom > 0.3)):
            dt = min(dt, 1e12) / 3
            fails += 1
            if nt and dt > DT_MIN:
                continue
            if not ok:
                return u, "singular", dt
        step = 1.0
        if nt:
            step = min(1.0, 3.0 / max(dth, 1e-30), 0.3 / max(dmom, 1e-30))
        if not nt and dmom > 0.3:
            step = 0.3 / dmom
        trial = u + step * du
        if nt:
            V = trial[: nn * nv].reshape(nn, nv)
            # transient guard only: convergence is judged on the unclipped Newton step
            V[:, :nt] = np.maximum(V[:, :nt], 0.2 * u[: nn * nv].reshape(nn, nv)[:, :nt])
            V[:, :nt] = np.maximum(V[:, :nt], 1e-4 * np.asarray(edge))
        if pb.kind == "wake":
            trial[-1] = max(trial[-1], 0.3 * u[-1])
        u = trial
        if nt:
            if conv < tol and dmom < 0.1 * tol and dt > 1e6:
                return u, "ok", dt
            if dth < 0.2:
                dt *= 2.0
            elif dth < 0.6:
                dt *= 1.3
            elif dth > 1.5:
                dt /= 1.5
            dt = min(max(dt, DT_MIN), 1e14)
            L = pb.length(u)
            gm = np.max(pb.eddy(u))
            if L and gm / L < 0.1 * LAMINAR:
                return u, "laminar", dt
        elif dmom < 1e-10:
            return u, "ok", dt
    return u, "maxit", dt


def transfer(old, u, new):
    """Interpolate a solution onto another mesh (values outside the old domain: edge values)."""
    U = old.fields(u)
    pts = np.clip(new.mesh.eta, old.mesh.eta[0], old.mesh.eta[-1])
    V = np.zeros((new.mesh.nn, new.nv))
    for k in range(new.nv):
        V[:, k] = old.mesh.interp(U[:, k], pts)
    v = V.ravel()
    if new.extra:
        v = np.concatenate((v, [u[-1]]))
    return v


def solve(flow, model, ambient_level=3, start=1, constant_g=None, n0=60, max_intervals=25600,
          grid_tol=2e-4, iter_tol=1e-6, domain_factor=1.0, max_steps=100000, allow_seed=False, verbose=False):
    """Solve one free-shear flow.

    ``n0`` intervals per half domain at first, doubled until S changes by < grid_tol; no grid has more than
    ``max_intervals`` intervals in total (for mixing layers both halves count). If the next doubling would pass
    that, the last pair is (max_intervals / 2, max_intervals). ``max_steps`` limits the pseudo-time steps of one
    path; no wall-clock limit enters.

    The start is always the sheet's (``start`` = 1 or 2), tried with two pseudo-time step controls in a fixed
    order; k-omega then repeats both with the "secant" momentum Jacobian (same residual and stopping rule, see
    Problem.residual). ``allow_seed=True`` (k-omega only; not one of the sheet's starts) adds marches begun from the SST
    level-0 solution. resolution["path"] is the path of the returned result (the first one if all are
    unconverged) and resolution["tried"] lists every path attempted with its outcome.
    """
    paths = [(1e-4, None, False), (1e-7, None, False)]
    if model == "kw":
        paths += [(1e-4, None, True), (1e-7, None, True)]
        if allow_seed:
            paths += [(1e-4, "sst", False), (1e-7, "sst", False)]
    if model == "lam":
        paths = [(1e-4, None, False)]
    t0 = time.time()
    first, tried = None, []
    for dt_scale, seed, secant in paths:
        budget = [max_steps]
        res = _solve(flow, model, ambient_level, start, constant_g, n0, max_intervals, grid_tol, iter_tol,
                     domain_factor, budget, verbose, dt_scale, seed, secant=secant)
        path = {"dt_scale": dt_scale, "seed": seed or "sheet start",
                "momentum_jacobian": "secant" if secant else "tangent"}
        tried.append(dict(path, status=res["status"], why=res["why"], steps=max_steps - budget[0]))
        res["resolution"].update(path=path, tried=tried, seconds=round(time.time() - t0, 1))
        if res["status"] != "unconverged":
            return res
        first = first or res
    first["resolution"]["seconds"] = round(time.time() - t0, 1)
    return first


def _solve(flow, model, ambient_level, start, constant_g, n0, max_intervals, grid_tol, iter_tol, domain_factor,
           budget, verbose, dt_scale, seed, level0=False, secant=False):
    kind, m, r = FLOWS[flow]
    if model == "lam" and constant_g is None:
        raise ValueError("model 'lam' needs constant_g")
    halves = 2 if kind == "mix" else 1
    n_cap = max_intervals // halves

    def out(status, why, S=None, grid_change=None, n=None):
        return {"status": status, "why": why, "S": S, "grid_change": grid_change,
                "resolution": {"intervals_per_half": n, "intervals_total": None if n is None else halves * n,
                               "ambient_level": ambient_level}}

    def build(eta_e, n):
        pb = Problem(flow, model, Mesh(make_nodes(kind, eta_e, n), m), constant_g)
        pb.secant = secant
        return pb

    eta_e = {"jet": 1.2, "wake": 8.0, "mix": 0.6}[kind]
    if model == "lam":
        g = constant_g
        eta_e = {"jet": 20 * np.sqrt(g), "wake": 1.0 * 9, "mix": 8 * np.sqrt(g) / min(1.0, 1.0)}[kind]
    n = n0
    pb = build(eta_e, n)
    u = initial_state(pb, start)
    turb = model != "lam"
    if seed:
        got = _solve(flow, seed, 0, start, None, n0, max_intervals, grid_tol, iter_tol, domain_factor,
                     budget, verbose, 1e-4, None, level0=True)
        if "state" not in got:
            return out("unconverged", "the seeding SST run did not reach its level-0 solution", n=n)
        eta_e, u = got["state"]
        pb = build(eta_e, n)

    def converge(pb, u, level, dt0=None):
        u2, st, _ = march(pb, u, level, budget, tol=iter_tol, verbose=verbose, dt0=dt0, dt_scale=dt_scale)
        return u2, st

    def laminar(pb, u):
        L = pb.length(u)
        return turb and L is not None and np.max(pb.eddy(u)) / L < LAMINAR

    # domain at ambient level 0
    hist = []
    for k in range(40):
        u, st = converge(pb, u, 0, dt0=None if k == 0 and not seed else 1.0)
        if verbose:
            print(f"  domain pass {k}: {st}", flush=True)
        if st == "laminar" or (st == "ok" and laminar(pb, u)):
            return out("laminar", "max eddy viscosity over length below the laminar limit", n=n)
        if st != "ok":
            return out("unconverged", f"level-0 domain iteration: {st}", n=n)
        e01 = pb.eta01(u)
        new_e = 2 * eta_e if e01 is None else 3 * e01 * domain_factor
        if e01 is not None and abs(new_e / eta_e - 1) < 2e-3:
            break
        if e01 is not None:
            hist.append((np.log(eta_e), np.log(new_e / eta_e)))
            if len(hist) > 1:
                (x0, r0), (x1, r1) = hist[-2], hist[-1]
                if abs(r1 - r0) > 1e-12 and (x1 - r1 * (x1 - x0) / (r1 - r0) - x1) * r1 > 0:
                    new_e = np.exp(x1 - r1 * (x1 - x0) / (r1 - r0))  # secant, same direction as the plain step
            if verbose:
                print(f"  domain mismatch {abs(np.log(3 * e01 * domain_factor / eta_e)):.1e}", flush=True)
        new_e = min(max(new_e, 0.4 * eta_e), 2.5 * eta_e)
        new = build(new_e, n)
        u = transfer(pb, u, new)
        pb, eta_e = new, new_e
    else:
        return out("unconverged", "domain iteration did not become consistent", n=n)

    if level0:
        res = out("level0", "level-0 state", n=n)
        res["state"] = (eta_e, u)
        return res

    # ambient levels
    if turb:
        for j in range(1, ambient_level + 1):
            u, st = converge(pb, u, j, dt0=1.0)
            if verbose:
                print(f"  level {j}: {st}", flush=True)
            if st == "laminar":
                return out("laminar", "max eddy viscosity over length below the laminar limit", n=n)
            if st != "ok":
                return out("unconverged", f"ambient level {j}: {st}", n=n)

    # grid refinement
    S = pb.S_value(u)
    change = None
    def regrid(pb, u, n_new):
        new = build(eta_e, n_new)
        v, st = converge(new, transfer(pb, u, new), ambient_level, dt0=10.0)
        if st != "ok":
            v, st = converge(new, transfer(pb, u, new), ambient_level, dt0=0.01)
        return new, v, st

    while True:
        if 2 * n > n_cap:
            if n >= n_cap:
                return out("unconverged", "grid change still above the limit on the finest grid", S, change, n)
            if n != n_cap // 2:  # so that the last comparison is a true doubling ending on the finest grid
                new, v, st = regrid(pb, u, n_cap // 2)
                if st != "ok":
                    return out("unconverged", f"refinement: {st}", None, change, n)
                pb, u, n = new, v, n_cap // 2
                S = pb.S_value(u)
                continue
        new, v, st = regrid(pb, u, 2 * n)
        if st != "ok":
            return out("unconverged", f"refinement: {st}", None, change, n)
        pb, u, n = new, v, 2 * n
        S_new = pb.S_value(u)
        change = abs(S_new / S - 1)
        S = S_new
        if verbose:
            print(f"  intervals {halves * n}: relative change {change:.1e}", flush=True)
        if change < grid_tol:
            break
    if laminar(pb, u):
        return out("laminar", "max eddy viscosity over length below the laminar limit", None, change, n)
    if not turb and constant_g / pb.length(u) < LAMINAR:
        return out("laminar", "converged; below the laminar limit", S, change, n)
    return out("turbulent", "converged", S, change, n)


# ---------------------------------------------------------------- exact checks (constant eddy viscosity)
def exact_S(flow, g):
    kind, m, r = FLOWS[flow]
    if kind == "wake":
        return 2 * g * np.log(2)
    if kind == "mix":
        return mixing_reference(r, g)
    if m == 0:
        return 2 * np.sqrt(g) * np.arccosh(np.sqrt(2))
    if m == 1:
        return np.sqrt(8 * g * (np.sqrt(2) - 1))
    return jet_reference(m, g)


def jet_reference(m, g):
    """Constant-viscosity jet of any geometry index, by scipy solve_ivp from a series start at the axis."""
    from scipy.integrate import solve_ivp

    p = 0.5 * (m + 1)
    e0 = 1e-5 * np.sqrt(g)

    def fun(e, y):
        f, F = y
        return [-p * F * f / (g * e ** m), e ** m * f]

    def half(e, y):
        return y[0] - 0.5

    half.terminal = True
    y0 = [1 - p * e0 ** 2 / (2 * g * (m + 1)), e0 ** (m + 1) / (m + 1)]
    sol = solve_ivp(fun, (e0, 100 * np.sqrt(g)), y0, method="DOP853", rtol=1e-12, atol=1e-14, events=half)
    return float(sol.t_events[0][0])


def mixing_reference(r, g):
    """Constant-viscosity mixing layer with scipy solve_bvp; the two halves are mapped onto [0, 1]."""
    from scipy.integrate import solve_bvp
    from scipy.special import erf

    lo, hi = r / (1 - r), 1 / (1 - r)
    E = 14 * np.sqrt(g) * max(1.0, np.sqrt(1 - r))

    def fun(t, y):
        fm, qm, Fm, fp, qp, Fp = y
        # left half: eta = -E t ; right half: eta = E t
        return np.vstack((-E * qm / g, E * Fm * qm / g, -E * fm, E * qp / g, -E * Fp * qp / g, E * fp))

    def bc(a, b):
        return np.array([a[0] - a[3], a[1] - a[4], a[2], a[5], b[0] - lo, b[3] - hi])

    t = np.linspace(0, 1, 400)
    mid = 0.5 * (lo + hi)
    s = np.sqrt(2 * g / mid)
    y = np.zeros((6, len(t)))
    for off, sign in ((0, -1), (3, 1)):
        z = sign * E * t / s
        y[off] = lo + 0.5 * (1 + erf(z))
        y[off + 1] = g * np.exp(-z ** 2) / s / np.sqrt(np.pi)
        y[off + 2] = sign * E * t * mid
    sol = solve_bvp(fun, bc, t, y, tol=1e-9, max_nodes=200000)
    assert sol.success, sol.message
    tt = np.linspace(0, 1, 200001)
    Y = sol.sol(tt)
    eta = np.concatenate((-E * tt[::-1], E * tt[1:]))
    f = np.concatenate((Y[0][::-1], Y[3][1:]))
    W = np.interp(lo + 0.9, f, eta) - np.interp(lo + 0.1, f, eta)
    return (1 + r) / (2 * (1 - r)) * W
