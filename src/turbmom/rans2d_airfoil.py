"""Airfoil C-grids for the curvilinear 2-D RANS solver (``rans2d_curv.py``). Infrastructure only, no physics.

What this adds on top of ``rans2d_curv`` (whose defaults are unchanged; the C-grid pieces there are options):
  * ``cgrid_split``: finds the wake cut of a single-block C-grid (the j = 0 line meets itself with reversed i, as
    in the NASA Turbulence Modeling Resource airfoil grids) and the airfoil faces between the two cut halves.
  * ``FarField``: the outer boundary (side N, the C, and the two downstream boundaries W and E). Each face is
    an inflow face (fixed velocity, ghost pressure extrapolated, nu~ = ``nut_ratio`` nu) or an outflow face (fixed
    static pressure, zero-gradient velocity and nu~), chosen once from the sign of U_inf . n at the face. With
    ``vortex=True`` the fixed velocity is the free stream plus a point vortex of circulation
    Gamma = C_L U_inf c / 2 at (x0, y0) (Kutta-Joukowski), and the outflow pressure follows Bernoulli,
    p = p_inf + (U_inf^2 - |u_ff|^2) / 2; Gamma follows the current lift each outer iteration (relaxed). The
    vortex removes the leading O(c C_L / R) far-field error of a domain of radius R, leaving O(1/R^2).
    ``vortex=False``: uniform free stream and p = p_inf (domain-size error O(1/R)).
  * ``Airfoil``: builds the solver (S side: CUT on the wake, WALL on the airfoil) and post-processes the
    solution: surface C_p and C_f (upper and lower surfaces, C_f positive for flow from the leading towards the
    trailing edge), lift and drag (pressure and viscous parts), and the upper-surface separation point.

Conventions: rho = 1, U_inf = 1 (scaled by ``U``), chord 1 from the grid, p_inf = 0, C_p = (p - p_inf)/(U^2/2),
C_f = tau_w/(U^2/2); the free stream is at angle ``alpha_deg`` to the grid's x axis; lift is normal to it.
"""
from __future__ import annotations

import numpy as np

from . import rans2d_curv as C


def cgrid_split(X, Y, tol=1e-12):
    """Number of wake faces on each half of the j = 0 line of a C-grid: n such that the vertices i and
    ni-1-i coincide for i <= n (the trailing edge is vertex n). Faces 0..n-1 and nx-n..nx-1 are the cut; the
    airfoil is faces n..nx-n-1."""
    ni = X.shape[0]
    n = 0
    while n < ni // 2 and abs(X[n, 0] - X[ni - 1 - n, 0]) <= tol and abs(Y[n, 0] - Y[ni - 1 - n, 0]) <= tol:
        n += 1
    if n < 2:
        raise ValueError("no C-grid wake cut found on j = 0")
    return n - 1


def _side_geom(X, Y, side):
    """Face midpoints and unit outward normals of one side (face order k; same normals as rans2d_curv)."""
    if side in "SN":
        j = 0 if side == "S" else -1
        ax, ay, bx, by = X[:-1, j], Y[:-1, j], X[1:, j], Y[1:, j]
    else:
        i = 0 if side == "W" else -1
        ax, ay, bx, by = X[i, :-1], Y[i, :-1], X[i, 1:], Y[i, 1:]
    tx, ty = bx - ax, by - ay
    L = np.hypot(tx, ty)
    sgn = 1.0 if side in "NW" else -1.0
    nxv, nyv = -ty / L * sgn, tx / L * sgn
    return 0.5 * (ax + bx), 0.5 * (ay + by), nxv, nyv


class FarField:
    """Far-field boundary for sides N, W, E (see the module docstring). Call ``sides(X, Y)`` before building
    the solver; pass the instance as the solver's ``bc_hook``."""

    def __init__(self, alpha_deg, nu, U=1.0, nut_ratio=3.0, vortex=True, x0=0.25, y0=0.0, relax=0.2,
                 chord=1.0):
        self.alpha = np.radians(alpha_deg)
        self.U, self.nu, self.nut_ratio = U, nu, nut_ratio
        self.vortex, self.x0, self.y0, self.relax, self.chord = vortex, x0, y0, relax, chord
        self.ux, self.uy = U * np.cos(self.alpha), U * np.sin(self.alpha)
        self.gamma = 0.0
        self.inflow = {}
        self.airfoil = None            # set by Airfoil (lift for Gamma)

    def velocity(self, x, y, gamma=None):
        g = self.gamma if gamma is None else gamma
        u, v = np.full(np.shape(x), self.ux), np.full(np.shape(x), self.uy)
        if self.vortex and g != 0.0:
            dx, dy = x - self.x0, y - self.y0
            r2 = dx * dx + dy * dy
            u = u + g / (2 * np.pi) * dy / r2
            v = v - g / (2 * np.pi) * dx / r2
        return u, v

    def side(self, X, Y, side):
        xm, ym, nxv, nyv = _side_geom(X, Y, side)
        inflow = self.ux * nxv + self.uy * nyv < 0
        self.inflow[side] = inflow
        n = len(xm)
        kind = np.where(inflow, C.INLET, C.OUTLET).astype(int)
        return C.CSide(kind, np.where(inflow, self.ux, 0.0), np.where(inflow, self.uy, 0.0), None,
                       {"nut": np.full(n, self.nut_ratio * self.nu)}, np.zeros(n))

    def __call__(self, sol):
        if self.vortex and self.airfoil is not None:
            cl = self.airfoil.forces(sol)["CL"]
            g = 0.5 * cl * self.U * self.chord
            self.gamma = self.gamma + self.relax * (g - self.gamma)
        self.apply(sol)

    def apply(self, sol):
        for side, inflow in self.inflow.items():
            xb, yb = sol.boundary_points(side)
            u, v = self.velocity(xb, yb)
            k_in, k_out = np.flatnonzero(inflow), np.flatnonzero(~inflow)
            if len(k_in):
                sol.set_boundary_values(side, k_in, u=u[k_in], v=v[k_in])
            if len(k_out):
                q2 = u[k_out] ** 2 + v[k_out] ** 2
                sol.set_boundary_values(side, k_out, pout=0.5 * (self.U ** 2 - q2))


class Airfoil:
    """Single-block C-grid around an airfoil: j = 0 holds the wake cut and the airfoil, j = ny the outer C,
    i = 0 and i = nx the downstream boundaries. Returns the solver via ``solver``; post-processing below."""

    def __init__(self, X, Y, alpha_deg, nu, closure, farfield=None, **solver_kw):
        self.X, self.Y = np.asarray(X, float), np.asarray(Y, float)
        nx, ny = self.X.shape[0] - 1, self.X.shape[1] - 1
        self.nw = cgrid_split(self.X, self.Y)
        self.alpha = np.radians(alpha_deg)
        ff = farfield if farfield is not None else FarField(alpha_deg, nu)
        ff.airfoil = self
        self.ff = ff
        kind = np.full(nx, C.WALL, int)
        kind[:self.nw] = C.CUT
        kind[nx - self.nw:] = C.CUT
        S = C.CSide(kind, np.zeros(nx), np.zeros(nx))
        self.sol = C.Solver(self.X, self.Y, nu=nu, S=S, N=ff.side(self.X, self.Y, "N"),
                            W=ff.side(self.X, self.Y, "W"), E=ff.side(self.X, self.Y, "E"), closure=closure,
                            bc_hook=ff, **solver_kw)
        self.wall = np.arange(self.nw, nx - self.nw)            # S face numbers on the airfoil
        xw = 0.5 * (self.X[self.wall, 0] + self.X[self.wall + 1, 0])
        self.ile = int(np.argmin(xw))                           # leading-edge face (index into self.wall)
        self.chord = float(self.X[self.nw, 0] - self.X[self.nw:nx - self.nw + 1, 0].min())

    def freestream_init(self):
        s = self.sol
        s.u[:], s.v[:] = self.ff.ux, self.ff.uy
        self.ff.apply(s)
        s.set_state(s.get_state())

    def surface(self, sol=None):
        """Per airfoil face (S faces nw..nx-nw-1, in i order: trailing edge, lower surface, leading edge, upper
        surface, trailing edge): x, y, C_p, C_f (signed, positive for flow from LE to TE), the face area vector
        (pointing into the fluid), the wall shear vector, and a mask of the upper surface."""
        s = self.sol if sol is None else sol
        xf, yf, tau = s.wall_shear("S")
        _, pw = s.wall_pressure("S")
        f = s._side_faces("S")
        f = f[np.argsort(s.fk[f])][self.wall]
        w = self.wall
        q = 0.5 * self.ff.U ** 2
        upper = np.arange(len(w)) >= self.ile
        cf = np.where(upper, 1.0, -1.0) * tau[w] / q
        Sx, Sy = s.Sx[f], s.Sy[f]                  # S faces: P is the ghost, the vector points into the fluid
        L = np.hypot(Sx, Sy)
        tx, ty = Sy / L, -Sx / L                   # +i direction along the face
        return dict(x=xf[w], y=yf[w], cp=pw[w] / q, cf=cf, Sx=Sx, Sy=Sy, tx=tx * tau[w], ty=ty * tau[w],
                    L=L, upper=upper, p=pw[w])

    def forces(self, sol=None):
        """Lift and drag coefficients (per unit span, chord from the grid): pressure and viscous parts."""
        r = self.surface(sol)
        fpx, fpy = -np.sum(r["p"] * r["Sx"]), -np.sum(r["p"] * r["Sy"])
        fvx, fvy = np.sum(r["tx"] * r["L"]), np.sum(r["ty"] * r["L"])
        ca, sa = np.cos(self.alpha), np.sin(self.alpha)
        q = 0.5 * self.ff.U ** 2 * self.chord
        lift = lambda fx, fy: (-fx * sa + fy * ca) / q
        drag = lambda fx, fy: (fx * ca + fy * sa) / q
        return dict(CL=lift(fpx + fvx, fpy + fvy), CD=drag(fpx + fvx, fpy + fvy), CDp=drag(fpx, fpy),
                    CDv=drag(fvx, fvy), CLp=lift(fpx, fpy))

    def separation(self, sol=None, xmin=0.3):
        """Upper-surface mean separation x/c: the first sign change of C_f from + to - downstream of xmin
        (linear interpolation in x); also the last - to + change (reattachment, if any) and the number of
        sign changes."""
        r = self.surface(sol)
        m = r["upper"] & (r["x"] > xmin)
        x, cf = r["x"][m], r["cf"][m]
        k = np.flatnonzero(np.sign(cf[1:]) != np.sign(cf[:-1]))
        z = x[k] - cf[k] * (x[k + 1] - x[k]) / (cf[k + 1] - cf[k])
        down = [zz for kk, zz in zip(k, z) if cf[kk] > 0]
        return dict(xsep=down[0] if down else np.nan, nzero=len(z), zeros=z)
