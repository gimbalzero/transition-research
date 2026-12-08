"""Steady axisymmetric Navier-Stokes mean flow of a spherically blunted cone.

Module A of the nose-region receptivity design (`reports/Nose region design.md`).

Physics
-------
Compressible, laminar, calorically perfect gas (`gas.PerfectGas`, Keyes viscosity,
constant Pr), axisymmetric, steady. Isothermal wall, uniform supersonic free stream.
The bow shock is captured.

Coordinates
-----------
Wall-fitted (s, n): s is the arc length from the stagnation point, n the wall-normal
distance (see `SphereCone`). A point (s, n) sits at axial position a = x_w - n sin(th_w),
radius R = r_w + n cos(th_w). The computational grid lines are exactly the lines
s = const (wall normals) and the curves eta = const of the normal mapping

    n = H(s) G(eta; Lam(s)),   G = 1 - tanh(Lam (1 - eta)) / tanh(Lam),   eta in [0, 1],

with H(s) the outer boundary (outside the bow shock) and Lam(s) a stretching that
clusters points at the wall. H and Lam are C2 cubic splines in s, so the mapping is
smooth and its derivatives are known analytically (used by `NoseMeanFlow.fields`).

Discretisation
--------------
Cell-centred finite volumes on the meridional plane, with the axisymmetric
(r-weighted) form: d/dt (U r) + d(F r)/da + d(G r)/dR = (0, 0, p - tau_thth, 0).

* inviscid flux: AUSM+-up (Liou 2006), MUSCL reconstruction of (rho, u_a, u_r, p)
  with the van Albada limiter (differentiable, so Newton converges);
* viscous flux: central, face gradients from the local (xi, eta) transformation
  (exact for linear fields on any quadrilateral grid);
* boundary conditions: no-slip isothermal wall; free stream on the outer boundary;
  symmetry on the axis (s = 0, a face of zero area); zero-gradient outflow.

Solution
--------
Implicit pseudo-transient continuation: (dU/dW / dt + dR/dW) dW = -R with local time
steps and a CFL that grows to ~1e8 (Newton). The Jacobian dR/dW of the full
second-order residual is formed by finite differences with a 13-colour lattice
colouring of the 13-point stencil, and the linear systems are solved with SuperLU
(`scipy.sparse.linalg.splu`). The whole domain (nose to s_max) is solved as one
elliptic problem: no space marching, so the result is the steady NS solution of the
discrete problem. Grid sequencing: a half-resolution grid is converged first from an
impulsive start, the outer boundary is refitted to the captured shock, and the
solution is interpolated to the full grid and reconverged.

Nondimensionalisation
---------------------
Internally: lengths by l0 (= 1 mm), density, velocity and temperature by the free
stream, pressure by rho_inf U_inf^2, viscosity by mu(T_inf). The output object
(`NoseMeanFlow`) follows the design doc: reference state = `cone_edge(...)` of the
sharp cone (as `pse.ConeMeanFlow`), pressure by rho_ref U_ref^2, Re = U_ref l0 / nu_ref.
"""
from __future__ import annotations

import functools
import time
from dataclasses import dataclass, field

import numpy as np
import scipy.sparse as sps
import scipy.sparse.linalg as spla
from scipy.interpolate import CubicSpline, RectBivariateSpline, make_smoothing_spline
from scipy.optimize import brentq

from .gas import PerfectGas
from .taylor_maccoll import ConeEdge, cone_edge

HWT8 = dict(M1=8.08, p1=448.8, T1=43.9, Tw=298.0, half_angle_deg=7.0)


# =========================================================================== geometry

@dataclass(frozen=True)
class SphereCone:
    """Spherically blunted cone; all lengths in l0 units.

    s: wall arc length from the stagnation point. The sphere ends at s_t = Rn (pi/2 - th_c).
    """
    Rn: float
    half_angle_deg: float = 7.0

    @property
    def thc(self) -> float:
        return np.radians(self.half_angle_deg)

    @property
    def s_t(self) -> float:
        return self.Rn * (0.5 * np.pi - self.thc)

    def theta_w(self, s):
        s = np.asarray(s, float)
        return np.where(s < self.s_t, 0.5 * np.pi - s / self.Rn, self.thc)

    def kappa(self, s):
        s = np.asarray(s, float)
        return np.where(s < self.s_t, 1.0 / self.Rn, 0.0)

    def r_w(self, s):
        s = np.asarray(s, float)
        return np.where(s < self.s_t, self.Rn * np.sin(s / self.Rn),
                        self.Rn * np.cos(self.thc) + (s - self.s_t) * np.sin(self.thc))

    def x_w(self, s):
        s = np.asarray(s, float)
        return np.where(s < self.s_t, self.Rn * (1.0 - np.cos(s / self.Rn)),
                        self.Rn * (1.0 - np.sin(self.thc)) + (s - self.s_t) * np.cos(self.thc))

    def point(self, s, n):
        """(axial a, radius R) of the point (s, n)."""
        th = self.theta_w(s)
        return self.x_w(s) - n * np.sin(th), self.r_w(s) + n * np.cos(th)

    def s_of_x(self, x):
        """Arc length of the wall point at axial position x (from the nose tip)."""
        x = np.asarray(x, float)
        xt = self.Rn * (1.0 - np.sin(self.thc))
        return np.where(x < xt, self.Rn * np.arccos(np.clip(1.0 - x / self.Rn, -1, 1)),
                        self.s_t + (x - xt) / np.cos(self.thc))


# =========================================================================== correlations

def billig(M1: float, Rn: float, shock_angle_deg: float):
    """Billig (1967) sphere-cone bow shock: standoff, shock vertex radius and shape.

    Returns (delta, Rc, f) with f(R) the axial position of the shock at radius R,
    measured from the nose tip (negative upstream).
    """
    delta = 0.143 * Rn * np.exp(3.24 / M1**2)
    Rc = 1.143 * Rn * np.exp(0.54 / (M1 - 1.0) ** 1.2)
    tb = np.tan(np.radians(shock_angle_deg))

    def f(R):
        R = np.asarray(R, float)
        return -delta + Rc / tb**2 * (np.sqrt(1.0 + (R * tb / Rc) ** 2) - 1.0)

    return delta, Rc, f


def billig_normal_distance(geom: SphereCone, M1: float, shock_angle_deg: float, s):
    """Normal distance from the wall point s to the Billig shock (along the wall normal)."""
    _, _, f = billig(M1, geom.Rn, shock_angle_deg)
    out = []
    for si in np.atleast_1d(s):
        g = lambda n: geom.point(si, n)[0] - f(geom.point(si, n)[1])
        hi = 0.05 * geom.Rn
        while g(hi) > 0:
            hi *= 1.6
        out.append(brentq(g, 0.0, hi, xtol=1e-12 * max(hi, 1e-9)))
    return np.array(out)


def rayleigh_pitot(M1: float, p1: float, gamma: float = 1.4) -> float:
    g = gamma
    return p1 * ((g + 1) ** 2 * M1**2 / (4 * g * M1**2 - 2 * (g - 1))) ** (g / (g - 1)) * \
        (1 - g + 2 * g * M1**2) / (g + 1)


def fay_riddell(M1: float, p1: float, T1: float, Tw: float, Rn_m: float,
                gas: PerfectGas = PerfectGas()) -> float:
    """Fay-Riddell (1958) stagnation-point heat flux (W/m^2), perfect gas, Newtonian
    velocity gradient du_e/dx = sqrt(2 (p_e - p_inf) / rho_e) / Rn."""
    g = gas.gamma
    T0 = T1 * (1 + 0.5 * (g - 1) * M1**2)
    pe = rayleigh_pitot(M1, p1, g)
    rhoe, rhow = pe / (gas.R * T0), pe / (gas.R * Tw)
    due = np.sqrt(2 * (pe - p1) / rhoe) / Rn_m
    return float(0.763 * gas.Pr**-0.6 * (rhoe * gas.mu(T0)) ** 0.4 * (rhow * gas.mu(Tw)) ** 0.1
                 * np.sqrt(due) * gas.cp * (T0 - Tw))


# =========================================================================== grid

def _G(eta, lam):
    return 1.0 - np.tanh(lam * (1.0 - eta)) / np.tanh(lam)


def _lam_for_wall_spacing(ratio):
    """Lam such that G'(0) = 2 Lam / sinh(2 Lam) equals `ratio` (= NJ dn_w / H)."""
    ratio = np.atleast_1d(np.asarray(ratio, float))
    out = np.empty_like(ratio)
    for k, r in enumerate(ratio):
        if r >= 0.999:
            out[k] = 0.05
        else:
            out[k] = max(brentq(lambda L: 2 * L / np.sinh(2 * L) - r, 1e-6, 50.0), 0.05)
    return out


def s_distribution(Rn: float, s_max: float, ds0: float, growth: float, ds_max: float,
                   even: bool = True) -> np.ndarray:
    """Smooth wall-node distribution: spacing ds0 on the sphere, then geometric growth
    (ratio 1 + growth) to ds_max. The number of cells is made even (for coarsening)."""
    s_t = Rn * (0.5 * np.pi - np.radians(7.0))
    w = 0.25 * Rn

    def f(s):   # target spacing
        soft = w * np.logaddexp(0.0, (s - s_t) / w)
        lin = ds0 + growth * soft
        return 1.0 / np.sqrt(1.0 / lin**2 + 1.0 / ds_max**2)

    sf = np.concatenate([np.linspace(0, 20 * Rn, 20001)[:-1], np.linspace(20 * Rn, s_max, 20001)])
    xi = np.concatenate([[0.0], np.cumsum(np.diff(sf) * 0.5 * (1 / f(sf[1:]) + 1 / f(sf[:-1])))])
    N = int(np.ceil(xi[-1]))
    if even and N % 2:
        N += 1
    return np.interp(np.linspace(0, xi[-1], N + 1), xi, sf)


@dataclass
class GridDef:
    """Definition of the (s, eta) grid: wall nodes, outer boundary H and stretching Lam
    sampled at the wall nodes (C2 splines with zero slope at the axis), NJ cells in eta."""
    s_nodes: np.ndarray
    H_nodes: np.ndarray
    Lam_nodes: np.ndarray
    NJ: int

    @functools.cached_property
    def H(self):
        return CubicSpline(self.s_nodes, self.H_nodes, bc_type=((1, 0.0), "not-a-knot"))

    @functools.cached_property
    def Lam(self):
        return CubicSpline(self.s_nodes, self.Lam_nodes, bc_type=((1, 0.0), "not-a-knot"))

    @property
    def NI(self):
        return len(self.s_nodes) - 1

    def coarsen(self) -> "GridDef":
        assert self.NI % 2 == 0 and self.NJ % 2 == 0
        return GridDef(self.s_nodes[::2].copy(), self.H_nodes[::2].copy(),
                       self.Lam_nodes[::2].copy(), self.NJ // 2)

    def n_of(self, s, eta):
        return self.H(s) * _G(eta, self.Lam(s))

    def eta_of(self, s, n):
        lam, H = self.Lam(s), self.H(s)
        return 1.0 - np.arctanh(np.clip((1.0 - n / H) * np.tanh(lam), -1 + 1e-15, 1 - 1e-15)) / lam

    @property
    def s_c(self):
        return 0.5 * (self.s_nodes[1:] + self.s_nodes[:-1])

    @property
    def eta_c(self):
        return (np.arange(self.NJ) + 0.5) / self.NJ

    def to_dict(self, prefix=""):
        return {prefix + "s_nodes": self.s_nodes, prefix + "H_nodes": self.H_nodes,
                prefix + "Lam_nodes": self.Lam_nodes, prefix + "NJ": np.array(self.NJ)}

    @classmethod
    def from_dict(cls, d, prefix=""):
        return cls(np.asarray(d[prefix + "s_nodes"]), np.asarray(d[prefix + "H_nodes"]),
                   np.asarray(d[prefix + "Lam_nodes"]), int(d[prefix + "NJ"]))


def make_griddef(geom: SphereCone, s_nodes, H_nodes, NJ, dn_wall):
    """GridDef with outer boundary H_nodes and wall spacing dn_wall(s) (callable)."""
    s_nodes = np.asarray(s_nodes, float)
    lam = _lam_for_wall_spacing(NJ * dn_wall(s_nodes) / H_nodes)
    return GridDef(s_nodes, np.asarray(H_nodes, float), lam, NJ)


class Grid:
    """Finite-volume geometry of a GridDef (meridional plane, axisymmetric weights)."""

    def __init__(self, geom: SphereCone, gd: GridDef):
        self.geom, self.gd = geom, gd
        NI, NJ = gd.NI, gd.NJ
        self.NI, self.NJ = NI, NJ
        s = gd.s_nodes
        eta = np.arange(NJ + 1) / NJ
        n = gd.H_nodes[:, None] * _G(eta[None, :], gd.Lam_nodes[:, None])
        self.n_nodes = n
        a, R = geom.point(s[:, None], n)
        R[0, :] = 0.0                                   # s = 0 is the axis
        P = np.stack([a, R], -1)                        # nodes (NI+1, NJ+1, 2)
        self.P = P
        # cell areas (shoelace, CCW order (i,j),(i+1,j),(i+1,j+1),(i,j+1))
        p1, p2, p3, p4 = P[:-1, :-1], P[1:, :-1], P[1:, 1:], P[:-1, 1:]
        cross = lambda u, v: u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]
        self.A = 0.5 * (cross(p1, p2) + cross(p2, p3) + cross(p3, p4) + cross(p4, p1))
        if np.any(self.A <= 0):
            raise ValueError("grid has non-positive cell areas")
        # cell centres at the mapped (s_c, eta_c) points
        sc, ec = gd.s_c, gd.eta_c
        self.s_c, self.eta_c = sc, ec
        self.n_c = gd.n_of(sc[:, None], ec[None, :])
        ac, Rc = geom.point(sc[:, None], self.n_c)
        self.Xc = np.stack([ac, Rc], -1)
        self.rc = Rc
        self.V = self.A * Rc                            # volume per radian
        # i-faces: nodes (i, j) -> (i, j+1); normal along +xi
        t = P[:, 1:] - P[:, :-1]
        L = np.hypot(t[..., 0], t[..., 1])
        self.nI = np.stack([t[..., 1], -t[..., 0]], -1) / L[..., None]
        self.rI = 0.5 * (P[:, 1:, 1] + P[:, :-1, 1])
        self.SI = L * self.rI
        self.LI = L
        # j-faces: nodes (i, j) -> (i+1, j); normal along +eta
        t = P[1:, :] - P[:-1, :]
        L = np.hypot(t[..., 0], t[..., 1])
        self.nJ = np.stack([-t[..., 1], t[..., 0]], -1) / L[..., None]
        self.rJ = 0.5 * (P[1:, :, 1] + P[:-1, :, 1])
        self.SJ = L * self.rJ
        self.LJ = L
        # ghost-extended cell centres (one layer) for viscous gradients
        X = np.empty((NI + 2, NJ + 2, 2))
        X[1:-1, 1:-1] = self.Xc
        for jg, jc, jf in ((0, 1, 0), (NJ + 1, NJ, NJ)):   # mirror across wall / outer face
            fm = 0.5 * (P[1:, jf] + P[:-1, jf])
            nn = self.nJ[:, jf]
            d = np.sum((X[1:-1, jc] - fm) * nn, -1)
            X[1:-1, jg] = X[1:-1, jc] - 2 * d[:, None] * nn
        X[0] = X[1] * np.array([1.0, -1.0])               # mirror across the axis
        X[-1] = 2 * X[-2] - X[-3]                         # outflow: extrapolate
        self.Xg = X
        self._metrics()
        # wall data
        self.d_wall = np.sum((self.Xc[:, 0] - 0.5 * (P[1:, 0] + P[:-1, 0])) * self.nJ[:, 0], -1)

    def _metrics(self):
        X = self.Xg

        def inv(ax, Rx, ae, Re):
            det = ax * Re - ae * Rx
            return np.stack([Re / det, -Rx / det, -ae / det, ax / det], 0)
        # i-faces (NI+1, NJ): xi between columns, eta central over neighbours
        dXx = X[1:, 1:-1] - X[:-1, 1:-1]
        dXe = 0.25 * (X[:-1, 2:] - X[:-1, :-2] + X[1:, 2:] - X[1:, :-2])
        self.mI = inv(dXx[..., 0], dXx[..., 1], dXe[..., 0], dXe[..., 1])
        # j-faces (NI, NJ+1)
        dXe = X[1:-1, 1:] - X[1:-1, :-1]
        dXx = 0.25 * (X[2:, :-1] - X[:-2, :-1] + X[2:, 1:] - X[:-2, 1:])
        self.mJ = inv(dXx[..., 0], dXx[..., 1], dXe[..., 0], dXe[..., 1])


# =========================================================================== solver

_STENCIL = [(0, 0), (1, 0), (-1, 0), (2, 0), (-2, 0), (0, 1), (0, -1), (0, 2), (0, -2),
            (1, 1), (1, -1), (-1, 1), (-1, -1)]
_NCOL = 13          # colour = (i + 5 j) mod 13 separates every pair in stencil - stencil


def _vanalbada(a, b, eps2):
    """Van Albada slope in its differentiable form (keeps the Newton Jacobian smooth)."""
    return (a * (b * b + eps2) + b * (a * a + eps2)) / (a * a + b * b + 2 * eps2)


class NSSolver:
    """Residual, Jacobian and pseudo-transient Newton iteration on one Grid.

    The unknowns are the primitive variables W = (rho, u_a, u_r, T) per cell, nondimensional
    by the free stream (pressure p = rho T / (gamma M^2)).
    """

    Kp, Ku, sigma = 0.25, 0.75, 1.0

    def __init__(self, grid: Grid, M1: float, T1: float, p1: float, Tw: float,
                 gas: PerfectGas = PerfectGas(), l0: float = 1e-3):
        self.g, self.gas = grid, gas
        self.M1, self.T1, self.p1, self.Tw_dim, self.l0 = M1, T1, p1, Tw, l0
        self.gam = gas.gamma
        self.gM2 = gas.gamma * M1**2
        rho1 = p1 / (gas.R * T1)
        U1 = M1 * float(gas.sound_speed(T1))
        self.rho1, self.U1, self.mu1 = rho1, U1, float(gas.mu(T1))
        self.Re = rho1 * U1 * l0 / self.mu1
        self.Tw = Tw / T1
        self.ck = 1.0 / (gas.Pr * (self.gam - 1.0) * M1**2)
        self.cv = 1.0 / (self.gam * (self.gam - 1.0) * M1**2)
        self.pinf = 1.0 / self.gM2
        self.order = 2
        self._pattern = None

    # ------------------------------------------------------------------ helpers
    def mu(self, T):
        return self.gas.mu(np.maximum(T, 1e-3) * self.T1) / self.mu1

    def freestream(self):
        W = np.zeros((self.g.NI, self.g.NJ, 4))
        W[..., 0] = 1.0
        W[..., 1] = 1.0
        W[..., 3] = 1.0
        return W

    def conservative(self, W):
        rho, u, v, T = np.moveaxis(W, -1, 0)
        E = self.cv * T + 0.5 * (u * u + v * v)
        return np.stack([rho, rho * u, rho * v, rho * E], -1)

    # ------------------------------------------------------------------ fluxes
    def _ausm(self, QL, QR, nx, ny):
        gam = self.gam
        rL, uL, vL, pL = np.moveaxis(QL, -1, 0)
        rR, uR, vR, pR = np.moveaxis(QR, -1, 0)
        unL = uL * nx + vL * ny
        unR = uR * nx + vR * ny
        HL = gam / (gam - 1) * pL / rL + 0.5 * (uL * uL + vL * vL)
        HR = gam / (gam - 1) * pR / rR + 0.5 * (uR * uR + vR * vR)
        c = 2 * (gam - 1) / (gam + 1)
        asL, asR = np.sqrt(c * HL), np.sqrt(c * HR)
        a = np.minimum(asL**2 / np.maximum(asL, unL), asR**2 / np.maximum(asR, -unR))
        ML, MR = unL / a, unR / a
        Mb2 = 0.5 * (unL**2 + unR**2) / a**2
        # split Mach and pressure polynomials (beta = 1/8, alpha = 3/16, f_a = 1)
        bigL, bigR = np.abs(ML) >= 1.0, np.abs(MR) >= 1.0
        M2pL, M2mL = 0.25 * (ML + 1) ** 2, -0.25 * (ML - 1) ** 2
        M2pR, M2mR = 0.25 * (MR + 1) ** 2, -0.25 * (MR - 1) ** 2
        M4p = np.where(bigL, 0.5 * (ML + np.abs(ML)), M2pL * (1 - 2.0 * M2mL))
        M4m = np.where(bigR, 0.5 * (MR - np.abs(MR)), M2mR * (1 + 2.0 * M2pR))
        P5p = np.where(bigL, 0.5 * (1 + np.sign(ML)), M2pL * ((2 - ML) - 3.0 * ML * M2mL))
        P5m = np.where(bigR, 0.5 * (1 - np.sign(MR)), M2mR * ((-2 - MR) + 3.0 * MR * M2pR))
        rh = 0.5 * (rL + rR)
        Mh = M4p + M4m - self.Kp * np.maximum(1 - self.sigma * Mb2, 0.0) * (pR - pL) / (rh * a * a)
        ph = P5p * pL + P5m * pR - self.Ku * P5p * P5m * 2 * rh * a * (unR - unL)
        mL = a * np.maximum(Mh, 0.0) * rL
        mR = a * np.minimum(Mh, 0.0) * rR
        return np.stack([mL + mR,
                         mL * uL + mR * uR + ph * nx,
                         mL * vL + mR * vR + ph * ny,
                         mL * HL + mR * HR], -1)

    psi1, psi2 = 0.05, 0.25      # shock-sensor ramp (pressure jump |dp| / (p_L + p_R))

    def _blend(self, psi):
        x = np.clip((psi - self.psi1) / (self.psi2 - self.psi1), 0.0, 1.0)
        return x * x * (3 - 2 * x)

    def _rusanov(self, QL, QR, nx, ny):
        gam = self.gam
        out = []
        lam = 0.0
        UF = []
        for Qs in (QL, QR):
            r, u, v, p = np.moveaxis(Qs, -1, 0)
            un = u * nx + v * ny
            E = p / ((gam - 1) * r) + 0.5 * (u * u + v * v)
            lam = np.maximum(lam, np.abs(un) + np.sqrt(gam * p / r))
            UF.append((np.stack([r, r * u, r * v, r * E], -1),
                       np.stack([r * un, r * u * un + p * nx, r * v * un + p * ny, (r * E + p) * un], -1)))
        (UL, FL), (UR, FR) = UF
        return 0.5 * (FL + FR) - 0.5 * lam[..., None] * (UR - UL)

    def _flux(self, QL, QR, nx, ny, w):
        """AUSM+-up, blended with Rusanov where the shock sensor fires (carbuncle cure)."""
        F = self._ausm(QL, QR, nx, ny)
        if np.any(w > 0):
            F = F + w[..., None] * (self._rusanov(QL, QR, nx, ny) - F)
        return F

    def _recon(self, Q, eps2):
        """MUSCL along axis 0 of Q (n+4 cells incl. 2 ghosts each side) -> (n+1) faces."""
        if self.order == 1:
            return Q[1:-2], Q[2:-1]
        d = Q[1:] - Q[:-1]
        sl = _vanalbada(d[:-1], d[1:], eps2)           # slopes of cells 1 .. n+2
        QL = Q[1:-2] + 0.5 * sl[:-1]
        QR = Q[2:-1] - 0.5 * sl[1:]
        bad = (QL[..., 0] <= 0) | (QL[..., 3] <= 0)
        QL = np.where(bad[..., None], Q[1:-2], QL)
        bad = (QR[..., 0] <= 0) | (QR[..., 3] <= 0)
        QR = np.where(bad[..., None], Q[2:-1], QR)
        return QL, QR

    def residual(self, W, parts=False):
        """Steady residual per unit volume, shape (NI, NJ, 4). parts=True also returns
        face fluxes (for wall quantities)."""
        g = self.g
        NI, NJ = g.NI, g.NJ
        rho, u, v, T = (W[..., k] for k in range(4))
        p = rho * T / self.gM2
        # ---------------- inviscid ghosts (two layers), Q = (rho, u, v, p)
        Q = np.empty((NI + 4, NJ + 4, 4))
        Q[2:-2, 2:-2] = np.stack([rho, u, v, p], -1)
        Tg = np.maximum(2 * self.Tw - T[:, 0], 0.2 * self.Tw)     # isothermal no-slip ghost
        wall = np.stack([p[:, 0] * self.gM2 / Tg, -u[:, 0], -v[:, 0], p[:, 0]], -1)
        Q[2:-2, 1] = wall
        Q[2:-2, 0] = wall
        Q[2:-2, -2:] = np.array([1.0, 1.0, 0.0, self.pinf])
        mirror = np.array([1.0, 1.0, -1.0, 1.0])
        Q[1] = Q[2] * mirror
        Q[0] = Q[3] * mirror
        Q[-2] = Q[-3]
        Q[-1] = Q[-3]
        eps2 = np.array([1e-10, 1e-10, 1e-10, 1e-14])
        # i-faces
        QL, QR = self._recon(Q[:, 2:-2], eps2)
        # shock sensor (pressure jumps to the 4 neighbours) -> Rusanov blending weights
        P = Q[..., 3]
        c = P[1:-1, 1:-1]
        psi = np.maximum.reduce([np.abs(P[2:, 1:-1] - c) / (P[2:, 1:-1] + c),
                                 np.abs(P[:-2, 1:-1] - c) / (P[:-2, 1:-1] + c),
                                 np.abs(P[1:-1, 2:] - c) / (P[1:-1, 2:] + c),
                                 np.abs(P[1:-1, :-2] - c) / (P[1:-1, :-2] + c)])
        wI = self._blend(np.maximum(psi[:-1, 1:-1], psi[1:, 1:-1]))
        wJ = self._blend(np.maximum(psi[1:-1, :-1], psi[1:-1, 1:]))
        wJ[:, 0] = 0.0
        FI = self._flux(QL, QR, g.nI[..., 0], g.nI[..., 1], wI)
        # j-faces
        QL, QR = self._recon(np.swapaxes(Q[2:-2], 0, 1), eps2)
        QL, QR = np.swapaxes(QL, 0, 1), np.swapaxes(QR, 0, 1)
        # wall face: first order, slip-reflected left state (zero mass flux)
        nw = g.nJ[:, 0]
        c0 = Q[2:-2, 2]
        un = c0[:, 1] * nw[:, 0] + c0[:, 2] * nw[:, 1]
        QR[:, 0] = c0
        QL[:, 0] = np.stack([c0[:, 0], c0[:, 1] - 2 * un * nw[:, 0],
                             c0[:, 2] - 2 * un * nw[:, 1], c0[:, 3]], -1)
        FJ = self._flux(QL, QR, g.nJ[..., 0], g.nJ[..., 1], wJ)
        # ---------------- viscous: ghost-extended (u, v, T), one layer
        Vg = np.empty((NI + 2, NJ + 2, 3))
        Vg[1:-1, 1:-1] = np.stack([u, v, T], -1)
        Vg[1:-1, 0] = np.stack([-u[:, 0], -v[:, 0], 2 * self.Tw - T[:, 0]], -1)
        Vg[1:-1, -1] = np.array([1.0, 0.0, 1.0])
        Vg[0] = Vg[1] * np.array([1.0, -1.0, 1.0])
        Vg[-1] = Vg[-2]
        # gradients on i-faces
        m = g.mI
        dx = Vg[1:, 1:-1] - Vg[:-1, 1:-1]
        de = 0.25 * (Vg[:-1, 2:] - Vg[:-1, :-2] + Vg[1:, 2:] - Vg[1:, :-2])
        GaI = m[0][..., None] * dx + m[1][..., None] * de
        GrI = m[2][..., None] * dx + m[3][..., None] * de
        fI = 0.5 * (Vg[1:, 1:-1] + Vg[:-1, 1:-1])
        # gradients on j-faces
        m = g.mJ
        de = Vg[1:-1, 1:] - Vg[1:-1, :-1]
        dx = 0.25 * (Vg[2:, :-1] - Vg[:-2, :-1] + Vg[2:, 1:] - Vg[:-2, 1:])
        GaJ = m[0][..., None] * dx + m[1][..., None] * de
        GrJ = m[2][..., None] * dx + m[3][..., None] * de
        fJ = 0.5 * (Vg[1:-1, 1:] + Vg[1:-1, :-1])
        FI -= self._visc(fI, GaI, GrI, g.nI, g.rI)
        FJ -= self._visc(fJ, GaJ, GrJ, g.nJ, g.rJ)
        FI *= g.SI[..., None]
        FJ *= g.SJ[..., None]
        R = FI[1:] - FI[:-1] + FJ[:, 1:] - FJ[:, :-1]
        # ---------------- axisymmetric source: radial momentum (p - tau_thth) A
        ua_a = 0.25 * (GaI[1:, :, 0] + GaI[:-1, :, 0] + GaJ[:, 1:, 0] + GaJ[:, :-1, 0])
        ur_r = 0.25 * (GrI[1:, :, 1] + GrI[:-1, :, 1] + GrJ[:, 1:, 1] + GrJ[:, :-1, 1])
        vr = v / g.rc
        div = ua_a + ur_r + vr
        tth = self.mu(T) / self.Re * (2 * vr - 2.0 / 3.0 * div)
        R[..., 2] -= (p - tth) * g.A
        R /= g.V[..., None]
        if parts:
            return R, FI, FJ
        return R

    def _visc(self, f, Ga, Gr, nrm, r):
        u, v, T = f[..., 0], f[..., 1], f[..., 2]
        mu = self.mu(T) / self.Re
        rs = np.where(r > 0, r, 1.0)
        div = Ga[..., 0] + Gr[..., 1] + np.where(r > 0, v / rs, Gr[..., 1])
        taa = mu * (2 * Ga[..., 0] - 2.0 / 3.0 * div)
        trr = mu * (2 * Gr[..., 1] - 2.0 / 3.0 * div)
        tar = mu * (Gr[..., 0] + Ga[..., 1])
        nx, ny = nrm[..., 0], nrm[..., 1]
        fx = taa * nx + tar * ny
        fy = tar * nx + trr * ny
        q = -self.ck * mu * (Ga[..., 2] * nx + Gr[..., 2] * ny)
        return np.stack([np.zeros_like(u), fx, fy, u * fx + v * fy - q], -1)

    # ------------------------------------------------------------------ time step
    def local_dt(self, W, cfl):
        g = self.g
        rho, u, v, T = (W[..., k] for k in range(4))
        a = np.sqrt(np.maximum(T, 1e-6)) / self.M1
        nu = max(4.0 / 3.0, self.gam / self.gas.Pr) * self.mu(T) / (self.Re * rho)
        lam = np.zeros_like(rho)
        for nn, SS in ((g.nI[1:], g.SI[1:]), (g.nI[:-1], g.SI[:-1]),
                       (g.nJ[:, 1:], g.SJ[:, 1:]), (g.nJ[:, :-1], g.SJ[:, :-1])):
            lam += 0.5 * (np.abs(u * nn[..., 0] + v * nn[..., 1]) + a) * SS + nu * SS**2 / g.V
        return cfl * g.V / lam

    def dUdW(self, W):
        rho, u, v, T = (W[..., k] for k in range(4))
        M = np.zeros(W.shape[:-1] + (4, 4))
        M[..., 0, 0] = 1.0
        M[..., 1, 0], M[..., 1, 1] = u, rho
        M[..., 2, 0], M[..., 2, 2] = v, rho
        M[..., 3, 0] = self.cv * T + 0.5 * (u * u + v * v)
        M[..., 3, 1], M[..., 3, 2], M[..., 3, 3] = rho * u, rho * v, rho * self.cv
        return M

    # ------------------------------------------------------------------ Jacobian
    def _build_pattern(self):
        NI, NJ = self.g.NI, self.g.NJ
        ii, jj = np.meshgrid(np.arange(NI), np.arange(NJ), indexing="ij")
        rows, cols = [], []
        for di, dj in _STENCIL:
            ok = (ii + di >= 0) & (ii + di < NI) & (jj + dj >= 0) & (jj + dj < NJ)
            rows.append((ii * NJ + jj)[ok])
            cols.append(((ii + di) * NJ + (jj + dj))[ok])
        r = np.concatenate(rows)
        c = np.concatenate(cols)
        colour = ((c // NJ) + 5 * (c % NJ)) % _NCOL
        npair = len(r)
        e = np.arange(4)
        R4 = (4 * r[:, None, None] + e[None, :, None]) + 0 * e[None, None, :]
        C4 = (4 * c[:, None, None] + e[None, None, :]) + 0 * e[None, :, None]
        data = np.arange(npair * 16, dtype=float) + 1.0
        A = sps.csc_matrix((data, (R4.ravel(), C4.ravel())), shape=(4 * NI * NJ,) * 2)
        perm = np.empty(npair * 16, dtype=np.int64)
        perm[A.data.astype(np.int64) - 1] = np.arange(npair * 16)
        # perm[k] = position in csc data of coo entry k
        self._pattern = dict(r=r, c=c, colour=colour, indices=A.indices.copy(),
                             indptr=A.indptr.copy(), pos=perm.reshape(npair, 4, 4),
                             diag=np.flatnonzero(r == c), n=4 * NI * NJ)

    def jacobian(self, W, R0=None):
        """dR/dW as a CSC matrix (finite differences, 13-colour lattice colouring)."""
        if self._pattern is None:
            self._build_pattern()
        pt = self._pattern
        NI, NJ = self.g.NI, self.g.NJ
        if R0 is None:
            R0 = self.residual(W)
        R0f = R0.reshape(-1, 4)
        Wf = W.reshape(-1, 4)
        h = 1e-7 * (1.0 + np.abs(Wf))
        ii, jj = np.divmod(np.arange(NI * NJ), NJ)
        cell_colour = (ii + 5 * jj) % _NCOL
        data = np.zeros(len(pt["indices"]))
        r, c, colour, pos = pt["r"], pt["c"], pt["colour"], pt["pos"]
        for col in range(_NCOL):
            cells = cell_colour == col
            sel = colour == col
            rs, cs = r[sel], c[sel]
            for k in range(4):
                Wp = Wf.copy()
                Wp[cells, k] += h[cells, k]
                dR = (self.residual(Wp.reshape(W.shape)).reshape(-1, 4)[rs] - R0f[rs]) / h[cs, k][:, None]
                data[pos[sel][:, :, k]] = dR
        return sps.csc_matrix((data, pt["indices"], pt["indptr"]), shape=(pt["n"],) * 2)

    def add_time_term(self, J, W, dt):
        pt = self._pattern
        D = self.dUdW(W).reshape(-1, 4, 4) / dt.reshape(-1)[:, None, None]
        d = pt["diag"]
        J.data[pt["pos"][d]] += D[pt["r"][d]]
        return J

    # ------------------------------------------------------------------ Newton loop
    def solve(self, W, cfl0=1.0, cfl_max=1e8, tol=1e-9, max_it=400, order=2,
              first_order_drop=1e-2, verbose=True, max_time=None, cfl_growth=1.6,
              callback=None):
        """Pseudo-transient Newton. If order == 2, starts first order (when the
        initial residual is large) and switches once the residual dropped by
        `first_order_drop`. Returns (W, history)."""
        t0 = time.time()
        R = self.residual(W)
        start_first = order == 2 and first_order_drop is not None and first_order_drop < 1
        self.order = 1 if start_first else order
        hist = []
        cfl = cfl0
        R = self.residual(W)
        rn0 = rn = self._norm(R)
        rn_ref = rn0
        for it in range(max_it):
            J = self.jacobian(W, R)
            dt = self.local_dt(W, cfl)
            self.add_time_term(J, W, dt)
            try:
                dW = self.linear_solve(J, -R.reshape(-1)).reshape(W.shape)
            except RuntimeError:
                cfl *= 0.3
                continue
            # positivity / relaxation, per cell
            rel = np.maximum(np.abs(dW[..., 0]) / W[..., 0], np.abs(dW[..., 3]) / W[..., 3])
            alpha = np.minimum(1.0, 0.3 / np.maximum(rel, 1e-30))
            Wn = W + alpha[..., None] * dW
            Rn = self.residual(Wn)
            rnn = self._norm(Rn)
            if not np.isfinite(rnn) or rnn > 3 * rn or np.any(Wn[..., [0, 3]] <= 0):
                cfl = max(cfl * 0.3, 0.05)
                hist.append((it, rn, cfl, -1.0))
                if verbose:
                    print(f"  it {it:4d} rejected (res {rnn:.3e}), cfl -> {cfl:.3g}", flush=True)
                continue
            limited = float(np.mean(alpha < 1))
            if rnn < rn:
                fac = cfl_growth if limited < 1e-3 else (1.2 if limited < 1e-2 else 1.05)
            elif rnn < 1.2 * rn:
                fac = 1.0
            else:
                fac = 0.7
            cfl = min(cfl * fac, cfl_max)
            W, R, rn = Wn, Rn, rnn
            hist.append((it, rn, cfl, limited))
            if callback is not None:
                callback(it, W, R, alpha)
            if verbose and (it % 5 == 0 or rn / rn0 < tol):
                print(f"  it {it:4d} order {self.order} res {rn:.3e} ({rn / rn0:.2e}) cfl {cfl:.3g}"
                      f" lim {limited:.3f}  t {time.time() - t0:.0f}s", flush=True)
            if self.order == 1 and start_first and rn / rn_ref < first_order_drop:
                self.order = 2
                R = self.residual(W)
                rn = rn_ref = self._norm(R)
                cfl = max(cfl / 10, 1.0)
                if verbose:
                    print(f"  switch to second order, res {rn:.3e}", flush=True)
                continue
            if self.order == order and rn / rn0 < tol:
                break
            if max_time is not None and time.time() - t0 > max_time:
                break
        self.order = order
        return W, np.array(hist)

    def linear_solve(self, J, b):
        """Solve J x = b with SuperLU. Rows are first scaled by the inverse 4x4 diagonal
        blocks, which makes diagonal pivoting safe; pivoting would destroy the fill-
        reducing ordering (10-50x slower). Falls back to threshold pivoting if the
        unpivoted factorisation is inaccurate."""
        pt = self._pattern
        dg = pt["diag"]
        D = np.empty((len(dg), 4, 4))
        D[pt["r"][dg]] = J.data[pt["pos"][dg]]
        Dinv = np.linalg.inv(D)
        n = len(dg)
        B = sps.bsr_matrix((Dinv, np.arange(n), np.arange(n + 1)), shape=J.shape)
        A = (B @ J).tocsc()
        rhs = B @ b
        x = None
        try:
            lu = spla.splu(A, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.0,
                           options=dict(SymmetricMode=True))
            x = lu.solve(rhs)
            if not np.all(np.isfinite(x)) or \
                    np.linalg.norm(A @ x - rhs) > 1e-8 * np.linalg.norm(rhs):
                x = None
        except RuntimeError:
            x = None
        if x is None:
            lu = spla.splu(A, permc_spec="MMD_AT_PLUS_A", diag_pivot_thresh=0.1,
                           options=dict(SymmetricMode=True))
            x = lu.solve(rhs)
        return x

    @staticmethod
    def _norm(R):
        return float(np.sqrt(np.mean(R[..., 0] ** 2 + R[..., 3] ** 2)))

    # ------------------------------------------------------------------ wall data
    def wall(self, W):
        """Wall pressure (p/p_inf), heat flux (W/m^2, into the wall positive) and skin
        friction tau_w (Pa) at the wall nodes' midpoints s_c."""
        g = self.g
        rho, u, v, T = (W[..., k] for k in range(4))
        p = rho * T / self.gM2
        n0, n1 = g.n_c[:, 0], g.n_c[:, 1]
        pw = p[:, 0] - (p[:, 1] - p[:, 0]) * n0**2 / (n1**2 - n0**2)
        d = g.d_wall
        kw = self.gas.mu(self.Tw_dim) * self.gas.cp / self.gas.Pr
        qw = kw * (T[:, 0] - self.Tw) * self.T1 / (d * self.l0)
        th = self.g.geom.theta_w(g.s_c)
        ut = u[:, 0] * np.cos(th) + v[:, 0] * np.sin(th)
        tw = self.gas.mu(self.Tw_dim) * ut * self.U1 / (d * self.l0)
        return pw / self.pinf, qw, tw


# =========================================================================== initial guess

def initial_guess(solver: NSSolver, n_shock):
    """Approximate shock layer for the impulsive start: free stream outside n_shock(s)
    (one value per column); inside, the free-stream velocity with its wall-normal
    component removed, total enthalpy conserved, modified-Newtonian pressure (bounded
    below by the sharp-cone value), and a wall layer that brings u to 0 and T to T_w."""
    sv, g = solver, solver.g
    geom = g.geom
    th = geom.theta_w(g.s_c)[:, None]
    M1, gam = sv.M1, sv.gam
    W = sv.freestream()
    inside = g.n_c < n_shock[:, None]
    ut = np.cos(th) * np.ones_like(g.n_c)
    delta = 0.15 * n_shock[:, None]
    f = 1.0 - np.exp(-g.n_c / delta)
    T0 = 1.0 + 0.5 * (gam - 1) * M1**2
    p02 = rayleigh_pitot(M1, 1.0, gam) * sv.pinf
    edge = cone_edge(M1, 1.0, 1.0, geom.half_angle_deg, sv.gas)
    p = np.maximum(sv.pinf + (p02 - sv.pinf) * np.sin(th) ** 2, edge.p * sv.pinf) * np.ones_like(g.n_c)
    u_mag = ut * f
    T = T0 - 0.5 * (gam - 1) * M1**2 * u_mag**2
    T = sv.Tw + (T - sv.Tw) * f
    rho = p * sv.gM2 / T
    Wi = np.stack([rho, u_mag * np.cos(th), u_mag * np.sin(th), T], -1)
    W[inside] = Wi[inside]
    return W


# =========================================================================== transfer

def interpolate_solution(gd_old: GridDef, W_old, gd_new: GridDef, Winf=(1.0, 1.0, 0.0, 1.0)):
    """Interpolate a cell solution between grids in (s, eta_old(s, n)) coordinates;
    points outside the old domain get the free stream."""
    from scipy.interpolate import RegularGridInterpolator
    sc_o, ec_o = gd_old.s_c, gd_old.eta_c
    s_ext = np.concatenate([[-sc_o[0]], sc_o, [2 * sc_o[-1] - sc_o[-2]]])
    e_ext = np.concatenate([[0.0], ec_o, [1.0]])
    Wext = np.empty((len(s_ext), len(e_ext), 4))
    Wext[1:-1, 1:-1] = W_old
    Wext[0, 1:-1] = W_old[0] * np.array([1, 1, -1, 1])
    Wext[-1, 1:-1] = W_old[-1]
    Wext[:, 0] = Wext[:, 1]
    Wext[:, -1] = Wext[:, -2]
    sn, en = gd_new.s_c, gd_new.eta_c
    nn = gd_new.n_of(sn[:, None], en[None, :])
    S = np.broadcast_to(sn[:, None], nn.shape)
    Eo = gd_old.eta_of(np.clip(S, 0, gd_old.s_nodes[-1]), nn)
    pts = np.stack([np.clip(S, s_ext[0], s_ext[-1]), np.clip(Eo, 0, 1)], -1)
    out = np.empty(nn.shape + (4,))
    for k in range(4):
        out[..., k] = RegularGridInterpolator((s_ext, e_ext), Wext[..., k])(pts)
    outside = Eo > 1.0
    out[outside] = np.array(Winf)
    return out


# =========================================================================== shock

def shock_columns(gd: GridDef, W, gM2, frac=0.05):
    """Captured bow shock on each grid column.

    Returns (n_mid, n_up): the shock centre (maximum of d ln p / d eta, refined by a
    parabola) and the upstream edge, where the pressure rise reaches `frac` of the jump
    to the post-shock value (taken 3 cells behind the centre).
    """
    p = W[..., 0] * W[..., 3] / gM2
    lp = np.log(p)
    NI, NJ = lp.shape
    n_mid = np.empty(NI)
    n_up = np.empty(NI)
    ec = gd.eta_c
    for i in range(NI):
        col = lp[i]
        pinf = p[i, -1]
        # outermost strong rise: search from the outside for the first cell where the
        # pressure exceeds 1.5 p_inf, then the steepest gradient around it
        idx = np.flatnonzero(p[i] > 1.5 * pinf)
        jo = idx.max()
        d = np.diff(col)
        lo, hi = max(jo - 4, 0), min(jo + 4, NJ - 2)
        k = lo + int(np.argmax(-d[lo:hi + 1]))      # p decreases outward across the shock
        y0, y1, y2 = (-d[max(k - 1, 0)], -d[k], -d[min(k + 1, NJ - 2)])
        den = y0 - 2 * y1 + y2
        off = 0.5 * (y0 - y2) / den if abs(den) > 1e-30 else 0.0
        off = np.clip(off, -0.5, 0.5)
        e_mid = (k + 1.0 + off) / NJ                 # between centres k and k+1
        n_mid[i] = gd.n_of(gd.s_c[i], e_mid)
        jpost = max(k - 3, 0)
        ppost = p[i, jpost]
        target = pinf + frac * (ppost - pinf)
        # first crossing of target going inward from outside, between jpost and NJ-1
        seg = p[i, jpost:]
        above = np.flatnonzero(seg >= target)
        ja = jpost + above.max()
        if ja >= NJ - 1:
            n_up[i] = gd.n_of(gd.s_c[i], ec[-1])
            continue
        t = (seg[ja - jpost] - target) / (seg[ja - jpost] - p[i, ja + 1])
        e_up = ec[ja] + t * (ec[ja + 1] - ec[ja])
        n_up[i] = gd.n_of(gd.s_c[i], e_up)
    return n_mid, n_up


def _Rn_of(gd):
    return gd.Rn if hasattr(gd, "Rn") else 0.0


def shock_downstream_edge(gd: GridDef, W, gM2, tol=0.03, margin=1, Rn=None):
    """Downstream edge of the captured bow shock on each column: going inward from the
    steepest cell, past the cells where the per-cell rise of ln p exceeds 20 % of its
    maximum, then down to the valley of the rise behind the shock (or to `tol` of the
    maximum), moved `margin` further cells inward. (A fixed number of cells is not
    enough: the shock spans ~3 cells behind its centre on the cone but ~8 near the
    stagnation point.)"""
    from scipy.ndimage import median_filter
    p = W[..., 0] * W[..., 3] / gM2
    lp = np.log(p)
    NI, NJ = lp.shape
    k_c = np.empty(NI)
    j_c = np.empty(NI)
    for i in range(NI):
        pinf = p[i, -1]
        jo = np.flatnonzero(p[i] > 1.5 * pinf).max()
        d = -np.diff(lp[i])                            # > 0 across the shock
        lo, hi = max(jo - 4, 0), min(jo + 4, NJ - 2)
        k = lo + int(np.argmax(d[lo:hi + 1]))
        j = k
        while j > 0 and d[j] > 0.2 * d[k]:
            j -= 1
        while j > 0 and d[j] > tol * d[k] and d[j - 1] < d[j]:   # to the valley
            j -= 1
        k_c[i], j_c[i] = k, max(j - margin, 0)
    # The offset (cells behind the steepest cell) varies slowly along the shock. A
    # running median removes isolated misdetections, clipping removes stretches where a
    # post-shock gradient (expansion from the sphere-cone junction meeting the shock)
    # was taken as shock, and a smoothing spline removes the integer steps. The edge is
    # then n_mid - (offset - 1/2) local cells, with the offset of the centre (k + 1).
    off = median_filter(k_c - j_c, size=9, mode="nearest").astype(float)
    # near the stagnation point a low-Re_Rn shock is a thick viscous structure (~45 cells
    # for Rn = 0.05 mm): allow wide offsets there, at most 12 cells on the cone
    Rn = _Rn_of(gd) if Rn is None else Rn
    hi = np.where(gd.s_c < 3.0 * Rn, 60.0, 12.0)
    off = np.clip(off, 3.0, hi)
    xi = np.arange(NI) + 0.5
    off = make_smoothing_spline(xi, off, lam=200.0)(xi)
    n_mid, _ = shock_columns(gd, W, gM2)
    e_mid = gd.eta_of(gd.s_c, n_mid)
    return gd.n_of(gd.s_c, np.clip(e_mid - (off + 0.5) / NJ, 0.0, 1.0))


# =========================================================================== output object

@dataclass
class _Profile:
    gas: PerfectGas
    Me: float
    Te: float
    Tw: float


class NoseMeanFlow:
    """Mean-flow interface of `reports/Nose region design.md` built from a NS solution.

    Attributes: geometry, l0, edge (ConeEdge reference), profile (gas, Me, Te), Re,
    freestream (dict M1, p1, T1, U1, rho1). Lengths in l0 units.
    """

    def __init__(self, geom: SphereCone, gd: GridDef, W, M1, p1, T1, Tw,
                 gas: PerfectGas = PerfectGas(), l0: float = 1e-3, meta: dict | None = None):
        self.geometry, self.gd, self.W = geom, gd, np.asarray(W, float)
        self.l0 = l0
        self.gas = gas
        self.Tw = Tw
        self.meta = dict(meta or {})
        rho1 = p1 / (gas.R * T1)
        U1 = M1 * float(gas.sound_speed(T1))
        self.freestream = dict(M1=M1, p1=p1, T1=T1, U1=U1, rho1=rho1)
        self.edge: ConeEdge = cone_edge(M1, p1, T1, geom.half_angle_deg, gas)
        e = self.edge
        self.profile = _Profile(gas, float(e.M), float(e.T), Tw)
        self.Re = float(e.U * l0 / e.nu)
        self._build()

    # ---------------------------------------------------------------- construction
    def _build(self):
        gd, W, fs, e = self.gd, self.W, self.freestream, self.edge
        geom = self.geometry
        gM2 = self.gas.gamma * fs["M1"] ** 2
        sc, ec = gd.s_c, gd.eta_c
        th = geom.theta_w(sc)[:, None]
        rho, ua, ur, T = (W[..., k] for k in range(4))
        Uf = (ua * np.cos(th) + ur * np.sin(th)) * fs["U1"] / e.U
        Vf = (-ua * np.sin(th) + ur * np.cos(th)) * fs["U1"] / e.U
        Tf = T * fs["T1"] / e.T
        Pf = rho * T / gM2 * fs["rho1"] * fs["U1"] ** 2 / (e.rho * e.U**2)
        # wall row (eta = 0): no slip, T_w, p extrapolated with zero normal slope
        n_c = gd.n_of(sc[:, None], ec[None, :])
        n0, n1 = n_c[:, 0], n_c[:, 1]
        Pw = Pf[:, 0] - (Pf[:, 1] - Pf[:, 0]) * n0**2 / (n1**2 - n0**2)
        rows = dict(U=np.zeros_like(sc), V=np.zeros_like(sc), T=np.full_like(sc, self.Tw / e.T), P=Pw)
        nm = 4                                   # mirrored columns across the axis
        s_ext = np.concatenate([-sc[:nm][::-1], sc])
        e_ext = np.concatenate([[0.0], ec])
        self._s_range = (0.0, float(gd.s_nodes[-1]))
        self._spl = {}
        # The first cell centre carries the O(h^2) error of the finite-volume wall
        # closure; interpolating it as well as the exact wall row makes the eta-spline
        # ring over the first few cells (5-10 % in U_yy, T_yy). Skip it for U, V, T
        # (for P the wall row is itself extrapolated from the first two cells).
        keep = np.r_[0, 2:len(e_ext)]
        for name, F, sign in (("U", Uf, -1.0), ("V", Vf, 1.0), ("T", Tf, 1.0), ("P", Pf, 1.0)):
            D = np.concatenate([rows[name][:, None], F], 1)
            D = np.concatenate([sign * D[:nm][::-1], D], 0)
            k = keep if name != "P" else slice(None)
            self._spl[name] = RectBivariateSpline(s_ext, e_ext[k], D[:, k], kx=3, ky=5, s=0)
        inf = dict(U=fs["U1"] / e.U, T=fs["T1"] / e.T, P=fs["p1"] / (e.rho * e.U**2))
        self._inf = inf
        # shock
        n_mid, n_up = shock_columns(gd, W, gM2)
        self.shock_mid_raw, self.shock_up_raw = n_mid, n_up
        self.shock_down_raw = shock_downstream_edge(gd, W, gM2, Rn=geom.Rn)
        self._shock_spl = {k: self._fit_shock(v) for k, v in (("up", n_up), ("mid", n_mid),
                                                               ("down", self.shock_down_raw))}

    def _fit_shock(self, n_raw):
        gd = self.gd
        sc = gd.s_c
        xi = np.arange(len(sc)) + 0.5
        y = np.log(n_raw)
        xe = np.concatenate([-xi[:8][::-1], xi])
        ye = np.concatenate([y[:8][::-1], y])
        spl = make_smoothing_spline(xe, ye, lam=2.0)
        s_of_xi = CubicSpline(np.concatenate([-xi[:8][::-1], xi]),
                              np.concatenate([-sc[:8][::-1], sc]))
        xi_of_s = CubicSpline(sc, xi)
        return spl, s_of_xi, xi_of_s

    # ---------------------------------------------------------------- interface
    def shock(self, s, which="up"):
        """(n_s, dn_s/ds) of the captured bow shock at s (l0 units). which='up' (default)
        is the upstream edge (5 % of the pressure jump), 'mid' the shock centre and 'down'
        the downstream edge (shock_downstream_edge)."""
        spl, s_of_xi, xi_of_s = self._shock_spl[which]
        s = np.asarray(s, float)
        xi = np.where(s < self.gd.s_c[0], s / self.gd.s_c[0] * 0.5, xi_of_s(np.maximum(s, self.gd.s_c[0])))
        n = np.exp(spl(xi))
        dn = n * spl.derivative()(xi) / s_of_xi(xi, 1)
        return n, dn

    def _eta_derivs(self, s, n):
        """eta(s, n) of the grid mapping and its first and second partial derivatives."""
        gd = self.gd
        H, H1, H2 = gd.H(s), gd.H(s, 1), gd.H(s, 2)
        L, L1, L2 = gd.Lam(s), gd.Lam(s, 1), gd.Lam(s, 2)
        g = n / H
        tL = np.tanh(L)
        z = (1 - g) * tL
        at = np.arctanh(np.clip(z, -1 + 1e-15, 1 - 1e-15))
        eta = 1 - at / L
        # F(g, L) = 1 - atanh((1-g) tanh L) / L
        w = 1.0 / (1 - z * z)                    # d atanh / dz
        w1 = 2 * z * w * w                       # d2 atanh / dz2
        zg, zL = -tL, (1 - g) * (1 - tL**2)
        zgL = -(1 - tL**2)
        zLL = (1 - g) * (-2 * tL * (1 - tL**2))
        Fg = -w * zg / L
        Fgg = -w1 * zg * zg / L
        FL = at / L**2 - w * zL / L
        FgL = -(w1 * zL * zg + w * zgL) / L + w * zg / L**2
        FLL = -2 * at / L**3 + 2 * w * zL / L**2 - (w1 * zL * zL + w * zLL) / L
        gn = 1.0 / H
        gs = -n * H1 / H**2
        gsn = -H1 / H**2
        gss = -n * (H2 / H**2 - 2 * H1**2 / H**3)
        e_n = Fg * gn
        e_nn = Fgg * gn**2
        e_s = Fg * gs + FL * L1
        e_sn = Fgg * gs * gn + FgL * L1 * gn + Fg * gsn
        e_ss = Fgg * gs**2 + 2 * FgL * gs * L1 + FLL * L1**2 + Fg * gss + FL * L2
        return eta, e_s, e_n, e_ss, e_sn, e_nn

    def fields(self, s, n, cfg=None):
        """Mean flow at scalar s and array n (l0 units): dict of U, V, T, P with (s, n)
        partial derivatives (_x = d/ds, _y = d/dn, _xx, _xy, _yy; _x, _y for P) and
        M0, MT, MTT. Above the outer boundary the free stream is returned. (cfg is
        accepted and ignored, for call compatibility with pse.ConeMeanFlow.)"""
        s = float(s)
        n = np.atleast_1d(np.asarray(n, float))
        s = min(max(s, 0.0), self._s_range[1])
        out = self._fields(s, n)
        # Second derivatives: between the wall row and the first cell centre the spline
        # is pinned only by the wall values and overshoots (about 2x at the wall). Hold
        # them at their first-cell-centre values there.
        n_c0 = float(self.gd.n_of(np.array([s]), np.array([self.gd.eta_c[0]]))[0])
        below = n < n_c0
        if np.any(below):
            ref = self._fields(s, np.array([n_c0]))
            for k in out:
                if k.endswith(("_xx", "_xy", "_yy")):
                    out[k] = np.where(below, ref[k][0], out[k])
        gas, Te = self.gas, self.profile.Te
        mue = float(gas.mu(Te))
        Td = out["T"] * Te
        out["M0"] = gas.mu(Td) / mue
        out["MT"] = gas.dmu_dT(Td) * Te / mue
        out["MTT"] = gas.d2mu_dT2(Td) * Te**2 / mue
        return out

    def _fields(self, s, n):
        eta, es, en, ess, esn, enn = self._eta_derivs(s, n)
        outside = eta > 1.0
        et = np.clip(eta, 0.0, 1.0)
        out = {}
        sv = np.full_like(et, s)
        for name in ("U", "V", "T", "P"):
            sp_ = self._spl[name]
            Q = sp_.ev(sv, et)
            Qs, Qe = sp_.ev(sv, et, dx=1), sp_.ev(sv, et, dy=1)
            out[name] = Q
            out[name + "_y"] = Qe * en
            out[name + "_x"] = Qs + Qe * es
            if name != "P":
                Qss, Qse, Qee = sp_.ev(sv, et, dx=2), sp_.ev(sv, et, dx=1, dy=1), sp_.ev(sv, et, dy=2)
                out[name + "_yy"] = Qee * en**2 + Qe * enn
                out[name + "_xy"] = Qse * en + Qee * es * en + Qe * esn
                out[name + "_xx"] = Qss + 2 * Qse * es + Qee * es**2 + Qe * ess
        if np.any(outside):
            fill = dict(U=self._inf["U"], V=0.0, T=self._inf["T"], P=self._inf["P"])
            for k in list(out):
                base = k.split("_")[0]
                out[k] = np.where(outside, fill[base] if k == base else 0.0, out[k])
        return out

    # ---------------------------------------------------------------- diagnostics
    def solver(self):
        return NSSolver(Grid(self.geometry, self.gd), self.freestream["M1"], self.freestream["T1"],
                        self.freestream["p1"], self.Tw, self.gas, self.l0)

    def wall(self):
        """(s_c, p_w/p_inf, q_w [W/m^2], tau_w [Pa]) at the wall cell centres."""
        pw, qw, tw = self.solver().wall(self.W)
        return self.gd.s_c, pw, qw, tw

    # ---------------------------------------------------------------- I/O
    def save(self, path):
        fs = self.freestream
        d = dict(W=self.W.astype(np.float64), Rn=self.geometry.Rn,
                 half_angle_deg=self.geometry.half_angle_deg, M1=fs["M1"], p1=fs["p1"],
                 T1=fs["T1"], Tw=self.Tw, l0=self.l0, gas_R=self.gas.R, gas_gamma=self.gas.gamma,
                 gas_Pr=self.gas.Pr, gas_law=self.gas.law)
        d.update(self.gd.to_dict())
        for k, v in self.meta.items():
            d["meta_" + k] = np.asarray(v)
        np.savez_compressed(path, **d)

    @classmethod
    def load(cls, path) -> "NoseMeanFlow":
        d = np.load(path, allow_pickle=False)
        gas = PerfectGas(float(d["gas_R"]), float(d["gas_gamma"]), float(d["gas_Pr"]), str(d["gas_law"]))
        geom = SphereCone(float(d["Rn"]), float(d["half_angle_deg"]))
        meta = {k[5:]: d[k] for k in d.files if k.startswith("meta_")}
        return cls(geom, GridDef.from_dict(d), d["W"], float(d["M1"]), float(d["p1"]),
                   float(d["T1"]), float(d["Tw"]), gas, float(d["l0"]), meta)


# =========================================================================== driver

@dataclass
class CaseSetup:
    """Grid parameters for one nose radius (lengths in mm = l0)."""
    Rn: float
    s_max: float = 66.0
    NJ: int = 160
    ds0_over_Rn: float = 1.0 / 40.0
    growth: float = 0.05
    ds_max: float = 0.5
    dn_wall0_over_Rn: float = 1.5e-3
    H_factor: float = 1.25          # outer boundary / captured shock after refitting
    extra: dict = field(default_factory=dict)

    def dn_wall(self, s):
        return self.dn_wall0_over_Rn * self.Rn * np.sqrt(1.0 + np.asarray(s) / self.Rn)

    def s_nodes(self):
        return s_distribution(self.Rn, self.s_max, self.ds0_over_Rn * self.Rn, self.growth, self.ds_max)


def initial_outer_boundary(geom: SphereCone, M1, beta_deg, s_nodes, factor=1.5):
    """Generous outer boundary from the Billig shock (for the first, coarse solve)."""
    nb = billig_normal_distance(geom, M1, beta_deg, s_nodes)
    nb_sharp = np.maximum(s_nodes - geom.s_t, 0) * np.tan(np.radians(beta_deg) - geom.thc)
    return factor * np.maximum(nb, nb_sharp) + 0.15 * geom.Rn


def refit_outer_boundary(gd: GridDef, W, gM2, s_nodes, factor, lam_smooth=5.0):
    """Outer boundary = factor x captured shock centre, smoothed (in log, versus cell index)."""
    n_mid, _ = shock_columns(gd, W, gM2)
    xi = np.arange(gd.NI) + 0.5
    xe = np.concatenate([-xi[:6][::-1], xi])
    ye = np.log(factor * np.concatenate([n_mid[:6][::-1], n_mid]))
    spl = make_smoothing_spline(xe, ye, lam=lam_smooth)
    # map new nodes to old cell-index coordinates
    xi_nodes = np.interp(s_nodes, gd.s_nodes, np.arange(gd.NI + 1))
    return np.exp(spl(xi_nodes))


def solve_case(setup: CaseSetup, M1=HWT8["M1"], p1=HWT8["p1"], T1=HWT8["T1"], Tw=HWT8["Tw"],
               gas: PerfectGas = PerfectGas(), l0=1e-3, levels=("coarse", "fine"), verbose=True,
               refits=2, tol=1e-9):
    """Full pipeline: impulsive start on the half grid, outer boundary refits, then the
    full grid. Returns dict of NoseMeanFlow per level plus timing/history."""
    geom = SphereCone(setup.Rn, HWT8["half_angle_deg"])
    edge = cone_edge(M1, p1, T1, geom.half_angle_deg, gas)
    gM2 = gas.gamma * M1**2
    s_nodes = setup.s_nodes()
    H0 = initial_outer_boundary(geom, M1, edge.shock_angle_deg, s_nodes)
    fine = make_griddef(geom, s_nodes, H0, setup.NJ, setup.dn_wall)
    coarse = fine.coarsen()
    info = dict(timing={}, history={})

    def run(gd, W, tag, **kw):
        t = time.time()
        sv = NSSolver(Grid(geom, gd), M1, T1, p1, Tw, gas, l0)
        if W is None:
            nb = billig_normal_distance(geom, M1, edge.shock_angle_deg, gd.s_c)
            nb = np.maximum(nb, np.maximum(gd.s_c - geom.s_t, 0)
                            * np.tan(np.radians(edge.shock_angle_deg) - geom.thc))
            W = initial_guess(sv, nb)
        if verbose:
            print(f"[{tag}] grid {gd.NI} x {gd.NJ}", flush=True)
        W, h = sv.solve(W, verbose=verbose, **kw)
        info["timing"][tag] = time.time() - t
        info["history"][tag] = h
        return W

    W = run(coarse, None, "coarse-start", order=2, cfl0=1.0, tol=1e-6, max_it=600)
    W_c, gd_c = W, coarse
    for k in range(refits):
        H = refit_outer_boundary(gd_c, W_c, gM2, s_nodes, setup.H_factor)
        fine = make_griddef(geom, s_nodes, H, setup.NJ, setup.dn_wall)
        new_c = fine.coarsen()
        W_c = interpolate_solution(gd_c, W_c, new_c)
        gd_c = new_c
        W_c = run(gd_c, W_c, f"coarse-refit{k}", order=2, cfl0=10.0, tol=tol if k == refits - 1 else 1e-6,
                  max_it=300, first_order_drop=None)
    out = {}
    if "coarse" in levels:
        out["coarse"] = NoseMeanFlow(geom, gd_c, W_c, M1, p1, T1, Tw, gas, l0,
                                     dict(level="coarse", time_s=sum(info["timing"].values())))
    if "fine" in levels:
        W_f = interpolate_solution(gd_c, W_c, fine)
        W_f = run(fine, W_f, "fine", order=2, cfl0=10.0, tol=tol, max_it=200, first_order_drop=None)
        out["fine"] = NoseMeanFlow(geom, fine, W_f, M1, p1, T1, Tw, gas, l0,
                                   dict(level="fine", time_s=sum(info["timing"].values())))
    out["info"] = info
    return out
