"""Elliptic-blending Reynolds-stress model (Manceau 2015, appendix C) in one space dimension, finite volumes.

Equations, constants and sources: reports/turbmom_ops/b1d/rsm_equations.md. Nothing here is tuned. Standalone: it
imports only numpy and scipy and changes no other module.

Geometry
  "plane": coordinate y, components (x, y, z); velocities U1 = U_x, U2 = U_z (kept, unused).
  "cyl":   coordinate r, components (r, theta, z); velocities U1 = U_theta, U2 = U_z.
Each end of the domain is "wall" (velocities given), "sym" (plane of symmetry) or "axis" (r = 0).

Unknowns per cell (10): U1, U2, the six stresses (11, 22, 33, 12, 13, 23), epsilon, alpha.
"""
from dataclasses import dataclass, field

import numpy as np
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import splu

C = dict(g1=3.4, g1s=1.8, g3=0.8, g3s=1.3, g4=1.25, g5=0.4, cmu=0.21, sk=1.0, se=1.15, ct=6.0, cl=0.133,
         ceta=80.0, ce1=1.44, ce2=1.83, a1=0.065)

NV = 10
PAIRS = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
TINY = 1e-30
LAM = np.array([[0.0, -1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]])


@dataclass
class Case:
    geom: str                       # "plane" or "cyl"
    a: float                        # lower end of the coordinate
    b: float                        # upper end
    lo: str                         # "wall", "sym" or "axis"
    hi: str                         # "wall" or "sym"
    nu: float
    f: float = 0.0                  # -(1/rho) dp/dx (plane) or -(1/rho) dp/dz (cyl)
    K: float = 0.0                  # cyl: azimuthal pressure drive K/r (curved channel)
    omega: float = 0.0              # frame rotation (plane: about z; cyl: about the axis)
    V: float = 0.0                  # plane: wall-normal velocity (transpiration)
    Ulo: tuple = (0.0, 0.0)         # wall velocities (U1, U2)
    Uhi: tuple = (0.0, 0.0)
    utau: float = 1.0               # scale for the starting fields only
    lref: float = 1.0               # length for the starting fields only
    stretch: float = 2.5            # tanh clustering parameter at the walls
    source: object = None           # callable(yc) -> (n, NV) added to the residual (manufactured solutions)
    wall_values: dict = field(default_factory=dict)   # manufactured: {"lo": (NV,), "hi": (NV,)}
    constants: dict = field(default_factory=lambda: dict(C))
    constraint: tuple = None        # None, or (kind, component, target): the value of `drive` becomes an unknown
    drive: str = "f"                # "f", "K" or "Uhi" (speed of the upper wall, component 1)
                                    # kind "area": mean velocity over the cross-section (r-weighted in cyl);
                                    # "gap": plain mean across the gap; "wall_lo", "wall_hi": wall stress there
                                    # (to drive a wall's speed, fix the stress on that wall)


def faces(case, n):
    """Face coordinates: tanh clustering toward each wall end, smooth under doubling."""
    s = np.linspace(0.0, 1.0, n + 1)
    g = case.stretch
    lw, hw = case.lo == "wall", case.hi == "wall"
    if lw and hw:
        m = 0.5 * (1.0 + np.tanh(g * (2 * s - 1)) / np.tanh(g))
    elif lw:
        m = 1.0 - np.tanh(g * (1 - s)) / np.tanh(g)
    elif hw:
        m = np.tanh(g * s) / np.tanh(g)
    else:
        m = s
    return case.a + (case.b - case.a) * m


def centres(case, n):
    """Cell points: the same map at the half points (keeps second order on stretched grids)."""
    fine = faces(case, 2 * n)
    return fine[1::2]


def sym_tensor(v):
    """(n, 6) -> (n, 3, 3)."""
    R = np.empty((v.shape[0], 3, 3))
    for m, (i, j) in enumerate(PAIRS):
        R[:, i, j] = v[:, m]
        R[:, j, i] = v[:, m]
    return R


def pack(R):
    return np.stack([R[:, i, j] for i, j in PAIRS], axis=1)


def parities(geom):
    """+1 even, -1 odd across a symmetry plane or the axis, for the 10 unknowns."""
    p = np.ones(NV)
    if geom == "plane":             # reflection y -> -y: R_xy and R_yz change sign
        p[2 + 3] = p[2 + 5] = -1
    else:                           # axis: U_theta, R_rz, R_theta_z odd
        p[0] = -1
        p[2 + 4] = p[2 + 5] = -1
    return p


class Solver:
    def __init__(self, case, n):
        self.case, self.n = case, n
        self.yf = faces(case, n)
        self.yc = centres(case, n)
        self.dy = np.diff(self.yf)
        self.cyl = case.geom == "cyl"
        self.normal = 0 if self.cyl else 1
        self.rbar = 0.5 * (self.yf[1:] + self.yf[:-1]) if self.cyl else np.ones(n)
        self.rf = self.yf if self.cyl else np.ones(n + 1)
        self.parity = parities(case.geom)
        self.src = None if case.source is None else case.source(self.yc)
        yc, yf = self.yc, self.yf
        # points used by cell-centre gradients: one extra at each end
        lo = yf[0] if case.lo == "wall" else 2 * yf[0] - yc[0]
        hi = yf[-1] if case.hi == "wall" else 2 * yf[-1] - yc[-1]
        self.yx = np.concatenate([[lo], yc, [hi]])
        hm, hp = self.yx[1:-1] - self.yx[:-2], self.yx[2:] - self.yx[1:-1]
        self.gm = -hp / (hm * (hm + hp))
        self.gp = hm / (hp * (hm + hp))
        self.g0 = -self.gm - self.gp
        if case.lo == "wall" and case.hi == "wall":
            self.dist = np.minimum(yc - yf[0], yf[-1] - yc)
        elif case.lo == "wall":
            self.dist = yc - yf[0]
        else:
            self.dist = yf[-1] - yc

    # ----- boundary values -------------------------------------------------------------------------------------
    def wall_state(self, q, end):
        """Values of the 10 unknowns on a wall face."""
        c = self.case
        if end in c.wall_values:
            return np.asarray(c.wall_values[end], float)
        w = np.zeros(NV)
        w[0:2] = c.Ulo if end == "lo" else c.Uhi
        i0, i1, yw = (0, 1, self.yf[0]) if end == "lo" else (-1, -2, self.yf[-1])
        d0, d1 = abs(self.yc[i0] - yw), abs(self.yc[i1] - yw)
        q0 = 0.5 * (q[i0, 2] + q[i0, 3] + q[i0, 4]) / d0**2
        q1 = 0.5 * (q[i1, 2] + q[i1, 3] + q[i1, 4]) / d1**2
        w[8] = 2 * c.nu * (q0 * d1 - q1 * d0) / (d1 - d0)      # 2 nu lim k/y^2, linear extrapolation of k/y^2
        return w

    def extended(self, q):
        """q with one extra point at each end, and the face gradients (n + 1, NV)."""
        c, yc, yf = self.case, self.yc, self.yf
        x = np.empty((self.n + 2, NV))
        x[1:-1] = q
        gf = np.empty((self.n + 1, NV))
        gf[1:-1] = (q[1:] - q[:-1]) / (yc[1:] - yc[:-1])[:, None]
        walls = {}
        for end, kind, col, i0, i1, face, sign in (("lo", c.lo, 0, 0, 1, 0, 1.0), ("hi", c.hi, -1, -1, -2, -1, -1.0)):
            if kind == "wall":
                w = self.wall_state(q, end)
                walls[end] = w
                x[col] = w
                h0, h1 = abs(yc[i0] - yf[face]), abs(yc[i1] - yf[face])
                gf[face] = sign * (-(h0 + h1) / (h0 * h1) * w + h1 / (h0 * (h1 - h0)) * q[i0]
                                   - h0 / (h1 * (h1 - h0)) * q[i1])
            else:
                x[col] = self.parity * q[i0]
                gf[face] = sign * (q[i0] - self.parity * q[i0]) / (2 * abs(yc[i0] - yf[face]))
        return x, gf, walls

    def cell_grad(self, x):
        return self.gm[:, None] * x[:-2] + self.g0[:, None] * x[1:-1] + self.gp[:, None] * x[2:]

    # ----- model ------------------------------------------------------------------------------------------------
    def fields(self, q, gc):
        """Cell quantities of the model."""
        c, k_ = self.case, self.case.constants
        R = sym_tensor(q[:, 2:8])
        eps = np.maximum(q[:, 8], TINY)
        al = q[:, 9]
        k = np.maximum(0.5 * np.trace(R, axis1=1, axis2=2), TINY)
        T = np.maximum(k / eps, k_["ct"] * np.sqrt(c.nu / eps))
        L = k_["cl"] * np.maximum(k**1.5 / eps, k_["ceta"] * c.nu**0.75 / eps**0.25)
        n = self.n
        G = np.zeros((n, 3, 3))                                  # G_ij = dU_i/dx_j
        if self.cyl:
            G[:, 1, 0] = gc[:, 0]
            G[:, 0, 1] = -q[:, 0] / self.yc
            G[:, 2, 0] = gc[:, 1]
        else:
            G[:, 0, 1] = gc[:, 0]
            G[:, 2, 1] = gc[:, 1]
        Om = c.omega * LAM                                       # Om_ij = e_ikj Omega_k
        Pij = -(R @ np.swapaxes(G, 1, 2) + G @ np.swapaxes(R, 1, 2))
        P = 0.5 * np.trace(Pij, axis1=1, axis2=2)
        Fij = -2 * (Om @ R + R @ Om.T)
        S = 0.5 * (G + np.swapaxes(G, 1, 2))
        W = 0.5 * (G - np.swapaxes(G, 1, 2)) + Om
        eye = np.eye(3)
        b = R / (2 * k)[:, None, None] - eye / 3
        bS = b @ S
        bW = b @ np.swapaxes(W, 1, 2)
        nb = np.sqrt(np.sum(b * b, axis=(1, 2)) + TINY)
        phih = (-(k_["g1"] * eps + k_["g1s"] * P)[:, None, None] * b
                + ((k_["g3"] - k_["g3s"] * nb) * k)[:, None, None] * S
                + (k_["g4"] * k)[:, None, None] * (bS + np.swapaxes(bS, 1, 2)
                                                   - (2.0 / 3.0) * np.trace(bS, axis1=1, axis2=2)[:, None, None] * eye)
                + (k_["g5"] * k)[:, None, None] * (bW + np.swapaxes(bW, 1, 2)))
        nv = np.zeros(3)
        nv[self.normal] = 1.0
        nn = np.outer(nv, nv)
        Rn = R @ nv
        Rnn = Rn @ nv
        Rnt = Rn[:, :, None] * nv[None, None, :]
        phiw = -5 * (eps / k)[:, None, None] * (Rnt + np.swapaxes(Rnt, 1, 2) - 0.5 * Rnn[:, None, None] * (nn + eye))
        a3 = (al**3)[:, None, None]
        epsij = (1 - a3) * R * (eps / k)[:, None, None] + a3 * ((2.0 / 3.0) * eps)[:, None, None] * eye
        src = Pij + Fij + (1 - a3) * phiw + a3 * phih - epsij
        return dict(R=R, eps=eps, al=al, k=k, T=T, L=L, P=P, src=src)

    def residual(self, q):
        """d q / dt for U, stresses and epsilon; the elliptic-equation residual for alpha."""
        c, k_, n = self.case, self.case.constants, self.n
        x, gf, walls = self.extended(q)
        gc = self.cell_grad(x)
        m = self.fields(q, gc)
        R, eps, T, P = m["R"], m["eps"], m["T"], m["P"]
        res = np.zeros((n, NV))
        nidx = self.normal
        rf, rbar, dy, yc = self.rf, self.rbar, self.dy, self.yc
        t = (dy[1:] * 0 + (self.yf[1:-1] - yc[:-1]) / (yc[1:] - yc[:-1]))      # weight of the upper cell at faces

        def to_faces(v):
            """Cell values (n, ...) to faces (n + 1, ...); ends copy the adjacent cell."""
            out = np.empty((n + 1,) + v.shape[1:])
            w = t.reshape((-1,) + (1,) * (v.ndim - 1))
            out[1:-1] = (1 - w) * v[:-1] + w * v[1:]
            out[0], out[-1] = v[0], v[-1]
            return out

        def div(flux, rpow=1):
            """(1/r^rpow) d(r^rpow flux)/dr, or d flux/dy in the plane."""
            w = rf**rpow
            vol = rbar**rpow * dy
            shape = (-1,) + (1,) * (flux.ndim - 1)
            return (w.reshape(shape)[1:] * flux[1:] - w.reshape(shape)[:-1] * flux[:-1]) / vol.reshape(shape)

        walls_lo, walls_hi = c.lo == "wall", c.hi == "wall"
        # ----- stresses at faces
        Rf = to_faces(q[:, 2:8])
        if walls_lo:
            Rf[0] = walls["lo"][2:8]
        elif c.lo == "sym":
            Rf[0] = 0.5 * (q[0, 2:8] + self.parity[2:8] * q[0, 2:8])
        if walls_hi:
            Rf[-1] = walls["hi"][2:8]
        elif c.hi == "sym":
            Rf[-1] = 0.5 * (q[-1, 2:8] + self.parity[2:8] * q[-1, 2:8])
        # ----- mean momentum
        if self.cyl:
            rs = np.where(self.rf > 0, self.rf, 1.0)
            Utf = to_faces(q[:, 0:1])[:, 0]
            if walls_lo:
                Utf[0] = walls["lo"][0]
            if walls_hi:
                Utf[-1] = walls["hi"][0]
            tau_t = c.nu * (gf[:, 0] - Utf / rs) - Rf[:, 3]
            tau_z = c.nu * gf[:, 1] - Rf[:, 4]
            if c.lo == "axis":
                tau_t[0] = tau_z[0] = 0.0
            res[:, 0] = div(tau_t, 2) + c.K / rbar
            res[:, 1] = div(tau_z, 1) + c.f
        else:
            tau_x = c.nu * gf[:, 0] - Rf[:, 3]
            tau_z = c.nu * gf[:, 1] - Rf[:, 5]
            res[:, 0] = div(tau_x) + c.f + 2 * c.omega * c.V - c.V * gc[:, 0]
            res[:, 1] = div(tau_z) - c.V * gc[:, 1]
        # ----- stresses: generalised gradient diffusion, D = nu I + (cmu/sigma) T R
        TR = (k_["cmu"] / k_["sk"] * T)[:, None, None] * R
        TRf = to_faces(TR)
        TRe = k_["cmu"] / k_["se"] * T * R[:, nidx, nidx]
        TRef = to_faces(TRe)
        for flag, idx, end in ((walls_lo, 0, "lo"), (walls_hi, -1, "hi")):
            if flag:
                Rw = sym_tensor(walls[end][None, 2:8])[0]
                ew = max(walls[end][8], TINY)
                kw = max(0.5 * np.trace(Rw), 0.0)
                Tw = max(kw / ew, k_["ct"] * np.sqrt(c.nu / ew))
                TRf[idx] = k_["cmu"] / k_["sk"] * Tw * Rw
                TRef[idx] = k_["cmu"] / k_["se"] * Tw * Rw[nidx, nidx]
        dRf = sym_tensor(gf[:, 2:8])
        Dnn = c.nu + TRf[:, nidx, nidx]
        flux = Dnn[:, None, None] * dRf
        if self.cyl:
            rs = np.where(self.rf > 0, self.rf, 1.0)
            Rff = sym_tensor(Rf)
            LRf = LAM @ Rff + Rff @ LAM.T
            flux = flux + (TRf[:, 0, 1] / rs)[:, None, None] * LRf
            if c.lo == "axis":
                flux[0] = 0.0
            dRc = sym_tensor(gc[:, 2:8])
            LR = LAM @ R + R @ LAM.T
            fth = TR[:, 1, 0, None, None] * dRc + ((c.nu + TR[:, 1, 1]) / yc)[:, None, None] * LR
            diff = div(flux, 1) + (LAM @ fth + fth @ LAM.T) / yc[:, None, None]
            conv = (q[:, 0] / yc)[:, None, None] * LR
        else:
            diff = div(flux, 1)
            conv = c.V * sym_tensor(gc[:, 2:8])
        res[:, 2:8] = pack(diff + m["src"] - conv)
        # ----- epsilon
        flux_e = (c.nu + TRef) * gf[:, 8]
        if c.lo == "axis":
            flux_e[0] = 0.0
        ce1 = k_["ce1"] * (1 + k_["a1"] * (1 - m["al"]**3) * P / eps)
        res[:, 8] = div(flux_e) + (ce1 * P - k_["ce2"] * q[:, 8]) / T - (0 if self.cyl else c.V * gc[:, 8])
        # ----- alpha
        flux_a = gf[:, 9].copy()
        if c.lo == "axis":
            flux_a[0] = 0.0
        res[:, 9] = m["L"]**2 * div(flux_a) + 1 - q[:, 9]
        if self.src is not None:
            res += self.src
        return res

    # ----- starting fields ---------------------------------------------------------------------------------------
    def start(self, factor=1.0):
        """nu_t = factor min(0.41 utau d, 0.09 utau L) (b1d/SPEC.md section 4), stresses from it."""
        c, n, d = self.case, self.n, self.dist
        ut = c.utau
        nut = factor * np.minimum(0.41 * ut * d, 0.09 * ut * c.lref)
        k = np.full(n, ut**2 / 0.3)
        above = nut > c.nu
        dk = d[above].min() if above.any() else d.max()
        k = np.where(d < dk, k * (d / dk)**2, k)
        dplus = d * ut / c.nu
        eps = ut**4 / (c.nu * 0.41 * np.maximum(dplus, 12.0))           # log layer, levelled off at the wall
        eps = np.maximum(eps, ut**3 / (0.41 * c.lref))
        q = np.zeros((n, NV))
        q[:, 2] = q[:, 3] = q[:, 4] = 2 * k / 3
        q[:, 8] = eps
        q[:, 9] = 1 - np.exp(-d * ut / (30 * c.nu))
        nut0 = np.minimum(0.41 * ut * d * (1 - np.exp(-d * ut / (26 * c.nu)))**2, 0.09 * ut * c.lref)
        q = self.momentum(q, nu_t=nut0)
        x, gf, _ = self.extended(q)
        gc = self.cell_grad(x)
        if self.cyl:
            q[:, 2 + 3] = -nut * (gc[:, 0] - q[:, 0] / self.yc)
            q[:, 2 + 4] = -nut * gc[:, 1]
        else:
            q[:, 2 + 3] = -nut * gc[:, 0]
        lim = 0.3 * 2 * k
        for j in (5, 6):
            q[:, j] = np.clip(q[:, j], -lim, lim)
        return q

    def momentum(self, q, nu_t=None):
        """Solve the mean momentum equations for the velocities with the other unknowns fixed. With nu_t = None the
        shear stresses of q are used; otherwise nu is raised by nu_t and the stresses are ignored (start, laminar)."""
        c = self.case
        base = q.copy()
        if nu_t is not None:
            base[:, 2:8] = 0.0
        visc = c.nu

        def res_u(u):
            s = base.copy()
            s[:, 0:2] = u
            if nu_t is None:
                return self.residual(s)[:, 0:2]
            return self.momentum_residual(s, visc + nu_t)

        r0 = res_u(np.zeros((self.n, 2)))
        rows, cols, vals = [], [], []
        for comp in range(2):
            for color in range(3):
                u = np.zeros((self.n, 2))
                u[color::3, comp] = 1.0
                dr = res_u(u) - r0
                for j in range(color, self.n, 3):
                    for i in range(max(j - 1, 0), min(j + 2, self.n)):
                        for eq in range(2):
                            rows.append(2 * i + eq)
                            cols.append(2 * j + comp)
                            vals.append(dr[i, eq])
        A = csc_matrix((vals, (rows, cols)), shape=(2 * self.n, 2 * self.n))
        A.eliminate_zeros()
        diag = np.asarray(abs(A).sum(axis=1)).ravel() == 0       # a velocity the case does not have
        A = A + csc_matrix((diag.astype(float), (np.arange(2 * self.n), np.arange(2 * self.n))),
                           shape=A.shape)
        rhs = -r0.ravel()
        rhs[diag] = 0.0
        out = base.copy()
        out[:, 0:2] = splu(A.tocsc()).solve(rhs).reshape(self.n, 2)
        if nu_t is not None:
            out[:, 2:8] = q[:, 2:8]
        return out

    def momentum_residual(self, q, nu_face_cells):
        """Mean momentum with viscosity nu + nu_t (given per cell) and no Reynolds stress."""
        c = self.case
        x, gf, walls = self.extended(q)
        gc = self.cell_grad(x)
        nu = np.empty(self.n + 1)
        nu[1:-1] = 0.5 * (nu_face_cells[1:] + nu_face_cells[:-1])
        nu[0] = c.nu if c.lo == "wall" else nu_face_cells[0]
        nu[-1] = c.nu if c.hi == "wall" else nu_face_cells[-1]
        out = np.zeros((self.n, 2))

        def div(flux, rpow):
            w = self.rf**rpow
            return (w[1:] * flux[1:] - w[:-1] * flux[:-1]) / (self.rbar**rpow * self.dy)

        if self.cyl:
            rs = np.where(self.rf > 0, self.rf, 1.0)
            Utf = np.empty(self.n + 1)
            Utf[1:-1] = 0.5 * (q[1:, 0] + q[:-1, 0])
            Utf[0] = walls["lo"][0] if c.lo == "wall" else 0.0
            Utf[-1] = walls["hi"][0] if c.hi == "wall" else q[-1, 0]
            tt = nu * (gf[:, 0] - Utf / rs)
            tz = nu * gf[:, 1]
            if c.lo == "axis":
                tt[0] = tz[0] = 0.0
            out[:, 0] = div(tt, 2) + c.K / self.rbar
            out[:, 1] = div(tz, 1) + c.f
        else:
            out[:, 0] = div(nu * gf[:, 0], 1) + c.f + 2 * c.omega * c.V - c.V * gc[:, 0]
            out[:, 1] = div(nu * gf[:, 1], 1) - c.V * gc[:, 1]
        return out

    # ----- Newton with pseudo-time --------------------------------------------------------------------------------
    def jacobian(self, q, r0, scale):
        n = self.n
        h = 1e-7 * np.maximum(np.abs(q), scale)
        data = np.zeros((n, 3, NV, NV))                         # row cell, offset, equation, unknown
        for color in range(3):
            cells = np.arange(color, n, 3)
            for v in range(NV):
                p = q.copy()
                p[cells, v] += h[cells, v]
                dr = self.residual(p) - r0
                for off in (-1, 0, 1):
                    rows = cells - off                          # row i sees column i + off
                    ok = (rows >= 0) & (rows < n)
                    data[rows[ok], off + 1, :, v] = dr[rows[ok]] / h[cells[ok], v][:, None]
        i = np.arange(n)[:, None, None, None]
        off = np.arange(-1, 2)[None, :, None, None]
        rows = np.broadcast_to(i * NV + np.arange(NV)[None, None, :, None], data.shape)
        cols = np.broadcast_to((i + off) * NV + np.arange(NV)[None, None, None, :], data.shape)
        ok = (cols >= 0) & (cols < n * NV) & (data != 0)
        return csc_matrix((data[ok], (rows[ok], cols[ok])), shape=(n * NV, n * NV))

    def scales(self, q):
        c = self.case
        u = c.utau
        s = np.empty((self.n, NV))
        s[:, 0:2] = 10 * u
        s[:, 2:8] = 1e-3 * u**2
        s[:, 8] = 1e-3 * u**3 / c.lref
        s[:, 9] = 1e-2
        return s

    def solve(self, q=None, tol=1e-9, max_iter=600, dt0=None, verbose=False):
        """Return (q, info). Converged when a full Newton step changes no unknown by more than tol (relative)."""
        if q is None:
            q = self.start()
        c, n = self.case, self.n
        dt = dt0 if dt0 is not None else 0.02 * c.lref / c.utau
        mass = np.ones((n, NV))
        mass[:, 9] = 0.0
        scale = self.scales(q)
        from scipy.sparse import diags

        def norm(r, s):
            return float(np.sqrt(np.mean((r / (np.abs(s) + scale))**2)))

        r = self.residual(q)
        rn = norm(r, q)
        con = c.constraint is not None

        def miss(x):
            return (c.constraint[2] - self.measure(x)[0]) / max(abs(c.constraint[2]), 1e-30) if con else 0.0

        for it in range(1, max_iter + 1):
            J = self.jacobian(q, r, scale)
            A = (diags((mass / dt).ravel()) - J).tocsc()
            lu = splu(A)
            dq = lu.solve(r.ravel()).reshape(n, NV)
            dc, drive_old = 0.0, None
            if con:                                             # bordered system for the driving value
                value, grad, direct = self.measure(q)
                x2 = lu.solve(self.drive_column(q, r).ravel()).reshape(n, NV)
                dc = (c.constraint[2] - value - np.sum(grad * dq)) / (np.sum(grad * x2) + direct)
                dq = dq + x2 * dc
                drive_old = self.get_drive()
                self.set_drive(drive_old + dc)
            # limits on the trial state only: epsilon and the normal stresses fall by at most a factor 5 in one step,
            # shear stresses stay realisable, 0 <= alpha <= 1. The stop test below uses the unlimited Newton step, so a
            # limit that is still acting can never pass as convergence.
            new = q + dq
            for j in (2, 3, 4, 8):
                new[:, j] = np.maximum(new[:, j], 0.2 * q[:, j])
            for j, (a, b) in zip((5, 6, 7), ((2, 3), (2, 4), (3, 4))):
                lim = np.sqrt(np.abs(new[:, a] * new[:, b]))
                new[:, j] = np.clip(new[:, j], -lim, lim)
            new[:, 9] = np.clip(new[:, 9], 0.0, 1.0)
            r_new = self.residual(new)
            rn_new = norm(r_new, new)
            if not np.isfinite(rn_new) or rn_new > 3 * rn + 1e-6:
                if con:
                    self.set_drive(drive_old)
                dt *= 0.3
                if dt < 1e-12:
                    break
                continue
            change = float(np.max(np.abs(dq) / (np.abs(new) + 100 * scale)))
            q, r = new, r_new
            if verbose:
                print("  it %3d dt %.2e res %.3e change %.3e" % (it, dt, rn_new, change))
            if con:
                change = max(change, abs(dc) / max(abs(self.get_drive()), 1e-30), abs(miss(q)))
            if change < tol and dt > 1e4 * c.lref / c.utau:
                return q, dict(converged=True, iters=it, change=change)
            dt = min(dt * min(max((rn / max(rn_new, 1e-300)), 1.0) * 1.7, 20.0), 1e12)
            rn = rn_new
        return q, dict(converged=False, iters=max_iter, change=np.nan)

    # ----- damped march: the same result on every machine ----------------------------------------------------------
    def solve_march(self, q, cap=3.0, tol=1e-9, max_iter=1500):
        """(q, info). Pseudo-time march that accepts every step: the step is damped to a relative change of at most
        0.3, and the time step (in units lref/utau) is a continuous function of that change, at most `cap` until the
        change is small and unbounded then. No accept/reject branch, so rounding cannot send it down another path
        (solve() has such a branch, and at stiff points converged or not with the processor)."""
        from scipy.sparse import diags
        c, n = self.case, self.n
        con = c.constraint is not None
        mass = np.ones((n, NV))
        mass[:, 9] = 0.0
        scale = self.scales(q)
        T = c.lref / c.utau
        dt = 1e-2 * T
        for it in range(1, max_iter + 1):
            r = self.residual(q)
            lu = splu((diags((mass / dt).ravel()) - self.jacobian(q, r, scale)).tocsc())
            dq = lu.solve(r.ravel()).reshape(n, NV)
            dc = 0.0
            if con:
                value, grad, direct = self.measure(q)
                x2 = lu.solve(self.drive_column(q, r).ravel()).reshape(n, NV)
                dc = (c.constraint[2] - value - np.sum(grad * dq)) / (np.sum(grad * x2) + direct)
                dq = dq + x2 * dc
            change = float(np.max(np.abs(dq) / (np.abs(q) + 100 * scale)))
            if not np.isfinite(change):
                break
            w = min(1.0, 0.3 / max(change, TINY))
            new = q + w * dq
            if con:
                self.set_drive(self.get_drive() + w * dc)
                change = max(change, abs(dc) / max(abs(self.get_drive()), TINY))
            for j in (2, 3, 4, 8):
                new[:, j] = np.maximum(new[:, j], 0.5 * q[:, j])
            for j, (a, b) in zip((5, 6, 7), ((2, 3), (2, 4), (3, 4))):
                lim = np.sqrt(np.abs(new[:, a] * new[:, b]))
                new[:, j] = np.clip(new[:, j], -lim, lim)
            new[:, 9] = np.clip(new[:, 9], 0.0, 1.0)
            q = new
            if change < tol and dt > 1e4 * T:
                return q, dict(converged=True, iters=it)
            dt = min(dt * min(max(0.1 / max(change, TINY), 0.7), 3.0),
                     cap * T * max(1.0, (1e-2 / max(change, TINY))**3), 1e12 * T)
            dt = max(dt, 1e-4 * T)
        return q, dict(converged=False, iters=max_iter)

    # ----- driving as an unknown ----------------------------------------------------------------------------------
    def get_drive(self):
        c = self.case
        return float(c.Uhi[0] if c.drive == "Uhi" else getattr(c, c.drive))

    def set_drive(self, v):
        c = self.case
        if c.drive == "Uhi":
            c.Uhi = (float(v), c.Uhi[1])
        else:
            setattr(c, c.drive, float(v))

    def drive_column(self, q, r):
        """d residual / d drive (the residual is affine in f, K and the wall speed up to the wall-face gradient)."""
        v = self.get_drive()
        h = max(abs(v), 1.0) * 1e-6
        self.set_drive(v + h)
        col = (self.residual(q) - r) / h
        self.set_drive(v)
        return col

    def measure(self, q):
        """The quantity the constraint fixes, its gradient with respect to q and its derivative in the drive."""
        kind, comp, _ = self.case.constraint
        grad = np.zeros((self.n, NV))
        if kind in ("area", "gap"):
            w = self.dy * (self.rbar if kind == "area" else 1.0)
            grad[:, comp] = w / w.sum()
            return float(np.sum(grad[:, comp] * q[:, comp])), grad, 0.0
        if kind not in ("wall_lo", "wall_hi") or self.cyl:
            raise ValueError(kind)
        lo = kind == "wall_lo"
        i0, i1, yw, sign = (0, 1, self.yf[0], 1.0) if lo else (-1, -2, self.yf[-1], -1.0)
        value = self.wall_stress(q)[0 if lo else 1][comp]
        h0, h1 = abs(self.yc[i0] - yw), abs(self.yc[i1] - yw)
        grad[i0, comp] = sign * self.case.nu * h1 / (h0 * (h1 - h0))
        grad[i1, comp] = -sign * self.case.nu * h0 / (h1 * (h1 - h0))
        direct = 0.0
        if not lo and self.case.drive == "Uhi" and comp == 0:          # the upper wall's own speed
            direct = self.case.nu * (h0 + h1) / (h0 * h1)
        return float(value), grad, direct

    def wall_stress(self, q):
        """nu dU/dn (towards the fluid's positive coordinate) at the two ends, per velocity component: the wall flux
        of the discrete momentum equations (Reynolds stresses vanish there)."""
        x, gf, walls = self.extended(q)
        out = []
        for end, face, kind in (("lo", 0, self.case.lo), ("hi", -1, self.case.hi)):
            if kind != "wall":
                out.append(None)
                continue
            tau = self.case.nu * gf[face, 0:2].copy()
            if self.cyl:
                tau[0] -= self.case.nu * walls[end][0] / self.yf[face]
            out.append(tau)
        return out

    # ----- outputs -----------------------------------------------------------------------------------------------
    def bulk(self, q, comp=0):
        w = self.rbar * self.dy
        return float(np.sum(w * q[:, comp]) / np.sum(w))

    def max_nut_ratio(self, q):
        """Largest nu_t / nu with nu_t = -(shear stress) / (mean strain), for the laminar test of SPEC section 4."""
        x, _, _ = self.extended(q)
        gc = self.cell_grad(x)
        if self.cyl:
            s = np.stack([gc[:, 0] - q[:, 0] / self.yc, gc[:, 1]], axis=1)
            tau = q[:, [5, 6]]
        else:
            s = gc[:, :1]
            tau = q[:, [5]]
        num = np.abs(np.sum(tau * s, axis=1))
        den = np.sum(s * s, axis=1)
        ok = den > 1e-8 * den.max()
        return float(np.max(num[ok] / den[ok]) / self.case.nu)


def channel(re_tau, **kw):
    """Smooth plane channel, half domain, utau = h = 1."""
    return Case("plane", 0.0, 1.0, "wall", "sym", nu=1.0 / re_tau, f=1.0, **kw)


def pipe(re_tau, **kw):
    """Smooth pipe, radius 1, utau = 1 (wall is the upper end)."""
    return Case("cyl", 0.0, 1.0, "axis", "wall", nu=1.0 / re_tau, f=2.0, **kw)


def stretch_for(re_tau, n=100, y1p=0.4):
    """tanh parameter giving a first face at y+ = y1p on n cells of a half channel."""
    lo, hi = 0.1, 12.0
    for _ in range(60):
        g = 0.5 * (lo + hi)
        y1 = 1 - np.tanh(g * (1 - 1.0 / n)) / np.tanh(g)
        lo, hi = (g, hi) if y1 * re_tau > y1p else (lo, g)
    return g
