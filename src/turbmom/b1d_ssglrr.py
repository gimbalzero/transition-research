"""SSG/LRR-omega Reynolds-stress model (SSG/LRR-RSM-w2012, NASA TMR) in one space dimension, finite volumes.

Equations, constants, boundary conditions and sources: reports/turbmom_ops/b1d/baseline_rsm.md. Nothing here is tuned.
A reference column for the 1-D benchmark; it changes no other module (grids and tensor helpers are imported from
b1d_rsm).

Geometry
  "plane": coordinate y, components (x, y, z); velocities U1 = U_x, U2 = U_z.
  "cyl":   coordinate r, components (r, theta, z); velocities U1 = U_theta, U2 = U_z.
End kinds: "wall" (velocities given), "slip_wall" (wall for the turbulence, zero velocity gradient), "sym" (mirror),
"point" (Couette centre: velocities given, turbulence zero gradient), "axis".
Unknowns per cell (9): U1, U2, the stresses (11, 22, 33, 12, 13, 23), s = omega^(-1/2).
"""
import json
import os
from dataclasses import dataclass, field

import numpy as np
from scipy.sparse import csc_matrix, diags
from scipy.sparse.linalg import splu

from .b1d_rsm import LAM, centres, faces, pack, sym_tensor

NV = 9
S = 8                                   # column of s
TINY = 1e-30
CMU = 0.09
C2LRR = 0.52
# (inner omega / LRR value, outer epsilon / SSG value)
COEF = dict(al=(0.5556, 0.44), be=(0.075, 0.0828), sig=(0.5, 0.856), sd=(0.0, 1.712), c1=(1.8, 1.7),
            c1s=(0.0, 0.9), c2=(0.0, 1.05), c3=(0.8, 0.8), c3s=(0.0, 0.65),
            c4=(0.5 * (18 * C2LRR + 12) / 11, 0.625), c5=(0.5 * (-14 * C2LRR + 20) / 11, 0.2),
            d=(0.75 * CMU, 0.22))
SOLID = ("wall", "slip_wall")
FROZEN = os.path.join(os.path.dirname(__file__), "..", "..", "reports", "turbmom_ops", "b1d", "frozen_inputs.json")


def check_not_a_row(flow, **inputs):
    """Refuse a case whose inputs all lie within 2% of a frozen row's (baseline_rsm.md section 8)."""
    with open(FROZEN) as fh:
        rows = json.load(fh)["wall"]
    for row in rows:
        if row["flow"] != flow:
            continue
        shared = [k for k in inputs if k in row["inputs"]]
        if shared and all(abs(inputs[k] - row["inputs"][k]) <= 0.02 * abs(row["inputs"][k]) for k in shared):
            raise RuntimeError("refused: %s %s is a benchmark row %s" % (flow, inputs, row["inputs"]))


@dataclass
class Case:
    geom: str                       # "plane" or "cyl"
    a: float
    b: float
    lo: str
    hi: str
    nu: float
    f: float = 0.0                  # -(1/rho) dp/dx (plane) or -(1/rho) dp/dz (cyl)
    K: float = 0.0                  # cyl: azimuthal pressure drive K/r
    omega: float = 0.0              # frame rotation (plane: about z; cyl: about the axis)
    V: float = 0.0                  # plane: wall-normal velocity (transpiration)
    Ulo: tuple = (0.0, 0.0)
    Uhi: tuple = (0.0, 0.0)
    utau: float = 1.0               # for the starting fields and solver scales only
    lref: float = 1.0
    stretch: float = 2.5
    drive: str = "f"                # "f", "K" or "Uhi"
    constraint: tuple = None        # None, or ("area", component, target): the drive becomes an unknown
    source: object = None           # manufactured: callable(yc) -> (n, NV) added to the residual
    wall_values: dict = field(default_factory=dict)     # manufactured: {"lo": (NV,), "hi": (NV,)}
    f1_fixed: float = None          # manufactured only: freeze the blending function
    cd_floor: float = 0.0           # 0: the published CD. Above 0: the separately named variant "CD floor"
    wall_omega: str = "exact"       # "first_cell": Yin's discretisation (omega itself, set in the wall cell), for his
                                    # published numbers only; smooth walls, no transpiration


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
        self.src = None if case.source is None else case.source(self.yc)
        yc, yf = self.yc, self.yf
        lo = yf[0] if case.lo in SOLID or case.lo == "point" else 2 * yf[0] - yc[0]
        hi = yf[-1] if case.hi in SOLID or case.hi == "point" else 2 * yf[-1] - yc[-1]
        yx = np.concatenate([[lo], yc, [hi]])
        hm, hp = yx[1:-1] - yx[:-2], yx[2:] - yx[1:-1]
        self.gm = -hp / (hm * (hm + hp))
        self.gp = hm / (hp * (hm + hp))
        self.g0 = -self.gm - self.gp
        d = np.full(n, np.inf)
        if case.lo in SOLID:
            d = np.minimum(d, yc - yf[0])
        if case.hi in SOLID:
            d = np.minimum(d, yf[-1] - yc)
        self.dist = d
        self.f1_lag = None                  # the blending function held during part of the iteration (path only)

    # ----- boundaries --------------------------------------------------------------------------------------------
    def parity(self, kind):
        """+1 even, -1 odd across a mirror, a half turn or the axis, for the 9 unknowns."""
        p = np.ones(NV)
        if kind == "sym":                       # y -> -y: R_xy, R_yz
            p[5] = p[7] = -1
        elif kind == "axis":                    # U_theta, R_rz, R_theta_z
            p[0] = -1
            p[6] = p[7] = -1
        return p                                # "point": all turbulence even (U handled apart)

    def extended(self, q):
        """q with one extra point at each end, face gradients (n + 1, NV) and face values at the two ends."""
        c, yc, yf = self.case, self.yc, self.yf
        x = np.empty((self.n + 2, NV))
        x[1:-1] = q
        gf = np.empty((self.n + 1, NV))
        gf[1:-1] = (q[1:] - q[:-1]) / (yc[1:] - yc[:-1])[:, None]
        ends = {}
        for end, kind, col, i0, i1, face, sign in (("lo", c.lo, 0, 0, 1, 0, 1.0), ("hi", c.hi, -1, -1, -2, -1, -1.0)):
            h0, h1 = abs(yc[i0] - yf[face]), abs(yc[i1] - yf[face])

            def one_sided(w, i0=i0, i1=i1, h0=h0, h1=h1, sign=sign):
                return sign * (-(h0 + h1) / (h0 * h1) * w + h1 / (h0 * (h1 - h0)) * q[i0]
                               - h0 / (h1 * (h1 - h0)) * q[i1])

            if kind in SOLID or kind == "point":
                u = c.Ulo if end == "lo" else c.Uhi
                if end in c.wall_values:
                    w = np.asarray(c.wall_values[end], float).copy()
                else:
                    w = np.zeros(NV)
                    w[0:2] = u
                if kind in SOLID:
                    g = one_sided(w)
                    if kind == "slip_wall":
                        w[0:2] = q[i0, 0:2]
                        g[0:2] = 0.0
                else:                                       # point: U given, the rest zero gradient
                    w[2:] = q[i0, 2:]
                    g = one_sided(w)
                    g[2:] = 0.0
            else:
                p = self.parity(kind)
                x[col] = p * q[i0]
                w = 0.5 * (q[i0] + p * q[i0])
                gf[face] = sign * (q[i0] - p * q[i0]) / (2 * h0)
                ends[end] = w
                continue
            x[col] = w
            gf[face] = g
            ends[end] = w
        return x, gf, ends

    def cell_grad(self, x):
        return self.gm[:, None] * x[:-2] + self.g0[:, None] * x[1:-1] + self.gp[:, None] * x[2:]

    # ----- model -------------------------------------------------------------------------------------------------
    def tensors(self, q, gc):
        c, n = self.case, self.n
        G = np.zeros((n, 3, 3))                                 # G_ij = dU_i/dx_j
        if self.cyl:
            G[:, 1, 0] = gc[:, 0]
            G[:, 0, 1] = -q[:, 0] / self.yc
            G[:, 2, 0] = gc[:, 1]
        else:
            G[:, 0, 1] = gc[:, 0]
            G[:, 2, 1] = gc[:, 1]
        return G, c.omega * LAM                                 # Om_ij = e_ikj Omega_k

    def grad_product(self, gf):
        """grad k . grad s per cell: the weighted mean of the two faces' products. A product of central gradients does
        not see a cell-to-cell oscillation, and the iteration then does not settle."""
        dkf = 0.5 * (gf[:, 2] + gf[:, 3] + gf[:, 4])
        prod = dkf * gf[:, S]
        w = (self.yc - self.yf[:-1]) / self.dy
        return (1 - w) * prod[:-1] + w * prod[1:]

    def omega_faces(self, q):
        """Face gradients of omega = s^-2 (first_cell only); a wall face copies its neighbour (the wall cell is set)."""
        om = np.maximum(np.abs(q[:, S]), TINY)**-2
        g = np.zeros(self.n + 1)
        g[1:-1] = (om[1:] - om[:-1]) / (self.yc[1:] - self.yc[:-1])
        for i, j, kind in ((0, 1, self.case.lo), (-1, -2, self.case.hi)):
            if kind in SOLID:
                g[i] = g[j]
        return g

    def omega_product(self, q, gf):
        """grad k . grad omega per cell (first_cell only)."""
        prod = 0.5 * (gf[:, 2] + gf[:, 3] + gf[:, 4]) * self.omega_faces(q)
        w = (self.yc - self.yf[:-1]) / self.dy
        return (1 - w) * prod[:-1] + w * prod[1:]

    def blend(self, q, gf):
        """F1 and the blended coefficients per cell."""
        c = self.case
        k = np.maximum(0.5 * (q[:, 2] + q[:, 3] + q[:, 4]), TINY)
        s = np.maximum(np.abs(q[:, S]), TINY)
        kdot = self.grad_product(gf)                             # grad k . grad s; grad w = -2 grad s / s^3
        if c.wall_omega == "first_cell":
            kdot = -0.5 * s**3 * self.omega_product(q, gf)
        if self.f1_lag is not None:
            F1 = self.f1_lag
        elif c.f1_fixed is not None:
            F1 = np.full(self.n, float(c.f1_fixed))
        else:
            d = self.dist
            arg = np.maximum(np.sqrt(k) * s**2 / (CMU * d), 500 * c.nu * s**2 / d**2)
            cd = COEF["sd"][1] * np.maximum(-2 * kdot, 0.0) / s              # sigma_d max(grad k.grad w, 0)/w
            cd = np.maximum(cd, c.cd_floor)
            with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
                third = np.where(cd > 0, 4 * COEF["sig"][1] * k / (np.maximum(cd, 1e-300) * d**2), np.inf)
            z = np.minimum(np.minimum(arg, third), 10.0)
            F1 = np.tanh(z**4)
        co = {key: F1 * v[0] + (1 - F1) * v[1] for key, v in COEF.items()}
        return k, s, kdot, F1, co

    def sources(self, q, gf, gc):
        c = self.case
        k, s, kdot, F1, co = self.blend(q, gf)
        R = sym_tensor(q[:, 2:8])
        G, Om = self.tensors(q, gc)
        Pij = -(R @ np.swapaxes(G, 1, 2) + G @ np.swapaxes(R, 1, 2))
        P = 0.5 * np.trace(Pij, axis1=1, axis2=2)
        Fij = -2 * (Om @ R + R @ Om.T)
        Sm = 0.5 * (G + np.swapaxes(G, 1, 2))
        W = 0.5 * (G - np.swapaxes(G, 1, 2)) + Om
        eye = np.eye(3)
        a = R / k[:, None, None] - (2.0 / 3.0) * eye
        eps = CMU * k / s**2
        aa = a @ a
        aS = a @ Sm
        aW = a @ np.swapaxes(W, 1, 2)
        II = np.trace(aa, axis1=1, axis2=2)

        def col(v):
            return v[:, None, None]

        Pi = (-col(co["c1"] * eps + co["c1s"] * P) * a
              + col(co["c2"] * eps) * (aa - col(II / 3) * eye)
              + col((co["c3"] - co["c3s"] * np.sqrt(np.maximum(II, 0.0) + TINY)) * k) * Sm
              + col(co["c4"] * k) * (aS + np.swapaxes(aS, 1, 2) - col((2.0 / 3.0) * np.trace(aS, axis1=1, axis2=2)) * eye)
              + col(co["c5"] * k) * (aW + np.swapaxes(aW, 1, 2)))
        src = Pij + Fij + Pi - col((2.0 / 3.0) * eps) * eye
        return dict(R=R, k=k, s=s, kdot=kdot, F1=F1, co=co, P=P, src=src)

    def residual(self, q):
        """d q / dt."""
        c, n = self.case, self.n
        x, gf, ends = self.extended(q)
        gc = self.cell_grad(x)
        m = self.sources(q, gf, gc)
        R, k, s, co = m["R"], m["k"], m["s"], m["co"]
        res = np.zeros((n, NV))
        rf, rbar, dy, yc = self.rf, self.rbar, self.dy, self.yc
        t = (self.yf[1:-1] - yc[:-1]) / (yc[1:] - yc[:-1])

        def to_faces(v):
            out = np.empty((n + 1,) + v.shape[1:])
            w = t.reshape((-1,) + (1,) * (v.ndim - 1))
            out[1:-1] = (1 - w) * v[:-1] + w * v[1:]
            out[0], out[-1] = v[0], v[-1]
            return out

        def div(flux, rpow=1):
            w = rf**rpow
            vol = rbar**rpow * dy
            shape = (-1,) + (1,) * (flux.ndim - 1)
            return (w.reshape(shape)[1:] * flux[1:] - w.reshape(shape)[:-1] * flux[:-1]) / vol.reshape(shape)

        Rf = to_faces(q[:, 2:8])
        Rf[0], Rf[-1] = ends["lo"][2:8], ends["hi"][2:8]
        # ----- mean momentum
        if self.cyl:
            rs = np.where(rf > 0, rf, 1.0)
            Utf = to_faces(q[:, 0:1])[:, 0]
            Utf[0], Utf[-1] = ends["lo"][0], ends["hi"][0]
            tau_t = c.nu * (gf[:, 0] - Utf / rs) - Rf[:, 3]
            tau_z = c.nu * gf[:, 1] - Rf[:, 4]
            if c.lo == "axis":
                tau_t[0] = tau_z[0] = 0.0
            for end, i, kind in (("lo", 0, c.lo), ("hi", -1, c.hi)):
                if kind == "slip_wall":
                    tau_t[i] = tau_z[i] = 0.0
            res[:, 0] = div(tau_t, 2) + c.K / rbar
            res[:, 1] = div(tau_z, 1) + c.f
        else:
            tau_x = c.nu * gf[:, 0] - Rf[:, 3]
            tau_z = c.nu * gf[:, 1] - Rf[:, 5]
            for i, kind in ((0, c.lo), (-1, c.hi)):
                if kind == "slip_wall":
                    tau_x[i] = tau_z[i] = 0.0
            res[:, 0] = div(tau_x) + c.f + 2 * c.omega * c.V - c.V * gc[:, 0]
            res[:, 1] = div(tau_z) - c.V * gc[:, 1]
        # ----- stresses: generalised gradient diffusion, D = nu I + (D/Cmu) R/omega
        TR = (co["d"] / CMU * s**2)[:, None, None] * R
        TRf = to_faces(TR)
        for i, kind in ((0, c.lo), (-1, c.hi)):
            end = "lo" if i == 0 else "hi"
            if kind in SOLID:                       # the face value of D R/omega (zero for the model's R = 0, s = 0)
                w = ends[end]
                TRf[i] = COEF["d"][0] / CMU * w[S]**2 * sym_tensor(w[None, 2:8])[0]
        dRf = sym_tensor(gf[:, 2:8])
        flux = (c.nu + TRf[:, self.normal, self.normal])[:, None, None] * dRf
        if self.cyl:
            rs = np.where(rf > 0, rf, 1.0)
            LRf = LAM @ sym_tensor(Rf) + sym_tensor(Rf) @ LAM.T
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
        # ----- s = omega^(-1/2)
        Gam = c.nu + co["sig"] * k * s**2
        Gf = to_faces(Gam)
        for i, kind in ((0, c.lo), (-1, c.hi)):
            if kind in SOLID:
                w = ends["lo" if i == 0 else "hi"]
                Gf[i] = c.nu + COEF["sig"][0] * 0.5 * (w[2] + w[3] + w[4]) * w[S]**2
        flux_s = Gf * gf[:, S]
        if c.lo == "axis":
            flux_s[0] = 0.0
        t2 = (self.yc - self.yf[:-1]) / dy
        g2 = (1 - t2) * gf[:-1, S]**2 + t2 * gf[1:, S]**2          # mean of the face values squared
        cross = co["sd"] * s**2 * np.maximum(-m["kdot"], 0.0)
        res[:, S] = (div(flux_s, 1 if self.cyl else 0) - 3 * Gam * g2 / s - co["al"] * m["P"] * s / (2 * k)
                     + co["be"] / (2 * s) - cross - (0.0 if self.cyl else c.V * gc[:, S]))
        if c.wall_omega == "first_cell":
            om = s**-2
            gw = self.omega_faces(q)
            cross_w = co["sd"] * np.maximum(self.omega_product(q, gf), 0.0) / om
            rw = (div(Gf * gw, 1 if self.cyl else 0) + co["al"] * om * m["P"] / k - co["be"] * om**2 + cross_w)
            res[:, S] = -0.5 * s**3 * rw
            for i, kind in ((0, c.lo), (-1, c.hi)):
                if kind in SOLID:                                   # omega_1 = 6 nu / (beta y1^2)
                    res[i, S] = 1e3 * (np.sqrt(COEF["be"][0] / (6 * c.nu)) * self.dist[i] - q[i, S])
        if self.src is not None:
            res += self.src
        return res

    # ----- starting fields ---------------------------------------------------------------------------------------
    def start(self, factor=1.0):
        """SPEC section 4: nu_t = factor min(0.41 utau d, 0.09 utau L); stresses and omega from it."""
        c, n, d = self.case, self.n, self.dist
        ut = c.utau
        nut = factor * np.minimum(0.41 * ut * d, 0.09 * ut * c.lref)
        k = np.full(n, ut**2 / 0.3)
        above = nut > c.nu
        dk = d[above].min() if above.any() else d.max()
        k = np.where(d < dk, k * (d / dk)**2, k)
        om = np.maximum(k / np.maximum(nut, TINY), 6 * c.nu / (COEF["be"][0] * d**2))
        q = np.zeros((n, NV))
        q[:, 2] = q[:, 3] = q[:, 4] = 2 * k / 3
        q[:, S] = om**-0.5
        nut0 = np.minimum(0.41 * ut * d * (1 - np.exp(-d * ut / (26 * c.nu)))**2, 0.09 * ut * c.lref)
        q = self.momentum(q, nu_t=nut0)
        x, _, _ = self.extended(q)
        gc = self.cell_grad(x)
        lim = 0.6 * k
        if self.cyl:
            q[:, 5] = np.clip(-nut * (gc[:, 0] - q[:, 0] / self.yc), -lim, lim)
            q[:, 6] = np.clip(-nut * gc[:, 1], -lim, lim)
        else:
            q[:, 5] = np.clip(-nut * gc[:, 0], -lim, lim)
        return q

    def momentum(self, q, nu_t=None):
        """Mean momentum with the other unknowns fixed (linear). With nu_t given the stresses are replaced by a viscosity
        nu + nu_t; nu_t = 0 is the laminar solution."""
        c, n = self.case, self.n
        base = q.copy()
        if nu_t is not None:
            base[:, 2:8] = 0.0

        def res_u(u):
            st = base.copy()
            st[:, 0:2] = u
            if nu_t is None:
                return self.residual(st)[:, 0:2]
            return self.momentum_residual(st, c.nu + np.broadcast_to(nu_t, (n,)))

        r0 = res_u(np.zeros((n, 2)))
        rows, cols, vals = [], [], []
        for comp in range(2):
            for color in range(3):
                u = np.zeros((n, 2))
                u[color::3, comp] = 1.0
                dr = res_u(u) - r0
                for j in range(color, n, 3):
                    for i in range(max(j - 1, 0), min(j + 2, n)):
                        for eq in range(2):
                            rows.append(2 * i + eq)
                            cols.append(2 * j + comp)
                            vals.append(dr[i, eq])
        A = csc_matrix((vals, (rows, cols)), shape=(2 * n, 2 * n))
        A.eliminate_zeros()
        empty = np.asarray(abs(A).sum(axis=1)).ravel() == 0
        A = A + diags(empty.astype(float))
        rhs = -r0.ravel()
        rhs[empty] = 0.0
        out = base.copy()
        out[:, 0:2] = splu(A.tocsc()).solve(rhs).reshape(n, 2)
        out[:, 2:8] = q[:, 2:8]
        return out

    def momentum_residual(self, q, nu_eff):
        c = self.case
        x, gf, ends = self.extended(q)
        gc = self.cell_grad(x)
        nu = np.empty(self.n + 1)
        nu[1:-1] = 0.5 * (nu_eff[1:] + nu_eff[:-1])
        nu[0] = c.nu if c.lo in SOLID else nu_eff[0]
        nu[-1] = c.nu if c.hi in SOLID else nu_eff[-1]
        out = np.zeros((self.n, 2))

        def div(flux, rpow):
            w = self.rf**rpow
            return (w[1:] * flux[1:] - w[:-1] * flux[:-1]) / (self.rbar**rpow * self.dy)

        if self.cyl:
            rs = np.where(self.rf > 0, self.rf, 1.0)
            Utf = np.empty(self.n + 1)
            Utf[1:-1] = 0.5 * (q[1:, 0] + q[:-1, 0])
            Utf[0], Utf[-1] = ends["lo"][0], ends["hi"][0]
            tt = nu * (gf[:, 0] - Utf / rs)
            tz = nu * gf[:, 1]
        else:
            tt, tz = nu * gf[:, 0], nu * gf[:, 1]
        for i, kind in ((0, c.lo), (-1, c.hi)):
            if kind in ("slip_wall", "axis"):
                tt[i] = tz[i] = 0.0
        if self.cyl:
            out[:, 0] = div(tt, 2) + c.K / self.rbar
            out[:, 1] = div(tz, 1) + c.f
        else:
            out[:, 0] = div(tt, 1) + c.f + 2 * c.omega * c.V - c.V * gc[:, 0]
            out[:, 1] = div(tz, 1) - c.V * gc[:, 1]
        return out

    # ----- Newton with pseudo-time -------------------------------------------------------------------------------
    def scales(self):
        c = self.case
        u = c.utau
        sc = np.empty((self.n, NV))
        sc[:, 0:2] = 10 * u
        sc[:, 2:8] = 1e-3 * u**2
        sc[:, S] = 1e-12
        return sc

    def jacobian(self, q, r0, scale):
        """Forward differences, block pentadiagonal: a face coefficient holds F1, which holds gradients, so a cell's
        residual reaches two cells on either side."""
        n = self.n
        h = 1e-7 * np.maximum(np.abs(q), scale)
        data = np.zeros((n, 5, NV, NV))
        for color in range(5):
            cells = np.arange(color, n, 5)
            for v in range(NV):
                p = q.copy()
                p[cells, v] += h[cells, v]
                dr = self.residual(p) - r0
                for off in (-2, -1, 0, 1, 2):
                    rows = cells - off                          # row i sees column i + off
                    ok = (rows >= 0) & (rows < n)
                    data[rows[ok], off + 2, :, v] = dr[rows[ok]] / h[cells[ok], v][:, None]
        i = np.arange(n)[:, None, None, None]
        off = np.arange(-2, 3)[None, :, None, None]
        rows = np.broadcast_to(i * NV + np.arange(NV)[None, None, :, None], data.shape)
        cols = np.broadcast_to((i + off) * NV + np.arange(NV)[None, None, None, :], data.shape)
        ok = (cols >= 0) & (cols < n * NV) & (data != 0)
        return csc_matrix((data[ok], (rows[ok], cols[ok])), shape=(n * NV, n * NV))

    def _norm(self, r, q, scale):
        sc = np.abs(q) + np.where(np.arange(NV) == S, TINY, scale)
        return float(np.sqrt(np.mean((r / sc)**2)))

    def _limit(self, new, q):
        """Trial-state limits only (the stop test uses the unlimited Newton step)."""
        for j in (2, 3, 4):
            new[:, j] = np.maximum(new[:, j], 0.2 * q[:, j])
        new[:, S] = np.clip(new[:, S], 0.5 * q[:, S], 2.0 * q[:, S])
        for j, (a, b) in zip((5, 6, 7), ((2, 3), (2, 4), (3, 4))):
            lim = np.sqrt(np.abs(new[:, a] * new[:, b]))
            new[:, j] = np.clip(new[:, j], -lim, lim)
        return new

    def solve(self, q=None, tol=1e-9, max_iter=800, dt0=None, verbose=False):
        """(q, info). Converged when a full Newton step changes no unknown by more than tol (relative; s locally)."""
        if q is None:
            q = self.start()
        q = q.copy()
        c, n = self.case, self.n
        T = c.lref / c.utau
        dt = dt0 if dt0 is not None else 0.02 * T
        scale = self.scales()
        r = self.residual(q)
        rn = self._norm(r, q, scale)
        con = c.constraint is not None
        for it in range(1, max_iter + 1):
            J = self.jacobian(q, r, scale)
            try:
                lu = splu((diags(np.full(n * NV, 1.0 / dt)) - J).tocsc())
            except RuntimeError:
                dt *= 0.3
                continue
            dq = lu.solve(r.ravel()).reshape(n, NV)
            dc, old = 0.0, None
            if con:
                value, grad = self.measure(q)
                x2 = lu.solve(self.drive_column(q, r).ravel()).reshape(n, NV)
                dc = (c.constraint[2] - value - np.sum(grad * dq)) / np.sum(grad * x2)
                dq = dq + x2 * dc
                old = self.get_drive()
                self.set_drive(old + dc)
            new = self._limit(q + dq, q)
            r_new = self.residual(new)
            rn_new = self._norm(r_new, new, scale)
            if not np.isfinite(rn_new) or rn_new > 3 * rn + 1e-6:
                if con:
                    self.set_drive(old)
                dt *= 0.3
                if dt < 1e-12 * T:
                    break
                continue
            change = float(np.max(np.abs(dq) / (np.abs(new) + 100 * scale)))
            q, r = new, r_new
            if con:
                change = max(change, abs(dc) / max(abs(self.get_drive()), TINY),
                             abs(c.constraint[2] - self.measure(q)[0]) / abs(c.constraint[2]))
            if verbose and it % 10 == 0:
                print("  it %3d dt %.2e res %.3e change %.3e" % (it, dt, rn_new, change), flush=True)
            if change < tol and dt > 1e4 * T:
                return q, dict(converged=True, iters=it, change=change)
            dt = min(dt * min(max(rn / max(rn_new, 1e-300), 1.0) * 1.7, 20.0), 1e12 * T)
            rn = rn_new
        return q, dict(converged=False, iters=it, change=np.nan)

    def march(self, q, tol=1e-9, max_iter=3000, cap=3.0):
        """Damped pseudo-time march that accepts every step (for stiff points where solve() stalls)."""
        c, n = self.case, self.n
        q = q.copy()
        T = c.lref / c.utau
        dt = 1e-2 * T
        scale = self.scales()
        con = c.constraint is not None
        for it in range(1, max_iter + 1):
            r = self.residual(q)
            lu = splu((diags(np.full(n * NV, 1.0 / dt)) - self.jacobian(q, r, scale)).tocsc())
            dq = lu.solve(r.ravel()).reshape(n, NV)
            dc = 0.0
            if con:
                value, grad = self.measure(q)
                x2 = lu.solve(self.drive_column(q, r).ravel()).reshape(n, NV)
                dc = (c.constraint[2] - value - np.sum(grad * dq)) / np.sum(grad * x2)
                dq = dq + x2 * dc
            change = float(np.max(np.abs(dq) / (np.abs(q) + 100 * scale)))
            if not np.isfinite(change):
                break
            w = min(1.0, 0.3 / max(change, TINY))
            new = self._limit(q + w * dq, q)
            if con:
                self.set_drive(self.get_drive() + w * dc)
                change = max(change, abs(dc) / max(abs(self.get_drive()), TINY))
            q = new
            if change < tol and dt > 1e4 * T:
                return q, dict(converged=True, iters=it, change=change)
            dt = min(dt * min(max(0.1 / max(change, TINY), 0.7), 3.0),
                     cap * T * max(1.0, (1e-2 / max(change, TINY))**3), 1e12 * T)
            dt = max(dt, 1e-4 * T)
        return q, dict(converged=False, iters=max_iter, change=np.nan)

    # ----- the driving value as an unknown -------------------------------------------------------------------------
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
        v = self.get_drive()
        h = max(abs(v), 1.0) * 1e-6
        self.set_drive(v + h)
        col = (self.residual(q) - r) / h
        self.set_drive(v)
        return col

    def measure(self, q):
        kind, comp, _ = self.case.constraint
        if kind not in ("area", "gap"):
            raise ValueError(kind)
        grad = np.zeros((self.n, NV))
        w = self.dy * (self.rbar if kind == "area" else 1.0)         # "gap": the plain mean, printed beside only
        grad[:, comp] = w / w.sum()
        return float(np.sum(grad[:, comp] * q[:, comp])), grad

    # ----- outputs -----------------------------------------------------------------------------------------------
    def wall_stress(self, q):
        """nu (dU/dn) at the two ends per velocity component, in the positive coordinate direction."""
        x, gf, ends = self.extended(q)
        out = []
        for end, face, kind in (("lo", 0, self.case.lo), ("hi", -1, self.case.hi)):
            if kind != "wall":
                out.append(None)
                continue
            tau = self.case.nu * gf[face, 0:2].copy()
            if self.cyl:
                tau[0] -= self.case.nu * ends[end][0] / self.yf[face]
            out.append(tau)
        return out

    def bulk(self, q, comp=0):
        w = self.rbar * self.dy
        return float(np.sum(w * q[:, comp]) / np.sum(w))

    def k_omega_ratio(self, q):
        """Largest k/(omega nu) anywhere: the laminar test of a model that transports stresses (SPEC section 4):
        laminar below 1. max_nut_ratio, shear stress over strain rate, is printed beside."""
        k = 0.5 * (q[:, 2] + q[:, 3] + q[:, 4])
        return float(np.max(k * q[:, S]**2) / self.case.nu)

    def max_nut_ratio(self, q):
        x, _, _ = self.extended(q)
        gc = self.cell_grad(x)
        if self.cyl:
            st = np.stack([gc[:, 0] - q[:, 0] / self.yc, gc[:, 1]], axis=1)
            tau = q[:, [5, 6]]
        else:
            st = gc[:, :1]
            tau = q[:, [5]]
        num = np.abs(np.sum(tau * st, axis=1))
        den = np.sum(st * st, axis=1)
        ok = den > 1e-8 * den.max()
        return float(np.max(num[ok] / den[ok]) / self.case.nu)

    def realisability(self, q):
        """(smallest normal stress / largest k, smallest eigenvalue / largest k, largest R_ij^2/(R_ii R_jj) over
        cells with k above 1e-6 of the largest)."""
        R = sym_tensor(q[:, 2:8])
        k = 0.5 * np.trace(R, axis1=1, axis2=2)
        km = k.max()
        if km <= 0:
            return 0.0, 0.0, 0.0
        diag = np.stack([R[:, 0, 0], R[:, 1, 1], R[:, 2, 2]], axis=1)
        eig = np.linalg.eigvalsh(R)
        big = k > 1e-6 * km
        cs = 0.0
        for i, j in ((0, 1), (0, 2), (1, 2)):
            cs = max(cs, float(np.max(R[big, i, j]**2 / np.maximum(diag[big, i] * diag[big, j], TINY))))
        return float(diag.min() / km), float(eig.min() / km), cs


def interpolate(case, q, n_from, n_to):
    """A converged field moved to a finer grid (linear in the computational coordinate)."""
    y0, y1 = centres(case, n_from), centres(case, n_to)
    out = np.empty((n_to, NV))
    for j in range(NV):
        out[:, j] = np.interp(y1, y0, q[:, j])
    for side, end in (("lo", case.a), ("hi", case.b)):
        kind = getattr(case, side)
        if kind in SOLID:                                   # zero at the wall: s and R
            m = y1 < y0[0] if side == "lo" else y1 > y0[-1]
            i0 = 0 if side == "lo" else -1
            frac = np.abs(y1[m] - end) / abs(y0[i0] - end)
            out[m, S] = q[i0, S] * frac
            out[m, 2:8] = q[i0, 2:8] * (frac**2)[:, None]
    return out


def grid_sequence(case, factor, levels, tol=1e-9, max_iter=200):
    """One start of SPEC section 4 taken up the grids: [(n, solver, q, info, path)]. On each grid: Newton from the
    coarser converged field (else from the SPEC start), then the damped march from the same field and Newton again. A
    grid that fails does not end the sequence."""
    out, q, pn = [], None, None
    for n in levels:
        sol = Solver(case, n)
        q0 = sol.start(factor) if q is None else interpolate(case, q, pn, n)
        path = "newton"
        sol_q, info = sol.solve(q0, tol=tol, max_iter=max_iter)
        if not info["converged"]:
            path = "march"
            mq, _ = sol.march(sol.start(factor) if q is None else q0, max_iter=600)
            sol_q, info = sol.solve(mq, tol=tol, max_iter=max_iter)
        out.append((n, sol, sol_q, info, path))
        if info["converged"]:
            q, pn = sol_q, n
    return out


def stretch_for(re_tau, n=100, y1p=0.4):
    """tanh parameter giving a first face at y+ = y1p on n cells of a half channel."""
    lo, hi = 0.1, 12.0
    for _ in range(60):
        g = 0.5 * (lo + hi)
        y1 = 1 - np.tanh(g * (1 - 1.0 / n)) / np.tanh(g)
        lo, hi = (g, hi) if y1 * re_tau > y1p else (lo, g)
    return g


# ----- the flows -------------------------------------------------------------------------------------------------
def channel(re_tau, **kw):
    kw.setdefault("stretch", stretch_for(re_tau))
    return Case("plane", 0.0, 1.0, "wall", "sym", nu=1.0 / re_tau, f=1.0, utau=1.0, **kw)


def pipe(re_b, utau, **kw):
    """Radius 1, area mean velocity 1."""
    kw.setdefault("stretch", stretch_for(utau * re_b / 2))
    return Case("cyl", 0.0, 1.0, "axis", "wall", nu=2.0 / re_b, f=2 * utau**2, utau=utau,
                constraint=("area", 1, 1.0), **kw)


def couette(re_c, utau, **kw):
    """Half domain: wall at rest at y = 0, centre velocity 1 at y = 1."""
    kw.setdefault("stretch", stretch_for(utau * re_c))
    return Case("plane", 0.0, 1.0, "wall", "point", nu=1.0 / re_c, Uhi=(1.0, 0.0), utau=utau, drive="Uhi", **kw)


def rotating_channel(re_b, ro, utau, **kw):
    """Two walls, half-height 1, bulk velocity 1, Ro = 2 Omega h / U_b. Wall y = 0 is the unstable one."""
    kw.setdefault("stretch", stretch_for(utau * re_b, n=200))
    return Case("plane", 0.0, 2.0, "wall", "wall", nu=1.0 / re_b, omega=ro / 2, f=utau**2, utau=utau,
                constraint=("area", 0, 1.0), **kw)


def rotating_pipe(re_b, N, utau, **kw):
    kw.setdefault("stretch", stretch_for(utau * re_b / 2))
    return Case("cyl", 0.0, 1.0, "axis", "wall", nu=2.0 / re_b, omega=N, f=2 * utau**2, utau=utau,
                constraint=("area", 1, 1.0), **kw)


def curved_channel(re_b, R, utau, **kw):
    """r from R - 1/2 to R + 1/2, r-weighted mean velocity 1."""
    kw.setdefault("stretch", stretch_for(utau * re_b / 2, n=200))
    return Case("cyl", R - 0.5, R + 0.5, "wall", "wall", nu=1.0 / re_b, K=2 * utau**2 * R, utau=utau, lref=0.5,
                drive="K", constraint=("area", 0, 1.0), **kw)


def output(sol, q, flow):
    """The scored quantity (or pair) of a flow, from a solution."""
    c = sol.case
    if flow == "channel":
        return (sol.bulk(q, 0),)
    if flow in ("pipe", "rotating_pipe"):
        return (8 * abs(sol.wall_stress(q)[1][1]),)
    if flow == "couette":
        return (2 * abs(sol.wall_stress(q)[0][0]),)
    lo, hi = sol.wall_stress(q)
    if flow == "rotating_channel":
        return (np.sqrt(abs(lo[0])) / c.nu, np.sqrt(abs(hi[0])) / c.nu)
    if flow == "curved_channel":
        return (2 * abs(lo[0]), 2 * abs(hi[0]))              # convex (inner), concave (outer)
    raise ValueError(flow)
