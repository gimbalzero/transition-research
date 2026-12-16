"""Steady 2-D incompressible RANS on body-fitted (curvilinear) structured grids.

Infrastructure for separated flows over curved walls (NASA hump, periodic hill); no new physics. A sibling of
``rans2d.py`` (Cartesian, staggered) that keeps its closure interface (``names``, ``init``, ``nut``, ``step``,
``Solver.scalar_step``, ``Solver.wall_dist``, ``grads``) and its outer iteration (coupled Picard solve of u, v, p
with a sparse direct LU, segregated pseudo-time steps for the turbulence scalars, optional Anderson mixing). It
imports from ``rans2d`` and changes nothing there.

Discretisation (finite volumes, collocated: u, v, p and scalars at cell centroids of a single-block structured
grid of quadrilaterals given by its vertices X[i, j], Y[i, j]; i along the wall, j away from it; the grid must be
right-handed, i.e. j to the left of i):
  * Pressure-velocity coupling by momentum interpolation (Rhie-Chow): face mass flux
        F_f = u_bar_f . S_f - D_f [(p_N - p_P) - grad(p)_bar_f . d_PN],   D_f = (V/a_P)_f |S_f|^2 / (S_f . d_PN)
    with a_P the momentum diagonal (pseudo-time term excluded, so the steady solution does not depend on it) and
    the bracket's second term lagged. At non-periodic boundary faces D_f = 0.
  * Convection: first-order upwind implicit plus deferred correction to a limited second-order face value (the
    van Leer limiter of rans2d, applied along grid lines with distances measured along the line).
  * Diffusion: full stress (nu + nu_t)(grad u + grad u^T). The part (nu + nu_t) |S|^2/(S.d) (phi_N - phi_P) is
    implicit; the non-orthogonal correction and the transpose part (nu_t only, as in rans2d) are lagged. Face
    viscosity = arithmetic mean of the two cells (as rans2d).
  * Gradients: at vertices by Green-Gauss on the dual cell through the four surrounding cell centres (exact for
    linear fields on any grid); cell gradients = mean of the four vertex gradients; face gradients = mean of the
    two end vertices. On a Cartesian grid the velocity gradients used by closures (vorticity, strain) are then
    the same corner-averaged differences as rans2d's staggered ones, and the gradient of a scalar
    (``central_grad``) is rans2d's central difference, so a fully developed channel gives rans2d's discrete
    equations exactly.
  * Pressure at faces: midpoint value plus a lagged gradient correction to the face centre (exact for linear p).
  * Boundaries: one ring of ghost cells, ghost centres = mirror images of the interior centres across the face
    (periodic images for periodic x). Every ghost value is a linear function of the unknowns plus a constant
    (sparse map), so symmetry planes (which couple u and v) and composite corner ghosts are handled uniformly.
    Kinds per face (from rans2d): WALL (no slip, optional wall velocity), INLET (Dirichlet velocity, or a total
    pressure p0 with the speed sqrt(2 (p0 - p_face)) normal to the face, updated every outer iteration),
    OUTLET (static pressure p_out at the face, zero-gradient velocity and scalars), SYM (slip). Pressure at
    walls, inlets and symmetry planes: linear extrapolation with the lagged cell gradient.
  * Wall-resolved; wall distance = exact distance to the WALL faces (polyline).
Closures: ``Laminar`` (from rans2d) and ``SA`` (rans2d's Spalart-Allmaras "SA-noft2", with the scalar gradient and
pseudo-time rate taken from this grid). Closures that use only ``scalar_step``, ``scalar_map``, ``wall_dist``,
``nu`` and ``grads`` run unchanged; rans2d closures that index Cartesian arrays (``xce``, ``dx``) need a subclass
as here. ``KOmega2006`` is rans2d's Wilcox (2006) k-omega with the same subclassing (added 2026-12-11, opt-in).
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from . import sa as _sa
from .rans2d import INLET, OUTLET, SYM, WALL, Laminar, _tvd  # noqa: F401  (Laminar re-exported)
from .rans2d import SA as _SA2D
from .rans2d import KOmega2006 as _KW2D

__all__ = ["WALL", "INLET", "OUTLET", "SYM", "CUT", "CSide", "Solver", "SA", "KOmega2006", "Laminar",
           "cartesian_vertices", "read_plot3d_2d"]

# C-grid wake cut (option; only on side S): face k of S is the same physical face as face nx-1-k, so the ghost
# cell of S face k is the interior cell (nx-1-k, 0) (one-to-one connection with reversed i, as in the TMR
# airfoil C-grids). Not a rans2d kind.
CUT = 5


# --------------------------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------------------------
@dataclass
class CSide:
    """Boundary kinds per face of one side with Cartesian velocity values per face.
    WALL: (u, v) = wall velocity; INLET: (u, v) = inflow velocity, or p0 (total pressure) if given;
    OUTLET: p_out from the solver, or per face from ``pout`` if given; SYM: no values; CUT (side S only): wake
    cut, no values. scal: inlet values of transported scalars."""
    kind: np.ndarray
    u: np.ndarray
    v: np.ndarray
    p0: np.ndarray | None = None
    scal: dict = field(default_factory=dict)
    pout: np.ndarray | None = None

    @staticmethod
    def uniform(n, kind, u=0.0, v=0.0, p0=None, **scal):
        return CSide(np.full(n, kind, int), np.full(n, float(u)), np.full(n, float(v)),
                     None if p0 is None else np.full(n, float(p0)),
                     {k: np.full(n, float(x)) for k, x in scal.items()})


def cartesian_vertices(xf, yf):
    X, Y = np.meshgrid(np.asarray(xf, float), np.asarray(yf, float), indexing="ij")
    return X, Y


def read_plot3d_2d(path):
    """Formatted 2-D PLOT3D grid (nbl = 1), optionally gzipped -> X, Y with shape (idim, jdim)."""
    import gzip
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rt") as f:
        tok = f.read().split()
    ni, nj = int(tok[1]), int(tok[2])
    a = np.array(tok[3:3 + 2 * ni * nj], float)
    return a[:ni * nj].reshape(nj, ni).T.copy(), a[ni * nj:].reshape(nj, ni).T.copy()


class LinMap:
    """ext = E @ x + C @ slots: values on the ghost-extended grid as a linear map of the unknowns x and of
    boundary constants ('slots'). ``values(x)`` returns the extended array (shape ``shape``)."""

    def __init__(self, E, C, slots, shape):
        self.E, self.C, self.slots, self.shape = E.tocsr(), C.tocsr(), slots, shape

    def const(self):
        return self.C @ self.slots

    def values(self, x):
        return (self.E @ np.asarray(x, float).ravel() + self.const()).reshape(self.shape)


# --------------------------------------------------------------------------------------------
# solver
# --------------------------------------------------------------------------------------------
class Solver:
    def __init__(self, X, Y, nu, W=None, E=None, S=None, N=None, periodic_x=False, fx=0.0, fy=0.0,
                 p_out=0.0, closure=None, second_order=True, turb_second_order=False, nut_relax=1.0,
                 p_extrap=True, p0_relax=1.0, lu_reuse=0, lin_tol=1e-10, lin_maxit=30, bc_hook=None,
                 rc_grad=None, rc_implicit=False, implicit_skew=False,
                 dc_off=None, dc_kappa=None, dc_implicit=False, prec_compact=False, lin_restarts=1):
        X, Y = np.asarray(X, float), np.asarray(Y, float)
        self.X, self.Y = X, Y
        nx, ny = X.shape[0] - 1, X.shape[1] - 1
        self.nx, self.ny, self.nu = nx, ny, float(nu)
        self.nc = nx * ny
        self.fx, self.fy, self.p_out = fx, fy, p_out
        self.periodic_x = periodic_x
        self.second_order, self.turb_second_order = second_order, turb_second_order
        self.p_extrap = p_extrap
        self.p0_relax = p0_relax          # under-relaxation of the total-pressure inlet speed per update
        self.lu_reuse, self.lin_tol, self.lin_maxit = lu_reuse, lin_tol, lin_maxit
        self._lu, self._lu_age = None, 0
        self.lin_stats = dict(lu=0, gmres=0, gmres_it=0)
        if periodic_x:
            W = E = CSide.uniform(ny, 0)
        self.sides = dict(W=W, E=E, S=S, N=N)
        # C-grid wake cut (option): S faces of kind CUT, partner face nx-1-k
        self.cut = None
        if S is not None and np.any(S.kind == CUT):
            ck = np.flatnonzero(S.kind == CUT)
            if not np.all(S.kind[nx - 1 - ck] == CUT):
                raise ValueError("CUT faces on side S must pair face k with face nx-1-k")
            self.cut = ck
        self.bc_hook = bc_hook          # optional callable(solver) at the start of every outer iteration
        self.prec_compact, self.lin_restarts = prec_compact, lin_restarts  # see _linsolve_compact
        self.dc_implicit = dc_implicit  # True: kappa-scheme convection in the matrix (no deferred correction)
        self.dc_kappa = dc_kappa        # None: van Leer limited face values (rans2d); a number: kappa scheme
        self.dc_off = None if dc_off is None else np.asarray(dc_off, bool)  # faces without deferred correction
        self.implicit_skew = implicit_skew  # True: also the pressure and velocity skew corrections implicit
        self.rc_implicit = rc_implicit  # True: Rhie-Chow gradient term implicit (same steady equations)
        self.rc_grad = rc_grad          # None: cell_grad in the Rhie-Chow term; "central": central_grad
        self.closure = closure if closure is not None else Laminar()
        self._geometry()
        self._faces()
        self._vertex_ops()
        self._build_uvp_map()
        self.smaps = {}
        self.wall_dist = self._wall_distance()
        self.solid = np.zeros((nx, ny), bool)
        self.u = np.zeros(self.nc)
        self.v = np.zeros(self.nc)
        self.p = np.zeros(self.nc)
        self.F = np.zeros(self.nf)
        self.aP = np.ones(self.nc)
        self.st = self.closure.init(self)
        self.nut = np.zeros((nx, ny))
        self.nut_relax = nut_relax
        self.history = []
        self._update_flux_from_state(init=True)

    # ---------------- geometry ----------------
    def _geometry(self):
        X, Y, nx, ny = self.X, self.Y, self.nx, self.ny
        x0, y0 = X[:-1, :-1], Y[:-1, :-1]
        x1, y1 = X[1:, :-1], Y[1:, :-1]
        x2, y2 = X[1:, 1:], Y[1:, 1:]
        x3, y3 = X[:-1, 1:], Y[:-1, 1:]
        # two triangles (0,1,2), (0,2,3)
        a1 = 0.5 * ((x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0))
        a2 = 0.5 * ((x2 - x0) * (y3 - y0) - (x3 - x0) * (y2 - y0))
        vol = a1 + a2
        if np.any(vol <= 0):
            raise ValueError("grid is not right-handed or has folded cells (cell area <= 0)")
        xc = (a1 * (x0 + x1 + x2) + a2 * (x0 + x2 + x3)) / (3 * vol)
        yc = (a1 * (y0 + y1 + y2) + a2 * (y0 + y2 + y3)) / (3 * vol)
        self.vol, self.xc, self.yc = vol, xc, yc
        # extended centres
        xe = np.zeros((nx + 2, ny + 2))
        ye = np.zeros((nx + 2, ny + 2))
        xe[1:-1, 1:-1], ye[1:-1, 1:-1] = xc, yc

        def mirror(px, py, ax, ay, bx, by):
            tx, ty = bx - ax, by - ay
            L = np.hypot(tx, ty)
            nxv, nyv = ty / L, -tx / L
            dd = (px - ax) * nxv + (py - ay) * nyv
            return px - 2 * dd * nxv, py - 2 * dd * nyv

        if self.periodic_x:
            sx = np.mean(X[-1, :] - X[0, :])
            sy = np.mean(Y[-1, :] - Y[0, :])
            self.shift = (sx, sy)
            xe[0, 1:-1], ye[0, 1:-1] = xc[-1] - sx, yc[-1] - sy
            xe[-1, 1:-1], ye[-1, 1:-1] = xc[0] + sx, yc[0] + sy
        else:
            xe[0, 1:-1], ye[0, 1:-1] = mirror(xc[0], yc[0], X[0, :-1], Y[0, :-1], X[0, 1:], Y[0, 1:])
            xe[-1, 1:-1], ye[-1, 1:-1] = mirror(xc[-1], yc[-1], X[-1, :-1], Y[-1, :-1], X[-1, 1:], Y[-1, 1:])
        xe[1:-1, 0], ye[1:-1, 0] = mirror(xc[:, 0], yc[:, 0], X[:-1, 0], Y[:-1, 0], X[1:, 0], Y[1:, 0])
        xe[1:-1, -1], ye[1:-1, -1] = mirror(xc[:, -1], yc[:, -1], X[:-1, -1], Y[:-1, -1], X[1:, -1], Y[1:, -1])
        if self.cut is not None:            # wake cut: the ghost is the partner cell itself
            ck = self.cut
            xe[ck + 1, 0], ye[ck + 1, 0] = xc[nx - 1 - ck, 0], yc[nx - 1 - ck, 0]
        if self.periodic_x:
            sx, sy = self.shift
            for J in (0, ny + 1):
                xe[0, J], ye[0, J] = xe[nx, J] - sx, ye[nx, J] - sy
                xe[-1, J], ye[-1, J] = xe[1, J] + sx, ye[1, J] + sy
        else:
            for I, J, vi, vj in ((0, 0, 0, 0), (nx + 1, 0, nx, 0), (0, ny + 1, 0, ny), (nx + 1, ny + 1, nx, ny)):
                ii, jj = (1 if I == 0 else nx), (1 if J == 0 else ny)
                xe[I, J] = 2 * X[vi, vj] - xe[ii, jj]
                ye[I, J] = 2 * Y[vi, vj] - ye[ii, jj]
        self.xe, self.ye = xe, ye
        self.next = (nx + 2) * (ny + 2)

    def _eidx(self, I, J):
        return np.asarray(I) * (self.ny + 2) + np.asarray(J)

    def _cidx(self, i, j):
        return np.asarray(i) * self.ny + np.asarray(j)

    def _faces(self):
        nx, ny, X, Y = self.nx, self.ny, self.X, self.Y
        # i-faces: I = 0..nx, j = 0..ny-1
        I, j = np.meshgrid(np.arange(nx + 1), np.arange(ny), indexing="ij")
        I, j = I.ravel(), j.ravel()
        Ax, Ay, Bx, By = X[I, j], Y[I, j], X[I, j + 1], Y[I, j + 1]
        Sx_i, Sy_i = By - Ay, -(Bx - Ax)
        P_i, N_i = self._eidx(I, j + 1), self._eidx(I + 1, j + 1)
        U_i = np.where(I - 1 >= 0, self._eidx(np.maximum(I - 1, 0), j + 1), -1)
        D_i = np.where(I + 2 <= nx + 1, self._eidx(np.minimum(I + 2, nx + 1), j + 1), -1)
        vA_i, vB_i = I * (ny + 1) + j, I * (ny + 1) + j + 1
        side_i = np.where(I == 0, 0, np.where(I == nx, 1, -1))       # 0: W (P ghost), 1: E (N ghost)
        k_i = j.copy()
        # j-faces: i = 0..nx-1, J = 0..ny
        i, J = np.meshgrid(np.arange(nx), np.arange(ny + 1), indexing="ij")
        i, J = i.ravel(), J.ravel()
        Ax2, Ay2, Bx2, By2 = X[i, J], Y[i, J], X[i + 1, J], Y[i + 1, J]
        Sx_j, Sy_j = -(By2 - Ay2), Bx2 - Ax2
        P_j, N_j = self._eidx(i + 1, J), self._eidx(i + 1, J + 1)
        U_j = np.where(J - 1 >= 0, self._eidx(i + 1, np.maximum(J - 1, 0)), -1)
        if self.cut is not None:            # across the wake cut: the partner's j = 1 cell
            oncut = (J == 0) & np.isin(i, self.cut)
            U_j = np.where(oncut, self._eidx(nx - i, 1 + 1), U_j)
        D_j = np.where(J + 2 <= ny + 1, self._eidx(i + 1, np.minimum(J + 2, ny + 1)), -1)
        vA_j, vB_j = i * (ny + 1) + J, (i + 1) * (ny + 1) + J
        side_j = np.where(J == 0, 2, np.where(J == ny, 3, -1))       # 2: S (P ghost), 3: N (N ghost)
        k_j = i.copy()
        cat = np.concatenate
        self.fP, self.fN = cat([P_i, P_j]), cat([N_i, N_j])
        self.fU, self.fD = cat([U_i, U_j]), cat([D_i, D_j])
        self.Sx, self.Sy = cat([Sx_i, Sx_j]), cat([Sy_i, Sy_j])
        self.vA, self.vB = cat([vA_i, vA_j]), cat([vB_i, vB_j])
        self.fside, self.fk = cat([side_i, side_j]), cat([k_i, k_j])
        self.fxm = 0.5 * cat([Ax + Bx, Ax2 + Bx2])
        self.fym = 0.5 * cat([Ay + By, Ay2 + By2])
        self.nf = len(self.fP)
        self.nfi = len(P_i)
        xe, ye = self.xe.ravel(), self.ye.ravel()
        self.dx_f = xe[self.fN] - xe[self.fP]
        self.dy_f = ye[self.fN] - ye[self.fP]
        SS = self.Sx**2 + self.Sy**2
        Sd = self.Sx * self.dx_f + self.Sy * self.dy_f
        self.kf = SS / Sd                                   # |S|^2 / (S.d)
        self.Tx = self.Sx - self.kf * self.dx_f             # non-orthogonal part of S
        self.Ty = self.Sy - self.kf * self.dy_f
        self.mx = 0.5 * (xe[self.fP] + xe[self.fN])
        self.my = 0.5 * (ye[self.fP] + ye[self.fN])
        # interior / boundary
        per = self.periodic_x
        inter = lambda e: ((e // (self.ny + 2)) >= 1) & ((e // (self.ny + 2)) <= nx) & ((e % (self.ny + 2)) >= 1) & ((e % (self.ny + 2)) <= ny)
        self.Pin, self.Nin = inter(self.fP), inter(self.fN)
        self.rP = np.where(self.Pin, self._cidx(self.fP // (ny + 2) - 1, self.fP % (ny + 2) - 1), -1)
        self.rN = np.where(self.Nin, self._cidx(self.fN // (ny + 2) - 1, self.fN % (ny + 2) - 1), -1)
        # Rhie-Chow active on interior and periodic faces
        self.rc_on = (self.fside < 0) | (per & (self.fside <= 1))
        self.fcut = np.zeros(self.nf, bool)
        if self.cut is not None:
            self.fcut = (self.fside == 2) & np.isin(self.fk, self.cut)
            self.rc_on = self.rc_on | self.fcut
        # cell -> ext
        ii, jj = np.meshgrid(np.arange(nx), np.arange(ny), indexing="ij")
        self.c2e = self._eidx(ii.ravel() + 1, jj.ravel() + 1)
        # TVD positions along the line through P, N
        L = np.hypot(self.dx_f, self.dy_f)
        self.ex, self.ey = self.dx_f / L, self.dy_f / L
        self.sF = (self.fxm - xe[self.fP]) * self.ex + (self.fym - ye[self.fP]) * self.ey
        self.sN = L
        Uc = np.maximum(self.fU, 0)
        Dc = np.maximum(self.fD, 0)
        self.sU = (xe[Uc] - xe[self.fP]) * self.ex + (ye[Uc] - ye[self.fP]) * self.ey
        self.sD = (xe[Dc] - xe[self.fP]) * self.ex + (ye[Dc] - ye[self.fP]) * self.ey
        # per-cell sum of |S| and a cell length scale (for pseudo-time rates)
        Sm = np.hypot(self.Sx, self.Sy)
        ssum = np.zeros(self.nc)
        np.add.at(ssum, self.rP[self.Pin], Sm[self.Pin])
        np.add.at(ssum, self.rN[self.Nin], Sm[self.Nin])
        self.h = (4.0 * self.vol.ravel() / np.maximum(ssum, 1e-300)).reshape(nx, ny)

    def _vertex_ops(self):
        """Vertex gradients (dual-cell Green-Gauss): Gx, Gy (nv x next); cell average Cv (nc x nv); face
        average Fv (nf x nv); copy map ext -> source interior cell (for ghost cell gradients)."""
        nx, ny = self.nx, self.ny
        Iv, Jv = np.meshgrid(np.arange(nx + 1), np.arange(ny + 1), indexing="ij")
        Iv, Jv = Iv.ravel(), Jv.ravel()
        cs = [self._eidx(Iv, Jv), self._eidx(Iv + 1, Jv), self._eidx(Iv + 1, Jv + 1), self._eidx(Iv, Jv + 1)]
        xe, ye = self.xe.ravel(), self.ye.ravel()
        xs = [xe[c] for c in cs]
        ys = [ye[c] for c in cs]
        A = 0.5 * ((xs[0] - xs[2]) * (ys[1] - ys[3]) - (xs[1] - xs[3]) * (ys[0] - ys[2]))
        nv = len(Iv)
        rows, cx, cy, cols = [], [], [], []
        for a in range(4):
            b = (a + 1) % 4
            nxe, nye = ys[b] - ys[a], -(xs[b] - xs[a])
            for c in (a, b):
                rows.append(np.arange(nv)); cols.append(cs[c])
                cx.append(0.5 * nxe / A); cy.append(0.5 * nye / A)
        r, c = np.concatenate(rows), np.concatenate(cols)
        self.Gx = sp.csr_matrix((np.concatenate(cx), (r, c)), shape=(nv, self.next))
        self.Gy = sp.csr_matrix((np.concatenate(cy), (r, c)), shape=(nv, self.next))
        ii, jj = np.meshgrid(np.arange(nx), np.arange(ny), indexing="ij")
        ii, jj = ii.ravel(), jj.ravel()
        vr = np.repeat(np.arange(self.nc), 4)
        vc = np.stack([ii * (ny + 1) + jj, (ii + 1) * (ny + 1) + jj, (ii + 1) * (ny + 1) + jj + 1,
                       ii * (ny + 1) + jj + 1], 1).ravel()
        self.Cv = sp.csr_matrix((np.full(4 * self.nc, 0.25), (vr, vc)), shape=(self.nc, nv))
        fr = np.repeat(np.arange(self.nf), 2)
        fc = np.stack([self.vA, self.vB], 1).ravel()
        self.Fv = sp.csr_matrix((np.full(2 * self.nf, 0.5), (fr, fc)), shape=(self.nf, nv))
        self.CGx, self.CGy = (self.Cv @ self.Gx).tocsr(), (self.Cv @ self.Gy).tocsr()
        self.FGx, self.FGy = (self.Fv @ self.Gx).tocsr(), (self.Fv @ self.Gy).tocsr()
        if self.cut is not None:
            # the two copies of a wake-cut face use the mean of their face gradients (they differ only where
            # an end vertex is the trailing edge or a far corner), so both see the same flux: conservative
            fc = np.flatnonzero(self.fcut)
            part = np.empty(self.nf, int)
            part[fc] = fc[np.argsort(nx - 1 - self.fk[fc])][np.argsort(np.argsort(self.fk[fc]))]
            Pm = sp.identity(self.nf, format="lil")
            for f in fc:
                Pm[f, f] = 0.5
                Pm[f, part[f]] = 0.5
            Pm = Pm.tocsr()
            self.FGx, self.FGy = (Pm @ self.FGx).tocsr(), (Pm @ self.FGy).tocsr()
        # ext -> interior source cell
        I, J = np.meshgrid(np.arange(nx + 2), np.arange(ny + 2), indexing="ij")
        if self.periodic_x:
            Is = np.where(I == 0, nx, np.where(I == nx + 1, 1, I))
        else:
            Is = np.clip(I, 1, nx)
        Js = np.clip(J, 1, ny)
        if self.cut is not None:            # wake-cut ghosts copy the partner cell
            m = (J == 0) & np.isin(I - 1, self.cut)
            Is = np.where(m, nx - I + 1, Is)
        self.e2c = self._cidx(Is - 1, Js - 1).ravel()

    # ---------------- boundary maps ----------------
    def _ring(self):
        """Ghost nodes per side: list of (I, J, side, k, interior I, interior J, unit outward normal)."""
        nx, ny, X, Y = self.nx, self.ny, self.X, self.Y
        out = []
        for side in "WESN":
            if side in "WE":
                I = 0 if side == "W" else nx + 1
                Ii = 1 if side == "W" else nx
                vi = 0 if side == "W" else nx
                for k in range(ny):
                    tx, ty = X[vi, k + 1] - X[vi, k], Y[vi, k + 1] - Y[vi, k]
                    L = np.hypot(tx, ty)
                    n = np.array([ty, -tx]) / L * (-1 if side == "W" else 1)
                    out.append((I, k + 1, side, k, Ii, k + 1, n))
            else:
                J = 0 if side == "S" else ny + 1
                Ji = 1 if side == "S" else ny
                vj = 0 if side == "S" else ny
                for k in range(nx):
                    tx, ty = X[k + 1, vj] - X[k, vj], Y[k + 1, vj] - Y[k, vj]
                    L = np.hypot(tx, ty)
                    n = np.array([-ty, tx]) / L * (-1 if side == "S" else 1)
                    out.append((k + 1, J, side, k, k + 1, Ji, n))
        return out

    def _compose(self, rows_u, nfield, next_, nunk, nslot, shape):
        """rows_u: dict ext-global-index -> (dict unk->coef, dict slot->coef). Build E, C."""
        er, ec, ev, cr, cc, cv = [], [], [], [], [], []
        for g, (du, ds) in rows_u.items():
            for c, v in du.items():
                er.append(g); ec.append(c); ev.append(v)
            for c, v in ds.items():
                cr.append(g); cc.append(c); cv.append(v)
        E = sp.csr_matrix((ev, (er, ec)), shape=(nfield * next_, nunk))
        C = sp.csr_matrix((cv, (cr, cc)), shape=(nfield * next_, max(nslot, 1)))
        return E, C

    @staticmethod
    def _lin(*terms):
        """Linear combination of row expressions: terms = (coef, (dict_u, dict_s))."""
        du, ds = {}, {}
        for a, (u, s) in terms:
            for k, v in u.items():
                du[k] = du.get(k, 0.0) + a * v
            for k, v in s.items():
                ds[k] = ds.get(k, 0.0) + a * v
        return du, ds

    def _build_uvp_map(self):
        nx, ny, nc, ne = self.nx, self.ny, self.nc, self.next
        rows = {}
        for f in range(3):
            for i in range(nx):
                for j in range(ny):
                    e = f * ne + (i + 1) * (ny + 2) + j + 1
                    rows[e] = ({f * nc + i * ny + j: 1.0}, {})
        ring = self._ring()
        nb = len(ring)
        self.ring_slot = {(r[2], r[3]): b for b, r in enumerate(ring)}   # (side, face) -> ghost number b
        slots = np.zeros(3 * nb)                 # per ghost: (cu, cv, cp)
        self._pext = []                          # (slot, interior cell, ghost ext) for pressure extrapolation
        self._p0in = []                          # (slot base, k-side info) for total-pressure inlets
        for b, (I, J, side, k, Ii, Ji, n) in enumerate(ring):
            gi = I * (ny + 2) + J
            ci = (Ii - 1) * ny + Ji - 1
            if self.periodic_x and side in "WE":
                Is = nx if side == "W" else 1
                cs = (Is - 1) * ny + Ji - 1
                for f in range(3):
                    rows[f * ne + gi] = ({f * nc + cs: 1.0}, {})
                continue
            s = self.sides[side]
            kd = s.kind[k]
            if kd == CUT:
                cs = (nx - 1 - k) * ny
                for f in range(3):
                    rows[f * ne + gi] = ({f * nc + cs: 1.0}, {})
                continue
            U, V, P_ = (0 * ne + gi, 1 * ne + gi, 2 * ne + gi)
            cu, cv, cp = 3 * b, 3 * b + 1, 3 * b + 2
            pu, pv, pp = 0 * nc + ci, 1 * nc + ci, 2 * nc + ci
            if kd in (WALL, INLET):
                rows[U] = ({pu: -1.0}, {cu: 1.0})
                rows[V] = ({pv: -1.0}, {cv: 1.0})
                rows[P_] = ({pp: 1.0}, {cp: 1.0})
                slots[cu], slots[cv] = 2 * s.u[k], 2 * s.v[k]
                if self.p_extrap == "line":
                    rows[P_] = self._pline(side, k, ci, gi)
                else:
                    self._pext.append((cp, ci, gi))
                if kd == INLET and s.p0 is not None:
                    self._p0in.append((cu, cv, ci, gi, n, s.p0[k]))
            elif kd == OUTLET:
                rows[U] = ({pu: 1.0}, {})
                rows[V] = ({pv: 1.0}, {})
                rows[P_] = ({pp: -1.0}, {cp: 1.0})
                slots[cp] = 2 * (self.p_out if s.pout is None else s.pout[k])
            elif kd == SYM:
                R = np.eye(2) - 2 * np.outer(n, n)
                rows[U] = ({pu: R[0, 0], pv: R[0, 1]}, {})
                rows[V] = ({pu: R[1, 0], pv: R[1, 1]}, {})
                if self.p_extrap == "line":
                    rows[P_] = self._pline(side, k, ci, gi)
                else:
                    rows[P_] = ({pp: 1.0}, {cp: 1.0})
                    self._pext.append((cp, ci, gi))
            else:
                raise ValueError(f"boundary kind {kd} on side {side} face {k}")
        self._corners(rows, 3)
        E, C = self._compose(rows, 3, ne, 3 * nc, len(slots), None)
        self.muvp = LinMap(E, C, slots, (3, nx + 2, ny + 2))
        kinds = np.zeros(self.nf, int)
        for code, sd in enumerate("WESN"):
            f = self.fside == code
            if self.sides[sd] is not None and not (self.periodic_x and sd in "WE"):
                kinds[f] = self.sides[sd].kind[self.fk[f]]
        self.fkind = kinds
        self.skew_on = (kinds != WALL) & (kinds != SYM)
        self.has_pfix = any(self.sides[sd] is not None and np.any(self.sides[sd].kind == OUTLET)
                            for sd in "WESN" if not (self.periodic_x and sd in "WE"))
        if self._pext:
            a = np.array([[c, ci, gi] for c, ci, gi in self._pext])
            self._pext_slot, self._pext_c, self._pext_g = a[:, 0], a[:, 1], a[:, 2]
            xe, ye = self.xe.ravel(), self.ye.ravel()
            cex = self.c2e[self._pext_c]
            self._pext_dx = xe[self._pext_g] - xe[cex]
            self._pext_dy = ye[self._pext_g] - ye[cex]

    def _pline(self, side, k, ci, gi):
        """p_extrap="line" (option): ghost pressure by linear extrapolation along the grid line through the
        boundary cell P and the next interior cell P2, p_G = p_P + (p_P - p_P2) |x_G - x_P| / |x_P - x_P2|. A fixed
        row of the ghost map (no lagged gradient)."""
        nx, ny, nc = self.nx, self.ny, self.nc
        i, j = divmod(ci, ny)
        i2, j2 = {"W": (i + 1, j), "E": (i - 1, j), "S": (i, j + 1), "N": (i, j - 1)}[side]
        c2 = i2 * ny + j2
        xe, ye = self.xe.ravel(), self.ye.ravel()
        eP, e2 = self.c2e[ci], self.c2e[c2]
        a = np.hypot(xe[gi] - xe[eP], ye[gi] - ye[eP]) / np.hypot(xe[eP] - xe[e2], ye[eP] - ye[e2])
        return ({2 * nc + ci: 1.0 + a, 2 * nc + c2: -a}, {})

    def _corners(self, rows, nfield):
        nx, ny, ne = self.nx, self.ny, self.next
        for f in range(nfield):
            for I, J in ((0, 0), (nx + 1, 0), (0, ny + 1), (nx + 1, ny + 1)):
                g = f * ne + I * (ny + 2) + J
                if self.periodic_x:
                    src = (nx if I == 0 else 1) * (ny + 2) + J
                    rows[g] = rows[f * ne + src]
                else:
                    a = rows[f * ne + (1 if I == 0 else nx) * (ny + 2) + J]
                    b = rows[f * ne + I * (ny + 2) + (1 if J == 0 else ny)]
                    rows[g] = self._lin((0.5, a), (0.5, b))

    def scalar_map(self, name, wall="zero"):
        """Boundary map of a cell-centred scalar (as rans2d): WALL ghost = -P ('zero') or P ('neumann');
        INLET ghost = the inlet value CSide.scal[name] (0 if absent); OUTLET/SYM ghost = P; periodic: image."""
        key = (name, wall)
        if key in self.smaps:
            return self.smaps[key]
        nx, ny, ne = self.nx, self.ny, self.next
        rows = {}
        for i in range(nx):
            for j in range(ny):
                rows[(i + 1) * (ny + 2) + j + 1] = ({i * ny + j: 1.0}, {})
        ring = self._ring()
        slots = np.zeros(len(ring))
        for b, (I, J, side, k, Ii, Ji, n) in enumerate(ring):
            gi = I * (ny + 2) + J
            ci = (Ii - 1) * ny + Ji - 1
            if self.periodic_x and side in "WE":
                Is = nx if side == "W" else 1
                rows[gi] = ({(Is - 1) * ny + Ji - 1: 1.0}, {})
                continue
            s = self.sides[side]
            kd = s.kind[k]
            if kd == CUT:
                rows[gi] = ({(nx - 1 - k) * ny: 1.0}, {})
            elif kd == WALL:
                rows[gi] = ({ci: -1.0 if wall == "zero" else 1.0}, {})
            elif kd == INLET:
                rows[gi] = ({}, {b: 1.0})
                slots[b] = s.scal[name][k] if name in s.scal else 0.0
            else:
                rows[gi] = ({ci: 1.0}, {})
        self._corners(rows, 1)
        E, C = self._compose(rows, 1, ne, self.nc, len(slots), None)
        m = LinMap(E, C, slots, (nx + 2, ny + 2))
        self.smaps[key] = m
        return m

    def _wall_distance(self):
        from scipy.spatial import cKDTree
        segs = []
        X, Y = self.X, self.Y
        for side in "WESN":
            s = self.sides[side]
            if s is None or (self.periodic_x and side in "WE"):
                continue
            for k, kd in enumerate(s.kind):
                if kd != WALL:
                    continue
                if side == "W":
                    segs.append((X[0, k], Y[0, k], X[0, k + 1], Y[0, k + 1]))
                elif side == "E":
                    segs.append((X[-1, k], Y[-1, k], X[-1, k + 1], Y[-1, k + 1]))
                elif side == "S":
                    segs.append((X[k, 0], Y[k, 0], X[k + 1, 0], Y[k + 1, 0]))
                else:
                    segs.append((X[k, -1], Y[k, -1], X[k + 1, -1], Y[k + 1, -1]))
        if not segs:
            return np.full((self.nx, self.ny), 1e30)
        S = np.array(segs)
        if self.periodic_x:            # periodic images of the walls
            sx, sy = self.shift
            S = np.concatenate([S, S + [sx, sy, sx, sy], S - [sx, sy, sx, sy]])
        px, py = self.xc.ravel(), self.yc.ravel()
        mid = 0.5 * (S[:, :2] + S[:, 2:])
        kq = min(16, len(S))
        _, nb = cKDTree(mid).query(np.c_[px, py], k=kq)
        nb = nb.reshape(len(px), kq)
        x0, y0, x1, y1 = S[nb, 0], S[nb, 1], S[nb, 2], S[nb, 3]
        tx, ty = x1 - x0, y1 - y0
        t = np.clip(((px[:, None] - x0) * tx + (py[:, None] - y0) * ty) / (tx * tx + ty * ty), 0, 1)
        d = np.hypot(px[:, None] - x0 - t * tx, py[:, None] - y0 - t * ty).min(1)
        return d.reshape(self.nx, self.ny)

    # ---------------- fields ----------------
    def ext_uvp(self, u=None, v=None, p=None):
        x = np.concatenate([self.u if u is None else u, self.v if v is None else v, self.p if p is None else p])
        e = self.muvp.values(x)
        return e[0].ravel(), e[1].ravel(), e[2].ravel()

    def cell_grad(self, phie):
        return self.CGx @ phie, self.CGy @ phie

    def _rc_grad(self, pe):
        """Cell pressure gradient used in the Rhie-Chow term: ``cell_grad`` (default) or, with
        rc_grad="central", ``central_grad`` (index-space central differences with the chain rule; along a grid
        line the term is then the classic fourth-difference smoothing, which stays stable on the stretched,
        curved, high-aspect-ratio cells of airfoil C-grids where the lagged vertex-based gradient is not)."""
        if self.rc_grad == "central":
            gx, gy = self.central_grad(pe.reshape(self.nx + 2, self.ny + 2))
            return gx.ravel(), gy.ravel()
        return self.cell_grad(pe)

    def central_grad(self, pe):
        """Cell-centre gradient of an extended (nx+2, ny+2) field by central differences in index space and
        the chain rule (rans2d's central difference on a Cartesian grid)."""
        xe, ye = self.xe, self.ye
        fx_, fy_ = 0.5 * (pe[2:, 1:-1] - pe[:-2, 1:-1]), 0.5 * (pe[1:-1, 2:] - pe[1:-1, :-2])
        xx, xy = 0.5 * (xe[2:, 1:-1] - xe[:-2, 1:-1]), 0.5 * (xe[1:-1, 2:] - xe[1:-1, :-2])
        yx, yy = 0.5 * (ye[2:, 1:-1] - ye[:-2, 1:-1]), 0.5 * (ye[1:-1, 2:] - ye[1:-1, :-2])
        J = xx * yy - xy * yx
        return (fx_ * yy - fy_ * yx) / J, (fy_ * xx - fx_ * xy) / J

    def grads(self):
        """Velocity gradients at cell centres (mean of the four vertex gradients) and cell velocities."""
        ue, ve, _ = self.ext_uvp()
        uxv, uyv, vxv, vyv = self.Gx @ ue, self.Gy @ ue, self.Gx @ ve, self.Gy @ ve
        C = self.Cv
        sh = (self.nx, self.ny)
        dudx, dudy, dvdx, dvdy = (C @ uxv).reshape(sh), (C @ uyv).reshape(sh), (C @ vxv).reshape(sh), (C @ vyv).reshape(sh)
        vort = np.abs(C @ (vxv - uyv)).reshape(sh)
        s2 = 2.0 * (dudx**2 + dvdy**2) + (C @ ((uyv + vxv) ** 2)).reshape(sh)
        return dict(dudx=dudx, dvdy=dvdy, dudy=dudy, dvdx=dvdx, vort=vort, S2=s2,
                    uc=self.u.reshape(sh), vc=self.v.reshape(sh))

    def conv_rate(self):
        """Per-cell convective rate sum|F| / (2 V) (for pseudo-time steps)."""
        a = np.zeros(self.nc)
        Fa = np.abs(self.F)
        np.add.at(a, self.rP[self.Pin], Fa[self.Pin])
        np.add.at(a, self.rN[self.Nin], Fa[self.Nin])
        return (0.5 * a / self.vol.ravel()).reshape(self.nx, self.ny)

    def _nu_ext(self):
        m = self.scalar_map("__nut__", wall="zero")
        return self.nu + m.values(self.nut.ravel()).ravel()

    # ---------------- dynamic boundary constants ----------------
    def set_boundary_values(self, side, k, u=None, v=None, pout=None):
        """Change boundary data of faces k of a side after construction (for a bc_hook, e.g. a far field whose
        values depend on the solution): u, v for WALL and INLET faces (fixed-velocity inlets only), pout for
        OUTLET faces. The face kinds (hence the linear ghost maps) stay as built."""
        s = self.sides[side]
        k = np.atleast_1d(np.asarray(k, int))
        b = np.array([self.ring_slot[(side, int(q))] for q in k], int)
        sl = self.muvp.slots
        if u is not None:
            s.u[k] = u
            sl[3 * b] = 2.0 * s.u[k]
        if v is not None:
            s.v[k] = v
            sl[3 * b + 1] = 2.0 * s.v[k]
        if pout is not None:
            if s.pout is None:
                s.pout = np.full(len(s.kind), float(self.p_out))
            s.pout[k] = pout
            sl[3 * b + 2] = 2.0 * s.pout[k]

    def _update_slots(self):
        sl = self.muvp.slots
        if self._pext and self.p_extrap:
            pe = self.ext_uvp()[2]
            gx, gy = self.cell_grad(pe)
            c = self._pext_c
            sl[self._pext_slot] = gx[c] * self._pext_dx + gy[c] * self._pext_dy
        for cu, cv, ci, gi, n, p0 in self._p0in:
            pf = self.p[ci] + 0.5 * sl[3 * (cu // 3) + 2]           # face pressure = (p_P + p_G)/2
            q = np.sqrt(2.0 * max(p0 - pf, 0.0))
            q_old = -0.5 * (sl[cu] * n[0] + sl[cv] * n[1])
            q = q_old + self.p0_relax * (q - q_old)
            sl[cu], sl[cv] = -2.0 * q * n[0], -2.0 * q * n[1]       # inflow: against the outward normal

    # ---------------- assembly ----------------
    def _dc_face(self, phie, F):
        """Deferred correction (limited - upwind) of the convective flux per face, out of P."""
        pos = F >= 0
        U, D = self.fU, self.fD
        ok = np.where(pos, U >= 0, D >= 0)
        iU = np.where(pos, np.maximum(U, 0), np.maximum(D, 0))
        iC = np.where(pos, self.fP, self.fN)
        iD = np.where(pos, self.fN, self.fP)
        sU = np.where(pos, self.sU, self.sD)
        sC = np.where(pos, 0.0, self.sN)
        sD = np.where(pos, self.sN, 0.0)
        with np.errstate(all="ignore"):
            if self.dc_kappa is None:
                ho = _tvd(phie[iU], phie[iC], phie[iD], sU, sC, sD, self.sF)
            else:                     # option: unlimited kappa scheme (kappa = 1/3: third-order upwind-biased)
                k = self.dc_kappa
                gD = (phie[iD] - phie[iC]) / (sD - sC)
                gU = (phie[iC] - phie[iU]) / (sC - sU)
                ho = phie[iC] + (0.5 * (1 + k) * gD + 0.5 * (1 - k) * gU) * (self.sF - sC)
                ho = np.where(np.isfinite(ho), ho, phie[iC])
        if self.dc_off is not None:
            ok = ok & ~self.dc_off
        return np.where(ok, F * (ho - phie[iC]), 0.0)

    def _kappa_matrix(self, F):
        """dc_implicit (option): the kappa-scheme convective correction F (phi_f - phi_C) as a matrix on ext
        columns (nc x next), linear in phi for the current flux directions: phi_f - phi_C = a (phi_D - phi_C)
        + b (phi_C - phi_U), a = (1 + kappa)/2 (s_f - s_C)/(s_D - s_C), b = (1 - kappa)/2 (s_f - s_C)/(s_C - s_U).
        Faces without a far-upwind cell (boundaries) and dc_off faces get none, as in the deferred correction."""
        k = 1.0 / 3.0 if self.dc_kappa is None else self.dc_kappa
        pos = F >= 0
        U, D = self.fU, self.fD
        ok = np.where(pos, U >= 0, D >= 0)
        if self.dc_off is not None:
            ok = ok & ~self.dc_off
        iU = np.where(pos, np.maximum(U, 0), np.maximum(D, 0))
        iC = np.where(pos, self.fP, self.fN)
        iD = np.where(pos, self.fN, self.fP)
        sU = np.where(pos, self.sU, self.sD)
        sC = np.where(pos, 0.0, self.sN)
        sD = np.where(pos, self.sN, 0.0)
        with np.errstate(all="ignore"):
            a = 0.5 * (1 + k) * (self.sF - sC) / (sD - sC)
            b = 0.5 * (1 - k) * (self.sF - sC) / (sC - sU)
        a = np.where(ok & np.isfinite(a), a, 0.0) * F
        b = np.where(ok & np.isfinite(b), b, 0.0) * F
        cols = [iD, iC, iU]
        vals = [a, b - a, -b]
        rP, rN, Pin, Nin = self.rP, self.rN, self.Pin, self.Nin
        r = np.concatenate([rP[Pin]] * 3 + [rN[Nin]] * 3)
        c = np.concatenate([cc[Pin] for cc in cols] + [cc[Nin] for cc in cols])
        v = np.concatenate([vv[Pin] for vv in vals] + [-vv[Nin] for vv in vals])
        return sp.csr_matrix((v, (r, c)), shape=(self.nc, self.next))

    def _cd_matrix(self, gam_f, F):
        """Implicit upwind convection + orthogonal diffusion on ext columns (nc x next) and diag sum."""
        D = gam_f * self.kf
        cPP = np.maximum(F, 0) + D
        cPN = np.minimum(F, 0) - D
        rP, rN, Pin, Nin = self.rP, self.rN, self.Pin, self.Nin
        r = np.concatenate([rP[Pin], rP[Pin], rN[Nin], rN[Nin]])
        c = np.concatenate([self.fP[Pin], self.fN[Pin], self.fP[Nin], self.fN[Nin]])
        v = np.concatenate([cPP[Pin], cPN[Pin], -cPP[Nin], -cPN[Nin]])
        # minus phi_P times the cell's net mass outflow (zero at convergence): keeps the upwind operator
        # diagonally dominant while the iterate's fluxes are not yet divergence-free
        net = self._scatter(F)
        r = np.concatenate([r, np.arange(self.nc)])
        c = np.concatenate([c, self.c2e])
        v = np.concatenate([v, -net])
        return sp.csr_matrix((v, (r, c)), shape=(self.nc, self.next))

    def _scatter(self, q):
        """Net outflow per cell of a face flux q (out of P)."""
        out = np.zeros(self.nc)
        np.add.at(out, self.rP[self.Pin], q[self.Pin])
        np.subtract.at(out, self.rN[self.Nin], q[self.Nin])
        return out

    def assemble(self, cfl=np.inf):
        nc, ne = self.nc, self.next
        self._update_slots()
        ue, ve, pe = self.ext_uvp()
        nue = self._nu_ext()
        gam_f = 0.5 * (nue[self.fP] + nue[self.fN])
        nut_f = gam_f - self.nu
        F = self.F
        vol = self.vol.ravel()
        # lagged gradients
        fux, fuy, fvx, fvy = self.FGx @ ue, self.FGy @ ue, self.FGx @ ve, self.FGy @ ve
        fpx, fpy = self.FGx @ pe, self.FGy @ pe
        Acd = self._cd_matrix(gam_f, F)
        imp = self.implicit_skew
        # explicit face fluxes (out of P)
        if imp:                       # these diffusion parts go into the matrix below
            qu, qv = np.zeros(self.nf), np.zeros(self.nf)
        else:
            qu = -gam_f * (fux * self.Tx + fuy * self.Ty) - nut_f * (fux * self.Sx + fvx * self.Sy)
            qv = -gam_f * (fvx * self.Tx + fvy * self.Ty) - nut_f * (fuy * self.Sx + fvy * self.Sy)
        Akap = None
        if self.second_order and self.dc_implicit:
            Akap = self._kappa_matrix(F)
        elif self.second_order:
            qu = qu + self._dc_face(ue, F)
            qv = qv + self._dc_face(ve, F)
        if not imp:
            skew = fpx * (self.fxm - self.mx) + fpy * (self.fym - self.my)
            qu = qu + skew * self.Sx
            qv = qv + skew * self.Sy
        bu = self.fx * vol - self._scatter(qu)
        bv = self.fy * vol - self._scatter(qv)
        # pressure: p_f = (p_P + p_N)/2 on ext columns
        rP, rN, Pin, Nin = self.rP, self.rN, self.Pin, self.Nin

        def pgrad(S):
            r = np.concatenate([rP[Pin], rP[Pin], rN[Nin], rN[Nin]])
            c = np.concatenate([self.fP[Pin], self.fN[Pin], self.fP[Nin], self.fN[Nin]])
            v = np.concatenate([0.5 * S[Pin], 0.5 * S[Pin], -0.5 * S[Nin], -0.5 * S[Nin]])
            return sp.csr_matrix((v, (r, c)), shape=(nc, ne))
        Gpx, Gpy = pgrad(self.Sx), pgrad(self.Sy)
        Z = sp.csr_matrix((nc, ne))
        Mext = sp.bmat([[Acd, Z, Gpx], [Z, Acd, Gpy]], format="csr")
        E, c0 = self.muvp.E, self.muvp.const()
        M = (Mext @ E).tocsr()
        bm = np.concatenate([bu, bv]) - Mext @ c0
        dg = M.diagonal()
        aP = 0.5 * (dg[:nc] + dg[nc:2 * nc])
        self.aP = aP
        # options: corrections in the matrix ("extra" blocks; same steady equations as the lagged default)
        Mx = None
        if imp or Akap is not None:
            K = self._rc_K
            Axx = Akap if Akap is not None else Z
            if Akap is not None and self.prec_compact == "kappa":
                # the kappa convection goes into the preconditioner too (and so into the compact matrix)
                Mk = (sp.bmat([[Akap, Z, Z], [Z, Akap, Z]], format="csr") @ E).tocsr()
                M = (M + Mk).tocsr()
                bm = bm - sp.bmat([[Akap, Z, Z], [Z, Akap, Z]], format="csr") @ c0
                Axx = Z
            Auu, Avv, Auv, Avu, Gx2, Gy2 = Axx, Axx, Z, Z, Z, Z
            if imp:
                # non-orthogonal diffusion and the transpose stress (nu_t), flux out of P:
                # q_u = -gam (grad u . T) - nu_t (u_x S_x + v_x S_y), q_v = -gam (grad v . T) - nu_t (u_y S_x + v_y S_y)
                GT = sp.diags(gam_f * self.Tx) @ self.FGx + sp.diags(gam_f * self.Ty) @ self.FGy
                Auu = Axx - K @ (GT + sp.diags(nut_f * self.Sx) @ self.FGx)
                Auv = -K @ (sp.diags(nut_f * self.Sy) @ self.FGx)
                Avu = -K @ (sp.diags(nut_f * self.Sx) @ self.FGy)
                Avv = Axx - K @ (GT + sp.diags(nut_f * self.Sy) @ self.FGy)
                Gs = self._skew_G()   # face-pressure skew correction
                Gx2 = K @ sp.diags(self.Sx) @ Gs
                Gy2 = K @ sp.diags(self.Sy) @ Gs
            Mx = sp.bmat([[Auu, Auv, Gx2], [Avu, Avv, Gy2]], format="csr")
            bm = bm - Mx @ c0
            Mx = (Mx @ E).tocsr()
        # continuity with Rhie-Chow
        ae = aP[self.e2c]
        vole = vol[self.e2c]
        Dp = np.where(self.rc_on, 0.5 * (vole[self.fP] / ae[self.fP] + vole[self.fN] / ae[self.fN]) * self.kf, 0.0)
        cgx, cgy = self._rc_grad(pe)
        cgx, cgy = cgx[self.e2c], cgy[self.e2c]
        gbar_d = 0.5 * ((cgx[self.fP] + cgx[self.fN]) * self.dx_f + (cgy[self.fP] + cgy[self.fN]) * self.dy_f)
        if imp:
            qc = np.zeros(self.nf)
        elif self.rc_implicit:        # option: the Rhie-Chow gradient term in the matrix (same equations)
            qc = self._uskew(fux, fuy, fvx, fvy)
        else:
            qc = Dp * gbar_d + self._uskew(fux, fuy, fvx, fvy)
        bc = -self._scatter(qc)

        def cmat(cP, cN):
            r = np.concatenate([rP[Pin], rP[Pin], rN[Nin], rN[Nin]])
            c = np.concatenate([self.fP[Pin], self.fN[Pin], self.fP[Nin], self.fN[Nin]])
            v = np.concatenate([cP[Pin], cN[Pin], -cP[Nin], -cN[Nin]])
            return sp.csr_matrix((v, (r, c)), shape=(nc, ne))
        Cext = sp.hstack([cmat(0.5 * self.Sx, 0.5 * self.Sx), cmat(0.5 * self.Sy, 0.5 * self.Sy), cmat(Dp, -Dp)],
                         format="csr")
        Cm = (Cext @ E).tocsr()
        bc = bc - Cext @ c0
        Cx = None
        if self.rc_implicit or imp:
            Cpx = self._rc_K @ sp.diags(Dp) @ self._rc_Gd()
            Cux, Cvx = Z, Z
            if imp:                   # face-velocity skew correction
                Gs = self._skew_G()
                on = self.skew_on.astype(float)
                Cux = self._rc_K @ sp.diags(on * self.Sx) @ Gs
                Cvx = self._rc_K @ sp.diags(on * self.Sy) @ Gs
            Cx = sp.hstack([Cux, Cvx, Cpx], format="csr")
            bc = bc - Cx @ c0
            Cx = (Cx @ E).tocsr()
        A = sp.vstack([M, Cm], format="csr")
        rhs = np.concatenate([bm, bc])
        if np.ndim(cfl) > 0 or np.isfinite(cfl):        # cfl: a number or an array per cell (option)
            c2 = np.concatenate([cfl, cfl]) if np.ndim(cfl) > 0 else cfl
            d = np.concatenate([aP, aP]) / c2
            A = A + sp.diags(np.concatenate([d, np.zeros(nc)]))
            rhs[:2 * nc] += d * np.concatenate([self.u, self.v])
        if Mx is not None or Cx is not None:
            Zm, Zc = sp.csr_matrix((2 * nc, 3 * nc)), sp.csr_matrix((nc, 3 * nc))
            Ax = sp.vstack([Mx if Mx is not None else Zm, Cx if Cx is not None else Zc], format="csr")
            self._A_compact = A
            A = (A + Ax).tocsr()
        else:
            self._A_compact = None
        if not self.has_pfix:
            A = A.tolil()
            r0 = 2 * nc
            A.rows[r0] = [r0]
            A.data[r0] = [1.0]
            rhs[r0] = 0.0
            A = A.tocsr()
        self._rc = (Dp, gbar_d)
        return A.tocsc(), rhs

    def _rc_Gd(self):
        """Matrix (nf x next) of the Rhie-Chow term grad(p)_bar_f . d_PN acting on the ghost-extended pressure
        (the same cell gradient as the lagged default), and the scatter K (nc x nf); built once."""
        if getattr(self, "_rc_Gd_m", None) is None:
            nf = self.nf
            cP, cN = self.e2c[self.fP], self.e2c[self.fN]
            r = np.concatenate([np.arange(nf), np.arange(nf)])
            Sel = sp.csr_matrix((np.full(2 * nf, 0.5), (r, np.concatenate([cP, cN]))), shape=(nf, self.nc))
            self._rc_Gd_m = (sp.diags(self.dx_f) @ Sel @ self.CGx + sp.diags(self.dy_f) @ Sel @ self.CGy).tocsr()
        return self._rc_Gd_m

    def _skew_G(self):
        """Matrix (nf x next): face gradient . (x_f - midpoint of P, N) (the skew corrections), built once."""
        if getattr(self, "_skew_G_m", None) is None:
            self._skew_G_m = (sp.diags(self.fxm - self.mx) @ self.FGx + sp.diags(self.fym - self.my) @ self.FGy).tocsr()
        return self._skew_G_m

    @property
    def _rc_K(self):
        if getattr(self, "_rc_K_m", None) is None:
            Pin, Nin = self.Pin, self.Nin
            r = np.concatenate([self.rP[Pin], self.rN[Nin]])
            c = np.concatenate([np.flatnonzero(Pin), np.flatnonzero(Nin)])
            v = np.concatenate([np.ones(Pin.sum()), -np.ones(Nin.sum())])
            self._rc_K_m = sp.csr_matrix((v, (r, c)), shape=(self.nc, self.nf))
        return self._rc_K_m

    def _uskew(self, fux, fuy, fvx, fvy):
        """Lagged correction of the face velocity from the P-N midpoint to the face centre. Off at WALL and SYM
        faces, whose normal flux the ghost relation fixes exactly."""
        ox, oy = self.fxm - self.mx, self.fym - self.my
        q = (fux * ox + fuy * oy) * self.Sx + (fvx * ox + fvy * oy) * self.Sy
        return np.where(self.skew_on, q, 0.0)

    def _update_flux_from_state(self, init=False):
        """Face mass fluxes from the current (u, v, p) with the Rhie-Chow term (aP of the last assembly)."""
        self._update_slots()
        ue, ve, pe = self.ext_uvp()
        fP, fN = self.fP, self.fN
        ubar = 0.5 * (ue[fP] + ue[fN])
        vbar = 0.5 * (ve[fP] + ve[fN])
        F = ubar * self.Sx + vbar * self.Sy
        if not init:
            fux, fuy, fvx, fvy = self.FGx @ ue, self.FGy @ ue, self.FGx @ ve, self.FGy @ ve
            F = F + self._uskew(fux, fuy, fvx, fvy)
            ae = self.aP[self.e2c]
            vole = self.vol.ravel()[self.e2c]
            Dp = np.where(self.rc_on, 0.5 * (vole[fP] / ae[fP] + vole[fN] / ae[fN]) * self.kf, 0.0)
            cgx, cgy = self._rc_grad(pe)
            cgx, cgy = cgx[self.e2c], cgy[self.e2c]
            gbar_d = 0.5 * ((cgx[fP] + cgx[fN]) * self.dx_f + (cgy[fP] + cgy[fN]) * self.dy_f)
            F = F - Dp * ((pe[fN] - pe[fP]) - gbar_d)
        self.F = F

    # ---------------- generic scalar transport (for closures) ----------------
    def scalar_step(self, phi, m, gam, Su, Sp, dt_inv, fixed=None, second_order=None, wall="zero",
                    solid_value=0.0):
        """One implicit step of  d(phi)/dtau + div(F phi) - div(gam grad phi) = Su - Sp*phi  (per unit volume,
        Sp >= 0), rans2d's signature. Face diffusivity = arithmetic mean, ghost diffusivity copied from the
        interior source cell (as rans2d's edge padding); non-orthogonal diffusion lagged. fixed: (mask, values)
        cells held at a value. ``wall`` and ``solid_value`` are accepted for compatibility (no solid cells)."""
        nc = self.nc
        F = self.F
        ge = np.asarray(gam, float).ravel()[self.e2c]
        gf = 0.5 * (ge[self.fP] + ge[self.fN])
        Aext = self._cd_matrix(gf, F)
        vol = self.vol.ravel()
        pe = m.values(phi.ravel()).ravel()
        if self.implicit_skew:        # non-orthogonal diffusion in the matrix (option; same equations)
            q = np.zeros(self.nf)
            Aext = Aext - self._rc_K @ (sp.diags(gf * self.Tx) @ self.FGx + sp.diags(gf * self.Ty) @ self.FGy)
        else:
            q = -gf * ((self.FGx @ pe) * self.Tx + (self.FGy @ pe) * self.Ty)
        so = self.turb_second_order if second_order is None else second_order
        if so:
            q = q + self._dc_face(pe, F)
        b = (np.asarray(Su).ravel() + np.asarray(dt_inv).ravel() * phi.ravel()) * vol - self._scatter(q)
        A = (Aext @ m.E).tocsr()
        b = b - Aext @ m.const()
        A = A + sp.diags((np.asarray(Sp).ravel() + np.asarray(dt_inv).ravel()) * vol * np.ones(nc))
        if fixed is not None:
            mask = np.asarray(fixed[0]).ravel()
            val = np.broadcast_to(np.asarray(fixed[1], float), (self.nx, self.ny)).ravel()
            fi = np.flatnonzero(mask)
            Dg = np.ones(nc)
            Dg[fi] = 0.0
            A = sp.diags(Dg) @ A + sp.csr_matrix((np.ones(len(fi)), (fi, fi)), shape=(nc, nc))
            b[fi] = val[fi]
        return spla.spsolve(A.tocsc(), b).reshape(self.nx, self.ny)

    # ---------------- driver ----------------
    def _linsolve(self, A, rhs):
        """Coupled solve. lu_reuse <= 1: direct SuperLU every outer iteration (as rans2d). lu_reuse = k > 1: keep
        the LU factor for up to k outer iterations and solve the current system by GMRES preconditioned with
        it (relative residual lin_tol); a fresh factorisation is made when the factor is k iterations old or
        GMRES does not reach lin_tol in lin_maxit iterations. Same fixed point; only the cost changes."""
        k = self.lu_reuse
        if getattr(self, "_A_compact", None) is not None and self.prec_compact:
            return self._linsolve_compact(A, rhs)
        if k <= 1:
            return spla.spsolve(A, rhs)
        x0 = np.concatenate([self.u, self.v, self.p])
        if self._lu is not None and self._lu_age < k:
            M = spla.LinearOperator(A.shape, self._lu.solve)
            res = []
            x, info = spla.gmres(A, rhs, x0=x0, M=M, rtol=self.lin_tol, atol=0.0, restart=self.lin_maxit,
                                 maxiter=1, callback=lambda r: res.append(r), callback_type="pr_norm")
            if info == 0 and np.all(np.isfinite(x)):
                self._lu_age += 1
                self.lin_stats["gmres"] += 1
                self.lin_stats["gmres_it"] += len(res)
                return x
        self._lu = self._factor(A)
        self._lu_A = A                    # the factorised matrix (a checkpoint stores it; turbmom.rans2d_ckpt)
        self._lu_age = 1
        self.lin_stats["lu"] += 1
        return self._lu.solve(rhs)

    def _factor(self, A):
        return spla.splu(A)

    def _linsolve_compact(self, A, rhs):
        """prec_compact (option): GMRES on the full matrix (with the implicit corrections) preconditioned by the
        LU factor of the compact matrix (first-order convection, orthogonal diffusion, compact pressure terms:
        the default stencil). The factor is kept for up to max(lu_reuse, 1) outer iterations. The solve is
        inexact (residual reduced by lin_tol from its value at the current state, or lin_maxit x lin_restarts iterations); the fixed point is the full
        discrete system's."""
        if self._lu is None or self._lu_age >= max(self.lu_reuse, 1):
            P = self._A_compact
            if not self.has_pfix:
                P = P.tolil()
                r0 = 2 * self.nc
                P.rows[r0] = [r0]
                P.data[r0] = [1.0]
            self._lu = self._factor(P.tocsc())
            self._lu_A = P.tocsc()
            self._lu_age = 0
            self.lin_stats["lu"] += 1
        x0 = np.concatenate([self.u, self.v, self.p])
        M = spla.LinearOperator(A.shape, self._lu.solve)
        res = []
        r0 = np.linalg.norm(rhs - A @ x0)     # relative to the residual at the current state
        x, info = spla.gmres(A, rhs, x0=x0, M=M, rtol=0.0, atol=self.lin_tol * r0, restart=self.lin_maxit,
                             maxiter=self.lin_restarts, callback=lambda r: res.append(r), callback_type="pr_norm")
        self._lu_age += 1
        self.lin_stats["gmres"] += 1
        self.lin_stats["gmres_it"] += len(res)
        self.lin_stats["gmres_fail"] = self.lin_stats.get("gmres_fail", 0) + int(info != 0)
        if not np.all(np.isfinite(x)):
            raise FloatingPointError("linear solve failed")
        return x

    def iterate(self, cfl=np.inf, relax=1.0):
        if self.bc_hook is not None:
            self.bc_hook(self)
        A, rhs = self.assemble(cfl)
        x = self._linsolve(A, rhs)
        nc = self.nc
        un, vn, pn = x[:nc], x[nc:2 * nc], x[2 * nc:]
        dvel = max(np.max(np.abs(un - self.u)), np.max(np.abs(vn - self.v)))
        self.u = self.u + relax * (un - self.u)
        self.v = self.v + relax * (vn - self.v)
        self.p = self.p + relax * (pn - self.p)
        self._update_flux_from_state()
        g = self.grads()
        dturb = self.closure.step(self, self.st, g) if self.closure.names else 0.0
        g = self.grads()
        new = self.closure.nut(self, self.st, g)
        self.nut = self.nut + self.nut_relax * (new - self.nut)
        return dvel, dturb

    def get_state(self):
        return np.concatenate([self.u, self.v, self.p] + [self.st[k].ravel() for k in self.closure.names])

    def set_state(self, Xs):
        nc = self.nc
        self.u, self.v, self.p = Xs[:nc].copy(), Xs[nc:2 * nc].copy(), Xs[2 * nc:3 * nc].copy()
        for i, k in enumerate(self.closure.names):
            self.st[k] = np.maximum(Xs[3 * nc + i * nc:3 * nc + (i + 1) * nc].reshape(self.nx, self.ny),
                                    1e-20 if k == "k" else (1e-12 if k == "w" else 0.0))
        self._update_flux_from_state()
        self.nut = self.closure.nut(self, self.st, self.grads())

    def solve(self, iters=500, tol=1e-9, cfl=np.inf, relax=1.0, verbose=False, monitor=None, min_iters=3,
              anderson=0, anderson_start=0, ckpt=None):
        """Outer iterations until the max velocity change (relative to the max speed) and the closure's relative
        change are both below tol (rans2d's criterion). cfl may be a callable of the iteration. anderson=m > 0:
        Anderson mixing of depth m on the full state from anderson_start. ckpt (default None: unchanged code path):
        checkpoint hook for exact resume, as in rans2d.Solver.solve (turbmom.rans2d_ckpt)."""
        Xh, Fh = [], []
        it0 = 0
        if ckpt is not None:
            r = ckpt.enter(self)
            if r is not None:
                it0, Xh, Fh = r
        for it in range(it0, iters):
            if ckpt is not None and it > it0:
                ckpt.tick(self, it, Xh, Fh)
            c = cfl(it) if callable(cfl) else cfl
            X0 = self.get_state() if anderson else None
            dvel, dturb = self.iterate(c, relax)
            if anderson and it >= anderson_start:
                G = self.get_state()
                Fk = G - X0
                Xh.append(G); Fh.append(Fk)
                if len(Fh) > anderson + 1:
                    Xh.pop(0); Fh.pop(0)
                if len(Fh) > 1 and np.all(np.isfinite(Fk)):
                    dF = np.stack([Fh[i + 1] - Fh[i] for i in range(len(Fh) - 1)], 1)
                    dG = np.stack([Xh[i + 1] - Xh[i] for i in range(len(Xh) - 1)], 1)
                    try:
                        gm = np.linalg.lstsq(dF, Fk, rcond=None)[0]
                        self.set_state(G - dG @ gm)
                    except np.linalg.LinAlgError:
                        Xh, Fh = [], []
            vmax = max(np.max(np.abs(self.u)), np.max(np.abs(self.v)), 1e-30)
            res = (dvel / vmax, dturb)
            self.history.append(res)
            if monitor is not None:
                monitor(self, it, res)
            if verbose and (it % verbose == 0):
                import sys
                print(f"  it {it:5d}  dvel {res[0]:.3e}  dturb {res[1]:.3e}", file=sys.stderr, flush=True)
            if not np.all(np.isfinite(self.u)):
                raise FloatingPointError("diverged")
            if it >= min_iters and res[0] < tol and res[1] < tol:
                return it + 1
        return iters

    # ---------------- post-processing ----------------
    def continuity_residual(self):
        return np.abs(self._scatter(self.F)).max()

    def _side_faces(self, side):
        code = "WESN".index(side)
        return np.flatnonzero(self.fside == code)

    def boundary_points(self, side):
        """Points where the ghost-cell boundary values act, per face of a side (in face order): the foot of the
        perpendicular from the interior centre onto the face (midpoint of the centre and its mirror ghost).
        Dirichlet data that vary along a boundary should be given at these points (second order on skewed
        grids); they coincide with the face midpoints on orthogonal grids."""
        f = self._side_faces(side)
        f = f[np.argsort(self.fk[f])]
        xe, ye = self.xe.ravel(), self.ye.ravel()
        return 0.5 * (xe[self.fP[f]] + xe[self.fN[f]]), 0.5 * (ye[self.fP[f]] + ye[self.fN[f]])

    def wall_shear(self, side="S"):
        """Wall shear stress tau_w / rho along a side, per face: (x_face, y_face, tau) with tau = nu (u_t,P -
        u_t,wall) / h, h the normal distance of the interior centre from the face, t along +i (S/N) or +j
        (W/E)."""
        f = self._side_faces(side)
        f = f[np.argsort(self.fk[f])]
        inP = self.Pin[f]
        cell = np.where(inP, self.rP[f], self.rN[f])
        Sx, Sy = self.Sx[f], self.Sy[f]
        L = np.hypot(Sx, Sy)
        nxv, nyv = Sx / L, Sy / L
        tx, ty = (nyv, -nxv) if side in "SN" else (-nyv, nxv)
        xcf, ycf = self.xc.ravel()[cell], self.yc.ravel()[cell]
        h = np.abs((xcf - self.fxm[f]) * nxv + (ycf - self.fym[f]) * nyv)
        s = self.sides[side]
        k = self.fk[f]
        ut = (self.u[cell] - s.u[k]) * tx + (self.v[cell] - s.v[k]) * ty
        return self.fxm[f], self.fym[f], self.nu * ut / h

    def wall_pressure(self, side="S"):
        """Face pressure along a side: p_P + grad(p)_P . (x_f - x_P)."""
        f = self._side_faces(side)
        f = f[np.argsort(self.fk[f])]
        cell = np.where(self.Pin[f], self.rP[f], self.rN[f])
        pe = self.ext_uvp()[2]
        gx, gy = self.cell_grad(pe)
        pw = self.p[cell] + gx[cell] * (self.fxm[f] - self.xc.ravel()[cell]) + gy[cell] * (self.fym[f] - self.yc.ravel()[cell])
        return self.fxm[f], pw


# --------------------------------------------------------------------------------------------
# closures
# --------------------------------------------------------------------------------------------
class SA(_SA2D):
    """rans2d's Spalart-Allmaras (SA-noft2, TMR note-1(c) negative-S~ treatment): same terms (``_terms``), same
    steady equations; the gradient of nu~ comes from ``Solver.central_grad`` and the pseudo-time rate from the
    face mass fluxes of the curvilinear grid.

    Stepping (not the steady solution): ``linearize="full"`` (default here) linearises the whole local source
    S = P - D in nu~ per cell (finite-difference derivative) and moves max(-dS/dnu~, 0) to the implicit side.
    rans2d linearises only the destruction (``linearize="destruction"``); with an explicit production whose
    derivative is strongly negative (low chi, fv2 < 0, e.g. at a wall leading edge next to an inflow) that
    step limit-cycles at any useful pseudo-time step."""

    def __init__(self, cfl=5.0, clip="tmr", nut_init=3.0, linearize="full"):
        super().__init__(cfl=cfl, clip=clip, nut_init=nut_init)
        self.linearize = linearize

    def _local(self, sol, nt, g):
        St, fw, d = self._terms(sol, nt, g)
        P = _sa.CB1 * St * nt
        Dcoef = _sa.CW1 * fw * nt / d**2
        return P, Dcoef

    def step(self, sol, st, g):
        nt = st["nut"]
        m = sol.scalar_map("nut", wall="zero")
        P, Dcoef = self._local(sol, nt, g)
        pe = m.values(nt.ravel())
        gx, gy = sol.central_grad(pe)
        C = _sa.CB2 / _sa.SIG * (gx**2 + gy**2)
        gam = (sol.nu + nt) / _sa.SIG
        St = self._terms(sol, nt, g)[0]
        rate = St + sol.conv_rate() + 1e-12
        if self.linearize == "full":
            S0 = P - Dcoef * nt
            h = 1e-6 * nt + 1e-8 * sol.nu
            P1, D1 = self._local(sol, nt + h, g)
            dS = (P1 - D1 * (nt + h) - S0) / h
            Sp = np.maximum(-dS, 0.0)
            Su = S0 + Sp * nt + C
        else:
            Su, Sp = P + C + Dcoef * nt, 2.0 * Dcoef
        new = sol.scalar_step(nt, m, gam, Su, Sp, rate / self.cfl)
        new = np.maximum(new, 0.0)
        ch = float(np.max(np.abs(new - nt)) / max(np.max(np.abs(new)), 1e-300))
        st["nut"] = new
        return ch


class KOmega2006(_KW2D):
    """rans2d's Wilcox (2006) k-omega (constants komega.W06, cross diffusion, stress limiter C_lim = 7/8; omega =
    6 nu/(beta d^2) held in the wall-adjacent cells; k = 0 at walls) on the curvilinear grid: same steady
    equations; the scalar gradients come from ``Solver.central_grad`` and the pseudo-time rate from the face mass
    fluxes (``conv_rate``), as for ``SA``. Wall-adjacent cells = cells with a WALL face (no solid blocks here).
    Inlet values from CSide.scal['k'], ['w']."""

    def _wall_cells(self, sol):
        nx, ny = sol.nx, sol.ny
        mask = np.zeros((nx, ny), bool)
        if sol.sides["S"] is not None:
            mask[:, 0] |= np.asarray(sol.sides["S"].kind) == WALL
        if sol.sides["N"] is not None:
            mask[:, -1] |= np.asarray(sol.sides["N"].kind) == WALL
        if not sol.periodic_x:
            if sol.sides["W"] is not None:
                mask[0, :] |= np.asarray(sol.sides["W"].kind) == WALL
            if sol.sides["E"] is not None:
                mask[-1, :] |= np.asarray(sol.sides["E"].kind) == WALL
        self.mask = mask
        self.wwall = 6.0 * sol.nu / (self.c["b"] * np.maximum(sol.wall_dist, 1e-30) ** 2)

    def step(self, sol, st, g):
        c = self.c
        k, w = st["k"], st["w"]
        nut = self.nut(sol, st, g)
        Pk = nut * g["S2"]
        rate = c["bs"] * w + np.sqrt(g["S2"]) + sol.conv_rate()
        mk = sol.scalar_map("k", wall="zero")
        mw = sol.scalar_map("w", wall="neumann")
        kn = sol.scalar_step(k, mk, sol.nu + c["ss"] * k / w, Pk, c["bs"] * w, rate / self.cfl)
        kn = np.maximum(kn, 1e-20)
        gkx, gky = sol.central_grad(mk.values(kn.ravel()))
        gwx, gwy = sol.central_grad(mw.values(w.ravel()))
        cd = c["sd"] / w * np.maximum(gkx * gwx + gky * gwy, 0.0)
        Pw = c["a"] * w / np.maximum(k, 1e-30) * Pk
        wn = sol.scalar_step(w, mw, sol.nu + c["s"] * kn / w, Pw + cd, c["b"] * w, rate / self.cfl,
                             fixed=(self.mask, self.wwall))
        wn = np.maximum(wn, 1e-12)
        ch = max(float(np.max(np.abs(kn - k)) / np.max(kn)), float(np.max(np.abs(wn - w) / wn)))
        st["k"], st["w"] = kn, wn
        return ch
