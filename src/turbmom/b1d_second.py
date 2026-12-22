"""Independent second 1-D RANS solver for the B1D verification cases.

Written from reports/turbmom_ops/b1d/solver_equations.md only.

Method
  * continuous spectral elements (degree P Lagrange polynomials on Gauss-Lobatto nodes, Gauss quadrature),
    exponentially graded towards every wall, element boundary where the wall distance has its kink;
  * omega is not an unknown: the unknown is q with omega = exp(q)/s^2, s(y) a smooth wall-distance function plus a
    length d0 (d0 = 0 on a smooth wall, where q = ln(6 nu/beta) exactly; d0 = sqrt(6 nu/(beta omega_w)) on a rough
    wall, where omega_w is finite). The omega equation is tested with v*s^4, which removes the singularity;
  * unknown forcing, pressure level, rough-wall friction velocity and the sink-layer domain length are extra
    unknowns with their constraint equations, solved in the same Newton system;
  * Jacobian by complex step, sparse LU, pseudo-transient continuation (implicit Euler, growing step);
  * h-refinement (elements doubled) until the outputs change by less than the target.

solve(case, model, **kw) -> dict.  model: "lam", "sa", "kw", "sst".
kw: inertial=True (rotating side cases), const_mu=True (compressible constant viscosity), P (degree),
    levels (element counts), tol (refinement target), verbose.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import json
import sys
import time

import numpy as np
import scipy.sparse as sp
from numpy.polynomial import legendre as leg
from scipy.sparse.linalg import splu

H_CS = 1e-30
GAMMA, SUTH, PRT = 1.4, 0.41, 0.9


# --------------------------------------------------------------------------- complex-step safe helpers
def cmax(a, b):
    return np.where(np.real(a) >= np.real(b), a, b)


def cmin(a, b):
    return np.where(np.real(a) <= np.real(b), a, b)


def cabs(a):
    return np.where(np.real(a) >= 0, a, -a)


# --------------------------------------------------------------------------- reference element
def gll(P):
    c = np.zeros(P + 1)
    c[P] = 1
    x = np.concatenate(([-1.0], np.sort(np.real(leg.legroots(leg.legder(c)))), [1.0]))
    return x


def lagrange(nodes, x):
    """values and derivatives of the Lagrange basis on `nodes` at points x"""
    n = len(nodes)
    V = leg.legvander(nodes, n - 1)
    C = np.linalg.inv(V)  # coefficients, one column per basis function
    val = leg.legvander(x, n - 1) @ C
    dC = leg.legder(C, axis=0)
    der = leg.legvander(x, n - 2) @ dC
    return val, der

SINK_OMEGA_FLOOR = 1e-7          # units of U_e / L, SPEC section 4
START_LIST = (1.0, 10.0, 0.1)    # factors on the starting k and nu~, tried in this order (see solve)


class Mesh:
    def __init__(self, edges, P):
        self.P, self.edges = P, edges
        self.ne = len(edges) - 1
        self.ref = gll(P)
        xq, wq = leg.leggauss(P + 3)
        self.phi, dphi = lagrange(self.ref, xq)
        h = np.diff(edges)
        self.x = edges[:-1, None] + 0.5 * h[:, None] * (xq[None, :] + 1)
        self.w = 0.5 * h[:, None] * wq[None, :]
        self.dphi = dphi[None, :, :] * (2 / h)[:, None, None]
        self.nn = self.ne * P + 1
        self.conn = P * np.arange(self.ne)[:, None] + np.arange(P + 1)[None, :]
        nodes = np.empty(self.nn)
        nodes[self.conn] = edges[:-1, None] + 0.5 * h[:, None] * (self.ref[None, :] + 1)
        self.nodes = nodes

    def interp(self, f):
        fe = f[self.conn]
        return np.einsum("qi,ei->eq", self.phi, fe), np.einsum("eqi,ei->eq", self.dphi, fe)

    def eval(self, f, y):
        e = np.clip(np.searchsorted(self.edges, y, side="right") - 1, 0, self.ne - 1)
        xi = 2 * (y - self.edges[e]) / (self.edges[e + 1] - self.edges[e]) - 1
        val, _ = lagrange(self.ref, xi)
        return np.einsum("ki,ki->k", val, f[self.conn[e]])

    def point_value(self, node):
        r = np.zeros(self.nn)
        r[node] = 1
        return r

    def end_derivative(self, top):
        e = self.ne - 1 if top else 0
        h = self.edges[e + 1] - self.edges[e]
        _, der = lagrange(self.ref, np.array([1.0 if top else -1.0]))
        r = np.zeros(self.nn)
        r[self.conn[e]] = der[0] * 2 / h
        return r


def graded(length, y0, n):
    """element edges 0..length, exponentially refined towards 0; y0 = inner length of the map"""
    s = np.linspace(0, 1, n + 1)
    b = np.log1p(length / y0)
    y = y0 * np.expm1(s * b)
    y[-1] = length
    return y


# --------------------------------------------------------------------------- problem definition
class Problem:
    def __init__(self, case, model, inertial=False, const_mu=False, rough=True, kap_inf=2.25e-7, start_mult=1.0):
        c = dict(case)
        self.c, self.model = c, model
        fl = self.flow = c["flow"]
        self.m = 0
        self.inertial = inertial
        self.const_mu = const_mu
        self.comp = fl.startswith("compressible")
        self.sink = fl == "sink"
        self.azim = fl == "curved_channel"
        self.V = 0.0
        self.G = 0.0  # prescribed forcing
        self.Om = 0.0
        self.Wsub = 0.0  # rotating channel inertial: W = |u' - Ro|
        self.ks = 0.0
        self.a, self.b = 0.0, 1.0
        self.walls = (True, False)  # lower, upper
        self.ubc = {0: 0.0}  # end index 0/1 -> velocity
        self.glob = {}
        self.kap_inf = kap_inf
        self.start_mult = start_mult            # factor on the starting turbulence (k, nu~)
        ut = c["utau"]
        self.ut0 = ut
        self.L = 1.0
        nu = 1.0
        if fl == "channel":
            nu = 1.0 / c["Re_tau"]
            self.G = 1.0
        elif fl in ("pipe", "rough_pipe"):
            self.m = 1
            self.walls = (False, True)
            self.ubc = {1: 0.0}
            nu = 2.0 / c.get("Re_b", c.get("Re_D"))
            self.glob["G"] = 2 * ut ** 2
            if fl == "rough_pipe" and rough:
                self.ks = 1.0 / c["r_over_k"]
        elif fl == "open_channel":
            nu = 1.0 / c["Re_b"]
            self.glob["G"] = ut ** 2
        elif fl == "couette":
            nu = 1.0 / c["Re_c"]
            self.ubc = {0: 0.0, 1: 1.0}
        elif fl == "annulus":
            self.m = 1
            al = c["alpha"]
            self.a = al / (1 - al)
            self.b = self.a + 1
            self.walls = (True, True)
            self.ubc = {0: 0.0, 1: 0.0}
            nu = 1.0 / c["R_b"]
            self.glob["G"] = 2 * ut ** 2
            self.L = 0.5
        elif fl == "cp_kkh":
            self.b, self.walls = 2.0, (True, True)
            self.ubc = {0: 0.0, 1: 1.0}
            nu = 1.0 / c["Re_w"]
            self.G = c["P"]
        elif fl == "cp_flowrate":
            self.walls = (True, True)
            self.ubc = {0: c["Re_w"] / c["Re_q"], 1: 0.0}
            nu = 1.0 / c["Re_q"]
            self.glob["G"] = 2 * ut ** 2
            self.L = 0.5
        elif fl == "cp_cpqs":
            self.a, self.b, self.walls = -1.0, 1.0, (True, True)
            self.ubc = {0: -1.0, 1: 1.0}
            nu = 1.0 / c["Re"]
            self.G = c["P"]
        elif fl == "cp_cheng":
            self.b, self.walls = 2.0, (True, True)
            self.ubc = {0: 0.0}
            nu = 1.0 / c["Re"]
            self.glob["G"] = ut ** 2 / 2
        elif fl == "rotating_channel":
            nu = 1.0 / c["Re_b"]
            self.glob["G"] = ut ** 2
            if inertial:
                self.b, self.walls = 2.0, (True, True)
                self.ubc = {0: 0.0, 1: 0.0}
                self.Wsub = c["Ro"]
        elif fl == "rotating_pipe":
            # relative swirl w satisfies (r^2 nu_eff r (w/r)')' = 0 with w(1)=0 and regularity: w = 0 exactly
            self.m = 1
            self.walls = (False, True)
            self.ubc = {1: 0.0}
            nu = 2.0 / c["Re_b"]
            self.glob["G"] = 2 * ut ** 2
            if inertial:
                self.Om = c["N"]
        elif fl == "curved_channel":
            self.m = 1  # turbulence operators are cylindrical (the momentum one is handled by `azim`)
            self.a, self.b = c["R"] - 0.5, c["R"] + 0.5
            self.walls = (True, True)
            self.ubc = {0: 0.0, 1: 0.0}
            nu = 1.0 / c["Re_b"]
            self.glob["G"] = 2 * ut ** 2 * c["R"]
            self.L = 0.5
        elif fl == "injection":
            self.b, self.walls = 2.0, (True, True)
            self.ubc = {0: 0.0, 1: 0.0}
            nu = 2.0 / c["Re_m"]
            self.V = c["v_over_Um"]
            self.glob["G"] = ut ** 2
        elif fl == "rough_channel":
            nu = 1.0 / c["Re_tau"]
            self.G = 1.0
            if rough:
                self.ks = c["ks_over_delta"] if "ks_over_delta" in c else c["ks_over_k"] * c["k_over_H"]
        elif self.comp:
            if fl == "compressible_pipe":
                self.m = 1
                self.walls = (False, True)
                self.ubc = {1: 0.0}
            else:
                self.ubc = {0: 0.0}
            nu = 2.0 / c["Re_b"]  # = mu_w
            self.M, self.Pr = c["M"], c["Pr"]
            self.glob["G"] = (1 + self.m) * ut ** 2
            self.glob["p"] = 1.4
        elif self.sink:
            nu = c["K"]
            self.walls = (True, False)
            self.ubc = {0: 0.0, 1: 1.0}
            self.glob["ee"] = 3 * c["delta"]
            self.ee0 = 3 * c["delta"]
            self.L = c["delta"]
        else:
            raise ValueError(fl)
        self.nu = nu
        self.beta_w = {"kw": 0.0708, "sst": 0.075}.get(model, 0.075)

        turb = {"lam": [], "sa": ["nt"], "kw": ["k", "q"], "sst": ["k", "q"]}[model]
        self.fields = ["u"] + (["th"] if self.comp else []) + turb
        # rough wall (the walls of the two rough flows are single)
        self.rough_wall = None
        if self.ks > 0:
            self.rough_wall = 0 if self.walls[0] else 1
            if model in ("kw", "sst"):
                self.glob["ut"] = ut
                omw = self.omega_rough(ut)
                self.d0 = float(np.sqrt(6 * nu / (self.beta_w * omw)))
        self.gnames = list(self.glob)

    def omega_rough(self, ut):
        ksp = ut * self.ks / self.nu
        big = np.real(ksp) > (5 if self.model == "kw" else 25)
        if self.model == "kw":
            SR = 100 / ksp + ((200 / ksp) ** 2 - 100 / ksp) * np.exp(5 - ksp) if big else (200 / ksp) ** 2
        else:
            SR = 100 / ksp if big else (50 / ksp) ** 2
        return ut ** 2 * SR / self.nu

    # ---------------- mesh
    def mesh(self, n, P):
        nu, ut = self.nu, self.ut0
        lam = self.model == "lam"
        if self.sink:
            y0 = (1e3 if lam else 3 * nu / ut) / self.ee0
            inner = graded(1 / 3, min(y0, 10.0), n)
            if lam:
                inner = np.linspace(0, 1 / 3, n + 1)
            # outer part: refined towards the edge, where omega (and k) have a thin layer
            s_ = np.linspace(0, 1, int(1.5 * n) + 1)
            outer = 1 / 3 + 2 / 3 * (0.6 * s_ + 0.4 * np.sin(0.5 * np.pi * s_))
            outer[-1] = 1.0
            return Mesh(np.concatenate([inner, outer[1:]]), P)
        a, b = self.a, self.b
        y0 = 4 * nu / (ut * (1.0 if not self.comp else 0.8))
        if self.ks > 0:
            y0 = max(y0, 0.1 * self.ks)
        if all(self.walls):
            half = (b - a) / 2
            g = graded(half, half if lam else y0, n)
            e = np.concatenate([a + g, (b - g[::-1])[1:]])
        else:
            g = graded(b - a, (b - a) if lam else y0, int(1.5 * n))
            e = a + g if self.walls[0] else b - g[::-1]
        return Mesh(e, P)

    # ---------------- geometry
    def dist(self, y):
        if all(self.walls):
            return np.minimum(y - self.a, self.b - y)
        return y - self.a if self.walls[0] else self.b - y

    def sfun(self, y, ee=None):
        """smooth wall function s and ds/dy"""
        if self.sink:  # y is x in (0,1)
            eta = ee * y
            L = ee / 4
            return eta / (1 + eta / L), 1 / (1 + eta / L) ** 2
        a, b = self.a, self.b
        if all(self.walls):
            s = (y - a) * (b - y) / (b - a)
            ds = (a + b - 2 * y) / (b - a)
        else:
            H = b - a
            t = y - a if self.walls[0] else b - y
            s = t * (2 * H - t) / (2 * H)
            ds = (H - t) / H * (1 if self.walls[0] else -1)
        if self.ks > 0:
            s = s + self.d0
        return s, ds

    # ---------------- pointwise physics
    def props(self, th, g):
        if not self.comp:
            return 1.0, self.nu
        rho = g["p"] / th
        if self.const_mu:
            return rho, self.nu
        return rho, self.nu * th ** 1.5 * (1 + SUTH) / (th + SUTH)

    def point(self, y, v, dv, g):
        """returns A (coef of test derivative), B (coef of test value), mass coefficients, mu_t/mu"""
        A, B, M = {}, {}, {}
        x = y
        if self.sink:
            ee = g["ee"]
            y = ee * x
            dv = {n: dv[n] / ee for n in dv}
        th = v.get("th", 1.0)
        rho, mu = self.props(th, g)
        nu = mu / rho
        r = x if self.m == 1 else 1.0
        rm = r if self.m == 1 else 1.0
        u, du = v["u"], dv["u"]
        if self.azim:
            shear = du - u / y
            S = cabs(shear)
            W = cabs(du + u / y + 2 * self.Om)
        else:
            shear = du
            S = cabs(du)
            if self.Wsub:
                W = cabs(du - self.Wsub)
            elif self.Om:
                W = np.sqrt(du ** 2 + (2 * self.Om) ** 2)
            else:
                W = S
        if self.sink:
            W = S
        d = self.dist(y) if not self.sink else y
        G = g.get("G", self.G)
        mut = 0.0 * u
        V = self.V
        model = self.model

        if model == "sa":
            nt, dnt = v["nt"], dv["nt"]
            cb1, cb2, sig, kap, cw2, cw3, cv1, ct3, ct4 = 0.1355, 0.622, 2 / 3, 0.41, 0.3, 2.0, 7.1, 1.2, 0.5
            cw1 = cb1 / kap ** 2 + (1 + cb2) / sig
            ds = d + 0.03 * self.ks
            chi = nt / nu
            if self.ks > 0:
                chi = chi + 0.5 * self.ks / ds
            chi3 = chi * chi * chi
            fv1 = chi3 / (chi3 + cv1 ** 3)
            if self.ks > 0:
                fv2 = 1 - nt / (nu + nt * fv1)
            else:
                fv2 = 1 - chi / (1 + chi * fv1)
            ft2 = ct3 * np.exp(-ct4 * chi * chi)
            Sb = nt * fv2 / (kap ** 2 * ds ** 2)
            c2, c3 = 0.7, 0.9
            br = np.real(Sb) >= -c2 * np.real(W)
            den = np.where(br, 1.0, (c3 - 2 * c2) * W - Sb)
            St = np.where(br, W + Sb, W + W * (c2 ** 2 * W + c3 * Sb) / den)
            St = cmax(St, 1e-10)
            rr = cmin(nt / (St * kap ** 2 * ds ** 2), 10.0)
            gg = rr + cw2 * (rr ** 6 - rr)
            fw = gg * ((1 + cw3 ** 6) / (gg ** 6 + cw3 ** 6)) ** (1 / 6)
            mut = rho * nt * fv1
            src = (cb1 * (1 - ft2) * St * nt - (cw1 * fw - cb1 * ft2 / kap ** 2) * (nt / ds) ** 2
                   + cb2 / sig * dnt ** 2 - V * dnt)
            A["nt"] = -rm * (nu + nt) * dnt / sig
            B["nt"] = rm * src
            M["nt"] = rm
        elif model in ("kw", "sst"):
            k, dk, q, dq = v["k"], dv["k"], v["q"], dv["q"]
            ee = g.get("ee")
            s, dsdx = self.sfun(x, ee)
            eq = np.exp(q)
            om = eq / s ** 2
            dom_om = dq - 2 * dsdx / s  # om'/om
            dom = om * dom_om
            kp = cmax(k, 0.0)
            if model == "kw":
                wh = cmax(om, (7 / 8) * S / 0.3)
                mut = rho * kp / wh
                Dk = mu + 0.6 * rho * kp / om
                Dw = mu + 0.5 * rho * kp / om
                Pk = cmin(mut * S ** 2, 20 * 0.09 * rho * om * kp)
                ksrc = Pk - 0.09 * rho * om * k
                Pw = (13 / 25) * rho * S ** 2 * om / wh
                Xd = (1 / 8) * (rho / om) * cmax(dk * dom, 0.0)
                wsrc_reg = Pw + Xd  # everything but destruction
                beta = 0.0708
            else:
                bs, a1, kap = 0.09, 0.31, 0.41
                sk1, sw1, be1, sk2, sw2, be2 = 0.85, 0.5, 0.075, 1.0, 0.856, 0.0828
                sqk = np.sqrt(cmax(k, 1e-30))
                nuterm = 500 * nu / (d ** 2 * om)
                turb = sqk / (bs * om * d)
                CD = cmax(2 * rho * sw2 * dk * dom_om, 1e-20)
                arg1 = cmin(cmax(turb, nuterm), 4 * rho * sw2 * kp / (CD * d ** 2))
                F1 = np.tanh(cmin(arg1, 10.0) ** 4)
                arg2 = cmax(2 * turb, nuterm)
                F2 = np.tanh(cmin(arg2, 30.0) ** 2)
                al1 = be1 / bs - sw1 * kap ** 2 / np.sqrt(bs)
                al2 = be2 / bs - sw2 * kap ** 2 / np.sqrt(bs)

                def bl(p1, p2):
                    return F1 * p1 + (1 - F1) * p2

                mut = rho * a1 * kp / cmax(a1 * om, W * F2)
                Dk = mu + bl(sk1, sk2) * mut
                Dw = mu + bl(sw1, sw2) * mut
                ksrc = cmin(mut * W ** 2, 20 * bs * rho * om * kp) - bs * rho * om * k
                beta = bl(be1, be2)
                wsrc_reg = bl(al1, al2) * rho * W ** 2 + 2 * (1 - F1) * rho * sw2 * dk * dom_om
            if self.sink:
                ksrc = ksrc - 2 * u * k
            A["k"] = -rm * Dk * dk
            B["k"] = rm * (ksrc - rho * V * dk)
            M["k"] = rm * rho
            # omega equation tested with v*s^4
            om_s4 = eq * s ** 2
            dom_s4 = eq * (dq * s ** 2 - 2 * dsdx * s)
            dom_s3 = eq * (dq * s - 2 * dsdx)
            s4 = s ** 4
            # d/dx of s^4 is 4 s^3 ds/dx; physical derivative for the sink is taken with s'(eta)
            src_s4 = s4 * wsrc_reg - beta * rho * eq ** 2 - rho * V * dom_s4
            if self.sink:
                # SPEC section 4: inside the domain omega does not fall below 1e-7 U_e/L (a numerical floor)
                src_s4 = src_s4 - 2 * u * (om_s4 - SINK_OMEGA_FLOOR * s4)
            A["q"] = -rm * Dw * dom_s4
            B["q"] = -rm * Dw * dom_s3 * 4 * dsdx + rm * src_s4
            M["q"] = rm * rho * om_s4

        mueff = mu + mut
        if self.azim:
            A["u"] = -y ** 2 * mueff * shear
            B["u"] = G * y
            M["u"] = y ** 2
        elif self.sink:
            A["u"] = -mueff * du
            B["u"] = 1 - u * u
            M["u"] = 1.0 + 0 * y
        else:
            A["u"] = -rm * mueff * du
            B["u"] = rm * (G - rho * V * du)
            M["u"] = rm * rho
        if self.comp:
            dth = dv["th"]
            A["th"] = -rm * (mu / self.Pr + mut / PRT) * dth
            B["th"] = rm * (GAMMA - 1) * self.M ** 2 * mueff * du ** 2
            M["th"] = rm * rho / th

        if self.sink:  # integrate in x: d(eta) = ee dx, v_eta = v_x/ee
            A = {n: A[n] for n in A}  # A * ee / ee
            B = {n: B[n] * ee for n in B}
            M = {n: M[n] * ee for n in M}
            if "q" in A:
                # s^4 derivative was taken with respect to eta already (dsdx = ds/deta)
                pass
        return A, B, M, mut / mu

    # ---------------- constraints: list of (integrands, point functionals, function(I, P, g))
    def constraints(self, mesh):
        fl, out = self.flow, []
        # u_b is the area mean in r; on the curved channel int w r dr / (r_c H) (SPEC section 4).  c["bulk"] = "gap"
        # gives the plain mean, a side value only
        cyl = self.m == 1 and not (self.azim and self.c.get("bulk") == "gap")
        r = (lambda y: y) if cyl else (lambda y: np.ones_like(y))
        area = (self.b ** 2 - self.a ** 2) / 2 if cyl else self.b - self.a
        nn = mesh.nn
        mean_u = lambda y, v, g: r(y) * v["u"] / area
        for name in self.gnames:
            if name == "G":
                if self.comp:
                    out.append(([lambda y, v, g: r(y) * v["u"] / v["th"], lambda y, v, g: r(y) / v["th"]], [],
                                lambda I, P, g: I[0] / I[1] - 1))
                elif fl == "cp_cheng":
                    out.append(([mean_u], [("u", mesh.point_value(nn - 1))],
                                lambda I, P, g: (P[0] / 2) ** 2 + (I[0] - P[0] / 2) ** 2 - 1))
                else:
                    out.append(([mean_u], [], lambda I, P, g: I[0] - 1))
            elif name == "p":
                out.append(([lambda y, v, g: r(y) * g["p"] / v["th"] / area], [], lambda I, P, g: I[0] - 1))
            elif name == "ut":
                top = self.rough_wall == 1
                sign = -1 if top else 1
                out.append(([], [("u", mesh.end_derivative(top))],
                            lambda I, P, g, sign=sign: g["ut"] ** 2 - sign * self.nu * P[0]))
            elif name == "ee":
                iv = self.n_inner * mesh.P
                out.append(([], [("u", mesh.point_value(iv))], lambda I, P, g: P[0] - 0.99))
        return out


# --------------------------------------------------------------------------- discrete system
class System:
    def __init__(self, prob, n, P):
        self.p = prob
        mesh = self.mesh = prob.mesh(n, P)
        prob.n_inner = n
        self.F = prob.fields
        self.nf, self.nn = len(self.F), mesh.nn
        self.ng = len(prob.gnames)
        self.N = self.nf * self.nn + self.ng
        self.cons = prob.constraints(mesh)
        conn = mesh.conn
        nl = mesh.P + 1
        self.rows = np.repeat(conn, nl, axis=1).ravel()
        self.cols = np.tile(conn, (1, nl)).ravel()
        # Dirichlet nodes: (global dof index, value function(g))
        self.bc = []
        nn = self.nn
        for fi, f in enumerate(self.F):
            for end, node in ((0, 0), (1, nn - 1)):
                val = None
                wall = prob.walls[end]
                if f == "u" and end in prob.ubc:
                    val = (lambda g, v=prob.ubc[end]: v)
                elif f == "th" and wall:
                    val = lambda g: 1.0
                elif f == "nt":
                    if wall and not prob.ks > 0:
                        val = lambda g: 0.0
                    elif prob.sink and end == 1:
                        val = lambda g: 3 * prob.nu
                elif f == "k":
                    if wall:
                        val = lambda g: 0.0
                    elif prob.sink and end == 1:
                        val = lambda g: prob.kap_inf
                elif f == "q":
                    if wall:
                        if prob.ks > 0:
                            val = lambda g: np.log(prob.omega_rough(g["ut"]) * prob.d0 ** 2)
                        elif prob.comp:
                            val = lambda g: np.log(6 * prob.nu / (g["p"] * prob.beta_w))
                        else:
                            val = lambda g: np.log(6 * prob.nu / prob.beta_w)
                    elif prob.sink and end == 1:
                        val = lambda g: np.log(10 * prob.sfun(1.0, g["ee"])[0] ** 2)
                if val is not None:
                    self.bc.append((fi * nn + node, val))
        self.bcdofs = np.array([b[0] for b in self.bc], dtype=int)

    def split(self, U):
        nn = self.nn
        v = {f: U[i * nn:(i + 1) * nn] for i, f in enumerate(self.F)}
        g = {n: U[self.nf * nn + i] for i, n in enumerate(self.p.gnames)}
        return v, g

    def quad(self, U):
        v, g = self.split(U)
        val, der = {}, {}
        for f in self.F:
            val[f], der[f] = self.mesh.interp(v[f])
        return val, der, g

    def scatter(self, arr):
        return np.bincount(self.mesh.conn.ravel(), weights=arr.ravel(), minlength=self.nn)

    def interior_residual(self, U):
        """weak residual without boundary conditions"""
        m = self.mesh
        val, der, g = self.quad(U)
        A, B, M, mr = self.p.point(m.x, val, der, g)
        R = {}
        for f in self.F:
            Re = (np.einsum("eq,eqi->ei", m.w * A[f], m.dphi)
                  + np.einsum("eq,qi->ei", m.w * (B[f] + 0 * m.x), m.phi))
            R[f] = self.scatter(Re)
        return R, mr

    def assemble(self, U, dt):
        m, p = self.mesh, self.p
        nn, nf, ng = self.nn, self.nf, self.ng
        val, der, g = self.quad(U)
        x = m.x
        A0, B0, M, mr = p.point(x, val, der, g)
        R = np.zeros(self.N)
        for i, f in enumerate(self.F):
            Re = (np.einsum("eq,eqi->ei", m.w * A0[f], m.dphi)
                  + np.einsum("eq,qi->ei", m.w * (B0[f] + 0 * x), m.phi))
            R[i * nn:(i + 1) * nn] = self.scatter(Re)
        data, rows, cols = [], [], []
        phi = np.broadcast_to(m.phi[None], m.dphi.shape)
        for j, h in enumerate(self.F):
            v2 = dict(val)
            v2[h] = val[h] + 1j * H_CS
            Av, Bv, _, _ = p.point(x, v2, der, g)
            d2 = dict(der)
            d2[h] = der[h] + 1j * H_CS
            Ad, Bd, _, _ = p.point(x, val, d2, g)
            for i, f in enumerate(self.F):
                Ke = 0
                for Z, test, trial in ((Av[f], m.dphi, phi), (Ad[f], m.dphi, m.dphi),
                                       (Bv[f], phi, phi), (Bd[f], phi, m.dphi)):
                    c = np.imag(Z + 0j * x) / H_CS * m.w
                    if np.any(c):
                        Ke = Ke + np.einsum("eq,eqi,eqj->eij", c, test, trial, optimize=True)
                if i == j and dt is not None:
                    Ke = Ke - np.einsum("eq,eqi,eqj->eij", m.w * (M[f] + 0 * x) / dt, phi, phi, optimize=True)
                if np.isscalar(Ke):
                    continue
                data.append(Ke.ravel())
                rows.append(i * nn + self.rows)
                cols.append(j * nn + self.cols)
        # global columns
        Jg = np.zeros((self.N, ng))
        for k, name in enumerate(p.gnames):
            g2 = dict(g)
            g2[name] = g[name] + 1j * H_CS
            Ag, Bg, _, _ = p.point(x, val, der, g2)
            for i, f in enumerate(self.F):
                Re = (np.einsum("eq,eqi->ei", m.w * np.imag(Ag[f] + 0j * x) / H_CS, m.dphi)
                      + np.einsum("eq,qi->ei", m.w * np.imag(Bg[f] + 0j * x) / H_CS, m.phi))
                Jg[i * nn:(i + 1) * nn, k] = self.scatter(Re)
        # rough-wall Robin condition of S-A
        if "nt" in self.F and p.ks > 0:
            i = self.F.index("nt")
            node = 0 if p.rough_wall == 0 else nn - 1
            rm = m.nodes[node] if p.m == 1 else 1.0
            dof = i * nn + node
            nt = U[dof]
            c = rm / (0.03 * p.ks) / (2 / 3)
            R[dof] -= c * (p.nu + nt) * nt
            data.append(np.array([-c * (p.nu + 2 * nt)]))
            rows.append(np.array([dof]))
            cols.append(np.array([dof]))
        data = np.concatenate(data)
        rows = np.concatenate(rows)
        cols = np.concatenate(cols)
        # constraints
        Jc = np.zeros((ng, self.N))
        for k, (integrands, points, fun) in enumerate(self.cons):
            I = [np.sum(m.w * fn(x, val, g)) for fn in integrands]
            P = [functional @ U[self.F.index(f) * nn:(self.F.index(f) + 1) * nn] for f, functional in points]
            row = nf * nn + k
            R[row] = np.real(fun(I, P, g))
            dI = []
            for a in range(len(I)):
                I2 = list(I)
                I2[a] = I[a] + 1j * H_CS
                dI.append(np.imag(fun(I2, P, g)) / H_CS)
            for a, fn in enumerate(integrands):
                for j, h in enumerate(self.F):
                    v2 = dict(val)
                    v2[h] = val[h] + 1j * H_CS
                    c = np.imag(fn(x, v2, g) + 0j * x) / H_CS * m.w
                    Jc[k, j * nn:(j + 1) * nn] += dI[a] * self.scatter(np.einsum("eq,qi->ei", c, m.phi))
                for kk, name in enumerate(p.gnames):
                    g2 = dict(g)
                    g2[name] = g[name] + 1j * H_CS
                    Jc[k, nf * nn + kk] += dI[a] * np.sum(m.w * np.imag(fn(x, val, g2) + 0j * x)) / H_CS
            for a, (f, functional) in enumerate(points):
                P2 = list(P)
                P2[a] = P[a] + 1j * H_CS
                j = self.F.index(f)
                Jc[k, j * nn:(j + 1) * nn] += np.imag(fun(I, P2, g)) / H_CS * functional
            for kk, name in enumerate(p.gnames):
                g2 = dict(g)
                g2[name] = g[name] + 1j * H_CS
                Jc[k, nf * nn + kk] += np.imag(fun(I, P, g2)) / H_CS
        J = sp.coo_matrix((data, (rows, cols)), shape=(self.N, self.N)).tocsr()
        if ng:
            Z = np.zeros((self.N, self.N - ng))
            del Z
            Jgs = sp.hstack([sp.csr_matrix((self.N, self.N - ng)), sp.csr_matrix(Jg)])
            Jcs = sp.vstack([sp.csr_matrix((self.N - ng, self.N)), sp.csr_matrix(Jc)])
            J = J + Jgs.tocsr() + Jcs.tocsr()
        # Dirichlet rows
        keep = np.ones(self.N)
        keep[self.bcdofs] = 0
        J = sp.diags(keep) @ J
        er, ec, ev = [], [], []
        for dof, fn in self.bc:
            R[dof] = U[dof] - np.real(fn(g))
            er.append(dof)
            ec.append(dof)
            ev.append(1.0)
            for kk, name in enumerate(p.gnames):
                g2 = dict(g)
                g2[name] = g[name] + 1j * H_CS
                dv = np.imag(fn(g2)) / H_CS
                if dv:
                    er.append(dof)
                    ec.append(nf * nn + kk)
                    ev.append(-dv)
        J = J + sp.coo_matrix((ev, (er, ec)), shape=(self.N, self.N))
        return R, J.tocsc(), float(np.max(np.real(mr)))

    def linear_solve(self, J, R, active):
        idx = np.flatnonzero(active)
        J = J[idx][:, idx]
        scale = np.asarray(abs(J).max(axis=1).todense()).ravel()
        scale[scale == 0] = 1
        D = sp.diags(1 / scale)
        lu = splu((D @ J).tocsc())
        rhs = -R[idx] / scale
        sol = lu.solve(rhs)
        sol += lu.solve(rhs - (D @ J) @ sol)
        out = np.zeros(self.N)
        out[idx] = sol
        return out

    # ------------- initial state
    def initial(self):
        p, m = self.p, self.mesh
        nn = self.nn
        U = np.zeros(self.N)
        v = {f: U[i * nn:(i + 1) * nn] for i, f in enumerate(self.F)}
        ut, nu = p.ut0, p.nu
        for i, n in enumerate(p.gnames):
            U[self.nf * nn + i] = p.glob[n]
        g = self.split(U)[1]
        y = m.nodes
        if p.sink:
            eta = y * g["ee"]
            d = eta
            delta = p.c["delta"]
            L = delta
            if p.model == "lam":
                v["u"][:] = np.tanh(eta / np.sqrt(2 * nu))
            else:
                v["u"][:] = np.clip(eta / delta, 0, 1) ** (1 / 7)
        else:
            d = p.dist(y)
            L = p.L
        dd = np.maximum(d, 1e-3 * nu / ut)
        nut = np.minimum(0.41 * ut * dd, 0.09 * ut * L)
        if p.sink:
            nut = nut * np.clip((1.3 * p.c["delta"] - dd) / (0.3 * p.c["delta"]), 0, 1) + 3 * nu
        if p.flow == "cp_cheng":  # the flow-rate constraint has zero gradient at u = 0
            v["u"][:] = y * (2 - y / 2) / 1.5
        if "th" in v:
            v["th"][:] = 1.0
        if "nt" in v:
            v["nt"][:] = p.start_mult * nut * np.clip(d * ut / nu / 5, 0, 1)
        if "k" in v:
            k = ut ** 2 / 0.3 * np.minimum(1, (d * ut / nu / 15) ** 2)
            om = np.sqrt((6 * nu / (p.beta_w * dd ** 2)) ** 2 + (ut / (0.3 * np.minimum(0.41 * dd, 0.09 * L))) ** 2)
            if p.sink:
                blend = np.clip((1.5 * p.c["delta"] - d) / (0.7 * p.c["delta"]), 0, 1)
                k = np.maximum(k * blend, p.kap_inf)
                om = om * blend + 10 * (1 - blend)
            v["k"][:] = k if p.sink else p.start_mult * k
            s, _ = p.sfun(y, g.get("ee"))
            s = np.maximum(s, 1e-3 * nu / ut)
            v["q"][:] = np.log(om * s ** 2)
        for dof, fn in self.bc:
            U[dof] = fn(g)
        # momentum (and energy) with the guessed eddy viscosity
        if p.model != "lam":
            act = np.zeros(self.N, bool)
            act[:nn] = True
            if "G" in p.gnames:
                act[self.nf * nn + p.gnames.index("G")] = True
            if not p.sink:
                for it in range(1):
                    R, J, _ = self.assemble(U, None)
                    U = U + self.linear_solve(J, R, act)
            else:
                for it in range(30):
                    R, J, _ = self.assemble(U, None)
                    dU = self.linear_solve(J, R, act)
                    U = U + min(1.0, 0.5 / max(np.abs(dU[:nn]).max(), 1e-12)) * dU
                    if np.abs(dU[:nn]).max() < 1e-8:
                        break
        return U

    # ------------- solve
    def step_factor(self, U, dU):
        nn = self.nn
        alpha = 1.0
        for i, f in enumerate(self.F):
            u, d = U[i * nn:(i + 1) * nn], dU[i * nn:(i + 1) * nn]
            amax = np.abs(d).max()
            if amax == 0:
                continue
            if f == "q":
                lim = 1.5 / amax
            elif f in ("k", "nt"):
                top = max(np.abs(u).max(), 1e-30 if not self.p.sink else 1e-12)
                allow = np.maximum(0.7 * np.abs(u), 0.03 * top)
                down = np.where(d < 0, -d / allow, 0).max()
                up = d.max() / (0.5 * top + self.p.nu)
                lim = 1 / max(down, up, 1e-30)
            elif f == "th":
                lim = 0.3 / amax
            else:
                lim = 0.5 * max(np.abs(u).max(), 0.05) / amax
            alpha = min(alpha, lim)
        for i, n in enumerate(self.p.gnames):
            j = self.nf * nn + i
            if n in ("ut", "p", "ee") and dU[j] != 0:
                alpha = min(alpha, 0.2 * abs(U[j]) / abs(dU[j]))
        return alpha

    def update_norm(self, U, dU):
        nn = self.nn
        r = 0.0
        for i, f in enumerate(self.F):
            u, d = U[i * nn:(i + 1) * nn], dU[i * nn:(i + 1) * nn]
            scale = 1.0 if f in ("q", "th") else max(np.abs(u).max(), 1e-12)
            r = max(r, np.abs(d).max() / scale)
        for i in range(self.ng):
            j = self.nf * nn + i
            r = max(r, abs(dU[j]) / max(abs(U[j]), 1e-12))
        return r

    def eta99(self, U):
        """eta / eta_e at which f = 0.99 (first crossing)"""
        u = U[:self.nn]
        i = int(np.argmax(u >= 0.99))
        a, b = self.mesh.nodes[i - 1], self.mesh.nodes[i]
        for _ in range(60):
            c = 0.5 * (a + b)
            if self.mesh.eval(u, np.array([c]))[0] < 0.99:
                a = c
            else:
                b = c
        return 0.5 * (a + b)

    def solve(self, U, dt0=None, maxit=600, tol=1e-9, verbose=False):
        """for the sink layer the domain length eta_e = 3 eta99 is iterated around the Newton solve"""
        if not self.p.sink:
            return self._newton(U, dt0, maxit, tol, verbose)
        ie = self.nf * self.nn + self.p.gnames.index("ee")
        total = 0
        for outer in range(60):
            U, ok, mr, it = self._newton(U, dt0, maxit, tol, verbose)
            total += it
            if not ok:
                return U, False, mr, total
            x99 = self.eta99(U)
            if verbose:
                print(f"  eta_e {U[ie]:.8g}  3 eta99 / eta_e = {3 * x99:.10f}", flush=True)
            if abs(3 * x99 - 1) < 1e-8:
                return U, True, mr, total
            # move to the new domain, keeping the profiles fixed in eta
            fac = 3 * x99
            old = U.copy()
            x = np.minimum(self.mesh.nodes * fac, 1.0)
            for i in range(self.nf):
                f = old[i * self.nn:(i + 1) * self.nn]
                U[i * self.nn:(i + 1) * self.nn] = self.mesh.eval(f, x)
            U[ie] = old[ie] * fac
            g = self.split(U)[1]
            for dof, fn in self.bc:
                U[dof] = fn(g)
            dt0 = 1e3 * self.p.c["delta"]
        return U, False, mr, total

    def _newton(self, U, dt0, maxit, tol, verbose):
        p = self.p
        act = np.ones(self.N, bool)
        if p.sink:  # eta_e is frozen during a Newton solve
            k_ee = p.gnames.index("ee")
            act[self.nf * self.nn + k_ee] = False
        relax, window, last_best = 1.0, [], np.inf
        tscale = p.c["delta"] if p.sink else p.L / p.ut0
        if p.model == "lam":
            dt = None
        else:
            dt = dt0 if dt0 is not None else 0.05 * tscale
        for it in range(maxit):
            R, J, mr = self.assemble(U, dt)
            try:
                dU = self.linear_solve(J, R, act)
            except RuntimeError:
                dU = np.full(self.N, np.nan)
            if not np.all(np.isfinite(dU)):
                if dt is None:
                    dt = 1e3 * tscale
                dt *= 0.2
                continue
            alpha = self.step_factor(U, dU)
            if p.model == "lam":
                alpha = 1.0
            nrm = self.update_norm(U, dU)
            if verbose and it % 10 == 0:
                print(f"   it {it:4d} dt {0.0 if dt is None else float(dt):.3g} alpha {alpha:.3g} upd {nrm:.3e} "
                      f"mut/mu {mr:.3g}", [float(U[self.nf * self.nn + i]) for i in range(self.ng)], flush=True)
            if alpha < 0.05 and dt is not None and dt > 1e-5 * tscale:
                dt *= 0.4
                continue
            U = U + relax * alpha * dU
            if (dt is None or dt > 1e6 * tscale) and alpha == 1.0 and nrm < tol:
                return U, True, mr, it
            if p.model != "lam":
                if alpha == 1.0:
                    dt *= 2.0
                elif alpha > 0.5:
                    dt *= 1.3
                elif alpha < 0.2:
                    dt *= 0.6
                dt = min(dt, 1e12 * tscale)
                # damp Newton two-cycles at the kinks of the min/max limiters
                if dt > 1e6 * tscale:
                    window.append(nrm)
                    if len(window) == 12:
                        best = min(window)
                        if best > 0.3 * last_best:
                            relax = max(0.6 * relax, 0.1)
                        last_best, window = best, []
        return U, False, mr, maxit


# --------------------------------------------------------------------------- outputs
def wall_stress(system, U):
    """|tau_w| of the lower and upper end from the consistent (reaction) flux of the momentum weak form"""
    p, m = system.p, system.mesh
    R, _ = system.interior_residual(U)
    out = []
    for node in (0, m.nn - 1):
        y = m.nodes[node]
        w = y ** 2 if p.azim else (y if p.m == 1 else 1.0)
        out.append(abs(float(np.real(R["u"][node]))) / abs(w) if abs(w) > 0 else 0.0)
    return out


def outputs(system, U):
    p, m, c = system.p, system.mesh, system.p.c
    fl = p.flow
    val, der, g = system.quad(U)
    tau = None if p.sink else wall_stress(system, U)
    u = val["u"]
    nu = p.nu
    if fl == "channel":
        ut = np.sqrt(tau[0])
        return {"Ub_plus": float(np.sum(m.w * u) / (p.b - p.a) / ut)}
    if fl == "pipe":
        ut2 = tau[1]
        ub = np.sum(m.w * m.x * u) / 0.5
        return {"Ub_plus": float(ub / np.sqrt(ut2)), "lambda": float(8 * ut2 / ub ** 2)}
    if fl == "open_channel":
        return {"Ub_plus": float(np.sum(m.w * u) / np.sqrt(tau[0]))}
    if fl == "couette":
        return {"Cf": float(2 * tau[0])}
    if fl == "annulus":
        return {"Cf_inner": float(2 * tau[0]), "Cf_outer": float(2 * tau[1])}
    if fl == "cp_kkh":
        return {"Retau_fixed": float(np.sqrt(tau[0]) / nu), "Retau_moving": float(np.sqrt(tau[1]) / nu)}
    if fl == "cp_flowrate":
        return {"Retau_fixed": float(np.sqrt(tau[1]) * 0.5 / nu), "Retau_moving": float(np.sqrt(tau[0]) * 0.5 / nu)}
    if fl == "cp_cpqs":
        return {"Retau_fpg": float(np.sqrt(tau[0]) / nu)}
    if fl == "cp_cheng":
        return {"Retau_top": float(np.sqrt(tau[0]) / nu)}
    if fl == "rotating_channel":
        lo = float(np.sqrt(tau[0]) / nu)
        return {"Retau_unstable": lo, "Retau_stable": float(np.sqrt(tau[1]) / nu) if p.inertial else lo}
    if fl in ("rotating_pipe", "rough_pipe"):
        ub = np.sum(m.w * m.x * u) / 0.5
        return {"lambda": float(8 * tau[1] / ub ** 2)}
    if fl == "curved_channel":
        if p.c.get("bulk") == "gap":
            ub = np.sum(m.w * u) / (p.b - p.a)
        else:
            ub = np.sum(m.w * m.x * u) / ((p.b ** 2 - p.a ** 2) / 2)
        return {"Cf_convex": float(2 * tau[0] / ub ** 2), "Cf_concave": float(2 * tau[1] / ub ** 2)}
    if fl == "injection":
        return {"Cf_blown": float(2 * tau[0]), "Cf_suction": float(2 * tau[1])}
    if p.comp:
        return {"Cf": float(2 * tau[0 if p.walls[0] else 1])}
    if p.sink:
        ee = g["ee"]
        th = np.sum(m.w * u * (1 - u)) * ee
        ds = np.sum(m.w * (1 - u)) * ee
        return {"Re_theta": float(th / p.nu), "H": float(ds / th)}
    if fl == "rough_channel":
        return {"mean_u": float(np.sum(m.w * u))}
    raise ValueError(fl)


def change_between(a, b):
    return max(abs(a[k] - b[k]) / max(abs(a[k]), 1e-12) for k in a)


def transfer(old_sys, U, new_sys):
    V = np.zeros(new_sys.N)
    om, nm = old_sys.mesh, new_sys.mesh
    for i, f in enumerate(new_sys.F):
        V[i * nm.nn:(i + 1) * nm.nn] = om.eval(U[i * om.nn:(i + 1) * om.nn], nm.nodes)
    V[new_sys.nf * nm.nn:] = U[old_sys.nf * om.nn:]
    g = new_sys.split(V)[1]
    for dof, fn in new_sys.bc:
        V[dof] = fn(g)
    return V


def refine(case, model, levels, P, tol, verbose, pkw, warm=None):
    """solve on successive meshes; returns (outputs, change, converged, mut ratio, system, U, history)"""
    prev = prev_sys = None
    U = None
    hist = []
    change = np.inf
    ok = False
    mr = 0.0
    for n in levels:
        prob = Problem(case, model, **pkw)
        S = System(prob, n, P)
        if prev_sys is None and warm is None:
            U0 = S.initial()
            Uc, ok, mr, it = S.solve(U0, verbose=verbose, maxit=1500)
        else:
            src_sys, src_U = (prev_sys, U) if prev_sys is not None else warm
            U0 = transfer(src_sys, src_U, S)
            big = 1e8 * (prob.c["delta"] if prob.sink else prob.L / prob.ut0)
            Uc, ok, mr, it = S.solve(U0, dt0=big if model != "lam" else None, verbose=verbose, maxit=600)
        U = Uc
        prev_sys = S
        out = outputs(S, U)
        hist.append((n, out, ok, it))
        if verbose:
            print(f"  n={n} ok={ok} it={it} mut/mu={mr:.3g} {out}", flush=True)
        if prev is not None:
            change = change_between(out, prev)
            if ok and change < tol:
                break
        prev = out
    turb_ok = model == "lam" or mr >= 1.0
    return out, float(change), bool(ok and turb_ok), float(mr), prev_sys, U, hist


def solve_sink(case, model, levels, P, tol, verbose, pkw):
    if model in ("lam", "sa"):
        return refine(case, model, levels, P, tol, verbose, pkw) + (None,)
    # reduce kap_inf tenfold until Re_theta and H stop changing (at the second mesh level), then refine
    kap = 2.25e-7
    n = levels[1]
    prob = Problem(case, model, kap_inf=kap, **pkw)
    S = System(prob, levels[0], P)
    U, ok, mr, it = S.solve(S.initial(), verbose=verbose, maxit=2000)
    S2 = System(Problem(case, model, kap_inf=kap, **pkw), n, P)
    U, ok, mr, it = S2.solve(transfer(S, U, S2), verbose=verbose, maxit=1500)
    S = S2
    prev = outputs(S, U)
    trail = [(kap, prev, ok)]
    for red in range(8):
        kap /= 10
        S2 = System(Problem(case, model, kap_inf=kap, **pkw), n, P)
        U, ok, mr, it = S2.solve(transfer(S, U, S2), verbose=verbose, maxit=1500)
        S = S2
        out = outputs(S, U)
        trail.append((kap, out, ok))
        if verbose:
            print("  kap_inf", kap, out, ok, mr, flush=True)
        ch = change_between(out, prev)
        prev = out
        if ok and ch < 1e-4:
            break
    res = refine(case, model, levels, P, tol, verbose, dict(pkw, kap_inf=kap), warm=(S, U))
    info = {"kap_inf": kap, "kap_change": float(ch), "kap_trail": [(k, o, bool(q)) for k, o, q in trail]}
    return res + (info,)


def solve(case, model, inertial=False, const_mu=False, P=None, levels=None, tol=2e-5, verbose=False):
    fl = case["flow"]
    # sink layer: the start-up of the k-omega type models is more robust at degree 4 on these meshes
    if P is None:
        P = 4 if fl == "sink" else 5
    if levels is None:
        levels = [24, 48, 96, 192] if fl == "sink" else [20, 40, 80, 160]
    pkw = dict(inertial=inertial, const_mu=const_mu)
    info = None
    if fl == "sink":
        out, ch, ok, mr, S, U, hist, info = solve_sink(case, model, levels, P, tol, verbose, pkw)
    elif fl == "rough_channel":
        rs = refine(case, model, levels, P, 1e-7 if model != "lam" else tol, verbose, dict(pkw, rough=False))
        rr = refine(case, model, levels, P, 1e-7 if model != "lam" else tol, verbose, dict(pkw, rough=True))

        measure = case.get("measure")
        if measure not in (None, "centre", "bulk"):
            raise ValueError(f"unknown measure {measure!r}")

        def band_mean(S, U):
            """u+ (u_tau = 1) by the case's measure: 0.2-0.3 band mean (default), centre-line or half-height mean"""
            if measure == "centre":
                return U[S.mesh.nn - 1]
            if measure == "bulk":
                return np.sum(S.mesh.w * S.mesh.interp(U[:S.mesh.nn])[0])
            xq, wq = leg.leggauss(8)
            # integrate piecewise between element edges inside [0.2, 0.3]
            e = S.mesh.edges
            pts = np.concatenate([[0.2], e[(e > 0.2) & (e < 0.3)], [0.3]])
            tot = 0.0
            for a, b in zip(pts[:-1], pts[1:]):
                y = 0.5 * (a + b) + 0.5 * (b - a) * xq
                tot += 0.5 * (b - a) * np.dot(wq, S.mesh.eval(U[:S.mesh.nn], y))
            return tot / 0.1

        def dU_at(level_index):
            vals = []
            for res, rough in ((rs, False), (rr, True)):
                hist_n = res[6][level_index][0]
                if hist_n == res[6][-1][0]:
                    S, Uf = res[4], res[5]
                else:
                    S = System(Problem(case, model, rough=rough, **pkw), hist_n, P)
                    Uf = transfer(res[4], res[5], S)
                    Uf = S.solve(Uf, dt0=1e8 if model != "lam" else None)[0]
                vals.append(band_mean(S, Uf))
            return float(vals[0] - vals[1])

        common = min(len(rs[6]), len(rr[6]))
        fine = float(band_mean(rs[4], rs[5]) - band_mean(rr[4], rr[5]))
        coarse = dU_at(common - 2)
        out = {"dUplus": fine}
        ch = abs(fine - coarse) / max(abs(fine), 1e-4 if model != "lam" else 1.0)
        ok = rs[2] and rr[2]
        mr = max(rs[3], rr[3])
        hist = rr[6]
    else:
        # Where the models' limiters switch, a coarse mesh can hold more than one discrete state, and which one Newton
        # reaches from a start can turn on the last digit of the machine's arithmetic.  A start that does not settle
        # (converged, and the last refinement changing less than 2e-4) is followed by the rest of a fixed list.  The
        # first of the list that settles is taken: the choice uses the second code's own settling only, never the first
        # code's value.  Any later one that settles on another value (more than 0.1 %) is reported with it.
        tried = []
        for mult in START_LIST:
            got = refine(case, model, levels, P, tol, verbose, dict(pkw, start_mult=mult))
            tried.append((mult, got, bool(got[2]) and got[1] < 2e-4))
            if model == "lam" or (mult == START_LIST[0] and tried[0][2]):
                break
        used, (out, ch, ok, mr, S, U, hist), _ = next((t for t in tried if t[2]), tried[0])
        others = [(m, g[0]) for m, g, settled in tried
                  if settled and m != used and any(abs(g[0][k] / out[k] - 1) > 1e-3 for k in out if out[k])]
        if used != START_LIST[0]:
            info = dict(start_mult=used, other_states=others)
    res = dict(out)
    res.update(max_mut_ratio=mr, converged=bool(ok), change=float(ch),
               elements=int(hist[-1][0]))
    if info:
        res.update(info)
    return res


def main(argv):
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--casefile", default=os.path.join(root, "reports/turbmom_ops/b1d/solver_cases.json"))
    ap.add_argument("--cases", default=None)
    ap.add_argument("--models", default="sa,kw,sst")
    ap.add_argument("--out", default=None)
    ap.add_argument("-v", action="store_true")
    a = ap.parse_args(argv)
    cases = json.load(open(a.casefile))["cases"]
    results = {}
    for name in (a.cases or ",".join(cases)).split(","):
        for model in a.models.split(","):
            variants = [("", {})]
            if name in ("rotating_channel", "rotating_pipe") and model != "lam":
                variants.append(("_inertial", {"inertial": True}))
            for suffix, kw in variants:
                t = time.time()
                try:
                    r = solve(cases[name], model, verbose=a.v, **kw)
                except Exception as exc:  # report, do not hide
                    r = {"error": repr(exc), "converged": False}
                r["seconds"] = round(time.time() - t, 1)
                key = f"{name}{suffix}/{model}"
                results[key] = r
                print(key, json.dumps({k: v for k, v in r.items() if k != "kap_trail"}), flush=True)
                if a.out:
                    with open(a.out, "w") as fh:
                        json.dump(results, fh, indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
