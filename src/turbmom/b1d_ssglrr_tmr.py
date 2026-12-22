"""SSG/LRR-RSM-w2012 on 1-D plane and cylindrical flows.

Second code (b1d/SPEC.md section 8, item 3), written from the text and equation alt text of the NASA TMR page
https://tmbwg.github.io/turbmodels/rsm-ssglrr.html and from nothing else about the model.

Model (rho = 1), as published:
  dR/dt = P + Pi - (2/3) eps I + div[(nu I + D R/(Cmu om)) . grad R],   eps = Cmu k om, k = tr R / 2
  P = -(R G^T + G R^T),  G_ij = dU_i/dx_j
  Pi = -(C1 eps + C1s P_kk/2) a + C2 eps (a a - tr(a a) I/3) + (C3 - C3s sqrt(a:a)) k S
       + C4 k (a S + S a - (2/3)(a:S) I) + C5 k (a W^T + W a^T),   a = R/k - (2/3) I
  dom/dt = al om P_kk/(2k) - be om^2 + div[(nu + sig k/om) grad om] + sd/om max(grad k . grad om, 0)
  every coefficient phi = F1 phi_in + (1-F1) phi_out, F1 = tanh(zeta^4),
  zeta = min[max(sqrt k/(Cmu om d), 500 nu/(om d^2)), 4 sig_out k/(CD d^2)],  CD = sd_out max(grad k.grad om, 0)/om
  (CD = 0 makes the last argument infinite; no floor).

Reduction to 1-D. Plane flows: x stream, y wall normal, z span; stresses uu, vv, ww, uv. Cylindrical flows:
basis (x, r, theta) (curved channel: x is the span); fields depend on r only. With J the matrix of d e/d theta
(J e_r = e_theta, J e_theta = -e_r) and [J,T] = J T - T J:
  G_xr = U', G_tr = w', G_rt = -w/r
  convection of the stresses: (w/r) [J,R]
  diffusion: (1/r) d/dr (r Gam_rr T' + Gam_rt [J,T]) + (Gam_rt/r) [J,T'] + (Gam_tt/r^2) [J,[J,T]]
Rotating frame (SPEC section 4; walls at rest): Coriolis production -2 (A R + R A^T), A = Omega cross,
and the absolute vorticity W = (G - G^T)/2 + A in Pi.

Mean momentum is integrated once, so the velocity gradient is algebraic in the local stress and at most two
global constants; the velocity is its quadrature:
  plane:            nu U' - uv = tau0 - Gp y
  pipe, axial:      nu U' - R_xr = -Gp r/2
  pipe, swirl:      nu r (w/r)' - R_rt = 0
  curved channel:   nu r (w/r)' - R_rt = C/r^2 - Gp/2

Boundary conditions. Wall: R = 0; om d^2 -> 6 nu / be_in, the fine-grid limit of the TMR wall value
om_w = 60 nu/(be_in dd^2) (nu om'' = be om^2 with om(0) = om_w is om = 6 nu/(be (y + y0)^2), y0 = dd/sqrt(10) -> 0).
Symmetry plane (channel): uv odd, the rest and om even. Couette centre (a point of
antisymmetry, not a mirror): every turbulence variable has zero gradient, U is given. Pipe axis: xr and xt odd,
xx, rr, tt, rt and om even (rr - tt and rt then vanish as r^2 through the 1/r^2 terms).

Discretisation: second-order differences on tanh-stretched grids. The unknown for om is L = ln(om g^2), g a smooth
function equal to the wall distance at each wall; the om equation is divided by om and multiplied by g^2, so the
wall singularity is differentiated analytically. Solver: pseudo-transient Newton with a coloured finite-difference
Jacobian (five-point stencil).
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu

CMU = 0.09
C2LRR = 0.52
IN = dict(al=0.5556, be=0.075, sig=0.5, sd=0.0, C1=1.8, C1s=0.0, C2=0.0, C3=0.8, C3s=0.0,
          C4=0.5 * (18 * C2LRR + 12) / 11, C5=0.5 * (-14 * C2LRR + 20) / 11, D=0.75 * CMU)
OUT = dict(al=0.44, be=0.0828, sig=0.856, sd=1.712, C1=1.7, C1s=0.9, C2=1.05, C3=0.8, C3s=0.65,
           C4=0.625, C5=0.2, D=0.22)
I3 = np.eye(3)
J = np.array([[0., 0, 0], [0, 0, -1], [0, 1, 0]])
CYL = ("pipe", "rotating_pipe", "curved_channel", "annulus")
TWO_WALLS = {"rotating_channel": 2.0, "curved_channel": 1.0, "annulus": 1.0, "cp_kkh": 2.0, "cp_flowrate": 1.0,
             "cp_cpqs": 2.0, "cp_cheng": 2.0, "injection": 2.0}      # gap


def comm(T):
    return J @ T - T @ J


class Case:
    def __init__(self, flow, n, beta=None, turb=True, mean="weighted", frame="walls", **p):
        self.flow, self.n, self.turb, self.p = flow, n, turb, p
        cyl = flow in CYL
        self.cyl = cyl
        self.inertial = frame == "inertial"
        self.Om = 0.0
        self.A = np.zeros((3, 3))
        self.Gp = 0.0          # fixed part of the pressure gradient
        ut = p.get("utau", 0.05)
        two = flow in TWO_WALLS
        self.V = 0.0           # transpiration velocity (injection)
        if beta is None:
            beta = 3.5
        t = np.tanh(beta)

        def dist(eta):
            return 1.0 - np.tanh(beta * (1.0 - eta)) / t

        if flow == "channel":
            self.nu, self.Gp = 1.0 / p["Re_tau"], 1.0
        elif flow == "couette":
            self.nu = 1.0 / p["Re_c"]
        elif flow == "pipe":
            self.nu = 2.0 / p["Re_b"]
        elif flow == "rotating_pipe":
            self.nu, self.Om = 2.0 / p["Re_b"], p["N"]
            if not self.inertial:
                self.A = self.Om * J
        elif flow == "rotating_channel":
            self.nu, self.Om = 1.0 / p["Re_b"], 0.5 * p["Ro"]
            self.A = np.array([[0., -1, 0], [1, 0, 0], [0, 0, 0]]) * self.Om
        elif flow == "curved_channel":
            self.nu, self.R = 1.0 / p["Re_b"], p["R"]
        elif flow == "annulus":
            self.nu, self.ri = 1.0 / p["R_b"], p["alpha"] / (1 - p["alpha"])
        elif flow == "open_channel":
            self.nu = 1.0 / p["Re_b"]
        elif flow == "cp_kkh":
            self.nu, self.Gp = 1.0 / p["Re_w"], p["P"]
        elif flow == "cp_flowrate":
            self.nu = 1.0 / p["Re_q"]
        elif flow == "cp_cpqs":
            self.nu, self.Gp = 1.0 / p["Re"], p["P"]
        elif flow == "cp_cheng":
            self.nu = 1.0 / p["Re"]
        elif flow == "injection":
            self.nu, self.V = 2.0 / p["Re_m"], p["v_over_Um"]
        else:
            raise ValueError(flow)

        # x: all nodes including wall nodes; unknown nodes are x[i0:i1]
        if two:
            eta = 2.0 * np.arange(n + 1) / n
            x = dist(eta)
            x[-1] = 2.0
            x *= 0.5 * TWO_WALLS[flow]
            self.bot, self.top = "wall", "wall"
            if flow == "curved_channel":
                x = x + self.R - 0.5
            elif flow == "annulus":
                x = x + self.ri
            d = np.minimum(x - x[0], x[-1] - x)
            H = x[-1] - x[0]
            g = (x - x[0]) * (x[-1] - x) / H
            g1 = (x[-1] + x[0] - 2 * x) / H
            g2 = np.full_like(x, -2.0 / H)
        elif flow in ("pipe", "rotating_pipe"):
            s = dist(np.arange(n + 1) / (n + 0.5))
            x = 1.0 - s[::-1]
            self.bot, self.top = "axis", "wall"
            d = 1.0 - x
            g, g1, g2 = 0.5 * (1 - x * x), -x, np.full_like(x, -1.0)
        else:
            x = dist(np.arange(n + 1) / n)
            x[-1] = 1.0
            self.bot, self.top = "wall", "centre" if flow == "couette" else "sym"
            d = x.copy()
            g, g1, g2 = x * (2 - x) / 2, 1 - x, np.full_like(x, -1.0)
        self.x, self.d, self.g, self.g1, self.g2 = x, d, g, g1, g2
        self.i0 = 0 if self.bot == "axis" else 1
        self.i1 = len(x) - 1 if self.top == "wall" else len(x)
        self.m = self.i1 - self.i0
        self.walls = [i for i, kind in ((0, self.bot), (len(x) - 1, self.top)) if kind == "wall"]

        if flow == "curved_channel":
            self.comps = [(0, 0), (1, 1), (2, 2), (1, 2)]
        elif flow == "rotating_pipe":
            self.comps = [(0, 0), (1, 1), (2, 2), (0, 1), (1, 2), (0, 2)]
        else:
            self.comps = [(0, 0), (1, 1), (2, 2), (0, 1)]
        odd = {"sym": [(0, 1)], "axis": [(0, 1), (0, 2)]}
        self.parity = {}
        for side, kind in (("bot", self.bot), ("top", self.top)):
            sg = np.ones((3, 3))
            for i, j in odd.get(kind, []):
                sg[i, j] = sg[j, i] = -1
            self.parity[side] = sg
        self.field_u = flow == "injection"          # U is then an unknown (the momentum integral contains it)
        self.nv = len(self.comps) + 1 + self.field_u
        self.lcol = len(self.comps)
        self.Lw = np.log(6 * self.nu / IN["be"])

        # extended coordinates (one ghost past an axis or plane end)
        xe, ilo = x, 0
        if self.bot == "axis":
            xe, ilo = np.concatenate([[-x[0]], x]), 1
        if self.top != "wall":
            xe = np.concatenate([xe, [2 * x[-1] - x[-2]]])
        self.xe, self.ilo = xe, ilo

        # globals and linear constraints  sum(Cw * stress) + Cg . glob = target
        nu = self.nu
        w = np.zeros(len(x))       # trapezoid weights on [x0, x_end]
        h = np.diff(x)
        w[:-1] += h / 2
        w[1:] += h / 2
        self.w = w
        rows = []                  # (stress-weight w.r.t. nodal shear, coeffs of globals, fixed part, target)
        if flow == "pipe" or flow == "rotating_pipe":
            # u_b = int_0^1 r^2 (-U') dr = int r^2 (Gp r/2 - R_xr)/nu
            wt = w * x * x
            wt[0] += x[0] / 2 * x[0] ** 2
            rows.append(((0, 1), -wt / nu, [np.sum(wt * x) / (2 * nu) + x[0] / 2 * x[0] ** 3 / (2 * nu)], 0.0, 1.0))
            self.glob_names = ["Gp"]
            glob0 = [2 * ut ** 2]
        elif flow == "couette":
            rows.append(((0, 1), w / nu, [np.sum(w) / nu], 0.0, 1.0))
            self.glob_names = ["tau0"]
            glob0 = [ut ** 2]
        elif flow == "rotating_channel":
            rows.append(((0, 1), w / nu, [np.sum(w) / nu, -np.sum(w * x) / nu], 0.0, 0.0))
            wm = w * (2 - x) / 2
            rows.append(((0, 1), wm / nu, [np.sum(wm) / nu, -np.sum(wm * x) / nu], 0.0, 1.0))
            self.glob_names = ["tau0", "Gp"]
            glob0 = [ut ** 2, ut ** 2]
        elif flow == "curved_channel":
            # f = w/r, f' = (C/r^2 - Gp/2 + R_rt)/(nu r), f = 0 at both walls
            a = w / (nu * x)
            rows.append(((1, 2), a, [np.sum(a / x ** 2), -0.5 * np.sum(a)], 0.0, 0.0))
            if mean == "weighted":     # int w r dr/(R H) = -int r^3 f'/(3 R)
                b = -a * x ** 3 / (3 * self.R)
            else:                      # int w dr/H = -int r^2 f'/2
                b = -a * x ** 2 / 2
            rows.append(((1, 2), b, [np.sum(b / x ** 2), -0.5 * np.sum(b)], 0.0, 1.0))
            self.glob_names = ["C", "Gp"]
            Gp0 = 2 * ut ** 2 / 1.0 * self.R
            glob0 = [Gp0 * self.R ** 2 / 2, Gp0]
        elif flow == "annulus":
            # nu U' = R_xr + C/x - Gp x/2; U = 0 at both walls; area mean 1
            a = w / nu
            rows.append(((0, 1), a, [np.sum(a / x), -0.5 * np.sum(a * x)], 0.0, 0.0))
            b = -a * x ** 2 / (x[-1] ** 2 - x[0] ** 2)
            rows.append(((0, 1), b, [np.sum(b / x), -0.5 * np.sum(b * x)], 0.0, 1.0))
            self.glob_names, glob0 = ["C", "Gp"], [ut ** 2 * x.mean() ** 2, 2 * ut ** 2 / 0.5]
        elif flow == "open_channel":
            a = w * (1 - x) / nu                    # int U = int (1 - y) U'
            rows.append(((0, 1), a, [np.sum(a * (1 - x))], 0.0, 1.0))
            self.glob_names, glob0 = ["Gp"], [ut ** 2]
        elif flow in ("cp_kkh", "cp_cpqs"):
            a = w / nu                              # nu U' = tau0 - Gp y + R_xy, int U' = wall speed difference
            du = 1.0 if flow == "cp_kkh" else 2.0
            rows.append(((0, 1), a, [np.sum(a)], -self.Gp * np.sum(a * x), du))
            self.glob_names, glob0 = ["tau0"], [ut ** 2]
        elif flow == "cp_flowrate":
            Uw = p["Re_w"] / p["Re_q"]
            a = w / nu
            rows.append(((0, 1), a, [np.sum(a), -np.sum(a * x)], 0.0, -Uw))
            b = -a * x                              # int U = -int y U'
            rows.append(((0, 1), b, [np.sum(b), -np.sum(b * x)], 0.0, 1.0))
            self.glob_names, glob0 = ["tau0", "Gp"], [ut ** 2, 0.0]
        elif flow == "cp_cheng":
            # nu U' = Gp (2 - y) + R_xy (no shear on the far wall); c = U2/2, M = mean U - U2/2, c^2 + M^2 = 1
            c = w / nu / 2
            mm = w * (2 - x) / nu / 2 - c
            self.cheng = (c, np.sum(c * (2 - x)), mm, np.sum(mm * (2 - x)))
            self.glob_names, glob0 = ["Gp"], [ut ** 2]
            rows.append(((0, 1), None, None, 0.0, 1.0))
        elif flow == "injection":
            # nu U' = tau0 - Gp y + V U + R_xy; U = 0 at both walls, mean 1 (rows written in residual/jacobian)
            self.glob_names, glob0 = ["tau0", "Gp"], [ut ** 2, ut ** 2]
            rows += [("u_end",), ("u_mean",)]
        else:
            self.glob_names, glob0 = [], []
        self.rows, self.glob0 = rows, np.array(glob0, float)
        self.ng = len(glob0)

    # -------------------------------------------------------------- mean flow
    def shear(self, R, glob, U=None):
        """Velocity gradients at all nodes: (dU/dx-normal, f' = (w/r)' or None)."""
        x, nu = self.x, self.nu
        f = None
        U1 = np.zeros_like(x)
        if self.flow == "annulus":
            U1 = (R[:, 0, 1] + glob[0] / x - glob[1] * x / 2) / nu
        elif self.flow == "open_channel":
            U1 = (glob[0] * (1 - x) + R[:, 0, 1]) / nu
        elif self.flow in ("cp_kkh", "cp_cpqs"):
            U1 = (glob[0] - self.Gp * x + R[:, 0, 1]) / nu
        elif self.flow == "cp_flowrate":
            U1 = (glob[0] - glob[1] * x + R[:, 0, 1]) / nu
        elif self.flow == "cp_cheng":
            U1 = (glob[0] * (2 - x) + R[:, 0, 1]) / nu
        elif self.flow == "injection":
            U1 = (glob[0] - glob[1] * x + self.V * U + R[:, 0, 1]) / nu
        elif self.flow == "channel":
            U1 = (self.Gp * (1 - x) + R[:, 0, 1]) / nu
        elif self.flow == "couette":
            U1 = (glob[0] + R[:, 0, 1]) / nu
        elif self.flow == "rotating_channel":
            U1 = (glob[0] - glob[1] * x + R[:, 0, 1]) / nu
        elif self.flow in ("pipe", "rotating_pipe"):
            U1 = (R[:, 0, 1] - glob[0] * x / 2) / nu
            if self.flow == "rotating_pipe":
                r = np.where(x > 0, x, 1.0)
                f = R[:, 1, 2] / (nu * r)
        else:
            f = (glob[0] / x ** 2 - glob[1] / 2 + R[:, 1, 2]) / (nu * x)
        return U1, f

    def swirl(self, f):
        """w/r at all nodes from f' with w = 0 at the outer wall."""
        x = self.x
        cum = np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) / 2 * np.diff(x))])
        return cum - cum[-1] if self.flow == "rotating_pipe" else cum

    # -------------------------------------------------------------- unpack
    def fields(self, q):
        m, nv = self.m, self.nv
        Y = q[:m * nv].reshape(m, nv)
        N = len(self.x)
        R = np.zeros((N, 3, 3))
        L = np.full(N, self.Lw)
        for c, (i, j) in enumerate(self.comps):
            R[self.i0:self.i1, i, j] = Y[:, c]
            R[self.i0:self.i1, j, i] = Y[:, c]
        L[self.i0:self.i1] = Y[:, self.lcol]
        return R, L, q[m * nv:]

    def velocity(self, q):
        """The nodal U of a flow that carries it as an unknown (zero on the walls), else None."""
        if not self.field_u:
            return None
        U = np.zeros(len(self.x))
        U[self.i0:self.i1] = q[:self.m * self.nv].reshape(self.m, self.nv)[:, -1]
        return U

    def ext(self, F, parity=None):
        """Add ghost values of a nodal field."""
        out = F
        if self.bot == "axis":
            gh = F[0] if parity is None else F[0] * self.parity["bot"]
            out = np.concatenate([gh[None], out])
        if self.top != "wall":
            gh = F[-2] if parity is None else F[-2] * self.parity["top"]
            out = np.concatenate([out, gh[None]])
        return out

    def der(self, Fe):
        """Second-order nodal first derivative on the extended grid, at the nodes of x (ends: one-sided)."""
        xe = self.xe
        hm = (xe[1:-1] - xe[:-2]).reshape((-1,) + (1,) * (Fe.ndim - 1))
        hp = (xe[2:] - xe[1:-1]).reshape(hm.shape)
        mid = (hm ** 2 * Fe[2:] - hp ** 2 * Fe[:-2] + (hp ** 2 - hm ** 2) * Fe[1:-1]) / (hm * hp * (hm + hp))
        N = len(self.x)
        out = np.zeros((N,) + Fe.shape[1:])
        lo = 1 - self.ilo
        out[lo:lo + len(mid)] = mid
        return out

    # -------------------------------------------------------------- tensor diffusion
    def diffuse(self, R, Gam):
        """div(Gam . grad R) at the unknown nodes, components in the local basis."""
        x, cyl, i = self.x, self.cyl, slice(self.i0, self.i1)
        xe, ilo = self.xe, self.ilo
        Re = self.ext(R, True)
        Grr = self.ext(Gam[:, 1, 1])
        h = np.diff(xe)
        dR = (Re[1:] - Re[:-1]) / h[:, None, None]
        xf = 0.5 * (xe[1:] + xe[:-1])
        metric = xf if cyl else np.ones_like(xf)
        flux = (metric * 0.5 * (Grr[1:] + Grr[:-1]))[:, None, None] * dR
        if cyl:
            Grt = self.ext(Gam[:, 1, 2])
            X = Grt[:, None, None] * comm(Re)
            flux = flux + 0.5 * (X[1:] + X[:-1])
            if self.bot == "axis":
                flux[0] = 0.0
        hc = 0.5 * (xe[2:] - xe[:-2])
        Df = (flux[1:] - flux[:-1]) / hc[:, None, None]       # at xe[1:-1]
        lo = self.i0 + ilo - 1
        Df = Df[lo:lo + self.m]
        if cyl:
            r = x[i][:, None, None]
            T1 = self.der(Re)[i]
            Df = (Df / r + Gam[i, 1, 2][:, None, None] / r * comm(T1)
                  + Gam[i, 2, 2][:, None, None] / r ** 2 * comm(comm(R[i])))
        return Df

    # -------------------------------------------------------------- residual
    def blend(self, R, L):
        """F1 and coefficients at the unknown nodes plus wall nodes."""
        nu, g, g1, d = self.nu, self.g, self.g1, self.d
        k = 0.5 * np.trace(R, axis1=1, axis2=2)
        dk = self.der(self.ext(k))
        Le = self.ext(L)
        dL = self.der(Le)
        W = np.exp(L)
        inner = np.ones(len(g), bool)
        inner[self.walls] = False
        F1 = np.ones_like(g)
        cross = np.zeros_like(g)       # g^2 max(k' om'/om, 0)
        i = inner
        gi = g[i]
        om = W[i] / gi ** 2
        q1g = gi * dL[i] - 2 * g1[i]                        # g d(ln om)/dx
        kqp = np.maximum(dk[i] * q1g, 0.0) * gi             # g^2 k' (ln om)'
        cross[i] = kqp
        grad = kqp / gi ** 2 * om                            # max(k' om', 0)
        kk = np.maximum(k[i], 0.0)
        a = np.maximum(np.sqrt(kk) / (CMU * om * d[i]), 500 * nu / (om * d[i] ** 2))
        CD = OUT["sd"] * grad / om
        with np.errstate(divide="ignore", invalid="ignore"):
            b = np.where(CD > 0, 4 * OUT["sig"] * kk / (CD * d[i] ** 2), np.inf)
        F1[i] = np.tanh(np.minimum(a, b) ** 4)
        c = {key: F1 * IN[key] + (1 - F1) * OUT[key] for key in IN}
        return k, dk, dL, W, F1, c, cross

    def residual(self, q, wr=None):
        """Steady residual. `wr` holds w/r fixed (it is a quadrature over all nodes) for the Jacobian."""
        R, L, glob = self.fields(q)
        x, nu, cyl = self.x, self.nu, self.cyl
        N = len(x)
        i = slice(self.i0, self.i1)
        k, dk, dL, W, F1, c, cross = self.blend(R, L)
        g, g1, g2 = self.g, self.g1, self.g2
        U = self.velocity(q)
        U1, f = self.shear(R, glob, U)
        G = np.zeros((N, 3, 3))
        if self.flow != "curved_channel":
            G[:, 0, 1] = U1
        conv = 0.0
        if f is not None:
            if wr is None:                            # w/r (inertial frame, check only: plus Omega)
                wr = self.swirl(f) + (self.Om if self.inertial else 0.0)
            G[:, 2, 1] = x * f + wr                   # w'
            G[:, 1, 2] = -wr
            conv = wr[i, None, None] * comm(R[i])
        Gi, Ri = G[i], R[i]
        ki = np.maximum(k[i], 1e-30)[:, None, None]
        om = (W[i] / g[i] ** 2)[:, None, None]
        eps = CMU * ki * om
        P = -(Ri @ np.swapaxes(Gi, 1, 2) + Gi @ Ri)
        Pk = 0.5 * np.trace(P, axis1=1, axis2=2)[:, None, None]
        S = 0.5 * (Gi + np.swapaxes(Gi, 1, 2))
        Wm = 0.5 * (Gi - np.swapaxes(Gi, 1, 2)) + self.A
        a = Ri / ki - 2.0 / 3 * I3
        aa = a @ a
        a2 = np.trace(aa, axis1=1, axis2=2)[:, None, None]
        aS = np.sum(a * S, axis=(1, 2))[:, None, None]
        v = {key: val[i][:, None, None] for key, val in c.items()}
        Pi = (-(v["C1"] * eps + v["C1s"] * Pk) * a + v["C2"] * eps * (aa - a2 / 3 * I3)
              + (v["C3"] - v["C3s"] * np.sqrt(a2)) * ki * S
              + v["C4"] * ki * (a @ S + S @ a - 2.0 / 3 * aS * I3)
              + v["C5"] * ki * (a @ np.swapaxes(Wm, 1, 2) + Wm @ np.swapaxes(a, 1, 2)))
        cor = -2 * (self.A @ Ri - Ri @ self.A)        # A antisymmetric
        # diffusion of the stresses
        om_all = W / np.where(g > 0, g, 1.0) ** 2
        fac = np.where(g > 0, c["D"] / CMU / om_all, 0.0)
        Gam = nu * I3 + fac[:, None, None] * R
        Df = self.diffuse(R, Gam)
        FR = P + cor + Pi - 2.0 / 3 * eps * I3 + Df - conv
        # omega equation, divided by om and multiplied by g^2
        xe, ilo = self.xe, self.ilo
        h = np.diff(xe)
        hc = 0.5 * (xe[2:] - xe[:-2])
        xf = 0.5 * (xe[1:] + xe[:-1])
        lo = self.i0 + ilo - 1
        mu = nu + c["sig"] * k / om_all * (g > 0)
        mue = self.ext(mu)
        Le = self.ext(L)
        xm = xf if cyl else np.ones_like(xf)
        fl = xm * 0.5 * (mue[1:] + mue[:-1]) * np.diff(Le) / h
        dif = ((fl[1:] - fl[:-1]) / hc)[lo:lo + self.m]
        dmu = self.der(mue)[i]
        gi, g1i, g2i, mui, dLi = g[i], g1[i], g2[i], mu[i], dL[i]
        curv = 0.0
        if cyl:
            r = x[i]
            dif = dif / r
            curv = g1i * gi / r
        Fw = (c["al"][i] * (Pk / ki)[:, 0, 0] * gi ** 2 - c["be"][i] * W[i]
              + gi ** 2 * dif
              - 2 * (dmu * g1i * gi + mui * (g2i * gi - g1i ** 2 + curv))
              + mui * (gi * dLi - 2 * g1i) ** 2
              + c["sd"][i] * cross[i] * gi ** 2 / W[i]) / gi ** 2
        if self.V:                                   # mean convection by the transpiration velocity
            FR = FR - self.V * self.der(self.ext(R, True))[i]
            Fw = Fw - self.V * (dLi - 2 * g1i / gi)
        F = np.empty((self.m, self.nv))
        for n_, (a_, b_) in enumerate(self.comps):
            F[:, n_] = FR[:, a_, b_]
        F[:, self.lcol] = Fw
        if self.field_u:                             # U_i - U_(i-1) = trapezoid of U', from the wall y = 0
            F[:, -1] = -(U[i] - U[self.i0 - 1:self.i1 - 1] - np.diff(x)[self.i0 - 1:self.i1 - 1]
                         * 0.5 * (U1[i] + U1[self.i0 - 1:self.i1 - 1]))
        if self.top == "sym":
            F[-1, self.comps.index((0, 1))] = -Ri[-1, 0, 1] / nu
        con = []
        for row in self.rows:
            if row[0] == "u_end":                    # the last trapezoid reaches U = 0 on the far wall
                con.append(-(U[-2] + (x[-1] - x[-2]) * 0.5 * (U1[-1] + U1[-2])))
                continue
            if row[0] == "u_mean":
                con.append(1.0 - np.sum(self.w * U) / (x[-1] - x[0]))
                continue
            (a_, b_), wt, cg, fixed, target = row
            if wt is None:
                c_, cg_, mm, mg = self.cheng
                con.append(target - np.hypot(np.sum(c_ * R[:, a_, b_]) + cg_ * glob[0],
                                             np.sum(mm * R[:, a_, b_]) + mg * glob[0]))
                continue
            con.append(target - (np.sum(wt * R[:, a_, b_]) + np.dot(cg, glob) + fixed))
        return np.concatenate([F.ravel(), con])

    # -------------------------------------------------------------- Jacobian
    def jacobian(self, q):
        m, nv, ng = self.m, self.nv, self.ng
        nloc = m * nv
        R, L, glob = self.fields(q)
        k = 0.5 * np.trace(R, axis1=1, axis2=2)[self.i0:self.i1]
        Y = q[:nloc].reshape(m, nv)
        h = np.empty((m, nv))
        h[:] = 1e-7 * (k[:, None] + 1e-6 * np.max(k))
        h[:, self.lcol:] = 1e-7
        rows, cols, vals = [], [], []
        # flows with swirl are non-local through w/r: w/r is held at q in the Jacobian only, so the iteration
        # still converges to the root of the full residual
        U1, f = self.shear(R, glob, self.velocity(q))
        wr = None if f is None else self.swirl(f) + (self.Om if self.inertial else 0.0)
        F0 = self.residual(q, wr)
        # a residual reaches two nodes each side (coefficients at a neighbour use derivatives there)
        for col in range(5):
            for v in range(nv):
                Yp = Y.copy()
                nodes = np.arange(col, m, 5)
                Yp[nodes, v] += h[nodes, v]
                dF = (self.residual(np.concatenate([Yp.ravel(), glob]), wr) - F0)[:nloc].reshape(m, nv)
                for off in (-2, -1, 0, 1, 2):
                    nb = nodes + off
                    ok = (nb >= 0) & (nb < m)
                    src = nodes[ok]
                    block = dF[nb[ok]] / h[src, v][:, None]
                    rows.append((nb[ok][:, None] * nv + np.arange(nv)).ravel())
                    cols.append(np.repeat(src * nv + v, nv))
                    vals.append(block.ravel())
        for j in range(ng):
            gp = glob.copy()
            dg = 1e-7 * max(abs(glob[j]), 1e-6)
            gp[j] += dg
            dF = (self.residual(np.concatenate([q[:nloc], gp]), wr) - F0) / dg
            nzr = np.nonzero(dF)[0]
            rows.append(nzr)
            cols.append(np.full(len(nzr), nloc + j))
            vals.append(dF[nzr])
        for n_, row in enumerate(self.rows):
            if row[0] == "u_end":                    # derivatives by the last node's U and shear stress
                h_ = self.x[-1] - self.x[-2]
                v = self.comps.index((0, 1))
                rows.append(np.full(2, nloc + n_))
                cols.append(np.array([(m - 1) * nv + nv - 1, (m - 1) * nv + v]))
                vals.append(np.array([-(1 + 0.5 * h_ * self.V / self.nu), -0.5 * h_ / self.nu]))
                continue
            if row[0] == "u_mean":
                rows.append(np.full(m, nloc + n_))
                cols.append(np.arange(m) * nv + nv - 1)
                vals.append(-self.w[self.i0:self.i1] / (self.x[-1] - self.x[0]))
                continue
            comp, wt, cg, fixed, target = row
            v = self.comps.index(comp)
            if wt is None:
                c_, cg_, mm, mg = self.cheng
                S = R[:, comp[0], comp[1]]
                cv, mv = np.sum(c_ * S) + cg_ * glob[0], np.sum(mm * S) + mg * glob[0]
                wt = (cv * c_ + mv * mm) / np.hypot(cv, mv)
            rows.append(np.full(m, nloc + n_))
            cols.append(np.arange(m) * nv + v)
            vals.append(-wt[self.i0:self.i1])
        rows, cols, vals = map(np.concatenate, (rows, cols, vals))
        keep = vals != 0
        return sp.csc_matrix((vals[keep], (rows[keep], cols[keep])), shape=(nloc + ng, nloc + ng))

    # -------------------------------------------------------------- start
    def start(self, factor=1.0):
        x, nu, d = self.x, self.nu, self.d
        ut = self.p.get("utau", 0.05)
        half = 0.5 * (x[-1] - x[0]) if self.flow in TWO_WALLS else 1.0
        nt = factor * np.minimum(0.41 * ut * d, 0.09 * ut * half)
        above = d[nt > nu]
        d0 = above.min() if above.size else half
        k = ut ** 2 / 0.3 * np.minimum(1.0, (d / d0) ** 2)
        om = np.maximum(k / np.maximum(nt, 1e-30), 6 * nu / (IN["be"] * np.maximum(d, 1e-30) ** 2))
        Y = np.zeros((len(x), self.nv))
        damp = nt / (nt + nu)
        for n_, (i, j) in enumerate(self.comps):
            if i == j:
                Y[:, n_] = 2.0 / 3 * k
        sh = None
        if self.flow == "open_channel":
            sh, tau = (0, 1), -ut ** 2 * (1 - x)
        elif self.flow == "annulus" or (self.flow in TWO_WALLS and self.flow not in ("rotating_channel",
                                                                                    "curved_channel")):
            mid = 0.5 * (x[0] + x[-1])
            sh, tau = (0, 1), ut ** 2 * (x - mid) / (mid - x[0])
        elif self.flow == "channel":
            sh, tau = (0, 1), -self.Gp * (1 - x)
        elif self.flow == "couette":
            sh, tau = (0, 1), -ut ** 2 * np.ones_like(x)
        elif self.flow in ("pipe", "rotating_pipe"):
            sh, tau = (0, 1), ut ** 2 * x
        elif self.flow == "rotating_channel":
            sh, tau = (0, 1), -ut ** 2 * (1 - x)
        else:
            sh, tau = (1, 2), ut ** 2 * np.clip(x - self.R, -0.5, 0.5) * 2
        Y[:, self.comps.index(sh)] = tau * damp * np.minimum(1.0, k / (ut ** 2 / 0.3))
        Y[:, self.lcol] = np.log(om * np.where(self.g > 0, self.g, 1.0) ** 2)
        if self.field_u:
            Y[:, -1] = 1.2 * np.minimum(1.0, d) ** (1.0 / 7)
        return np.concatenate([Y[self.i0:self.i1].ravel(), self.glob0])

    # -------------------------------------------------------------- solve
    def solve(self, q=None, factor=1.0, tol=1e-8, maxit=1500, cap=0.5, dt0=1e-4, verbose=False):
        if not self.turb:
            return self.laminar()
        if q is None:
            q = self.start(factor)
        m, nv, ng = self.m, self.nv, self.ng
        nloc = m * nv
        M = np.concatenate([np.ones(nloc), np.zeros(ng)])
        if self.field_u:
            M[nv - 1:nloc:nv] = 0.0              # U is a quadrature, not a state: no pseudo-time term
        F = self.residual(q)
        # pseudo-time step: bounded by cap/u_tau, beyond which the iteration does not contract
        unit = 1.0 / self.p.get("utau", 0.05)
        dt, dtmax = dt0 * unit, cap * unit
        out_old = None
        hist = 0
        for it in range(maxit):
            Jm = self.jacobian(q)
            while True:
                A = sp.diags(M / dt) - Jm
                dq = splu(A.tocsc()).solve(F)
                qn = q + dq
                R, L, _ = self.fields(qn)
                k = 0.5 * np.trace(R, axis1=1, axis2=2)[self.i0:self.i1]
                k0 = 0.5 * np.trace(self.fields(q)[0], axis1=1, axis2=2)[self.i0:self.i1]
                dL = np.abs(dq[:nloc].reshape(m, nv)[:, self.lcol]).max()
                ok = np.all(np.isfinite(qn)) and np.all(k > 0.2 * k0) and dL < 1.0
                if ok:
                    ok = np.max(k) < 3 * np.max(k0) + 1e-12
                if ok:
                    Fn = self.residual(qn)
                    ok = np.all(np.isfinite(Fn))
                if ok:
                    break
                dt /= 3
                if dt < 1e-12 * unit:
                    raise RuntimeError("pseudo-time step collapsed")
            q, F = qn, Fn
            out = np.array(list(self.outputs(q).values()))
            change = np.inf if out_old is None else np.max(np.abs(out - out_old) / np.abs(out))
            out_old = out
            rel = np.abs(dq[:nloc].reshape(m, nv))
            rel = max(rel[:, self.lcol:].max(), rel[:, :self.lcol].max() / np.max(k))
            if verbose:
                print(it, f"dt={dt:.2e} dq={rel:.2e} out={out}")
            hist = hist + 1 if (change < tol and rel < 1e-7 and dt >= 0.99 * dtmax) else 0
            if hist >= 2:
                self.iterations = it + 1
                return q
            dt = min(dt * 1.3, dtmax)
        raise RuntimeError(f"no convergence in {maxit} iterations, last change {change:.2e}")

    def laminar(self):
        """Laminar solution of the same mean-flow discretisation (all stresses zero)."""
        q = np.zeros(self.m * self.nv + self.ng)
        if self.flow in ("cp_cheng", "injection"):    # Newton on the discrete mean flow (stresses zero)
            nloc = self.m * self.nv
            free = np.r_[np.arange(self.m) * self.nv + self.nv - 1 if self.field_u else np.arange(0),
                         np.arange(nloc, nloc + self.ng)].astype(int)
            rows = np.r_[free[:-self.ng], np.arange(nloc, nloc + self.ng)].astype(int)
            q[-self.ng:] = 1e-3
            for _ in range(20):
                J = self.jacobian_mean(q, free, rows)
                q[free] -= np.linalg.solve(J, self.residual(q)[rows])
            return q
        if self.ng:
            Mg = np.array([r[2] for r in self.rows])
            q[-self.ng:] = np.linalg.solve(Mg, [r[4] - r[3] for r in self.rows])
        return q

    def jacobian_mean(self, q, free, rows):
        """Dense finite-difference Jacobian of the mean-flow unknowns (laminar check only)."""
        F0 = self.residual(q)
        J = np.empty((len(rows), len(free)))
        for k, i in enumerate(free):
            qp = q.copy()
            qp[i] += 1e-7
            J[:, k] = (self.residual(qp) - F0)[rows] / 1e-7
        return J

    # -------------------------------------------------------------- outputs
    def outputs(self, q):
        R, L, glob = self.fields(q)
        x, nu, w = self.x, self.nu, self.w
        U1, f = self.shear(R, glob, self.velocity(q))
        flow = self.flow
        tau = nu * U1                                   # wall shear stress where y = wall
        if flow == "open_channel":
            return {"Ub_plus": 1 / np.sqrt(tau[0])}
        if flow == "annulus":
            return {"Cf_inner": 2 * abs(tau[0]), "Cf_outer": 2 * abs(tau[-1])}
        if flow in ("cp_kkh", "cp_flowrate"):
            half = 0.5 if flow == "cp_flowrate" else 1.0
            fixed, moving = (tau[0], tau[-1]) if flow == "cp_kkh" else (tau[-1], tau[0])
            return {"Retau_fixed": np.sqrt(abs(fixed)) * half / nu, "Retau_moving": np.sqrt(abs(moving)) * half / nu}
        if flow == "cp_cpqs":
            return {"Retau_fpg": np.sqrt(abs(tau[0])) / nu}
        if flow == "cp_cheng":
            return {"Retau_top": np.sqrt(abs(tau[0])) / nu}
        if flow == "injection":
            return {"Cf_blown": 2 * abs(tau[0]), "Cf_suction": 2 * abs(tau[-1])}
        if flow == "channel":
            ut = np.sqrt(nu * U1[0])
            Ub = np.sum(w * (1 - x) * U1)
            return {"Ub_plus": Ub / ut, "Uc_plus": np.sum(w * U1) / ut, "Cf": 2 * ut ** 2 / Ub ** 2}
        if flow in ("pipe", "rotating_pipe"):
            ut2 = -nu * U1[-1]
            return {"lambda": 8 * ut2, "Ub_plus": 1 / np.sqrt(ut2)}
        if flow == "couette":
            return {"Cf": 2 * nu * U1[0]}
        if flow == "rotating_channel":
            return {"Retau_unstable": np.sqrt(abs(nu * U1[0])) / nu,
                    "Retau_stable": np.sqrt(abs(nu * U1[-1])) / nu}
        tau = nu * x * f
        return {"Cf_convex": 2 * abs(tau[0]), "Cf_concave": 2 * abs(tau[-1])}

    def nut_max(self, q):
        """Largest k/om over nu (laminar if below 1, SPEC section 4)."""
        R, L, _ = self.fields(q)
        k = 0.5 * np.trace(R, axis1=1, axis2=2)
        return np.max(k * self.g ** 2 / np.exp(L)) / self.nu

    def diagnostics(self, q):
        """Smallest normal stress at an unknown node, and largest |R_ij|/sqrt(R_ii R_jj) where k > k_max/1000."""
        R = self.fields(q)[0][self.i0:self.i1]
        k = 0.5 * np.trace(R, axis1=1, axis2=2)
        mn = min(np.min(R[:, i, i]) for i in range(3))
        cs = 0.0
        sel = k > 1e-3 * k.max()
        for i, j in self.comps:
            if i != j:
                cs = max(cs, np.max(np.abs(R[sel, i, j]) / np.sqrt(np.abs(R[sel, i, i] * R[sel, j, j]))))
        return mn, cs
