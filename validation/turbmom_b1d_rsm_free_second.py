"""Second, independent code for SSG/LRR-omega free shear in similarity form.

Written from reports/turbmom_ops/b1d/baseline_rsm.md (sections 3-6, 9), SPEC.md section 4, rows_f7_f5t.md sections 2-4
and rsm_free_altered.md only.  Free shear: d = infinity, so F1 = 0 (outer constants).

Discretisation (staggered finite differences on a uniform grid; NOT a cell finite-volume scheme with collocated velocity):
  * velocity f and its integral F live on the NODES (one on eta = 0: axis / symmetry plane / dividing streamline);
  * all turbulence quantities (R11, R22, R33, R12, omega) live on the MIDPOINTS, so no stress is ever interpolated
    into another's production or pressure-strain term; the velocity gradient there is the compact two-node difference;
  * half domain: mirror images across eta = 0; free edges: the cell beyond the edge holds the ambient value;
  * momentum is used once integrated for jets and wakes (G = 0 at every midpoint), written as d f/d(pseudo-time);
    F by the trapezoidal rule (round jet: in eta^2); the velocity in the convective momentum term is biased to the outer (upstream) side;
  * central second-order differences, except convection: second-order upwind with van Albada limited slopes, for the
    positive quantities written as r (ln r)'; the omega cross term is formed from one-cell gradients at the faces;
  * normal stresses and omega are Newton unknowns through their logarithms, so every iterate has them positive;
    pseudo-transient Newton with a complex-step Jacobian; a start-up added viscosity is taken down to exactly zero.

A grid solve whose three stages all fail is tried again from the transferred state with each unknown times 1 + 1e-13
N(0,1), fixed seeds 1, 2, 3 (every case, start and grid; the first attempt is always unperturbed).  Seeds 1 to 3 were
known to work, on mixing_r03 start 1 at 25600 cells, when this rule was written.  Which solves were retried is not
printed: each values file (one per processor class) records it for the run that wrote it.

Cases: mixing_r03 (published constants); plane_jet, round_jet, plane_wake (ALTERED constants only).  The round wake is
listed in frozen_inputs.json and is not solved (parent's answer, 2026-12-23).
Nothing from which a spreading rate, width or scale could be read is printed; values go to a JSON file only.

Usage: python validation/turbmom_b1d_rsm_free_second.py CASE [CASE ...]
"""
import json
import os
import sys
import warnings

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

HERE = os.path.dirname(os.path.abspath(__file__))
FROZEN = os.path.join(HERE, "..", "reports", "turbmom_ops", "b1d", "frozen_inputs.json")
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from verify_logs import machine_class  # noqa: E402

# one values file per processor class (rounding decides which first attempts fail)
OUT = os.path.join(HERE, "turbmom_b1d_rsm_free_second_values_{}." + (machine_class() or "unknown") + ".json")

CMU = 0.09
PUBLISHED = dict(alpha=0.44, beta=0.0828, sigma=0.856, sigma_d=1.712, C1=1.7, C1s=0.9, C2=1.05, C3=0.8, C3s=0.65,
                 C4=0.625, C5=0.2, D=0.22)
ALTERED = dict(PUBLISHED, D=0.264, beta=0.09936)

# name: (kind, m, velocity ratio, constants)
CASES = {
    "mixing_r03": ("mixing", 0, 0.3, "published"),
    "plane_jet": ("jet", 0, None, "altered"),
    "round_jet": ("jet", 1, None, "altered"),
    "plane_wake": ("wake", 0, None, "altered"),
}
GRID_LIMIT = 2e-4
SRATE = 0.1  # pseudo-time rate of the wake eigenvalue (no effect on the converged state)
NV = 7  # per node: f, F, ln R11, ln R22, ln R33, ln omega, R12(i+1/2)
IF, IG, I11, I22, I33, IW, I12 = range(NV)
TRANSPORT = (I11, I22, I33, IW, I12)
NAMES = ("momentum", "F-integral", "R11", "R22", "R33", "omega", "R12")


def check_frozen(name):
    """A name listed as a frozen input is solved with the altered constants only, never with the published ones."""
    with open(FROZEN) as fh:
        free = json.load(fh)["free"]
    model = CASES[name][3]
    listed = name in free
    print(f"[{name}] constants: {model}; name listed in frozen_inputs.json 'free': {listed}")
    if listed:
        assert model == "altered", "the published constants are never run on a frozen input"
    else:
        assert name == "mixing_r03", "only the off-row cases of the order"


def interp_weights(eta, x0):
    """Cubic Lagrange interpolation weights for the node values at x0."""
    h = eta[1] - eta[0]
    j = int(np.clip(int((x0 - eta[0]) / h) - 1, 0, len(eta) - 4))
    xs = eta[j:j + 4]
    w = np.array([np.prod([(x0 - b) / (a - b) for b in xs if b != a]) for a in xs])
    return j, w


class Problem:
    def __init__(self, name, n, dom, amb, c):
        self.name = name
        self.kind, self.m, self.r, _ = CASES[name]
        self.p = 0.5 * (self.m + 1)
        self.c = c
        self.n = n
        self.dom = dom
        self.k_e, self.w_e = amb
        self.nu_a = 0.0
        if self.kind == "mixing":
            self.eta = np.linspace(-dom, dom, n + 1)
            self.ic = n // 2
            self.eta[self.ic] = 0.0
        else:
            self.eta = np.linspace(0.0, dom, n + 1)
            self.ic = 0
        self.h = self.eta[1] - self.eta[0]
        self.em = 0.5 * (self.eta[1:] + self.eta[:-1])
        self.wake = self.kind == "wake"
        self.size = (n + 1) * NV + (1 if self.wake else 0)
        if self.wake:
            self.j1, self.w1 = interp_weights(self.eta, 1.0)

    # ------------------------------------------------------------------ pressure-strain (3x3, only 12 off-diagonal)
    def rhs_stress(self, r11, r22, r33, r12, w, e1, e2, e3, sh):
        """Production and pressure-strain of the four stresses.  sh = d U1 / d x2 in scaled form."""
        c = self.c
        k = 0.5 * (r11 + r22 + r33)
        eps = CMU * k * w
        a11, a22, a33, a12 = r11 / k - 2 / 3, r22 / k - 2 / 3, r33 / k - 2 / 3, r12 / k
        II = a11 ** 2 + a22 ** 2 + a33 ** 2 + 2 * a12 ** 2
        s12 = w12 = 0.5 * sh
        P11 = -2 * (r11 * e1 + r12 * sh)
        P22 = -2 * r22 * e2
        P33 = -2 * r33 * e3
        P12 = -(r22 * sh + r12 * (e1 + e2))
        P = 0.5 * (P11 + P22 + P33)
        A = c["C1"] * eps + c["C1s"] * P
        q = c["C3"] - c["C3s"] * np.sqrt(II + 1e-300)
        trAS = a11 * e1 + a22 * e2 + a33 * e3 + 2 * a12 * s12
        aa11 = a11 ** 2 + a12 ** 2
        aa22 = a22 ** 2 + a12 ** 2
        aa33 = a33 ** 2
        aa12 = a12 * (a11 + a22)
        # (a S + S a)
        as11 = 2 * (a11 * e1 + a12 * s12)
        as22 = 2 * (a22 * e2 + a12 * s12)
        as33 = 2 * a33 * e3
        as12 = (a11 + a22) * s12 + a12 * (e1 + e2)
        # (a W^T + W a^T), W12 = -W21 = w12
        aw11 = 2 * a12 * w12
        aw22 = -2 * a12 * w12
        aw12 = (a22 - a11) * w12

        def pi(a, aa, s, as_, aw, d):
            return (-A * a + c["C2"] * eps * (aa - d * II / 3) + q * k * s
                    + c["C4"] * k * (as_ - d * (2 / 3) * trAS) + c["C5"] * k * aw)

        S11 = P11 + pi(a11, aa11, e1, as11, aw11, 1) - (2 / 3) * eps
        S22 = P22 + pi(a22, aa22, e2, as22, aw22, 1) - (2 / 3) * eps
        S33 = P33 + pi(a33, aa33, e3, as33, 0.0, 1) - (2 / 3) * eps
        S12 = P12 + pi(a12, aa12, s12, as12, aw12, 0)
        return S11, S22, S33, S12, P, k

    def strains(self, f, F_over, sh, eta, f_for_e):
        """e1, e2, e3 of exact production; F_over = F/eta^(m+1)."""
        z = 0.0 * f_for_e
        if self.kind == "jet":
            p, m = self.p, self.m
            e1 = -p * f_for_e - eta * sh
            e2 = f_for_e + eta * sh - p * f_for_e + p * m * F_over
            e3 = f_for_e - p * F_over if m else z
            return e1, e2, e3
        if self.kind == "mixing":
            return -eta * sh, eta * sh, z
        return z, z, z

    # ------------------------------------------------------------------ residual
    def residual(self, x, S=None, parts=False):
        n, m, h, eta, em = self.n, self.m, self.h, self.eta, self.em
        X = x[: (n + 1) * NV].reshape(n + 1, NV)
        if self.wake:
            S = np.exp(x[-1]) if S is None else S  # the unknown is ln S, so that S stays positive
        f, F = X[:, IF], X[:, IG]
        r11, r22, r33, w = (np.exp(X[:n, i]) for i in (I11, I22, I33, IW))
        r12 = X[:n, I12]
        c = self.c
        dtype = X.dtype
        half = self.kind != "mixing"
        sign = -1.0 if self.wake else 1.0  # shear rate dU1/dx2 = sign * df/deta

        fm = 0.5 * (f[1:] + f[:-1])  # midpoints
        Fm = 0.5 * (F[1:] + F[:-1])
        if self.kind == "jet" and m:
            # round jet: F = int f d(eta^2 / 2).  The mean of the two node values is twice F at the first midpoint, which
            # puts a grid-independent jump of f next to the axis
            Fm = F[:-1] + 0.5 * (em ** 2 - eta[:-1] ** 2) * (3 * f[:-1] + f[1:]) / 4
        sh = sign * (f[1:] - f[:-1]) / h
        FoM = 0.0 * Fm
        adv = 0.0 * Fm  # convection velocity F/eta^m
        if self.kind == "jet":
            FoM = Fm / em ** (m + 1)
            adv = Fm / em ** m
        elif self.kind == "mixing":
            adv = Fm
        e1, e2, e3 = self.strains(f, FoM, sh, em, fm)
        S11, S22, S33, S12, P, k = self.rhs_stress(r11, r22, r33, r12, w, e1, e2, e3, sh)

        # ---- two ghost cells on each side
        amb_r = np.full(2, 2 / 3 * self.k_e)
        amb_w = np.full(2, self.w_e)
        zero = np.zeros(2)

        def ghost(v, amb, parity):
            left = parity * v[[1, 0]] if half else amb
            return np.concatenate((left, v, amb))

        g11, g22, g33 = (ghost(v, amb_r, 1) for v in (r11, r22, r33))
        gw = ghost(w, amb_w, 1)
        g12 = ghost(r12, zero, -1)
        gk = 0.5 * (g11 + g22 + g33)

        # ---- diffusion: fluxes at the nodes (nu_a: start-up continuation only, zero in every accepted state)
        Dr = c["D"] / CMU * g22 / gw + self.nu_a
        Dw = c["sigma"] * gk / gw + self.nu_a
        face = eta ** m if m else np.ones(n + 1)
        if not half:
            face = np.ones(n + 1)
        vol = h * (em ** m if m else np.ones(n))

        def diff(g, D):
            v, Dv = g[1:-1], D[1:-1]
            flux = face * 0.5 * (Dv[1:] + Dv[:-1]) * (v[1:] - v[:-1]) / h
            return (flux[1:] - flux[:-1]) / vol

        d11, d22, d33, d12 = (diff(g, Dr) for g in (g11, g22, g33, g12))
        dw = diff(gw, Dw)
        if m:
            D3 = c["D"] / CMU * r33 / w
            az = D3 / em ** 2 * (r22 - r33)
            d22 = d22 - 2 * az
            d33 = d33 + 2 * az
            d12 = d12 - D3 * r12 / em ** 2

        # ---- upwind (van Albada limited) derivative at the midpoints.  d/dtau v = a v' + ..., so for a > 0 the
        # information comes from the larger-eta side
        def upw(ve, a):
            m2, m1, c0, p1, p2 = ve[:-4], ve[1:-3], ve[2:-2], ve[3:-1], ve[4:]
            def slope(a_, b_):
                """van Albada limited slope (in units of one cell): smooth where a_ and b_ agree, zero otherwise."""
                ab = a_ * b_
                den = a_ ** 2 + b_ ** 2
                ok_ = (ab.real > 0) & (den.real > 1e-24)
                return np.where(ok_, ab * (a_ + b_) / np.where(ok_, den, 1.0), 0.0)

            sm, s0, sp_ = slope(c0 - m1, m1 - m2), slope(p1 - c0, c0 - m1), slope(p2 - p1, p1 - c0)
            fwd = (p1 - c0 - 0.5 * (sp_ - s0)) / h  # face values taken from the larger-eta cell
            bwd = (c0 - m1 + 0.5 * (s0 - sm)) / h
            return np.where(a.real > 0, fwd, bwd)

        aM = S * em if self.wake else adv

        def conv(g, v):
            """a v' written as a v (ln v)', which cannot drive a positive quantity through zero."""
            return aM * v * upw(np.log(g), aM)

        conv12 = aM * upw(g12, aM)
        if self.kind == "jet":
            p = self.p
            C = [2 * p * fm * v + p * conv(g, v) for g, v in ((g11, r11), (g22, r22), (g33, r33))]
            Cw = (1 + p) * fm * w + p * conv(gw, w)
            C12 = 2 * p * fm * r12 + p * conv12
        elif self.kind == "mixing":
            C = [conv(g, v) for g, v in ((g11, r11), (g22, r22), (g33, r33))]
            Cw = fm * w + conv(gw, w)
            C12 = conv12
        else:
            C = [S * 2 * (m + 1) * v + conv(g, v) for g, v in ((g11, r11), (g22, r22), (g33, r33))]
            Cw = S * (m + 2) * w + conv(gw, w)
            C12 = S * 2 * (m + 1) * r12 + conv12

        # cross term max(k' omega', 0)/omega = max(k' (ln omega)', 0): the product of the two one-cell gradients at each
        # face, its positive part, averaged over the cell's two faces.  Wider (central or upwind) gradients converge as
        # h^(1/2) at the sharp edges of the layer.
        fk = (gk[2:-1] - gk[1:-2]) / h
        fw = np.log(gw[2:-1] / gw[1:-2]) / h
        prod = fk * fw
        prod = np.where(prod.real > 0, prod, 0.0)
        cross = 0.5 * (prod[1:] + prod[:-1])
        Wp = c["alpha"] * w * P / k
        Wd = c["beta"] * w * w
        Wx = c["sigma_d"] * cross

        R = np.zeros((n + 1, NV), dtype)
        R[:n, I11] = d11 + S11 + C[0]
        R[:n, I22] = d22 + S22 + C[1]
        R[:n, I33] = d33 + S33 + C[2]
        R[:n, IW] = dw + Wp - Wd + Wx + Cw
        R[:n, I12] = d12 + S12 + C12
        for col in TRANSPORT:
            R[n, col] = X[n, col]  # unused slots

        # ---- momentum: d f / d(pseudo-time) at the nodes
        mscale = np.ones(n + 1)
        if self.kind in ("jet", "wake"):
            # f at the midpoints biased to the outer side: central averaging lets an odd-even mode live
            fe = np.concatenate((f, f[-1:]))
            fq = (6 * fe[1:-1] + 3 * fe[:-2] - fe[2:]) / 8
            face_m = em ** m if m else np.ones(n)
            if self.kind == "jet":
                Ga, Gb, sgn = face_m * r12, -self.p * Fm * fq, -1.0
            else:
                Ga, Gb, sgn = face_m * r12, S * face_m * em * fq, 1.0
            G = np.concatenate((Ga + Gb, [0.0 * Ga[0]]))
            mv = eta[1:] ** m * h if m else np.full(n, h)
            R[0, IF] = f[0] - 1.0
            R[1:, IF] = sgn * (G[1:] - G[:-1]) / mv
            gabs = np.concatenate((np.abs(Ga) + np.abs(Gb), [0.0]))
            mscale[1:] = (gabs[1:] + gabs[:-1]) / np.abs(mv)
        else:
            fe = np.concatenate((f[[0, 0]], f, f[[-1, -1]]))
            ta = (r12[1:] - r12[:-1]) / h
            tb = F[1:-1] * upw(fe, F)[1:-1]
            R[0, IF] = f[0] - self.r / (1 - self.r)
            R[n, IF] = f[n] - 1 / (1 - self.r)
            R[1:-1, IF] = -(ta - tb)
            mscale[1:-1] = (np.abs(r12[1:]) + np.abs(r12[:-1])) / h + np.abs(tb)

        # ---- F
        if self.kind == "jet":
            em_ = eta ** m if m else np.ones(n + 1)
            R[0, IG] = F[0]
            R[1:, IG] = F[1:] - F[:-1] - 0.5 * h * (em_[1:] * f[1:] + em_[:-1] * f[:-1])
            if m:
                R[1:, IG] = F[1:] - F[:-1] - 0.5 * (eta[1:] ** 2 - eta[:-1] ** 2) * 0.5 * (f[1:] + f[:-1])
        elif self.kind == "wake":
            R[:, IG] = F
        else:
            trap = F[1:] - F[:-1] - 0.5 * h * (f[1:] + f[:-1])
            ic = self.ic
            R[ic, IG] = F[ic]
            R[ic + 1:, IG] = trap[ic:]
            R[:ic, IG] = trap[:ic]

        out = R.ravel()
        if self.wake:
            j, wt = self.j1, self.w1
            # the eigenvalue condition f(1) = 1/2, written as d S / d(pseudo-time) (a larger S gives a narrower deficit):
            # without it S would have no pseudo-time term and its Newton step would grow as 1/dt
            out = np.append(out, SRATE * (np.dot(wt, f[j:j + 4]) - 0.5))
        if parts:
            scale = np.ones((n + 1, NV))
            for col, terms in ((I11, (d11, S11, C[0])), (I22, (d22, S22, C[1])), (I33, (d33, S33, C[2])),
                               (IW, (dw, Wp, Wd, Wx, Cw))):
                base = CMU * k * w if col != IW else 0 * k
                scale[:n, col] = sum(np.abs(t) for t in terms) + np.abs(base)
            scale[:n, I12] = np.abs(d12) + np.abs(S12) + np.abs(C12) + np.abs(CMU * w * r12)
            scale[:, IF] = mscale
            return out, scale
        return out

    # ------------------------------------------------------------------ Jacobian by complex step with colouring
    def jacobian(self, x):
        n = self.n
        rows, cols, vals = [], [], []
        hh = 1e-30
        STEP = 7  # colour distance in nodes (stencil reaches +-2 nodes)
        nodes = np.arange(n + 1)
        nres = (n + 1) * NV
        for color in range(STEP):
            sel = nodes[color::STEP]
            if len(sel) == 0:
                continue
            for var in range(NV):
                xc = x.astype(complex)
                xc[sel * NV + var] += 1j * hh
                d = self.residual(xc).imag / hh
                D = d[:nres].reshape(n + 1, NV)
                nz_i, nz_e = np.nonzero(D)
                # the node of this colour nearest to the residual's node
                near = color + STEP * np.round((nz_i - color) / STEP).astype(int)
                near = np.clip(near, color, sel[-1])
                assert np.all(np.abs(near - nz_i) <= 3), "stencil wider than the colouring"
                rows.append(nz_i * NV + nz_e)
                cols.append(near * NV + var)
                vals.append(D[nz_i, nz_e])
                if self.wake:
                    nzc = d[-1]
                    if nzc != 0:
                        # the constraint row: fill entry by entry below
                        pass
        if self.wake:
            j, wt = self.j1, self.w1
            rows.append(np.full(4, nres))
            cols.append(np.arange(j, j + 4) * NV + IF)
            vals.append(SRATE * wt)
            xc = x.astype(complex)
            xc[-1] += 1j * hh
            d = self.residual(xc).imag / hh
            nz = np.nonzero(d)[0]
            rows.append(nz)
            cols.append(np.full(len(nz), nres))
            vals.append(d[nz])
        return sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                             shape=(self.size, self.size))

    def mass(self, x):
        """d(transported quantity)/d(unknown) on the diagonal of the transport equations."""
        n = self.n
        M = np.zeros(self.size)
        Md = M[: (n + 1) * NV].reshape(n + 1, NV)
        X = x[: (n + 1) * NV].reshape(n + 1, NV)
        for col in (I11, I22, I33, IW):
            Md[:n, col] = np.exp(X[:n, col])
        Md[:n, I12] = 1.0
        Md[:, IF] = 1.0
        if self.kind != "mixing":
            Md[0, IF] = 0.0
        else:
            Md[[0, n], IF] = 0.0
        if self.wake:
            M[-1] = np.exp(x[-1])
        return M

    # ------------------------------------------------------------------ diagnostics
    def scaled_residual(self, x):
        R, scale = self.residual(x.astype(float), parts=True)
        n = self.n
        Rn = np.abs(R[: (n + 1) * NV].reshape(n + 1, NV))
        for col in TRANSPORT + (IF,):
            floor = (1e-6 if col in (IF, I12) else 1e-10) * scale[:, col].max()
            Rn[:, col] = Rn[:, col] / np.maximum(scale[:, col], floor)
        for col in TRANSPORT:
            Rn[n, col] = 0.0
        Rn[0, IF] = abs(R[IF]) if not self.wake else max(abs(R[IF]), abs(R[-1]))
        if self.kind == "mixing":
            Rn[n, IF] = abs(R[n * NV + IF])
        return Rn


def solve(pb, x, dt0=0.3, maxit=600, tol=1e-9):
    """Pseudo-transient Newton.  Returns (x, converged, iterations, last scaled residual)."""
    dt = dt0
    n = pb.n
    logcols = np.zeros(pb.size, bool)
    lc = logcols[: (n + 1) * NV].reshape(n + 1, NV)
    lc[:, [I11, I22, I33, IW]] = True
    if pb.wake:
        logcols[-1] = True
    res = np.inf
    R = pb.residual(x)
    for it in range(1, maxit + 1):
        J = pb.jacobian(x)
        M = pb.mass(x)
        A = (sp.diags(M / dt) - J).tocsc()
        try:
            dx = splu(A).solve(R)
        except RuntimeError:
            dt *= 0.3
            if dt < 1e-8:
                break
            continue
        if not np.all(np.isfinite(dx)):
            dt *= 0.3
            if dt < 1e-9:
                break
            continue
        # positive quantities move as r -> r (1 + dz) going up and r / (1 - dz) going down (same to first order)
        dz = np.where(logcols, np.sign(dx) * np.log1p(np.abs(dx)), 0.0)
        big = np.max(np.abs(dz))
        rest = np.max(np.abs(dx[~logcols]))
        lam = min(1.0, 0.15 / max(rest, 1e-300))
        if lam < 0.05:
            dt *= 0.4
            if dt < 1e-10:
                break
            continue
        if os.environ.get("FS_TRACE_STEP") and it % int(os.environ["FS_TRACE_STEP"]) == 0:
            i = np.argmax(np.abs(np.where(logcols, dz, dx)[: (n + 1) * NV]))
            print(f"    trace it {it} dt {dt:.1e} big {big:.1e} rest {rest:.1e} lam {lam:.2f} node {i // NV} "
                  f"var {i % NV} res {pb.scaled_residual(x).max():.1e}", flush=True)
        xn = x + lam * np.where(logcols, np.clip(dz, -1.0, 1.0), dx)
        xn = np.where(logcols, np.maximum(xn, -90.0), xn)
        with np.errstate(all="ignore"):
            Rn = pb.residual(xn)
        if not np.all(np.isfinite(Rn)):
            dt *= 0.3
            if dt < 1e-9:
                break
            continue
        x, R = xn, Rn
        grow = 1.5 if (lam > 0.7 and big < 1.0) else (1.15 if (lam > 0.3 and big < 3.0) else (0.8 if big > 6 else 1.0))
        dt = min(dt * grow, 1e12)
        if it % 3 == 0 or dt > 1e3:
            res = pb.scaled_residual(x).max()
            step = max(big, rest)
            if res < 1e3 * tol and dt > 1e3 and step < tol * 10:
                return x, True, it, res
    res = pb.scaled_residual(x).max()
    return x, False, it, res


# ---------------------------------------------------------------------- derived quantities (never printed)
def profile(pb, x):
    X = x[: (pb.n + 1) * NV].reshape(pb.n + 1, NV)
    return X


def cross_position(eta, f, level):
    """eta where the monotone velocity crosses level (cubic interpolation)."""
    s = np.sign(f - level)
    idx = np.nonzero(s[1:] * s[:-1] <= 0)[0]
    if len(idx) == 0:
        return None
    i = idx[-1]
    j = int(np.clip(i - 1, 0, len(eta) - 4))
    xs, ys = eta[j:j + 4], f[j:j + 4] - level
    coef = np.polyfit(xs - xs[0], ys, 3)
    roots = np.roots(coef)
    lo, hi = eta[i] - xs[0], eta[i + 1] - xs[0]
    good = [r.real for r in roots if abs(r.imag) < 1e-9 and lo - 1e-9 <= r.real <= hi + 1e-9]
    if good:
        return good[0] + xs[0]
    return eta[i] + (eta[i + 1] - eta[i]) * (level - f[i]) / (f[i + 1] - f[i])


def quantities(pb, x):
    """Spreading rate, width L, largest nu_t, distance of the 1% point."""
    X = profile(pb, x)
    f, eta = X[:, IF], pb.eta
    Y = X[: pb.n]
    k = 0.5 * (np.exp(Y[:, I11]) + np.exp(Y[:, I22]) + np.exp(Y[:, I33]))
    nut = float(np.max(k / np.exp(Y[:, IW])))
    if pb.kind == "mixing":
        base = pb.r / (1 - pb.r)
        lo = cross_position(eta, f, base + 0.1)
        hi = cross_position(eta, f, base + 0.9)
        width = hi - lo
        S = (1 + pb.r) / (2 * (1 - pb.r)) * width
        a = cross_position(eta, f, base + 0.01)
        b = cross_position(eta, f, base + 0.99)
        d1 = max(abs(a), abs(b))
        return S, width, nut, d1
    d1 = cross_position(eta, f, 0.01)
    if pb.kind == "jet":
        S = cross_position(eta, f, 0.5)
        return S, S, nut, d1
    return float(np.exp(x[-1])), 1.0, nut, d1


def monotone_ok(pb, x):
    f = profile(pb, x)[:, IF]
    d = np.diff(f)
    if pb.kind == "mixing":
        return bool(d.min() > -1e-4)
    return bool(d.max() < 1e-4)


def axis_jump(pb, x):
    """Largest one-cell change of the velocity next to eta = 0, over the largest one-cell change elsewhere."""
    d = np.abs(np.diff(profile(pb, x)[:, IF]))
    i = pb.ic
    near = d[max(i - 1, 0):i + 2].max()
    return float(near / d.max())


def positive(pb, x):
    X = profile(pb, x)
    vals = np.exp(X[: pb.n, [I11, I22, I33, IW]])
    return bool(np.all(vals > 0) and np.all(np.isfinite(vals)))


def cold_start(name, n, start):
    kind, m, r, _ = CASES[name]
    L0 = 1.0 if kind == "wake" else 0.1
    nut0 = 0.02 * L0 * (1 if start == 1 else 10)
    # domain: 3 x the 1 % distance of the starting velocity
    if kind == "mixing":
        d1 = 1.645 * L0 / 1.8124 * 1.0
    else:
        d1 = L0 * np.sqrt(np.log(100) / np.log(2))
    dom = 3 * d1
    width = L0
    # edge values of the cold solve: the same for both starts (reset to the solution's own scales afterwards)
    w_e = 1e-2 / width
    k_e = 1e-3 * 0.2 * L0 * w_e
    return dom, (k_e, w_e), L0, nut0


def initial_field(pb, L0, nut0, S0=None):
    n, eta, em, h = pb.n, pb.eta, pb.em, pb.h
    from math import erf
    if pb.kind == "mixing":
        fun = lambda z: pb.r / (1 - pb.r) + 0.5 * (1 + np.array([erf(1.8124 * v / L0) for v in z]))
    else:
        fun = lambda z: np.exp(-np.log(2) * (z / L0) ** 2)
    f = fun(eta)
    X = np.zeros((n + 1, NV))
    X[:, IF] = f
    if pb.kind == "jet":
        g = eta ** pb.m * f
        X[1:, IG] = np.cumsum(0.5 * h * (g[1:] + g[:-1]))
    elif pb.kind == "mixing":
        F = np.concatenate(([0], np.cumsum(0.5 * h * (f[1:] + f[:-1]))))
        X[:, IG] = F - F[pb.ic]
    inside = 0.5 * (1 - np.tanh((np.abs(em) - 2 * L0) / (0.15 * L0)))
    k = pb.k_e + (0.01 - pb.k_e) * inside
    w = pb.w_e + (0.01 / nut0 - pb.w_e) * inside
    for col in (I11, I22, I33):
        X[:n, col] = np.log(2 / 3 * k)
    X[:n, IW] = np.log(w)
    sign = -1.0 if pb.kind == "wake" else 1.0
    r12 = -k / w * sign * np.diff(f) / h
    X[:n, I12] = np.clip(r12, -0.6 * k, 0.6 * k)
    x = X.ravel()
    if pb.wake:
        # SPEC gives no starting value for the wake's S: one value for both starts (that of a uniform nu_t = 0.2)
        x = np.append(x, np.log(S0 if S0 is not None else 2 * np.log(2) * 0.2 / L0 ** 2))
    return x


def transfer(pb_old, x_old, pb_new):
    """Interpolate a solution onto a new grid / domain; outside the old domain the new edge values."""
    X = profile(pb_old, x_old)
    n0, n1 = pb_old.n, pb_new.n
    Y = np.zeros((n1 + 1, NV))
    Y[:, IF] = np.interp(pb_new.eta, pb_old.eta, X[:, IF])
    lo, hi = pb_old.eta[0], pb_old.eta[-1]
    out = (pb_new.em > hi) | (pb_new.em < lo)
    for col, amb in ((I11, 2 / 3 * pb_new.k_e), (I22, 2 / 3 * pb_new.k_e), (I33, 2 / 3 * pb_new.k_e), (IW, pb_new.w_e)):
        Y[:n1, col] = np.where(out, np.log(amb), np.interp(pb_new.em, pb_old.em, X[:n0, col]))
    em0, r12 = pb_old.em, X[:n0, I12]
    if pb_old.kind != "mixing":
        em0, r12 = np.concatenate(([0.0], em0)), np.concatenate(([0.0], r12))
    Y[:n1, I12] = np.interp(pb_new.em, em0, r12, left=0.0, right=0.0)
    if pb_new.kind == "jet":
        g = pb_new.eta ** pb_new.m * Y[:, IF]
        Y[1:, IG] = np.cumsum(0.5 * pb_new.h * (g[1:] + g[:-1]))
    elif pb_new.kind == "mixing":
        F = np.concatenate(([0], np.cumsum(0.5 * pb_new.h * (Y[1:, IF] + Y[:-1, IF]))))
        Y[:, IG] = F - F[pb_new.ic]
    y = Y.ravel()
    if pb_new.wake:
        y = np.append(y, x_old[-1])
    return y


def ambient_for(level, width, nut):
    w_e = 10.0 ** -(2 + level) / width
    k_e = 10.0 ** -(3 + level) * nut * w_e
    return k_e, w_e


def converge_ambient(name, n, dom, level, x, pb, c, label):
    """At fixed level and domain, iterate the ambient values until they match the solution's own scales."""
    for sweep in range(30):
        S, width, nut, _ = quantities(pb, x)
        amb = ambient_for(level, width, nut)
        old = (pb.k_e, pb.w_e)
        change = max(abs(amb[0] / old[0] - 1), abs(amb[1] / old[1] - 1))
        if change < 1e-3 and sweep:
            return x, pb, True
        pb, x, ok, res = move_ambient(name, pb, x, amb, c)
        if not ok:
            say(f"  {label}: solve failed in the ambient-scale sweep, residual {res:.1e}")
            return x, pb, False
    return x, pb, False


def say(msg):
    print(msg, flush=True)


def state_line(pb, x, label):
    Rn = pb.scaled_residual(x)
    cells = " ".join(f"{NAMES[j]}={Rn[:, j].max():.1e}" for j in range(NV) if not (pb.wake and j == IG))
    say(f"  {label}: cells {pb.n}; omega>0 and R11,R22,R33>0 at all {pb.n} turbulence nodes (midpoints): {'yes' if positive(pb, x) else 'NO'};"
        f" velocity monotone: {'yes' if monotone_ok(pb, x) else 'no'}; one-cell velocity change at eta = 0 over the largest: {axis_jump(pb, x):.2f}; largest scaled residual by equation: {cells}")


def continuation(pb, x, nut0, start, quiet=False):
    """Cold solve from the initial fields; several first values of the added viscosity are tried in a fixed order, the
    same for both starts."""
    scale = 1.0 if pb.kind == "wake" else 0.1
    for first in (0.1, 0.03, 0.01, 0.3, 1.0, 0.003):
        xn, ok = continue_from(pb, x, first * scale, start, quiet)
        if ok:
            return xn, True
    if not quiet:
        say(f"  start {start}: cold solve on {pb.n} cells FAILED (added viscosity not taken to zero)")
    return x, False


def continue_from(pb, x, nu0, start, quiet=False):
    """Cold solve: add a uniform viscosity nu_a to all diffusion coefficients and take it down to exactly zero."""
    nu, factor, x_good, nu_good = nu0, 4.0, None, None
    steps = 0
    for trial in range(600):
        pb.nu_a = nu
        if x_good is None:
            xn, ok, it, res = solve(pb, x, dt0=0.02, maxit=600)
        else:
            xn, ok, it, res = solve(pb, x_good.copy(), dt0=1e6, maxit=40)
        steps += it
        if os.environ.get("FS_TRACE"):
            print(f"    continuation {trial}: nu_a/nu_t0 {nu / nu0:.2e} ok {ok} steps {it} res {res:.1e}", flush=True)
        if ok:
            x_good, nu_good = xn, nu
            if nu == 0.0:
                if not quiet:
                    say(f"  start {start}: cold solve on {pb.n} cells converged at zero added viscosity "
                    f"(first value {nu0:.0e}, {trial + 1} continuation solves, {steps} steps), residual {res:.1e}")
                return xn, True
            if it <= 12:
                factor = min(factor ** 1.6, 4.0)
            nu = nu / factor if nu > 2e-5 * nu0 else 0.0
        else:
            if x_good is None:
                nu *= 4.0
                if nu > 50 * nu0:
                    break
            else:
                factor = factor ** 0.5
                if factor < 1.004:
                    break
                nu = nu_good / factor
    pb.nu_a = 0.0
    return x, False


def resolve(pb, x, **kw):
    """Solve from a near solution: Newton first, then smaller pseudo-time steps."""
    for dt0, maxit in ((1e6, 60), (1.0, 600), (0.02, 3000)):
        xn, ok, it, res = solve(pb, x.copy(), dt0=dt0, maxit=maxit, **kw)
        if ok:
            break
    return xn, ok, it, res


def move_ambient(name, pb, x, amb, c, log=False):
    """Carry a solution to new edge values at fixed grid and domain, in adaptive geometric steps; if a step cannot be
    made small enough, through the added-viscosity continuation (ending at exactly zero)."""
    a0 = np.log([pb.k_e, pb.w_e])
    a1 = np.log(amb)
    t, dt = 0.0, 1.0
    cur, xc = pb, x
    while t < 1.0:
        tt = min(1.0, t + dt)
        nxt = Problem(name, pb.n, pb.dom, tuple(np.exp(a0 + tt * (a1 - a0))), c)
        xn, ok, it, res = solve(nxt, xc.copy(), dt0=1e6, maxit=40)
        if ok:
            cur, xc, t, dt = nxt, xn, tt, dt * 2
        else:
            dt *= 0.5
            if dt < 2e-3:
                break
    if t >= 1.0:
        return cur, xc, True, 0.0
    nxt = Problem(name, pb.n, pb.dom, tuple(amb), c)
    xn, ok = continuation(nxt, xc, None, 0, quiet=True)
    return nxt, xn, ok, float(np.max(nxt.scaled_residual(xn)))


def run_start(name, start, n0, c):
    """Level sequence and domain sequence for one cold start on the base grid n0."""
    dom, amb, L0, nut0 = cold_start(name, n0, start)
    pb = Problem(name, n0, dom, amb, c)
    x = initial_field(pb, L0, nut0)
    x, ok = continuation(pb, x, nut0, start)
    if not ok:
        return None
    # level 0 with the domain set from its own solution
    for sweep in range(12):
        x, pb, ok = converge_ambient(name, n0, pb.dom, 0, x, pb, c, f"start {start}")
        if not ok:
            return None
        S, width, nut, d1 = quantities(pb, x)
        new = 3 * d1
        if abs(new / pb.dom - 1) < 0.01:
            break
        pbn = Problem(name, n0, new, ambient_for(0, width, nut), c)
        xn = transfer(pb, x, pbn)
        xn, ok, it, res = resolve(pbn, xn)
        if not ok:
            say(f"  start {start}: domain reset solve FAILED, residual {res:.1e}")
            return None
        x, pb = xn, pbn
    else:
        say(f"  start {start}: domain did not settle")
        return None
    state_line(pb, x, f"start {start} level 0")
    return pb, x


def levels_and_domain(name, start, pb, x, c, n0):
    S_prev = quantities(pb, x)[0]
    level = 0
    for j in range(1, 9):
        _, width, nut, _ = quantities(pb, x)
        pbn = Problem(name, pb.n, pb.dom, ambient_for(j, width, nut), c)
        xn, ok, it, res = resolve(pbn, x)
        if not ok:
            say(f"  start {start}: level {j} FAILED to iterate, residual {res:.1e}")
            return None, "level failed"
        xn, pbn, ok = converge_ambient(name, pb.n, pb.dom, j, xn, pbn, c, f"start {start}")
        if not ok:
            return None, "level failed"
        S = quantities(pbn, xn)[0]
        rel = abs(S / S_prev - 1)
        x, pb, S_prev, level = xn, pbn, S, j
        say(f"  start {start}: level {j} vs {j - 1}: relative change of S {rel:.2e}; positive: {'yes' if positive(pb, x) else 'NO'}")
        if rel < GRID_LIMIT:
            break
    else:
        return None, "cannot run (ambient sequence)"
    for attempt in range(1, 4):
        _, width, nut, _ = quantities(pb, x)
        pbn = Problem(name, 2 * pb.n, 2 * pb.dom, ambient_for(level, width, nut), c)
        xn = transfer(pb, x, pbn)
        xn, ok, it, res = resolve(pbn, xn)
        if ok:
            xn, pbn, ok = converge_ambient(name, pbn.n, pbn.dom, level, xn, pbn, c, f"start {start}")
        if not ok:
            say(f"  start {start}: doubled domain FAILED to iterate, residual {res:.1e}")
            return None, "domain failed"
        rel = abs(quantities(pbn, xn)[0] / S_prev - 1)
        say(f"  start {start}: doubled domain {attempt}: relative change of S {rel:.2e}; positive: {'yes' if positive(pbn, xn) else 'NO'}")
        if rel < GRID_LIMIT:
            return (level, pb, x), "ok"
        pb, x, S_prev = pbn, xn, quantities(pbn, xn)[0]
    return None, "unconverged (domain)"


RETRY_SEEDS = (1, 2, 3)
STARTS_LIMIT = 1e-8     # two starts: largest node difference and S; the solver's own step test (10 tol)


def resolve_grid(pb, x, start):
    """A grid solve from the transferred state.  If every stage of resolve() fails, again from that state with each
    unknown times 1 + 1e-13 N(0,1), for the fixed seeds in turn; the first that converges is taken.  Returns resolve()'s
    result and a record of what happened (seed None: the first, unperturbed attempt, or none converged)."""
    say(f"  start {start}: cells {pb.n}: a first attempt may fail from round-off, seeds 1 to 3 are then used; "
        "the committed values files record what happened in the committed runs")
    out = resolve(pb, x)
    record = {"cells": pb.n, "first_attempt_failed": not out[1], "seed": None, "converged": bool(out[1])}
    if out[1]:
        return out, record
    for seed in RETRY_SEEDS:
        out = resolve(pb, x * (1 + 1e-13 * np.random.default_rng(seed).standard_normal(x.size)))
        if out[1]:
            record.update(seed=seed, converged=True)
            break
    return out, record


def grid_sequence(name, level, pb, x, c, start, records, nmax=25600):
    """Refine at fixed level and domain.  Returns list of (cells, S) and status."""
    hist = []
    n = pb.n
    hist.append((n, quantities(pb, x)[0], pb, x))
    while True:
        n *= 2
        if n > nmax:
            return hist, "unconverged"
        _, width, nut, _ = quantities(hist[-1][2], hist[-1][3])
        pbn = Problem(name, n, hist[-1][2].dom, ambient_for(level, width, nut), c)
        xn = transfer(hist[-1][2], hist[-1][3], pbn)
        (xn, ok, it, res), record = resolve_grid(pbn, xn, start)
        records.append(record)
        if ok:
            xn, pbn, ok = converge_ambient(name, n, pbn.dom, level, xn, pbn, c, f"start {start}")
        if not ok:
            say(f"  start {start}: grid {n} FAILED to iterate, residual {res:.1e}")
            return hist, "unconverged (grid solve failed)"
        S = quantities(pbn, xn)[0]
        rel = S / hist[-1][1] - 1
        order = ""
        if len(hist) >= 2:
            prev = hist[-1][1] - hist[-2][1]
            now = S - hist[-1][1]
            if now != 0 and prev != 0:
                order = f"; observed order {np.log2(abs(prev / now)):.2f}{'' if prev * now > 0 else ' (sign change)'}"
        hist.append((n, S, pbn, xn))
        say(f"  start {start}: cells {n // 2} -> {n}: relative change of S {rel:+.3e}{order}")
        state_line(pbn, xn, f"start {start}")
        # stricter than one pair, because the changes need not be monotone: two successive changes inside the limit,
        # and at least 3200 cells
        if (len(hist) >= 3 and n >= 3200 and abs(rel) < GRID_LIMIT
                and abs(hist[-2][1] / hist[-3][1] - 1) < GRID_LIMIT):
            return hist, "converged"


def tight_check(pb, x, start):
    S0 = quantities(pb, x)[0]
    x1, ok, it, res = solve(pb, x.copy(), dt0=1e6, maxit=30, tol=1e-11)
    rel = abs(quantities(pb, x1)[0] / S0 - 1)
    say(f"  start {start}: tenfold tighter solve on {pb.n} cells: {'converged' if ok else 'did not reach the tighter test'};"
        f" relative change of S {rel:.1e}; positive: {'yes' if positive(pb, x1) else 'NO'}")
    return rel


def node_table(pb, x, label):
    """Per equation, over all nodes: the largest scaled residual and the number of nodes above the solver's own
    residual test (1e3 times its default tol)."""
    Rn = pb.scaled_residual(x)
    cols = [j for j in range(NV) if not (pb.wake and j == IG)]
    say(f"  node residuals, {label}, {pb.n} cells, largest scaled residual (nodes above 1e-6) by equation: "
        + " ".join(f"{NAMES[j]}={Rn[:, j].max():.1e} ({int(np.sum(Rn[:, j] > 1e-6))})" for j in cols))


def starts_agree(finals, same):
    if same is None or not (same[0] and same[1] <= STARTS_LIMIT) or 1 not in finals or 2 not in finals:
        return False
    s1, s2 = ({h[0]: h[1] for h in finals[k][0]} for k in (1, 2))
    return max(s1) == max(s2) and all(abs(s2[n] / s1[n] - 1) <= STARTS_LIMIT for n in set(s1) & set(s2))


def run_case(name, n0=400):
    check_frozen(name)
    c = ALTERED if CASES[name][3] == "altered" else PUBLISHED
    result = {"case": name, "constants": CASES[name][3], "starts": {}}
    finals = {}
    same = None   # (solved, largest node difference) of the two starts on one discrete problem
    for start in (1, 2):
        say(f"[{name}] cold start {start}")
        got = run_start(name, start, n0, c)
        if got is None:
            result["starts"][start] = {"status": "unconverged (base grid)"}
            continue
        pb, x = got
        finals.setdefault("base", {})[start] = (pb, x)
        out, status = levels_and_domain(name, start, pb, x, c, n0)
        if out is None:
            say(f"[{name}] start {start}: {status}")
            result["starts"][start] = {"status": status}
            continue
        level, pb, x = out
        node_table(pb, x, f"start {start}, ambient level {level}")
        solves = []
        hist, gstatus = grid_sequence(name, level, pb, x, c, start, solves)
        tight = tight_check(hist[-1][2], hist[-1][3], start)
        Ss = [h[1] for h in hist]
        nut = quantities(hist[-1][2], hist[-1][3])[2]
        width = quantities(hist[-1][2], hist[-1][3])[1]
        laminar = bool(nut / width < 1e-4)
        say(f"[{name}] start {start}: status {gstatus}; laminar: {'yes' if laminar else 'no'}")
        result["starts"][start] = {"status": gstatus, "level": level, "laminar": laminar, "tight_change": tight,
                                   "cells": [h[0] for h in hist], "S": Ss, "S_final": Ss[-1],
                                   "cells_final": hist[-1][0], "domain_half": hist[-1][2].dom, "grid_solves": solves}
        finals[start] = (hist, level)
        json.dump(result, open(OUT.format(name), "w"), indent=1)
    # the two cold starts on the same discrete problem
    if 1 in finals and 2 in finals:
        h1, l1 = finals[1]
        h2, l2 = finals[2]
        common = min(h1[-1][0], h2[-1][0])
        pa = [h for h in h1 if h[0] == common]
        if pa and l1 == l2:
            _, _, pb1, x1 = pa[0]
            # solve start 2's field on start 1's discrete problem (same domain and ambient values)
            pbx = Problem(name, pb1.n, pb1.dom, (pb1.k_e, pb1.w_e), c)
            x2 = [h for h in h2 if h[0] == common][0]
            y = transfer(x2[2], x2[3], pbx) if abs(x2[2].dom - pb1.dom) > 0 else x2[3].copy()
            y, ok, it, res = resolve(pbx, y)
            a, b = profile(pb1, x1), profile(pbx, y)
            dmax = max(float(np.max(np.abs(a[:, IF] - b[:, IF]))),
                       float(np.max(np.abs(a[:pb1.n, [I11, I22, I33, IW]] - b[:pb1.n, [I11, I22, I33, IW]]))))
            dS = abs(quantities(pbx, y)[0] / quantities(pb1, x1)[0] - 1)
            say(f"[{name}] two starts on the same discrete problem ({common} cells): solved {'yes' if ok else 'NO'};"
                f" largest node difference (velocity, ln R_nn, ln omega) {dmax:.1e}; relative difference of S {dS:.1e};"
                f" positive: {'yes' if positive(pbx, y) else 'NO'}")
            same = (ok, dmax)
            result["starts_max_node_difference"] = dmax
            result["starts_S_difference"] = dS
        own = abs(h2[-1][1] / h1[-1][1] - 1)
        say(f"[{name}] final S of the two starts, each through its own sequences: relative difference {own:.1e}"
            f" (cells {h1[-1][0]} and {h2[-1][0]}, levels {l1} and {l2})")
        result["starts_final_S_difference"] = own
    say(f"[{name}] the two starts agree within {STARTS_LIMIT:.0e} (same finest grid, largest node difference, S on every "
        f"common grid): {'yes' if starts_agree(finals, same) else 'NO'}")
    json.dump(result, open(OUT.format(name), "w"), indent=1)
    say(f"[{name}] done")          # no run time: the log is replayed by tools/verify_logs.py


HEADER = (
    "Second 1-D code, SSG/LRR-omega free shear: runs of validation/turbmom_b1d_rsm_free_second.py, one case after another.",
    "The round wake is not solved.",
)


if __name__ == "__main__":
    warnings.simplefilter("ignore")
    np.seterr(all="ignore")
    cases = sys.argv[1:]
    if not cases:                       # a bare call reproduces the .log: every case, in its order
        cases = ["mixing_r03", "plane_jet", "round_jet", "plane_wake"]
        for line in HEADER:
            say(line)
    for case in cases:
        if not sys.argv[1:]:
            say(f"===== {case} =====")
        try:
            run_case(case)
        except Exception as exc:  # no traceback: array contents must not reach the log
            import traceback
            tb = traceback.extract_tb(exc.__traceback__)[-1]
            say(f"[{case}] ERROR {type(exc).__name__} at line {tb.lineno}")
