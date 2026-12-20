"""Steady 2-D incompressible RANS on a stretched Cartesian (tensor-product) grid.

Infrastructure for separated flows; no new physics. Finite volumes on a staggered (MAC) grid:
u on x-faces, v on y-faces, p and the turbulence scalars at cell centres.

Coupling. Each outer iteration assembles the momentum and continuity equations into ONE sparse
system (u, v, p), linearised by Picard (convecting mass fluxes and the eddy viscosity from the
previous iterate), with an optional local pseudo-time term, and solves it with a direct sparse
LU (SuperLU via scipy). The turbulence equations are then advanced by one implicit pseudo-time
step each (segregated; production explicit, destruction implicit), and the eddy viscosity passed
to the momentum equations is under-relaxed (``nut_relax``). Optional Anderson acceleration
(``solve(anderson=m)``) on the full state; optional Newton linearisation of the convection
(``newton=True``: exact Jacobian of the first-order part, verified by finite differences, but it
diverges together with the lagged second-order correction, so it is off by default). Steady state =
all changes at round-off; the pseudo-time and relaxation terms drop out.

Geometry. A rectangle on a tensor-product grid; internal obstacles (e.g. a backward step) are blocks of
``solid`` cells whose faces are no-slip walls (ghost values by linear extrapolation through the wall, so
unequal cell sizes across the wall are handled). Curved walls (hump, hill, airfoil, cylinder) need a
body-fitted extension and are not supported.

Discretisation.
  * Convection: first-order upwind implicit, plus a deferred correction to a second-order TVD
    face value (van Leer limiter on the gradient ratio, written for non-uniform spacing) for the
    momentum equations (``second_order=True``, default). At faces whose stencil leaves the
    one-cell ghost layer the correction is zero (first order next to boundaries). Turbulence
    scalars: first-order upwind (option ``turb_second_order`` adds the same correction).
  * Diffusion: central, conservative. The stress is the full (nu + nu_t)(du_i/dx_j + du_j/dx_i);
    the transpose part is lagged (explicit) and uses nu_t only, since with constant viscosity it
    vanishes identically by discrete continuity. The isotropic -2/3 k delta_ij part of the
    Boussinesq stress is absorbed into the pressure (p is the modified pressure).
  * Boundaries via a one-cell ghost ring whose cells mirror the adjacent interior cell. Each side
    carries a per-face kind: WALL (no slip, optional tangential speed), INLET (Dirichlet
    velocity and scalars), OUTLET (pressure p_out at the ghost centre, zero-gradient velocity
    and scalars), SYM (slip). Periodicity in x with an imposed body force is supported (fully
    developed channel).
  * Wall-resolved: no wall functions. Wall distance is the exact distance to the WALL faces.

Closures (pluggable). A closure object exposes
    names               transported scalars (tuple of str), e.g. ("nut",) or ("k", "w")
    init(sol)           -> dict of initial interior fields
    nut(sol, st, g)     -> interior eddy viscosity (g: velocity-gradient dict, see ``grads``)
    step(sol, st, g)    advances its scalars by one pseudo-time step (in place)
and may use ``Solver.scalar_step`` (implicit convection-diffusion-source operator with the
boundary map of each scalar) and ``Solver.wall_dist``. Provided: ``Laminar``, ``SA`` (standard
Spalart-Allmaras without trip, "SA-noft2" of the NASA TMR, with the TMR note-1(c) treatment of
negative S~) and ``KOmega2006`` (Wilcox 2006 with the constants of komega.py, cross diffusion and
the stress limiter C_lim = 7/8; the vortex-stretching factor f_beta = 1 in 2-D). Algebraic or
one/two-equation closures of this project (closures.py, sigma.py, klwidth.py) can be wrapped
the same way; none is implemented here.
"""
from __future__ import annotations

from contextlib import nullcontext as _nullctx
from dataclasses import dataclass, field

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla

from . import komega as _kw
from . import sa as _sa

WALL, INLET, OUTLET, SYM = 1, 2, 3, 4
UNK, FIX, REL, NONE = 0, 1, 2, 3


# --------------------------------------------------------------------------------------------
# grids
# --------------------------------------------------------------------------------------------
def geometric(a, b, n, ds):
    """n cells from a to b, first cell ds at a, growing geometrically (ds may be > uniform)."""
    from scipy.optimize import brentq
    L = b - a
    if abs(ds * n - L) < 1e-12 * abs(L):
        return np.linspace(a, b, n + 1)
    f = lambda r: ds * (r**n - 1) / (r - 1) - L
    hi = min(10.0, float(np.exp(300.0 / n)))
    r = brentq(f, 1 + 1e-12, hi) if ds * n < L else brentq(f, 0.1, 1 - 1e-12)
    x = a + ds * np.concatenate([[0.0], np.cumsum(r ** np.arange(n))])
    x[-1] = b
    return x


def two_sided(a, b, n, ds):
    """n cells (n even) on [a, b], clustered symmetrically at both ends with first cell ds."""
    h = geometric(a, 0.5 * (a + b), n // 2, ds)
    return np.concatenate([h, (a + b) - h[::-1][1:]])


@dataclass
class Side:
    """Boundary kinds per face of one side, with inlet / wall values per face."""
    kind: np.ndarray
    un: np.ndarray            # normal velocity (inlet), outward-independent: the u or v value
    ut: np.ndarray            # tangential velocity (inlet value or wall speed)
    scal: dict = field(default_factory=dict)   # inlet scalar values per face

    @staticmethod
    def uniform(n, kind, un=0.0, ut=0.0, **scal):
        return Side(np.full(n, kind, int), np.full(n, float(un)), np.full(n, float(ut)),
                    {k: np.full(n, float(v)) for k, v in scal.items()})


# --------------------------------------------------------------------------------------------
# node maps: every node of the extended arrays is UNK (index), FIX (value c0) or REL
# (c0 + c1 * unknown[idx]); built once.
# --------------------------------------------------------------------------------------------
class NodeMap:
    def __init__(self, shape):
        self.kind = np.full(shape, NONE, int)
        self.idx = np.full(shape, -1, int)
        self.c0 = np.zeros(shape)
        self.c1 = np.zeros(shape)
        self.n = 0

    def number(self):
        m = self.kind == UNK
        self.pos = np.argwhere(m)                 # (n, 2) positions of unknowns, C order
        self.n = len(self.pos)
        self.idx[m] = np.arange(self.n)

    def set_rel(self, i, j, partner, c0, c1):
        pi, pj = partner
        k = self.kind[pi, pj]
        if k == UNK:
            self.kind[i, j], self.idx[i, j], self.c0[i, j], self.c1[i, j] = REL, self.idx[pi, pj], c0, c1
        elif k == FIX:
            self.kind[i, j], self.c0[i, j] = FIX, c0 + c1 * self.c0[pi, pj]
        elif k == REL:
            self.kind[i, j], self.idx[i, j] = REL, self.idx[pi, pj]
            self.c0[i, j] = c0 + c1 * self.c0[pi, pj]
            self.c1[i, j] = c1 * self.c1[pi, pj]
        else:
            self.kind[i, j], self.c0[i, j] = FIX, c0

    def values(self, x):
        out = self.c0.copy()
        m = self.kind == UNK
        out[m] = x[self.idx[m]]
        r = self.kind == REL
        out[r] = self.c0[r] + self.c1[r] * x[self.idx[r]]
        return out


def _tvd(pU, pC, pD, xU, xC, xD, xf):
    """Limited (van Leer) face value on a non-uniform grid, upwind cell C, downwind D."""
    with np.errstate(divide="ignore", invalid="ignore"):
        gD = (pD - pC) / (xD - xC)
        gU = (pC - pU) / (xC - xU)
        r = np.where(np.abs(gD) > 1e-300, gU / gD, 0.0)
    psi = (r + np.abs(r)) / (1.0 + np.abs(r))
    out = pC + psi * gD * (xf - xC)
    return np.where(np.isfinite(out), out, pC)


# --------------------------------------------------------------------------------------------
# solver
# --------------------------------------------------------------------------------------------
class Solver:
    def __init__(self, xf, yf, nu, W=None, E=None, S=None, N=None, periodic_x=False,
                 fx=0.0, fy=0.0, p_out=0.0, closure=None, second_order=True,
                 turb_second_order=False, solid=None, nut_relax=1.0):
        self.xf, self.yf = np.asarray(xf, float), np.asarray(yf, float)
        nx, ny = len(xf) - 1, len(yf) - 1
        self.solid = np.zeros((nx, ny), bool) if solid is None else np.asarray(solid, bool)
        self.fluid_ext = np.zeros((nx + 2, ny + 2), bool)
        self.fluid_ext[1:-1, 1:-1] = ~self.solid
        self.solid_ext = np.zeros((nx + 2, ny + 2), bool)
        self.solid_ext[1:-1, 1:-1] = self.solid
        self.nx, self.ny, self.nu = nx, ny, float(nu)
        self.fx, self.fy, self.p_out = fx, fy, p_out
        self.periodic_x = periodic_x
        self.second_order, self.turb_second_order = second_order, turb_second_order
        dx, dy = np.diff(self.xf), np.diff(self.yf)
        self.dx, self.dy = dx, dy
        self.dxe = np.concatenate([[dx[0]], dx, [dx[-1]]])
        self.dye = np.concatenate([[dy[0]], dy, [dy[-1]]])
        if periodic_x:
            self.dxe[0], self.dxe[-1] = dx[-1], dx[0]
        self.xce = np.concatenate([[self.xf[0] - 0.5 * self.dxe[0]], 0.5 * (self.xf[1:] + self.xf[:-1]),
                                   [self.xf[-1] + 0.5 * self.dxe[-1]]])
        self.yce = np.concatenate([[self.yf[0] - 0.5 * self.dye[0]], 0.5 * (self.yf[1:] + self.yf[:-1]),
                                   [self.yf[-1] + 0.5 * self.dye[-1]]])
        if periodic_x:
            W = E = Side.uniform(ny, 0)
        self.sides = dict(W=W, E=E, S=S, N=N)
        self.closure = closure if closure is not None else Laminar()
        self._build_types()
        self._build_maps()
        self.wall_dist = self._wall_distance()
        self.u = np.zeros(self.mu.n)
        self.v = np.zeros(self.mv.n)
        self.p = np.zeros(self.mp.n)
        self.st = self.closure.init(self)
        self.nut = np.zeros((nx, ny))
        self.nut_relax = nut_relax    # under-relaxation of the eddy viscosity passed to momentum
        self.history = []
        # optional linear-solver hook f(A, rhs, x0, tag) -> x, tag "flow" or the scalar's NodeMap;
        # None (default) = direct SuperLU solve of every system (see rans2d_fast.install)
        self.linsolve = None
        # optional divergence guard of solve() (see solve(guard=...)); None (default) = off
        self.guard = None
        self.guard_events = []

    # ---------------- boundary types on the ghost ring ----------------
    def _build_types(self):
        nx, ny = self.nx, self.ny
        T = np.zeros((nx + 2, ny + 2), int)
        T[0, 1:-1] = self.sides["W"].kind
        T[-1, 1:-1] = self.sides["E"].kind
        T[1:-1, 0] = self.sides["S"].kind
        T[1:-1, -1] = self.sides["N"].kind
        T[0, 0] = T[0, -1] = T[-1, 0] = T[-1, -1] = -1
        self.T = T

    def _side_face(self, side, k):
        s = self.sides[side]
        return s.kind[k], s.un[k], s.ut[k]

    def _build_maps(self):
        nx, ny, per = self.nx, self.ny, self.periodic_x
        # ---- u: faces a = -1..nx+1 (stored at a+1), rows b = 0..ny+1
        mu = NodeMap((nx + 3, ny + 2))
        F = self.fluid_ext
        for b in range(1, ny + 1):
            for a in range(1, nx):
                if F[a, b] and F[a + 1, b]:
                    mu.kind[a + 1, b] = UNK
                elif F[a, b] or F[a + 1, b]:
                    mu.kind[a + 1, b] = FIX                  # fluid-solid face: no-slip, c0 = 0
            for a, side in ((0, "W"), (nx, "E")):
                if per:
                    if a == nx and F[nx, b] and F[1, b]:
                        mu.kind[a + 1, b] = UNK
                    elif a == nx and (F[nx, b] or F[1, b]):
                        mu.kind[a + 1, b] = FIX
                    continue
                if not F[1 if a == 0 else nx, b]:
                    mu.kind[a + 1, b] = FIX
                    continue
                kd, un, ut = self._side_face(side, b - 1)
                if kd == OUTLET:
                    mu.kind[a + 1, b] = UNK
                else:
                    mu.kind[a + 1, b], mu.c0[a + 1, b] = FIX, (un if kd == INLET else 0.0)
        mu.number()
        for b in range(1, ny + 1):
            if per:
                mu.set_rel(1, b, (nx + 1, b), 0.0, 1.0)          # face 0 == face nx
                mu.set_rel(0, b, (nx, b), 0.0, 1.0)              # face -1 == face nx-1
                mu.set_rel(nx + 2, b, (2, b), 0.0, 1.0)          # face nx+1 == face 1
            else:
                mu.set_rel(0, b, (1, b), 0.0, 1.0)
                mu.set_rel(nx + 2, b, (nx + 1, b), 0.0, 1.0)
        for b, side, inner in ((0, "S", 1), (ny + 1, "N", ny)):
            for ai in range(nx + 3):
                a = ai - 1
                cells = [c for c in (a, a + 1) if 1 <= c <= nx] or ([1] if a < 1 else [nx])
                kinds = [self.sides[side].kind[c - 1] for c in cells]
                uts = [self.sides[side].ut[c - 1] for c in cells]
                if per:
                    kinds = kinds if kinds else [WALL]
                if WALL in kinds:
                    uw = np.mean([u for k, u in zip(kinds, uts) if k == WALL])
                    mu.set_rel(ai, b, (ai, inner), 2.0 * uw, -1.0)
                elif INLET in kinds:
                    mu.kind[ai, b], mu.c0[ai, b] = FIX, np.mean(uts)
                else:
                    mu.set_rel(ai, b, (ai, inner), 0.0, 1.0)
        # u inside solid blocks: mirror of the fluid node across the horizontal wall
        yw = self.yf
        for ai, b in zip(*np.nonzero(mu.kind[:, 1:-1] == NONE)):
            b = b + 1
            for nb_, wall_y in ((b + 1, yw[b - 1 + 1] if b + 1 <= ny else None), (b - 1, yw[b - 1] if b - 1 >= 1 else None)):
                if wall_y is not None and mu.kind[ai, nb_] == UNK:
                    c1 = -abs(self.yce[b] - wall_y) / abs(self.yce[nb_] - wall_y)
                    mu.set_rel(ai, b, (ai, nb_), 0.0, c1)
                    break
            else:
                mu.kind[ai, b] = FIX
        self.mu = mu
        # ---- v: columns a = 0..nx+1, faces b = -1..ny+1 (stored at b+1)
        mv = NodeMap((nx + 2, ny + 3))
        for a in range(1, nx + 1):
            for b in range(1, ny):
                if F[a, b] and F[a, b + 1]:
                    mv.kind[a, b + 1] = UNK
                elif F[a, b] or F[a, b + 1]:
                    mv.kind[a, b + 1] = FIX
            for b, side in ((0, "S"), (ny, "N")):
                if not F[a, 1 if b == 0 else ny]:
                    mv.kind[a, b + 1] = FIX
                    continue
                kd, un, ut = self._side_face(side, a - 1)
                if kd == OUTLET:
                    mv.kind[a, b + 1] = UNK
                else:
                    mv.kind[a, b + 1], mv.c0[a, b + 1] = FIX, (un if kd == INLET else 0.0)
        mv.number()
        for a in range(1, nx + 1):
            mv.set_rel(a, 0, (a, 1), 0.0, 1.0)
            mv.set_rel(a, ny + 2, (a, ny + 1), 0.0, 1.0)
        for a, side, inner in ((0, "W", 1), (nx + 1, "E", nx)):
            for bi in range(ny + 3):
                if per:
                    src = nx if a == 0 else 1
                    mv.set_rel(a, bi, (src, bi), 0.0, 1.0)
                    continue
                b = bi - 1
                cells = [c for c in (b, b + 1) if 1 <= c <= ny] or ([1] if b < 1 else [ny])
                kinds = [self.sides[side].kind[c - 1] for c in cells]
                uts = [self.sides[side].ut[c - 1] for c in cells]
                if WALL in kinds:
                    vw = np.mean([u for k, u in zip(kinds, uts) if k == WALL])
                    mv.set_rel(a, bi, (inner, bi), 2.0 * vw, -1.0)
                elif INLET in kinds:
                    mv.kind[a, bi], mv.c0[a, bi] = FIX, np.mean([u for k, u in zip(kinds, uts) if k == INLET])
                else:
                    mv.set_rel(a, bi, (inner, bi), 0.0, 1.0)
        xw = self.xf
        for a, bi in zip(*np.nonzero(mv.kind[1:-1, :] == NONE)):
            a = a + 1
            for nb_, wall_x in ((a + 1, xw[a] if a + 1 <= nx else None), (a - 1, xw[a - 1] if a - 1 >= 1 else None)):
                if wall_x is not None and mv.kind[nb_, bi] == UNK:
                    c1 = -abs(self.xce[a] - wall_x) / abs(self.xce[nb_] - wall_x)
                    mv.set_rel(a, bi, (nb_, bi), 0.0, c1)
                    break
            else:
                mv.kind[a, bi] = FIX
        self.mv = mv
        # ---- p (cells)
        mp = NodeMap((nx + 2, ny + 2))
        mp.kind[1:-1, 1:-1] = np.where(self.solid, NONE, UNK)
        mp.number()
        T = self.T
        for a in range(nx + 2):
            for b in range(ny + 2):
                if mp.kind[a, b] == UNK:
                    continue
                if per and a in (0, nx + 1) and 1 <= b <= ny:
                    mp.set_rel(a, b, (nx if a == 0 else 1, b), 0.0, 1.0)
                elif T[a, b] == OUTLET:
                    mp.kind[a, b], mp.c0[a, b] = FIX, self.p_out
        self.mp = mp
        self.has_pfix = bool(np.any(mp.kind == FIX))
        self.smaps = {}

    def scalar_map(self, name, wall="zero"):
        """Boundary map of a cell-centred scalar. wall: 'zero' (Dirichlet 0 at the wall face) or
        'neumann'. Inlet ghosts take the inlet value given in Side.scal[name]."""
        key = (name, wall)
        if key in self.smaps:
            return self.smaps[key]
        nx, ny, per = self.nx, self.ny, self.periodic_x
        m = NodeMap((nx + 2, ny + 2))
        m.kind[1:-1, 1:-1] = UNK
        m.number()
        ring = []
        for b in range(1, ny + 1):
            ring += [(0, b, "W", b - 1, (1, b)), (nx + 1, b, "E", b - 1, (nx, b))]
        for a in range(1, nx + 1):
            ring += [(a, 0, "S", a - 1, (a, 1)), (a, ny + 1, "N", a - 1, (a, ny))]
        for a, b, side, k, inner in ring:
            if per and side in "WE":
                m.set_rel(a, b, (nx if a == 0 else 1, b), 0.0, 1.0)
                continue
            kd = self.sides[side].kind[k]
            if kd == WALL:
                m.set_rel(a, b, inner, 0.0, -1.0 if wall == "zero" else 1.0)
            elif kd == INLET:
                sc = self.sides[side].scal
                m.kind[a, b], m.c0[a, b] = FIX, (sc[name][k] if name in sc else 0.0)
            else:
                m.set_rel(a, b, inner, 0.0, 1.0)
        for a, b in ((0, 0), (0, ny + 1), (nx + 1, 0), (nx + 1, ny + 1)):
            ia, ib = (1 if a == 0 else nx), (1 if b == 0 else ny)
            m.set_rel(a, b, (ia, ib), 0.0, 1.0)
        self.smaps[key] = m
        return m

    def _wall_distance(self):
        segs = []
        xf, yf = self.xf, self.yf
        for side in "WESN":
            s = self.sides[side]
            for k, kd in enumerate(s.kind):
                if kd != WALL:
                    continue
                if side == "W":
                    segs.append((xf[0], yf[k], xf[0], yf[k + 1]))
                elif side == "E":
                    segs.append((xf[-1], yf[k], xf[-1], yf[k + 1]))
                elif side == "S":
                    segs.append((xf[k], yf[0], xf[k + 1], yf[0]))
                else:
                    segs.append((xf[k], yf[-1], xf[k + 1], yf[-1]))
        S_ = self.solid
        for i, j in zip(*np.nonzero(S_[:-1, :] != S_[1:, :])):          # vertical interfaces x = xf[i+1]
            segs.append((xf[i + 1], yf[j], xf[i + 1], yf[j + 1]))
        for i, j in zip(*np.nonzero(S_[:, :-1] != S_[:, 1:])):          # horizontal interfaces y = yf[j+1]
            segs.append((xf[i], yf[j + 1], xf[i + 1], yf[j + 1]))
        X, Y = np.meshgrid(self.xce[1:-1], self.yce[1:-1], indexing="ij")
        d = np.full(X.shape, np.inf)
        for x0, y0, x1, y1 in segs:
            tx, ty = x1 - x0, y1 - y0
            L2 = tx * tx + ty * ty
            t = np.clip(((X - x0) * tx + (Y - y0) * ty) / L2, 0.0, 1.0)
            d = np.minimum(d, np.hypot(X - x0 - t * tx, Y - y0 - t * ty))
        d[self.solid] = 1.0                # placeholder inside blocks (never used)
        return d

    # ---------------- fields on the extended grids ----------------
    def U(self):
        return self.mu.values(self.u)          # (nx+3, ny+2), face a at [a+1]

    def V(self):
        return self.mv.values(self.v)          # (nx+2, ny+3), face b at [:, b+1]

    def cell_ext(self, phi, m):
        return m.values(phi.ravel())

    def grads(self):
        """Velocity gradients at cell centres: dudx, dvdy, dudy, dvdx, vorticity magnitude,
        2 S_ij S_ij, and cell-centre velocities."""
        U, V = self.U(), self.V()
        nx, ny = self.nx, self.ny
        dudx = (U[2:nx + 2, 1:-1] - U[1:nx + 1, 1:-1]) / self.dx[:, None]
        dvdy = (V[1:-1, 2:ny + 2] - V[1:-1, 1:ny + 1]) / self.dy[None, :]
        # corners (a, b), a, b = 0..nx / 0..ny: top-right of cell (a, b)
        dyc = np.diff(self.yce)                          # ny+1
        dxc = np.diff(self.xce)                          # nx+1
        dudy_c = (U[1:nx + 2, 1:] - U[1:nx + 2, :-1]) / dyc[None, :]          # (nx+1, ny+1)
        dvdx_c = (V[1:, 1:ny + 2] - V[:-1, 1:ny + 2]) / dxc[:, None]          # (nx+1, ny+1)

        def avg(c):
            return 0.25 * (c[:-1, :-1] + c[1:, :-1] + c[:-1, 1:] + c[1:, 1:])
        dudy, dvdx = avg(dudy_c), avg(dvdx_c)
        vort = np.abs(avg(dvdx_c - dudy_c))
        s2 = 2.0 * (dudx**2 + dvdy**2) + avg((dudy_c + dvdx_c) ** 2)
        uc = 0.5 * (U[1:nx + 1, 1:-1] + U[2:nx + 2, 1:-1])
        vc = 0.5 * (V[1:-1, 1:ny + 1] + V[1:-1, 2:ny + 2])
        return dict(dudx=dudx, dvdy=dvdy, dudy=dudy, dvdx=dvdx, vort=vort, S2=s2, uc=uc, vc=vc)

    def face_fluxes(self):
        """Mass fluxes through cell faces: Fx (nx+1, ny) on x-faces, Fy (nx, ny+1) on y-faces."""
        U, V = self.U(), self.V()
        nx, ny = self.nx, self.ny
        Fx = U[1:nx + 2, 1:-1] * self.dy[None, :]
        Fy = V[1:-1, 1:ny + 2] * self.dx[:, None]
        return Fx, Fy

    # ---------------- momentum + continuity ----------------
    def _nu_ext(self):
        m = self.scalar_map("__nut__", wall="zero")
        return self.nu + m.values(self.nut.ravel())

    def assemble(self, cfl=np.inf, newton=False):
        nx, ny = self.nx, self.ny
        U, V = self.U(), self.V()
        nue = self._nu_ext()                                  # (nx+2, ny+2)
        nute = nue - self.nu
        P = self.mp.values(self.p)
        rows, cols, vals = [], [], []
        nu_, nv_, np_ = self.mu.n, self.mv.n, self.mp.n
        rhs = np.zeros(nu_ + nv_ + np_)
        diag_u = np.zeros(nu_)
        diag_v = np.zeros(nv_)

        def add(r, c, v):
            rows.append(r); cols.append(c); vals.append(v)

        jr, jc, jv = [], [], []

        def jac(m, row, I, J, coef, off):
            """Newton part: d(row)/d(node (I, J)) += coef (through the node map)."""
            k = m.kind[I, J]
            u = k == UNK
            jr.append(row[u]); jc.append(off + m.idx[I[u], J[u]]); jv.append(coef[u])
            r = k == REL
            jr.append(row[r]); jc.append(off + m.idx[I[r], J[r]]); jv.append(coef[r] * m.c1[I[r], J[r]])

        def nb(m, row, I, J, coef, off):
            """Neighbour (I, J) of field map m with coefficient coef moved to LHS as -coef."""
            k = m.kind[I, J]
            u = k == UNK
            add(row[u], off + m.idx[I[u], J[u]], -coef[u])
            r = k == REL
            add(row[r], off + m.idx[I[r], J[r]], -coef[r] * m.c1[I[r], J[r]])
            np.add.at(rhs, row[r], coef[r] * m.c0[I[r], J[r]])
            f = k == FIX
            np.add.at(rhs, row[f], coef[f] * m.c0[I[f], J[f]])

        def pterm(row, I, J, coef):
            k = self.mp.kind[I, J]
            u = k == UNK
            add(row[u], nu_ + nv_ + self.mp.idx[I[u], J[u]], coef[u])
            r = k == REL
            add(row[r], nu_ + nv_ + self.mp.idx[I[r], J[r]], coef[r] * self.mp.c1[I[r], J[r]])
            np.add.at(rhs, row[r], -coef[r] * self.mp.c0[I[r], J[r]])
            f = k == FIX
            np.add.at(rhs, row[f], -coef[f] * self.mp.c0[I[f], J[f]])

        # ===== u-momentum: node (ai, b), face a = ai-1 between ext cells a, a+1
        ai, b = self.mu.pos[:, 0], self.mu.pos[:, 1]
        a = ai - 1
        row = np.arange(nu_)
        dyb = self.dye[b]
        wx = 0.5 * (self.dxe[a] + self.dxe[a + 1])
        dE, dW = self.dxe[a + 1], self.dxe[a]
        dN = self.yce[b + 1] - self.yce[b]
        dS = self.yce[b] - self.yce[b - 1]
        uP, uE, uW, uN, uS = U[ai, b], U[ai + 1, b], U[ai - 1, b], U[ai, b + 1], U[ai, b - 1]
        Fe = 0.5 * (uP + uE) * dyb
        Fw = 0.5 * (uP + uW) * dyb
        Vb = V[:, 1:]          # V at face b -> index b+1; Vb[a, b] = face b (top of cell row b)
        Fn = 0.5 * (Vb[a, b] * self.dxe[a] + Vb[a + 1, b] * self.dxe[a + 1])
        Fs = 0.5 * (Vb[a, b - 1] * self.dxe[a] + Vb[a + 1, b - 1] * self.dxe[a + 1])
        nuE, nuW = nue[a + 1, b], nue[a, b]
        nuN = 0.25 * (nue[a, b] + nue[a + 1, b] + nue[a, b + 1] + nue[a + 1, b + 1])
        nuS = 0.25 * (nue[a, b] + nue[a + 1, b] + nue[a, b - 1] + nue[a + 1, b - 1])
        De, Dw, Dn, Ds = nuE * dyb / dE, nuW * dyb / dW, nuN * wx / dN, nuS * wx / dS
        aE, aW = De + np.maximum(-Fe, 0), Dw + np.maximum(Fw, 0)
        aN, aS = Dn + np.maximum(-Fn, 0), Ds + np.maximum(Fs, 0)
        aP = De + Dw + Dn + Ds + np.maximum(Fe, 0) + np.maximum(-Fw, 0) + np.maximum(Fn, 0) + np.maximum(-Fs, 0)
        vol = wx * dyb
        src = self.fx * vol
        # lagged transpose stress (nu_t only)
        ntE, ntW = nute[a + 1, b], nute[a, b]
        ntN = 0.25 * (nute[a, b] + nute[a + 1, b] + nute[a, b + 1] + nute[a + 1, b + 1])
        ntS = 0.25 * (nute[a, b] + nute[a + 1, b] + nute[a, b - 1] + nute[a + 1, b - 1])
        src = src + (ntE * (uE - uP) / dE - ntW * (uP - uW) / dW) * dyb \
            + ntN * (Vb[a + 1, b] - Vb[a, b]) - ntS * (Vb[a + 1, b - 1] - Vb[a, b - 1])
        if self.second_order:
            src = src - self._dc_u(U, ai, b, Fe, Fw, Fn, Fs)
        dt_inv = self._dtinv(cfl, np.abs(uP) / wx + np.abs(0.5 * (Vb[a, b] + Vb[a, b - 1])) / dyb
                             + 2 * nuN * (1 / wx**2 + 1 / dyb**2))
        aP = aP + vol * dt_inv
        src = src + vol * dt_inv * uP
        rhs[row] += src
        add(row, row, aP)
        diag_u[:] = aP
        nb(self.mu, row, ai + 1, b, aE, 0)
        nb(self.mu, row, ai - 1, b, aW, 0)
        nb(self.mu, row, ai, b + 1, aN, 0)
        nb(self.mu, row, ai, b - 1, aS, 0)
        if newton:
            pe_, pw_ = np.where(Fe >= 0, uP, uE), np.where(Fw >= 0, uW, uP)
            pn_, ps_ = np.where(Fn >= 0, uP, uN), np.where(Fs >= 0, uS, uP)
            for I, cf in ((ai, 0.5 * dyb * (pe_ - pw_)), (ai + 1, 0.5 * dyb * pe_), (ai - 1, -0.5 * dyb * pw_)):
                jac(self.mu, row, I, b, cf, 0)
            for I, J, cf in ((a, b + 1, 0.5 * self.dxe[a] * pn_), (a + 1, b + 1, 0.5 * self.dxe[a + 1] * pn_),
                             (a, b, -0.5 * self.dxe[a] * ps_), (a + 1, b, -0.5 * self.dxe[a + 1] * ps_)):
                jac(self.mv, row, I, J, cf, nu_)
        pterm(row, a + 1, b, dyb)
        pterm(row, a, b, -dyb)

        # ===== v-momentum: node (a, bi), face b = bi-1 between ext cells b, b+1
        a, bi = self.mv.pos[:, 0], self.mv.pos[:, 1]
        b = bi - 1
        row = nu_ + np.arange(nv_)
        dxa = self.dxe[a]
        wy = 0.5 * (self.dye[b] + self.dye[b + 1])
        dN, dS = self.dye[b + 1], self.dye[b]
        dE = self.xce[a + 1] - self.xce[a]
        dW = self.xce[a] - self.xce[a - 1]
        vP, vN, vS, vE, vW = V[a, bi], V[a, bi + 1], V[a, bi - 1], V[a + 1, bi], V[a - 1, bi]
        Fn = 0.5 * (vP + vN) * dxa
        Fs = 0.5 * (vP + vS) * dxa
        Ua = U[1:, :]          # Ua[a, b] = u-face a (east face of cell a)
        Fe = 0.5 * (Ua[a, b] * self.dye[b] + Ua[a, b + 1] * self.dye[b + 1])
        Fw = 0.5 * (Ua[a - 1, b] * self.dye[b] + Ua[a - 1, b + 1] * self.dye[b + 1])
        nuN, nuS = nue[a, b + 1], nue[a, b]
        nuE = 0.25 * (nue[a, b] + nue[a + 1, b] + nue[a, b + 1] + nue[a + 1, b + 1])
        nuW = 0.25 * (nue[a, b] + nue[a - 1, b] + nue[a, b + 1] + nue[a - 1, b + 1])
        Dn, Ds, De, Dw = nuN * dxa / dN, nuS * dxa / dS, nuE * wy / dE, nuW * wy / dW
        aE, aW = De + np.maximum(-Fe, 0), Dw + np.maximum(Fw, 0)
        aN, aS = Dn + np.maximum(-Fn, 0), Ds + np.maximum(Fs, 0)
        aP = De + Dw + Dn + Ds + np.maximum(Fe, 0) + np.maximum(-Fw, 0) + np.maximum(Fn, 0) + np.maximum(-Fs, 0)
        vol = dxa * wy
        src = self.fy * vol
        ntN, ntS = nute[a, b + 1], nute[a, b]
        ntE = 0.25 * (nute[a, b] + nute[a + 1, b] + nute[a, b + 1] + nute[a + 1, b + 1])
        ntW = 0.25 * (nute[a, b] + nute[a - 1, b] + nute[a, b + 1] + nute[a - 1, b + 1])
        src = src + (ntN * (vN - vP) / dN - ntS * (vP - vS) / dS) * dxa \
            + ntE * (Ua[a, b + 1] - Ua[a, b]) - ntW * (Ua[a - 1, b + 1] - Ua[a - 1, b])
        if self.second_order:
            src = src - self._dc_v(V, a, bi, Fe, Fw, Fn, Fs)
        dt_inv = self._dtinv(cfl, np.abs(vP) / wy + np.abs(0.5 * (Ua[a, b] + Ua[a - 1, b])) / dxa
                             + 2 * nuE * (1 / wy**2 + 1 / dxa**2))
        aP = aP + vol * dt_inv
        src = src + vol * dt_inv * vP
        rhs[row] += src
        add(row, row, aP)
        diag_v[:] = aP
        nb(self.mv, row, a + 1, bi, aE, nu_)
        nb(self.mv, row, a - 1, bi, aW, nu_)
        nb(self.mv, row, a, bi + 1, aN, nu_)
        nb(self.mv, row, a, bi - 1, aS, nu_)
        if newton:
            pn_, ps_ = np.where(Fn >= 0, vP, vN), np.where(Fs >= 0, vS, vP)
            pe_, pw_ = np.where(Fe >= 0, vP, vE), np.where(Fw >= 0, vW, vP)
            for J, cf in ((bi, 0.5 * dxa * (pn_ - ps_)), (bi + 1, 0.5 * dxa * pn_), (bi - 1, -0.5 * dxa * ps_)):
                jac(self.mv, row, a, J, cf, nu_)
            for I, J, cf in ((a + 1, b, 0.5 * self.dye[b] * pe_), (a + 1, b + 1, 0.5 * self.dye[b + 1] * pe_),
                             (a, b, -0.5 * self.dye[b] * pw_), (a, b + 1, -0.5 * self.dye[b + 1] * pw_)):
                jac(self.mu, row, I, J, cf, 0)
        pterm(row, a, b + 1, dxa)
        pterm(row, a, b, -dxa)

        # ===== continuity at cells (a, b)
        a, b = self.mp.pos[:, 0], self.mp.pos[:, 1]
        row = nu_ + nv_ + np.arange(np_)
        dyb, dxa = self.dye[b], self.dxe[a]
        crow_rhs = np.zeros(np_)

        def cterm(m, off, I, J, coef):
            k = m.kind[I, J]
            u = k == UNK
            add(row[u], off + m.idx[I[u], J[u]], coef[u])
            r = k == REL
            add(row[r], off + m.idx[I[r], J[r]], coef[r] * m.c1[I[r], J[r]])
            np.add.at(crow_rhs, np.flatnonzero(r), -coef[r] * m.c0[I[r], J[r]])
            f = k == FIX
            np.add.at(crow_rhs, np.flatnonzero(f), -coef[f] * m.c0[I[f], J[f]])

        cterm(self.mu, 0, a + 1, b, dyb)         # east face a  -> stored a+1
        cterm(self.mu, 0, a, b, -dyb)            # west face a-1 -> stored a
        cterm(self.mv, nu_, a, b + 1, dxa)
        cterm(self.mv, nu_, a, b, -dxa)
        rhs[row] = crow_rhs
        A = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                          shape=(len(rhs), len(rhs)))
        if newton:
            Jx = sp.csc_matrix((np.concatenate(jv), (np.concatenate(jr), np.concatenate(jc))), shape=A.shape)
            rhs = rhs + Jx @ np.concatenate([self.u, self.v, self.p])
            A = A + Jx
        if not self.has_pfix:                      # pressure level: replace cell 0's continuity
            A = A.tolil()
            r0 = nu_ + nv_
            A[r0, :] = 0.0
            A[r0, r0] = 1.0
            rhs[r0] = 0.0
            A = A.tocsc()
        return A, rhs

    def _dtinv(self, cfl, rate):
        if not np.isfinite(cfl):
            return np.zeros_like(rate)
        return rate / cfl

    def _dc_u(self, U, ai, b, Fe, Fw, Fn, Fs):
        """Deferred correction (TVD - upwind) net outflow for u-momentum CVs."""
        nxe = U.shape[0]
        xs = self.xf                                    # face a at xf[a]; stored index ai = a+1
        xa = np.concatenate([[self.xf[0] - self.dxe[0]], self.xf, [self.xf[-1] + self.dxe[-1]]])  # by ai
        corr = np.zeros(len(ai))
        # x-direction: east face (between ai, ai+1) and west face (ai-1, ai)
        for F, i0, i1, sgn in ((Fe, ai, ai + 1, 1.0), (Fw, ai - 1, ai, -1.0)):
            pos = F >= 0
            iC = np.where(pos, i0, i1); iD = np.where(pos, i1, i0); iU = np.where(pos, i0 - 1, i1 + 1)
            ok = (iU >= 0) & (iU < nxe)
            iUc = np.clip(iU, 0, nxe - 1)
            xfce = 0.5 * (xa[i0] + xa[i1])
            ho = _tvd(U[iUc, b], U[iC, b], U[iD, b], xa[iUc], xa[iC], xa[iD], xfce)
            corr += sgn * np.where(ok, F * (ho - U[iC, b]), 0.0)
        ye = self.yce
        nye = U.shape[1]
        for F, j0, j1, sgn in ((Fn, b, b + 1, 1.0), (Fs, b - 1, b, -1.0)):
            pos = F >= 0
            jC = np.where(pos, j0, j1); jD = np.where(pos, j1, j0); jU = np.where(pos, j0 - 1, j1 + 1)
            ok = (jU >= 0) & (jU < nye)
            jUc = np.clip(jU, 0, nye - 1)
            yfc = self.yf[np.clip(j0, 0, len(self.yf) - 1)]
            ho = _tvd(U[ai, jUc], U[ai, jC], U[ai, jD], ye[jUc], ye[jC], ye[jD], yfc)
            corr += sgn * np.where(ok, F * (ho - U[ai, jC]), 0.0)
        return corr

    def _dc_v(self, V, a, bi, Fe, Fw, Fn, Fs):
        nye = V.shape[1]
        ya = np.concatenate([[self.yf[0] - self.dye[0]], self.yf, [self.yf[-1] + self.dye[-1]]])
        corr = np.zeros(len(a))
        for F, j0, j1, sgn in ((Fn, bi, bi + 1, 1.0), (Fs, bi - 1, bi, -1.0)):
            pos = F >= 0
            jC = np.where(pos, j0, j1); jD = np.where(pos, j1, j0); jU = np.where(pos, j0 - 1, j1 + 1)
            ok = (jU >= 0) & (jU < nye)
            jUc = np.clip(jU, 0, nye - 1)
            yfc = 0.5 * (ya[j0] + ya[j1])
            ho = _tvd(V[a, jUc], V[a, jC], V[a, jD], ya[jUc], ya[jC], ya[jD], yfc)
            corr += sgn * np.where(ok, F * (ho - V[a, jC]), 0.0)
        xe = self.xce
        nxe = V.shape[0]
        for F, i0, i1, sgn in ((Fe, a, a + 1, 1.0), (Fw, a - 1, a, -1.0)):
            pos = F >= 0
            iC = np.where(pos, i0, i1); iD = np.where(pos, i1, i0); iU = np.where(pos, i0 - 1, i1 + 1)
            ok = (iU >= 0) & (iU < nxe) & (i0 >= 0) & (i1 < nxe)
            iUc = np.clip(iU, 0, nxe - 1)
            xfc = self.xf[np.clip(i0, 0, len(self.xf) - 1)]
            ho = _tvd(V[iUc, bi], V[iC, bi], V[iD, bi], xe[iUc], xe[iC], xe[iD], xfc)
            corr += sgn * np.where(ok, F * (ho - V[iC, bi]), 0.0)
        return corr

    # ---------------- generic scalar transport (for closures) ----------------
    def scalar_step(self, phi, m, gam, Su, Sp, dt_inv, fixed=None, second_order=None, wall="zero",
                    solid_value=0.0):
        """One implicit step of  d(phi)/dtau + div(F phi) - div(gam grad phi) = Su - Sp*phi
        (per unit volume; Sp >= 0). gam: interior diffusivity (nx, ny), faces by arithmetic
        mean with the ghost values from map m (ghost diffusivity copied from the interior).
        fixed: (mask, values) cells held at a value. Solid cells are held at solid_value, and a solid
        neighbour acts as a wall ('zero': Dirichlet 0 at the face, 'neumann': zero flux). Returns
        the new interior field."""
        nx, ny = self.nx, self.ny
        Fx, Fy = self.face_fluxes()
        vol = self.dx[:, None] * self.dy[None, :]
        ge = np.pad(gam, 1, mode="edge")
        gx = 0.5 * (ge[:-1, 1:-1] + ge[1:, 1:-1])                   # (nx+1, ny)
        gy = 0.5 * (ge[1:-1, :-1] + ge[1:-1, 1:])                   # (nx, ny+1)
        Dx = gx * self.dy[None, :] / np.diff(self.xce)[:, None]
        Dy = gy * self.dx[:, None] / np.diff(self.yce)[None, :]
        aE = Dx[1:, :] + np.maximum(-Fx[1:, :], 0)
        aW = Dx[:-1, :] + np.maximum(Fx[:-1, :], 0)
        aN = Dy[:, 1:] + np.maximum(-Fy[:, 1:], 0)
        aS = Dy[:, :-1] + np.maximum(Fy[:, :-1], 0)
        aP = (Dx[1:, :] + Dx[:-1, :] + Dy[:, 1:] + Dy[:, :-1] + np.maximum(Fx[1:, :], 0)
              + np.maximum(-Fx[:-1, :], 0) + np.maximum(Fy[:, 1:], 0) + np.maximum(-Fy[:, :-1], 0))
        aP = aP + (Sp + dt_inv) * vol
        b = (Su + dt_inv * phi) * vol
        so = self.turb_second_order if second_order is None else second_order
        if so:
            b = b - self._dc_scalar(m.values(phi.ravel()), Fx, Fy)
        A_rows, A_cols, A_vals = [], [], []
        n = nx * ny
        idx = np.arange(n).reshape(nx, ny)
        A_rows.append(idx.ravel()); A_cols.append(idx.ravel()); A_vals.append(aP.ravel())
        rhs = b.ravel().copy()
        I, J = np.meshgrid(np.arange(1, nx + 1), np.arange(1, ny + 1), indexing="ij")
        for coef, di, dj in ((aE, 1, 0), (aW, -1, 0), (aN, 0, 1), (aS, 0, -1)):
            Ii, Jj = (I + di).ravel(), (J + dj).ravel()
            c = coef.ravel()
            k = m.kind[Ii, Jj].copy()
            r = idx.ravel()
            sw = self.solid_ext[Ii, Jj]
            if np.any(sw):
                # solid neighbour: ghost = c1 * phi_P with the wall between the two centres
                Ip, Jp = I.ravel()[sw], J.ravel()[sw]
                if di:
                    xw = np.where(di > 0, self.xf[Ip], self.xf[Ip - 1])
                    rat = np.abs(self.xce[Ii[sw]] - xw) / np.abs(self.xce[Ip] - xw)
                else:
                    yw_ = self.yf[Jp] if dj > 0 else self.yf[Jp - 1]
                    rat = np.abs(self.yce[Jj[sw]] - yw_) / np.abs(self.yce[Jp] - yw_)
                c1s = -rat if wall == "zero" else np.ones_like(rat)
                A_rows.append(r[sw]); A_cols.append(r[sw]); A_vals.append(-c[sw] * c1s)
                k[sw] = NONE
            su = k == UNK
            A_rows.append(r[su]); A_cols.append(m.idx[Ii[su], Jj[su]]); A_vals.append(-c[su])
            sr = k == REL
            A_rows.append(r[sr]); A_cols.append(m.idx[Ii[sr], Jj[sr]]); A_vals.append(-c[sr] * m.c1[Ii[sr], Jj[sr]])
            sel = (k == REL) | (k == FIX)
            rhs[r[sel]] += c[sel] * m.c0[Ii[sel], Jj[sel]]
        A = sp.csr_matrix((np.concatenate(A_vals), (np.concatenate(A_rows), np.concatenate(A_cols))), shape=(n, n))
        if fixed is not None or np.any(self.solid):
            if fixed is None:
                mask, val = self.solid, np.full((nx, ny), solid_value)
            else:
                mask = fixed[0] | self.solid
                val = np.where(self.solid, solid_value, fixed[1])
            fi = idx[mask]
            D = np.ones(n); D[fi] = 0.0
            A = sp.diags(D) @ A + sp.csr_matrix((np.ones(len(fi)), (fi, fi)), shape=(n, n))
            rhs[fi] = val[mask]
        if self.linsolve is not None:
            return self.linsolve(A, rhs, phi.ravel(), m).reshape(nx, ny)
        return spla.spsolve(A.tocsc(), rhs).reshape(nx, ny)

    def _dc_scalar(self, pe, Fx, Fy):
        nx, ny = self.nx, self.ny
        corr = np.zeros((nx, ny))
        xe, ye = self.xce, self.yce
        # vectorised over x-faces
        I = np.arange(nx + 1)[:, None]; J = np.arange(1, ny + 1)[None, :]
        F = Fx
        pos = F >= 0
        iC = np.where(pos, I, I + 1); iD = np.where(pos, I + 1, I); iU = np.where(pos, I - 1, I + 2)
        ok = (iU >= 0) & (iU <= nx + 1)
        iUc = np.clip(iU, 0, nx + 1)
        Jb = np.broadcast_to(J, F.shape)
        ho = _tvd(pe[iUc, Jb], pe[iC, Jb], pe[iD, Jb], xe[iUc], xe[iC], xe[iD], self.xf[I] + 0 * Jb)
        fl = np.where(ok, F * (ho - pe[iC, Jb]), 0.0)
        corr += fl[1:, :] - fl[:-1, :]
        I = np.arange(1, nx + 1)[:, None]; J = np.arange(ny + 1)[None, :]
        F = Fy
        pos = F >= 0
        jC = np.where(pos, J, J + 1); jD = np.where(pos, J + 1, J); jU = np.where(pos, J - 1, J + 2)
        ok = (jU >= 0) & (jU <= ny + 1)
        jUc = np.clip(jU, 0, ny + 1)
        Ib = np.broadcast_to(I, F.shape)
        ho = _tvd(pe[Ib, jUc], pe[Ib, jC], pe[Ib, jD], ye[jUc], ye[jC], ye[jD], self.yf[J] + 0 * Ib)
        fl = np.where(ok, F * (ho - pe[Ib, jC]), 0.0)
        corr += fl[:, 1:] - fl[:, :-1]
        return corr

    # ---------------- driver ----------------
    def iterate(self, cfl=np.inf, relax=1.0, newton=False):
        A, rhs = self.assemble(cfl, newton)
        if self.linsolve is None:
            x = spla.spsolve(A, rhs)
        else:
            x = self.linsolve(A, rhs, np.concatenate([self.u, self.v, self.p]), "flow")
        nu_, nv_ = self.mu.n, self.mv.n
        un, vn, pn = x[:nu_], x[nu_:nu_ + nv_], x[nu_ + nv_:]
        du = np.max(np.abs(un - self.u)) if nu_ else 0.0
        dv = np.max(np.abs(vn - self.v)) if nv_ else 0.0
        self.u = self.u + relax * (un - self.u)
        self.v = self.v + relax * (vn - self.v)
        self.p = self.p + relax * (pn - self.p)
        g = self.grads()
        dturb = self.closure.step(self, self.st, g) if self.closure.names else 0.0
        g = self.grads()
        new = self.closure.nut(self, self.st, g)
        new[self.solid] = 0.0
        self.nut = self.nut + self.nut_relax * (new - self.nut)
        return max(du, dv), dturb

    def get_state(self):
        return np.concatenate([self.u, self.v, self.p] + [self.st[k].ravel() for k in self.closure.names])

    def set_state(self, X):
        n1, n2, n3 = self.mu.n, self.mu.n + self.mv.n, self.mu.n + self.mv.n + self.mp.n
        self.u, self.v, self.p = X[:n1].copy(), X[n1:n2].copy(), X[n2:n3].copy()
        m = self.nx * self.ny
        for i, k in enumerate(self.closure.names):
            self.st[k] = np.maximum(X[n3 + i * m:n3 + (i + 1) * m].reshape(self.nx, self.ny), 1e-20 if k == "k" else (1e-12 if k == "w" else 0.0))
        self.nut = self.closure.nut(self, self.st, self.grads())
        self.nut[self.solid] = 0.0

    def solve(self, iters=500, tol=1e-9, cfl=np.inf, relax=1.0, verbose=False, monitor=None,
              min_iters=3, anderson=0, anderson_start=0, newton=False, guard=None, ckpt=None):
        """Outer iterations until the max velocity change (relative to the max speed) and the
        closure's relative change are both below tol. cfl may be a callable of the iteration.
        anderson=m > 0 applies Anderson acceleration (depth m) to the fixed-point map of one
        outer iteration on the full state (u, v, p, turbulence scalars), from anderson_start.

        guard (default None: the attribute self.guard, itself None = off): divergence guard, a dict with
        'ratio' (default 100) and 'restarts' (default 5). The 2-norm of the fixed-point residual F = G(X) - X
        on the full state is compared with its smallest value so far; when it is not finite or exceeds
        'ratio' times that minimum, the state is reset to the iterate that gave the minimum, the Anderson
        history is cleared and the iteration continues (an event is appended to self.guard_events). After
        'restarts' resets, or a non-finite state with no finite iterate to return to, FloatingPointError is
        raised instead of returning a diverged state. The guard only reads the iterates: a run in which it
        never fires is bit-identical to the same run with guard off.

        ckpt (default None: unchanged code path): checkpoint hook for exact resume (turbmom.rans2d_ckpt). enter()
        returns None or (it0, Xh, Fh) to continue an interrupted solve at outer iteration it0 with that Anderson
        history; tick(solver, it, Xh, Fh) is called at the top of every later iteration and may save them. It only
        reads the iterates. Not combined with the guard."""
        Xh, Fh = [], []
        gd = self.guard if guard is None else guard
        if gd is not None:
            gd = dict(dict(ratio=100.0, restarts=5), **(gd if isinstance(gd, dict) else {}))
            g_best, g_X, g_n = np.inf, None, 0
        it0 = 0
        if ckpt is not None:
            if gd is not None:
                raise ValueError("ckpt is not combined with the divergence guard")
            r = ckpt.enter(self)
            if r is not None:
                it0, Xh, Fh = r
        for it in range(it0, iters):
            if ckpt is not None and it > it0:
                ckpt.tick(self, it, Xh, Fh)
            c = cfl(it) if callable(cfl) else cfl
            X0 = self.get_state() if (anderson or gd is not None) else None
            nwt = newton(it) if callable(newton) else newton
            failed = False
            with np.errstate(all="ignore") if gd is not None else _nullctx():
                try:
                    dvel, dturb = self.iterate(c, relax, nwt)
                except FloatingPointError:       # a linear solver refused a non-finite system
                    if gd is None:
                        raise
                    failed, dvel, dturb = True, np.inf, np.inf
            reset = False
            if gd is not None:
                F = self.get_state() - X0
                rn = float(np.linalg.norm(F)) if (not failed and np.all(np.isfinite(F))) else np.inf
                if rn < g_best:
                    g_best, g_X = rn, X0
                elif not rn <= gd["ratio"] * g_best:
                    g_n += 1
                    self.guard_events.append(dict(it=it, residual=rn, best=g_best))
                    if g_X is None or g_n > gd["restarts"]:
                        raise FloatingPointError(
                            f"rans2d.solve diverged at outer iteration {it}: fixed-point residual {rn:.3e} vs "
                            f"smallest {g_best:.3e} ({g_n} guard resets)")
                    self.set_state(g_X)
                    Xh, Fh = [], []
                    reset = True
            if anderson and it >= anderson_start and not reset:
                G = self.get_state()
                F = G - X0
                Xh.append(G); Fh.append(F)
                if len(Fh) > anderson + 1:
                    Xh.pop(0); Fh.pop(0)
                if len(Fh) > 1 and np.all(np.isfinite(F)):
                    dF = np.stack([Fh[i + 1] - Fh[i] for i in range(len(Fh) - 1)], 1)
                    dG = np.stack([Xh[i + 1] - Xh[i] for i in range(len(Xh) - 1)], 1)
                    try:
                        gam = np.linalg.lstsq(dF, F, rcond=None)[0]
                        self.set_state(G - dG @ gam)
                    except np.linalg.LinAlgError:
                        Xh, Fh = [], []
            vmax = max(np.max(np.abs(self.u)) if self.mu.n else 0, np.max(np.abs(self.v)) if self.mv.n else 0, 1e-30)
            res = (dvel / vmax, dturb)
            self.history.append(res)
            if monitor is not None:
                monitor(self, it, res)
            if verbose and (it % verbose == 0):
                import sys
                print(f"  it {it:5d}  dvel {res[0]:.3e}  dturb {res[1]:.3e}", file=sys.stderr, flush=True)
            if it >= min_iters and res[0] < tol and res[1] < tol and not reset:
                return it + 1
        return iters

    # ---------------- post-processing ----------------
    def wall_shear(self, side="S"):
        """Wall shear stress tau_w/rho = nu du_t/dn along a side (per face, sign: along +x or +y
        for S/N, +y for W/E)."""
        U, V = self.U(), self.V()
        nx, ny = self.nx, self.ny
        if side == "S":
            ut = 0.5 * (U[1:nx + 1, 1] + U[2:nx + 2, 1])
            return self.nu * (ut - self.sides["S"].ut) / (0.5 * self.dy[0])
        if side == "N":
            ut = 0.5 * (U[1:nx + 1, ny] + U[2:nx + 2, ny])
            return self.nu * (ut - self.sides["N"].ut) / (0.5 * self.dy[-1])
        raise NotImplementedError

    def cell_u(self):
        U = self.U()
        return 0.5 * (U[1:self.nx + 1, 1:-1] + U[2:self.nx + 2, 1:-1])


# --------------------------------------------------------------------------------------------
# closures
# --------------------------------------------------------------------------------------------
class Laminar:
    names = ()

    def init(self, sol):
        return {}

    def nut(self, sol, st, g):
        return np.zeros((sol.nx, sol.ny))

    def step(self, sol, st, g):
        return 0.0


class SA:
    """Spalart-Allmaras, standard constants of sa.py, no ft2 (NASA TMR 'SA-noft2'), with the TMR
    note-1(c) modification for negative S~ (clip='tmr') or the 0.3*Omega clip of sa.py
    (clip='sa1d'). nu~ = 0 at walls; inlet value from Side.scal['nut']."""
    names = ("nut",)

    def __init__(self, cfl=5.0, clip="tmr", nut_init=3.0):
        self.cfl, self.clip, self.nut_init = cfl, clip, nut_init

    def init(self, sol):
        return dict(nut=np.full((sol.nx, sol.ny), self.nut_init * sol.nu))

    def _terms(self, sol, nt, g):
        nu = sol.nu
        d = np.maximum(sol.wall_dist, 1e-30)
        chi = nt / nu
        fv1 = _sa._fv1(chi)
        fv2 = 1 - chi / (1 + chi * fv1)
        Om = g["vort"]
        Sbar = nt * fv2 / (_sa.KAP**2 * d**2)
        if self.clip == "tmr":
            c2, c3 = 0.7, 0.9
            with np.errstate(divide="ignore", invalid="ignore"):
                alt = Om + Om * (c2**2 * Om + c3 * Sbar) / ((c3 - 2 * c2) * Om - Sbar)
            St = np.where(Sbar >= -c2 * Om, Om + Sbar, alt)
        else:
            St = np.maximum(Om + Sbar, 0.3 * Om)
        St = np.maximum(St, 1e-16)
        r = np.minimum(nt / (St * _sa.KAP**2 * d**2), 10.0)
        gg = r + _sa.CW2 * (r**6 - r)
        fw = gg * ((1 + _sa.CW3**6) / (gg**6 + _sa.CW3**6)) ** (1 / 6)
        return St, fw, d

    def nut(self, sol, st, g):
        nt = st["nut"]
        return nt * _sa._fv1(nt / sol.nu)

    def step(self, sol, st, g):
        nt = st["nut"]
        m = sol.scalar_map("nut", wall="zero")
        St, fw, d = self._terms(sol, nt, g)
        P = _sa.CB1 * St * nt
        Dcoef = _sa.CW1 * fw * nt / d**2
        # cb2/sigma |grad nu~|^2 (explicit), gradients from ghost-extended field
        pe = m.values(nt.ravel())
        gx = (pe[2:, 1:-1] - pe[:-2, 1:-1]) / (sol.xce[2:] - sol.xce[:-2])[:, None]
        gy = (pe[1:-1, 2:] - pe[1:-1, :-2]) / (sol.yce[2:] - sol.yce[:-2])[None, :]
        C = _sa.CB2 / _sa.SIG * (gx**2 + gy**2)
        gam = (sol.nu + nt) / _sa.SIG
        rate = St + np.abs(g["uc"]) / sol.dx[:, None] + np.abs(g["vc"]) / sol.dy[None, :] + 1e-12
        # destruction Dcoef*nt (Dcoef ~ nt) linearised: 2 Dcoef nt - Dcoef nt0
        new = sol.scalar_step(nt, m, gam, P + C + Dcoef * nt, 2.0 * Dcoef, rate / self.cfl)
        new = np.maximum(new, 0.0)
        ch = float(np.max(np.abs(new - nt)) / max(np.max(np.abs(new)), 1e-300))
        st["nut"] = new
        return ch


class KOmega2006:
    """Wilcox (2006) k-omega with the constants of komega.W06, cross diffusion
    sigma_d/omega max(grad k . grad omega, 0), and the stress limiter (C_lim = 7/8; limiter=False
    reproduces komega.py). Walls: k = 0; omega = 6 nu/(beta d^2) held in the wall-adjacent cells
    (Wilcox's smooth-wall value, as komega.py imposes at its first node). Inlet values from
    Side.scal['k'], ['w']."""
    names = ("k", "w")

    def __init__(self, cfl=5.0, limiter=True, k_init=1e-4, w_init=1.0):
        self.c = _kw.W06
        self.cfl, self.limiter, self.k_init, self.w_init = cfl, limiter, k_init, w_init

    def init(self, sol):
        self._wall_cells(sol)
        return dict(k=np.full((sol.nx, sol.ny), self.k_init), w=np.full((sol.nx, sol.ny), self.w_init))

    def _wall_cells(self, sol):
        nx, ny = sol.nx, sol.ny
        mask = np.zeros((nx, ny), bool)
        if sol.sides["S"] is not None:
            mask[:, 0] |= sol.sides["S"].kind == WALL
            mask[:, -1] |= sol.sides["N"].kind == WALL
        if not sol.periodic_x:
            mask[0, :] |= sol.sides["W"].kind == WALL
            mask[-1, :] |= sol.sides["E"].kind == WALL
        Sd = sol.solid
        mask[:-1, :] |= Sd[1:, :]; mask[1:, :] |= Sd[:-1, :]
        mask[:, :-1] |= Sd[:, 1:]; mask[:, 1:] |= Sd[:, :-1]
        self.mask = mask & ~Sd
        self.wwall = 6.0 * sol.nu / (self.c["b"] * np.maximum(sol.wall_dist, 1e-30) ** 2)

    def nut(self, sol, st, g):
        k, w = st["k"], st["w"]
        if self.limiter:
            w = np.maximum(w, 7.0 / 8.0 * np.sqrt(np.maximum(g["S2"], 0.0) / self.c["bs"]))
        return k / w

    def step(self, sol, st, g):
        c = self.c
        k, w = st["k"], st["w"]
        nut = self.nut(sol, st, g)
        Pk = nut * g["S2"]
        rate = c["bs"] * w + np.sqrt(g["S2"]) + np.abs(g["uc"]) / sol.dx[:, None] + np.abs(g["vc"]) / sol.dy[None, :]
        mk = sol.scalar_map("k", wall="zero")
        mw = sol.scalar_map("w", wall="neumann")
        kn = sol.scalar_step(k, mk, sol.nu + c["ss"] * k / w, Pk, c["bs"] * w, rate / self.cfl)
        kn = np.maximum(kn, 1e-20)
        ke, we = mk.values(kn.ravel()), mw.values(w.ravel())
        gkx = (ke[2:, 1:-1] - ke[:-2, 1:-1]) / (sol.xce[2:] - sol.xce[:-2])[:, None]
        gky = (ke[1:-1, 2:] - ke[1:-1, :-2]) / (sol.yce[2:] - sol.yce[:-2])[None, :]
        gwx = (we[2:, 1:-1] - we[:-2, 1:-1]) / (sol.xce[2:] - sol.xce[:-2])[:, None]
        gwy = (we[1:-1, 2:] - we[1:-1, :-2]) / (sol.yce[2:] - sol.yce[:-2])[None, :]
        cd = c["sd"] / w * np.maximum(gkx * gwx + gky * gwy, 0.0)
        Pw = c["a"] * w / np.maximum(k, 1e-30) * Pk
        wn = sol.scalar_step(w, mw, sol.nu + c["s"] * kn / w, Pw + cd, c["b"] * w, rate / self.cfl,
                             fixed=(self.mask, self.wwall), wall="neumann", solid_value=1.0)
        wn = np.maximum(wn, 1e-12)
        ch = max(float(np.max(np.abs(kn - k)) / np.max(kn)), float(np.max(np.abs(wn - w) / wn)))
        st["k"], st["w"] = kn, wn
        return ch


class PT2:
    """principle-pt2 (derivation D87, rule version `principle-pt2`, frozen set `principle-c1`): the mixing length l from
    the field operator `turbmom.pt2` evaluated on the cell-centre state, nu_t = l^2 |S| with |S| = sqrt(2 S:S).
    Nothing is transported: the state `st["l"]` is the length itself, refreshed every `update_every` outer iterations
    (route (a) of the SU2 port plan: l is a frozen field between refreshes) and relaxed by `relax`; `step` returns the
    relative change of l at a refresh (0 otherwise), so `solve`'s stop test sees it.

    The operator's inputs come from the solver: nodal data on the extended tensor grid (cell centres, plus the wall
    faces as nodes: no-slip velocity, the wall shear from the one-sided difference, f extrapolated), A from the cell
    centres' own gradients (`grads`), f = (U.grad)U + grad p - (fx, fy) (the solver's body force). Boundary types:
    WALL -> 'wall'; INLET/OUTLET -> 'stream' (D87 section 12.5: a declared dependence on where the domain is cut);
    periodic x -> 'periodic'; SYM is not mapped (pass `sides` explicitly if a case needs it).
    Not a transported closure: defaults of the solver and of the other closures are untouched (this class is new)."""
    names = ("l",)

    def __init__(self, update_every=10, relax=1.0, sampler="mesh", sides=None, gstar=None):
        self.update_every, self.relax, self.sampler, self.sides_override, self.gstar = update_every, relax, sampler, sides, gstar
        self._calls = 0
        self.last = None

    def init(self, sol):
        return dict(l=np.zeros((sol.nx, sol.ny)))

    def nut(self, sol, st, g):
        return st["l"] ** 2 * np.sqrt(np.maximum(g["S2"], 0.0))

    def _field(self, sol, g):
        from . import pt2
        nx, ny = sol.nx, sol.ny
        xc = 0.5 * (sol.xf[1:] + sol.xf[:-1]); yc = 0.5 * (sol.yf[1:] + sol.yf[:-1])
        per = sol.periodic_x
        Lx = sol.xf[-1] - sol.xf[0]
        xs = np.concatenate([xc, [xc[0] + Lx]]) if per else xc
        ys = np.concatenate([[sol.yf[0]], yc, [sol.yf[-1]]])
        pe = sol.cell_ext(sol.p, sol.mp)
        dpx = (pe[2:, 1:-1] - pe[:-2, 1:-1]) / (sol.xce[2:] - sol.xce[:-2])[:, None]
        dpy = (pe[1:-1, 2:] - pe[1:-1, :-2]) / (sol.yce[2:] - sol.yce[:-2])[None, :]
        uc, vc = g["uc"], g["vc"]
        arrs = dict(U=uc, V=vc, Ux=g["dudx"], Uy=g["dudy"], Vx=g["dvdx"], Vy=g["dvdy"],
                    fx=uc * g["dudx"] + vc * g["dudy"] + dpx - sol.fx, fy=uc * g["dvdx"] + vc * g["dvdy"] + dpy - sol.fy)
        full = {}
        for k, a in arrs.items():
            w = np.empty((nx, ny + 2)); w[:, 1:-1] = a
            full[k] = w
        for row, (side, nb, nb2) in ((0, ("S", 1, 2)), (ny + 1, ("N", ny, ny - 1))):
            sd = sol.sides[side]
            ut = np.where(sd.kind == WALL, sd.ut, 0.0)
            ycs = (sol.yf[0] if row == 0 else sol.yf[-1])
            for k in ("U", "V", "Ux", "Uy", "Vx", "Vy"):
                full[k][:, row] = 0.0
            full["U"][:, row] = ut
            full["Uy"][:, row] = (full["U"][:, nb] - ut) / (yc[nb - 1] - ycs)
            for k in ("fx", "fy"):                              # linear extrapolation of f to the wall face
                a1, a2 = full[k][:, nb], full[k][:, nb2]
                y1, y2 = yc[nb - 1], yc[nb2 - 1]
                full[k][:, row] = a1 + (a1 - a2) * (ycs - y1) / (y1 - y2)
        if per:
            full = {k: np.concatenate([a, a[:1]], axis=0) for k, a in full.items()}
        kind = lambda s: {WALL: "wall", INLET: "stream", OUTLET: "stream"}.get(int(sol.sides[s].kind[0]))   # noqa: E731
        sides = dict(left="periodic" if per else kind("W"), right="periodic" if per else kind("E"),
                     bottom=kind("S"), top=kind("N"))
        if self.sides_override:
            sides.update(self.sides_override)
        if None in sides.values():
            raise NotImplementedError("PT2 maps WALL, INLET, OUTLET and periodic sides only; pass sides=")
        walls = []
        xa, xb = (sol.xf[0] - Lx, sol.xf[-1] + Lx) if per else (sol.xf[0], sol.xf[-1])
        if sides["bottom"] == "wall":
            walls.append([(xa, sol.yf[0]), (xb, sol.yf[0])])
        if sides["top"] == "wall":
            walls.append([(xa, sol.yf[-1]), (xb, sol.yf[-1])])
        F = pt2.Field(xs, ys, full["U"], full["V"], full["Ux"], full["Uy"], full["Vx"], full["Vy"], full["fx"],
                      full["fy"], sol.nu, sides, walls, sampler=self.sampler)
        return F

    def step(self, sol, st, g):
        self._calls += 1
        if (self._calls - 1) % self.update_every:
            return getattr(self, "_change", 1.0)                # the last refresh's change: the stop test waits for it
        from . import pt2
        F = self._field(sol, g)
        nodes = [(i, j) for i in range(sol.nx) for j in range(1, sol.ny + 1)]
        kw = {} if self.gstar is None else dict(gstar=self.gstar)
        lnew, diag = pt2.evaluate(F, nodes, **kw)
        lnew = lnew.reshape(sol.nx, sol.ny)
        lold = st["l"]
        st["l"] = lold + self.relax * (lnew - lold)
        self.last = dict(l=lnew, diag=diag)
        self._change = float(np.max(np.abs(st["l"] - lold)) / max(np.max(st["l"]), 1e-300))
        return self._change
