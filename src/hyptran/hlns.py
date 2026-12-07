"""Harmonic linearised Navier-Stokes (HLNS) receptivity solver for a sharp cone.

Solves the linearised Navier-Stokes equations at one frequency as an elliptic boundary
value problem on the meridional plane between the cone surface and its bow shock
(azimuthal mode exp(i n phi), n a parameter; n = 0 by default). The operator is the same symbolic linearisation as
pse.py, with every streamwise derivative of the disturbance kept (d/dx, d2/dx2, d2/dxdy).
Mean-flow terms are truncated to first order in delta exactly as in the PSE operator, so
that, without forcing, the solver and the PSE describe the same physics.

Disturbances are q(x, y) exp(i(alpha_ref x - omega t)) with a fixed alpha_ref close to the
second-mode wavenumber; q varies slowly in x, so a uniform x grid with three-point
central differences is enough.

Grid: conical, y = x Y with Y on a Malik-mapped Chebyshev grid between the wall (Y = 0)
and the shock (Y = tan(beta - theta_c)). Then d/dx at fixed y = d/dx at fixed Y - (1/x) E
with E = Y d/dY independent of x.

Boundaries
  * wall: u = v = w = T = 0, continuity kept;
  * shock (top): characteristic conditions for the inviscid operator normal to the shock.
    The four incoming characteristics (entropy, two vorticity, incoming acoustic) take
    the values of the transmitted disturbance (shock_transmission); the outgoing acoustic
    characteristic obeys the interior equations. A wave reaching the shock from below
    leaves without reflection (the true shock would reflect part of it);
  * inflow x0: q = q_in (zero, or an eigenmode for verification); the top forcing is
    switched on smoothly downstream of x0;
  * outflow: the PSE form of the equations (no second x derivatives, backward difference).

The block-tridiagonal system (one block per x station) is solved by block Gaussian
elimination; memory grows with (5 (N + 1))^2 times the number of stations.
"""
from __future__ import annotations

import functools
from dataclasses import dataclass

import numpy as np
import scipy.linalg as sla
import sympy as sp

from . import pse
from .lst import malik_grid
from .pse import MEAN, VARS, ConeMeanFlow, Config

DERIV = ["0", "y", "yy", "x", "xy", "xx"]


@functools.lru_cache(maxsize=2)
def operator_coefficients(truncate: bool = True):
    """coef[eq][var][d][p]: numpy function multiplying alpha**p * D_d q_var in equation eq,
    D_d in DERIV order (q, dq/dy, d2q/dy2, dq/dx, d2q/dxdy, d2q/dx2); None marks zero."""
    S = pse.linearised_equations()
    al, args = S["al"], S["args"]
    coef = []
    for lin in S["lin"]:
        if truncate:
            lin = pse.truncate_delta(lin, S, tag_x=False)
        row = []
        for n in VARS:
            syms = [S["q"][(n, 0)], S["q"][(n, 1)], S["q"][(n, 2)], S["qx"][n], S["qxy"][n],
                    S["qxx"][n]]
            row.append([pse._alpha_poly(lin.coeff(s), al, args) for s in syms])
        coef.append(row)
    return coef


@dataclass
class Forcing:
    """Top-boundary data: callable (x_l0, y_l0) -> dict of nondimensional complex
    amplitudes p, u, v, w, th (already multiplied by exp(-i alpha_ref x)) and ramp length."""
    field: callable
    ramp: float = 5.0


@dataclass
class Solution:
    x: np.ndarray          # stations (l0 units)
    Y: np.ndarray          # conical coordinate y / x at the collocation points
    q: np.ndarray          # (n_x, 5, N + 1) slowly varying amplitudes
    alpha_ref: float
    omega: float

    @property
    def p_wall(self):
        """Complex wall pressure including the phase factor exp(i alpha_ref x)."""
        return self.q[:, 0, -1] * np.exp(1j * self.alpha_ref * self.x)


class HLNS:
    def __init__(self, mf: ConeMeanFlow, f_hz: float, x0: float, x1: float, dx: float,
                 shock_angle_deg: float, N: int = 120, Yi: float = None, c_ref: float = 0.88,
                 truncate: bool = True, x: np.ndarray = None, store_single: bool = False,
                 n_az: int = 0):
        self.mf = mf
        self.omega = 2 * np.pi * f_hz * mf.l0 / mf.edge.U
        self.alpha_ref = self.omega / c_ref
        self.x = np.arange(x0, x1 + 0.5 * dx, dx) if x is None else np.asarray(x, float)
        x0, x1 = self.x[0], self.x[-1]
        self.store_single = store_single
        self.n_az = n_az
        self.N, self.n = N, N + 1
        gam = np.radians(shock_angle_deg - mf.half_angle_deg)
        self.gamma_s = gam
        Ys = np.tan(gam)
        if Yi is None:          # half the points inside the boundary layer at mid length
            xm = 0.5 * (x0 + x1)
            Yi = min(mf.profile.y99 * mf.Lt(xm) / xm, 0.4 * Ys)
        g = malik_grid(N, Ys, Yi)
        self.Y, self.DY, self.DY2 = g.y, g.D1, g.D2
        self.E = self.Y[:, None] * self.DY
        self.coef = operator_coefficients(truncate)
        self.cfg = Config()
        self.truncate = truncate

    # ------------------------------------------------------------------ coefficients
    def _station_coefs(self, x):
        """Per-derivative 5n x 5n coefficient blocks (lists of 5 x 5 arrays of n-vectors)."""
        mf, n = self.mf, self.n
        y = x * self.Y
        m = mf.fields(x, y, self.cfg)
        kap = mf.kap(x, y, self.cfg)
        gas = mf.profile.gas
        args = [m[k] for k in MEAN] + [kap, self.n_az * kap, mf._sth, mf._cth, self.omega, mf.Re,
                                        mf.profile.Me, gas.Pr, gas.gamma]
        a = self.alpha_ref
        C = np.zeros((6, 5, 5, n), complex)
        for e in range(5):
            for v in range(5):
                for d in range(6):
                    for pw, fn in enumerate(self.coef[e][v][d]):
                        if fn is not None:
                            C[d, e, v] += np.broadcast_to(np.asarray(fn(*args), complex), (n,)) * a**pw
        return C, m

    @staticmethod
    def _apply(Cd, op):
        """Block matrix with block (e, v) = diag(Cd[e, v]) @ op."""
        n = op.shape[0]
        out = np.empty((5 * n, 5 * n), complex)
        for e in range(5):
            for v in range(5):
                out[e * n:(e + 1) * n, v * n:(v + 1) * n] = Cd[e, v][:, None] * op
        return out

    def _blocks(self, i):
        """(A2, A1, B, C) multiplying q_{i-2}, q_{i-1}, q_i, q_{i+1} at station i (before BCs).

        First x derivatives use second-order backward differences (first order at the
        first and last stations), second x derivatives central ones; the x grid may be
        non-uniform (smoothly stretched). Central first differences
        support an odd-even mode that runs upstream and carries reflections from the
        outflow through the whole domain; the upwind form does not.
        """
        x, n = self.x[i], self.n
        h1 = x - self.x[i - 1]
        I = np.eye(n)
        DY, DY2, E = self.DY, self.DY2, self.E
        Co, _ = self._station_coefs(x)
        last = i == self.x.size - 1
        ap = self._apply
        Dy, Dyy = DY / x, DY2 / x**2
        if i == 1 or last:
            wx = {-1: -1 / h1, 0: 1 / h1}
        else:
            h2 = self.x[i - 1] - self.x[i - 2]
            wx = {-2: h1 / (h2 * (h1 + h2)), -1: -(h1 + h2) / (h1 * h2),
                  0: (2 * h1 + h2) / (h1 * (h1 + h2))}
        if last:
            wxx = {}
        else:
            hp = self.x[i + 1] - x
            wxx = {-1: 2 / (h1 * (h1 + hp)), 0: -2 / (h1 * hp), 1: 2 / (hp * (h1 + hp))}
        out = {k: np.zeros((5 * n, 5 * n), complex) for k in (-2, -1, 0, 1)}
        out[0] += ap(Co[0], I) + ap(Co[1], Dy) + ap(Co[2], Dyy) + ap(Co[3], -E / x)
        out[0] += ap(Co[4], -(DY + E @ DY) / x**2)
        if not last:
            out[0] += ap(Co[5], (E + E @ E) / x**2)
        for k, w in wx.items():
            out[k] += ap(Co[3], w * I) + ap(Co[4], w * DY / x)
            if not last:
                out[k] += ap(Co[5], -2 * w * E / x)
        for k, w in wxx.items():
            out[k] += ap(Co[5], w * I)
        Cn = None if last else out[1]
        return out[-2], out[-1], out[0], Cn, Co

    # ------------------------------------------------------------------ shock boundary
    def _characteristics(self, Co):
        """Left characteristic rows at the top point for the inviscid operator normal to the
        shock: returns (l_out, L_in) such that l_out . (M_t^-1 PDE) is the outgoing
        equation and L_in q are the four incoming amplitudes."""
        # Inviscid first-derivative and time-derivative coefficients (terms without 1/Re,
        # alpha = 0) at the top point.
        Mx, My, Mt = self._inviscid_matrices()
        nx, ny = -np.sin(self.gamma_s), np.cos(self.gamma_s)
        K = np.linalg.solve(Mt, nx * Mx + ny * My)
        lam, R = np.linalg.eig(K)
        Linv = np.linalg.inv(R)
        out = int(np.argmax(lam.real))
        assert lam.real[out] > 0 and np.sum(lam.real > 0) == 1, lam
        l_out = Linv[out] @ np.linalg.inv(Mt)
        L_in = np.delete(Linv, out, axis=0)
        return l_out, L_in, lam

    @functools.cached_property
    def _inviscid_coef(self):
        S = pse.linearised_equations()
        al, args = S["al"], S["args"]
        om = [a for a in args if a.name == "omega"][0]
        out = {}
        for key in ("x", "y", "t"):
            M = []
            for lin in S["lin"]:
                row = []
                for nvar in VARS:
                    if key == "x":
                        c = lin.coeff(S["qx"][nvar])
                    elif key == "y":
                        c = lin.coeff(S["q"][(nvar, 1)])
                    else:
                        c = sp.diff(lin.coeff(S["q"][(nvar, 0)]), om) * sp.I
                    c = sp.expand(c)
                    c = sp.Add(*[t for t in sp.Add.make_args(c) if not t.has(S["Re"])])
                    c = c.subs(al, 0)
                    row.append(sp.lambdify(args, c, "numpy"))
                M.append(row)
            out[key] = M
        return out

    def _inviscid_matrices(self):
        x = self._top_x
        mf = self.mf
        y = np.array([x * self.Y[0]])
        m = mf.fields(x, y, self.cfg)
        kap = mf.kap(x, y, self.cfg)
        gas = mf.profile.gas
        args = [m[k] for k in MEAN] + [kap, np.zeros_like(y), mf._sth, mf._cth, self.omega, mf.Re,
                                        mf.profile.Me, gas.Pr, gas.gamma]
        mats = []
        for key in ("x", "y", "t"):
            M = np.zeros((5, 5), complex)
            for e in range(5):
                for v in range(5):
                    M[e, v] = complex(np.ravel(np.asarray(self._inviscid_coef[key][e][v](*args), complex))[0])
            mats.append(M)
        return mats

    # ------------------------------------------------------------------ solve
    def solve(self, forcing: Forcing = None, q_in: np.ndarray = None, verbose: bool = False):
        nx, n, N = self.x.size, self.n, self.N
        m5 = 5 * n
        q0 = np.zeros(m5, complex) if q_in is None else np.asarray(q_in, complex)
        G = [None] * nx
        g = [None] * nx
        top = [e * n for e in range(5)]
        wall = [e * n + N for e in (1, 2, 3, 4)]
        prevA = None
        for i in range(1, nx):
            A2, A, B, Cn, Co = self._blocks(i)
            r = np.zeros(m5, complex)
            # wall: Dirichlet on u, v, w, T
            for row in wall:
                A[row] = 0
                A2[row] = 0
                B[row] = 0
                B[row, row] = 1
                if Cn is not None:
                    Cn[row] = 0
            # shock: characteristic conditions
            self._top_x = self.x[i]
            l_out, L_in, _ = self._characteristics(Co)
            mats = [A2, A, B] + ([Cn] if Cn is not None else [])
            comb = [l_out @ M[top] for M in mats]
            for M in mats:
                M[top] = 0
            for M, c in zip(mats, comb):
                M[top[0]] = c
            data = None
            if forcing is not None:
                x = self.x[i]
                f = forcing.field(x, x * self.Y[0])
                ramp = 0.5 * (1 - np.cos(np.pi * min(1.0, (x - self.x[0]) / forcing.ramp)))
                data = ramp * np.array([f[k] for k in ("p", "u", "v", "w", "th")])
            for k, row in enumerate(top[1:]):
                B[row, top] = L_in[k]
                if data is not None:
                    r[row] = L_in[k] @ data
            if i == 1:
                r -= A @ q0
            else:
                if i == 2:
                    r = r - A2 @ q0
                else:
                    A = A - A2 @ G[i - 2]
                    r = r - A2 @ g[i - 2]
                B = B - A @ G[i - 1]
                r = r - A @ g[i - 1]
            lu = sla.lu_factor(B, check_finite=False)
            if Cn is not None:
                G[i] = sla.lu_solve(lu, Cn, check_finite=False)
                if self.store_single:
                    G[i] = G[i].astype(np.complex64)
            g[i] = sla.lu_solve(lu, r, check_finite=False)
            if verbose and i % 50 == 0:
                print(f"  station {i}/{nx - 1}, x = {self.x[i]:.1f}", flush=True)
        q = np.zeros((nx, m5), complex)
        q[0] = q0
        q[-1] = g[-1]
        for i in range(nx - 2, 0, -1):
            q[i] = g[i] - G[i] @ q[i + 1]
        return Solution(self.x, self.Y, q.reshape(nx, 5, n), self.alpha_ref, self.omega)


def stretched_x(x0: float, x_fine: float, dx_fine: float, x1: float, dx_coarse: float,
                ratio: float = 1.03) -> np.ndarray:
    """Stations: uniform dx_fine from x0 to x_fine, then growing geometrically by `ratio`
    up to dx_coarse, uniform again to x1."""
    xs = list(np.arange(x0, x_fine + 0.5 * dx_fine, dx_fine))
    h = dx_fine
    while xs[-1] < x1:
        h = min(h * ratio, dx_coarse)
        xs.append(xs[-1] + h)
    return np.array(xs)


# ---------------------------------------------------------------------- forcing helpers

def transmitted_forcing(tr, mf: ConeMeanFlow, alpha_ref: float, scale: float = 1.0, ramp: float = 5.0):
    """Forcing from a shock_transmission.Transmission (per unit incident pressure, Pa),
    expressed in the cone frame and nondimensionalised by the mean-flow edge state."""
    from .shock_transmission import downstream_field
    th = np.radians(mf.half_angle_deg)
    edge, l0 = mf.edge, mf.l0
    rho_e = edge.rho

    def field(x, y):
        xs, ys = x * l0, y * l0
        a = xs * np.cos(th) - ys * np.sin(th)
        r = xs * np.sin(th) + ys * np.cos(th)
        d = downstream_field(tr, a, r)
        u = d["ua"] * np.cos(th) + d["ur"] * np.sin(th)
        v = -d["ua"] * np.sin(th) + d["ur"] * np.cos(th)
        ph = np.exp(-1j * alpha_ref * x) * scale
        return dict(p=d["p"] / (rho_e * edge.U**2) * ph, u=u / edge.U * ph, v=v / edge.U * ph,
                    w=0j * ph, th=d["T"] / edge.T * ph)
    return Forcing(field, ramp)


def plane_wave_mode_forcing(psi_deg: float, f_hz: float, mf: ConeMeanFlow, M1: float, p1: float,
                            T1: float, shock_angle_deg: float, n_modes, alpha_ref: float,
                            n_phi: int = 1024, ramp: float = 5.0, beta_of_x=None):
    """Azimuthal Fourier modes of the shock-boundary forcing by one plane slow acoustic wave.

    The incident wavevector is K (cos psi, sin psi, 0) in (axis, y, z) coordinates. At the
    shock point of azimuth phi the wave is transmitted through the locally plane shock
    (transmit3d) with local direction (cos psi, sin psi cos phi, -sin psi sin phi) in
    (axis, radial, azimuthal) components; its phase there is the incident phase
    exp(i K (cos psi a_s + sin psi r_s cos phi)). The n-th Fourier coefficient in phi of
    the post-shock fields is the forcing of azimuthal mode n. Returns {n: Forcing}, per
    unit incident pressure (Pa).

    beta_of_x (optional): local shock angle (rad) as a function of the wall distance (m),
    for the partial bluntness model (see local_shock_forcing); default: the conical shock."""
    from .shock_transmission import transmit3d
    th = np.radians(mf.half_angle_deg)
    edge, l0 = mf.edge, mf.l0
    gas = mf.profile.gas
    beta0 = np.radians(shock_angle_deg)
    ps = np.radians(psi_deg)
    phi = 2 * np.pi * np.arange(n_phi) / n_phi
    tables = {}

    def table(beta):
        key = round(float(beta) / 5e-4) * 5e-4      # 0.03 deg steps
        if key in tables:
            return tables[key]
        T = {k: np.zeros(n_phi, complex) for k in ("p", "ua", "ur", "uz", "T")}
        cache = {}
        K = None
        for j, ph in enumerate(phi):
            e = (np.cos(ps), np.sin(ps) * np.cos(ph), -np.sin(ps) * np.sin(ph))
            # mirror symmetry z -> -z: same fields with the spanwise velocity reversed
            ck = (round(e[1], 12), round(abs(e[2]), 12))
            if ck not in cache:
                cache[ck] = transmit3d(M1, p1, T1, key, (e[0], e[1], abs(e[2])), f_hz, gas)
            tr = cache[ck]
            d = tr.fields_dn
            T["p"][j], T["T"][j] = d["p"], d["T"]
            T["ua"][j], T["ur"][j] = d["u"][0], d["u"][1]
            T["uz"][j] = d["u"][2] * (1.0 if e[2] >= 0 else -1.0)
            K = np.linalg.norm(tr.k_inc)
        tables[key] = (T, K)
        return tables[key]

    rho_e = edge.rho

    def make(n):
        def field(x, y):
            xs, ys = x * l0, y * l0
            a = xs * np.cos(th) - ys * np.sin(th)
            r = xs * np.sin(th) + ys * np.cos(th)
            T, K = table(beta0 if beta_of_x is None else beta_of_x(xs))
            ph_inc = np.exp(1j * K * np.sin(ps) * r * np.cos(phi))
            c = {k: np.mean(v * ph_inc * np.exp(-1j * n * phi)) for k, v in T.items()}
            e_ax = np.exp(1j * K * np.cos(ps) * a - 1j * alpha_ref * x)
            u = c["ua"] * np.cos(th) + c["ur"] * np.sin(th)
            v = -c["ua"] * np.sin(th) + c["ur"] * np.cos(th)
            return dict(p=c["p"] / (rho_e * edge.U**2) * e_ax, u=u / edge.U * e_ax,
                        v=v / edge.U * e_ax, w=c["uz"] / edge.U * e_ax, th=c["T"] / edge.T * e_ax)
        return Forcing(field, ramp)
    return {n: make(n) for n in n_modes}


def billig_shock_angle(M1: float, nose_radius: float, beta_inf: float, half_angle_deg: float):
    """Local shock angle (rad) vs distance along the cone surface from the virtual sharp apex,
    for a spherically blunted cone, from Billig's (1967) sphere-cone shock-shape correlation
    (hyperbola with vertex curvature 1.143 Rn exp(0.54/(M-1)^1.2), standoff
    0.143 Rn exp(3.24/M^2), asymptotic angle beta_inf = the sharp-cone shock angle).
    Returns a callable x_wall (m) -> angle; beta_inf beyond the hyperbola's range."""
    th = np.radians(half_angle_deg)
    Rc = 1.143 * nose_radius * np.exp(0.54 / (M1 - 1) ** 1.2)
    D = 0.143 * nose_radius * np.exp(3.24 / M1**2)
    y = np.geomspace(1e-6, 2.0, 4000)
    xb = -D + Rc / np.tan(beta_inf) ** 2 * (np.sqrt(1 + y**2 * np.tan(beta_inf) ** 2 / Rc**2) - 1)
    ang = np.arctan(np.gradient(y, xb))
    apex = nose_radius * (1 / np.sin(th) - 1)       # nose tip to virtual apex, along the axis

    def beta(x_wall):
        return float(np.interp(x_wall * np.cos(th) - apex, xb, ang, left=ang[0], right=beta_inf))
    return beta


def local_shock_forcing(psi_deg: float, f_hz: float, mf: ConeMeanFlow, M1: float, p1: float,
                        T1: float, beta_of_x, alpha_ref: float, ramp: float = 5.0):
    """Axisymmetric forcing (meridional plane) by one plane wave, transmitted through a locally
    plane shock whose angle varies along the body, beta_of_x(x_wall_m) (rad). The fields at
    the boundary point are the local jump-condition amplitudes times the incident phase
    there. The boundary itself stays the conical shock line of the domain (a partial
    bluntness model: the shock-layer geometry and the entropy layer are not changed)."""
    from .shock_transmission import transmit
    th = np.radians(mf.half_angle_deg)
    edge, l0 = mf.edge, mf.l0
    ps = np.radians(psi_deg)
    cache = {}

    def coeffs(b):
        key = round(b, 5)
        if key not in cache:
            tr = transmit(M1, p1, T1, key, ps, f_hz, mf.profile.gas)
            cache[key] = (tr.fields_dn, np.linalg.norm(np.array([np.cos(ps), np.sin(ps)])
                                                       * tr.omega / (tr.up.u[0] * np.cos(ps) - tr.up.c)))
        return cache[key]

    def field(x, y):
        xs, ys = x * l0, y * l0
        a = xs * np.cos(th) - ys * np.sin(th)
        r = xs * np.sin(th) + ys * np.cos(th)
        d, K = coeffs(beta_of_x(xs))
        ph = np.exp(1j * K * (np.cos(ps) * a + np.sin(ps) * r) - 1j * alpha_ref * x)
        u = d["u"][0] * np.cos(th) + d["u"][1] * np.sin(th)
        v = -d["u"][0] * np.sin(th) + d["u"][1] * np.cos(th)
        return dict(p=d["p"] / (edge.rho * edge.U**2) * ph, u=u / edge.U * ph, v=v / edge.U * ph,
                    w=0j * ph, th=d["T"] / edge.T * ph)
    return Forcing(field, ramp)
