"""1-D RANS solver of the 1-D benchmark (B1D): S-A (f_t2), k-omega 2006 (klim), SST 1994 (vorticity).

Specification: reports/turbmom_ops/b1d/SPEC.md; equations: reports/turbmom_ops/b1d/solver_equations.md.

One code path.  A case is a `Setup` (interval, metric, boundary conditions, what drives the flow); the residual,
Jacobian and iteration are the same for every flow and model.
  * vertex-centred second-order finite volumes on a smooth tanh-mapped grid, metric r^m;
  * two-equation models solve phi = omega^(-1/2) between smooth walls (linear, and zero, at the wall: it removes the
    singularity of omega) and omega itself on rough walls (finite there; omega can rise away from such a wall, and the
    iteration on phi then runs to a spurious zero);
  * one coupled Newton iteration with pseudo-time damping; flow-rate constraints are bordered unknowns.
Nothing here reads a row's centre or band.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

import numpy as np
import scipy.sparse as sp
from scipy.optimize import brentq
from scipy.sparse.linalg import splu

GAMMA, SUTH, PR_T = 1.4, 0.41, 0.9
# Sink flow only, numerical: k-omega and SST let omega fall without bound in the free stream, where phi = omega^(-1/2)
# then grows until the arithmetic fails; omega decays towards this floor (units of U_e / L) instead of zero.
SINK_OMEGA_FLOOR = 1e-7
# S-A
CB1, CB2, SIG, KAP, CW2, CW3, CV1, CT3, CT4 = 0.1355, 0.622, 2.0 / 3.0, 0.41, 0.3, 2.0, 7.1, 1.2, 0.5
CW1 = CB1 / KAP**2 + (1 + CB2) / SIG
# SST
SK1, SW1, BE1, SK2, SW2, BE2, BSTAR, A1 = 0.85, 0.5, 0.075, 1.0, 0.856, 0.0828, 0.09, 0.31
AL1 = BE1 / BSTAR - SW1 * KAP**2 / math.sqrt(BSTAR)
AL2 = BE2 / BSTAR - SW2 * KAP**2 / math.sqrt(BSTAR)
MODELS = ("sa", "kw", "sst")


@dataclass
class Setup:
    """One 1-D problem.  Boundary kinds: 'wall', 'sym', 'fixed' (Dirichlet U, turbulence sym), 'free' (wall for the
    turbulence, zero shear for U), 'far' (outer edge of the sink layer: everything Dirichlet)."""
    x0: float
    x1: float
    bc: tuple
    nu: float                              # mu_w (rho_w = 1) when compressible
    utau: tuple                            # friction velocity near each end, for the starting guess and the grid only
    L: float                               # length in the starting guess
    m: int = 0
    mom: tuple = ("u",)                    # ("u",), ("w",) or ("u", "w")
    ubc: tuple = (0.0, 0.0)                # u at each end where prescribed
    G: float | None = 0.0                  # driving force; None: unknown, fixed by `constraint`
    Gw: float = 0.0                        # azimuthal: G is for w when mom == ("w",)
    constraint: str | None = None          # 'bulk' (mean u = 1), 'wbulk' (r-weighted mean w = 1), 'gapmean', 'cheng'
    Re_norm: float = 0.0                   # 'cheng' target
    V: float = 0.0                         # transpiration
    ks: float = 0.0                        # sand-grain height, both walls
    Om: float = 0.0                        # frame rotation added to the vorticity (axisymmetric, side print)
    vort_shift: float = 0.0                # planar: W = |du/dy - vort_shift| (rotating channel, side print)
    comp: dict | None = None               # {'M':..., 'Pr':...}
    sink: bool = False
    kinf: float = 0.0
    winf: float = 10.0
    nstart: int = 200


def grid(x0, x1, left, right, n, a):
    """n intervals; dx/ds = a at a wall end (s = 0..1)."""
    L = x1 - x0
    s = np.linspace(0.0, 1.0, n + 1)
    b = brentq(lambda b: 2 * L * b / math.sinh(2 * b) - a, 1e-6, 300) if a < L else 1e-3
    if left and right:
        return x0 + 0.5 * L * (1 + np.tanh(b * (2 * s - 1)) / math.tanh(b))
    if left:
        return x0 + L * (1 - np.tanh(b * (1 - s)) / math.tanh(b))
    if right:
        return x0 + L * np.tanh(b * s) / math.tanh(b)
    return x0 + L * s


def numerical_failure(exc) -> bool:
    """is this exception a failure of the arithmetic of a solve (a singular matrix, overflow, a domain or non-finite
    value)?  Everything else (memory, disk, an unreadable file, a programming error) must go up and end the run:
    SPEC section 4, machine faults are never a status of the model."""
    if isinstance(exc, (ArithmeticError, np.linalg.LinAlgError)):
        return True
    if type(exc) is RuntimeError:                              # SuperLU
        return "singular" in str(exc).lower()
    if type(exc) is ValueError:                                # not its subclasses (a truncated JSON file is one)
        return any(t in str(exc) for t in ("math domain error", "infs or NaNs", "must have different signs"))
    return False


class Problem:
    def __init__(self, su: Setup, model: str, n: int):
        self.su, self.model = su, model
        self.frozen = None                  # eddy viscosity held fixed (Picard momentum solve in the warm-up)
        walls = [k in ("wall", "free", "far") for k in su.bc]
        a = min(60.0 * su.nu / max(su.utau[0 if walls[0] else 1], 1e-12), 0.999 * (su.x1 - su.x0))
        x = grid(su.x0, su.x1, walls[0], walls[1], n, a)
        self.x, self.n = x, n + 1
        xf = 0.5 * (x[1:] + x[:-1])
        self.xf, self.dx = xf, np.diff(x)
        lo, hi = np.r_[x[0], xf], np.r_[xf, x[-1]]
        m = su.m
        self.vol = hi - lo if m == 0 else 0.5 * (hi**2 - lo**2)
        self.volr = 0.5 * (hi**2 - lo**2)                 # int r dr, azimuthal momentum
        self.len = hi - lo
        self.af = np.ones_like(xf) if m == 0 else xf
        d = np.full_like(x, np.inf)
        if su.bc[0] in ("wall", "free"):
            d = np.minimum(d, x - su.x0)
        if su.bc[1] in ("wall", "free"):
            d = np.minimum(d, su.x1 - x)
        self.d = d
        h1, h2 = self.dx[:-1], self.dx[1:]
        self.c = (-h2 / (h1 * (h1 + h2)), (h2 - h1) / (h1 * h2), h1 / (h2 * (h1 + h2)))
        turb = {"sa": ["nt"], "kw": ["k", "p"], "sst": ["k", "p"], "lam": []}[model]
        self.names = list(su.mom) + (["th"] if su.comp else []) + turb
        self.nv = len(self.names)
        self.gnames = (["G"] if su.G is None else []) + (["P"] if su.comp and "p" not in su.comp else [])

    # ---- derivatives ------------------------------------------------------------------------------------------
    def grad(self, f, sym=(False, False)):
        g = np.empty_like(f)
        cm, c0, cp = self.c
        g[1:-1] = cm * f[:-2] + c0 * f[1:-1] + cp * f[2:]
        for end, i, s in ((0, 0, 1), (1, -1, -1)):
            if sym[end]:
                g[i] = 0.0
            else:
                h1, h2 = (self.dx[0], self.dx[1]) if end == 0 else (self.dx[-1], self.dx[-2])
                i1, i2 = i + s, i + 2 * s
                g[i] = s * (-(2 * h1 + h2) / (h1 * (h1 + h2)) * f[i] + (h1 + h2) / (h1 * h2) * f[i1]
                            - h1 / (h2 * (h1 + h2)) * f[i2])
        return g

    def symflag(self, kinds):
        return (self.su.bc[0] in kinds, self.su.bc[1] in kinds)

    def grad_sq(self, f, sym=(False, False)):
        """(f')^2 at the nodes as the weighted mean of the two face values squared.  The square of the central node
        gradient ignores f at the node itself, which lets phi run to zero at one node and still satisfy the discrete
        equation (a spurious solution on rough walls); this form cannot."""
        d = np.diff(f) / self.dx
        g = self.grad(f, sym) ** 2
        h1, h2 = self.dx[:-1], self.dx[1:]
        g[1:-1] = (h2 * d[:-1] ** 2 + h1 * d[1:] ** 2) / (h1 + h2)
        return g

    def diffuse(self, gam, f, fluxes=False):
        """net flux into each control volume, (r^m gam f')|faces."""
        F = self.af * 0.5 * (gam[1:] + gam[:-1]) * np.diff(f) / self.dx
        out = np.zeros_like(f)
        out[:-1] += F
        out[1:] -= F
        return (out, F) if fluxes else out

    def convect(self, f):
        """V * (f at right face - f at left face), per control volume."""
        ff = np.r_[f[0], 0.5 * (f[1:] + f[:-1]), f[-1]]
        return self.su.V * np.diff(ff)

    # ---- state -------------------------------------------------------------------------------------------------
    def properties(self, F, g):
        su = self.su
        if su.comp:
            th = F["th"]
            rho = g.get("P", su.comp.get("p")) / th
            mu = su.nu * th**1.5 * (1 + SUTH) / (th + SUTH)
            if su.comp.get("const_mu"):                    # used by the laminar exact-solution check only
                mu = np.full(self.n, su.nu)
        else:
            rho = np.ones(self.n)
            mu = np.full(self.n, su.nu)
        return rho, mu

    def rates(self, F):
        """strain S, vorticity W (scored or side frame)."""
        su, x = self.su, self.x
        sym = self.symflag(("sym", "free"))
        s2 = np.zeros(self.n)
        w2 = np.zeros(self.n)
        if "u" in su.mom:
            du = self.grad(F["u"], sym)
            s2 = s2 + du**2
            w2 = w2 + (du - su.vort_shift) ** 2
        if "w" in su.mom:
            om = F["w"] / np.where(x > 0, x, 1.0)
            if x[0] == 0:
                om[0] = om[1]
            r_dom = x * self.grad(om, self.symflag(("sym",)))
            s2 = s2 + r_dom**2
            w2 = w2 + (r_dom + 2 * om + 2 * su.Om) ** 2
        elif su.Om:
            w2 = w2 + (2 * su.Om) ** 2
        return np.sqrt(s2), np.sqrt(w2)

    def eddy(self, F, rho, mu, S, W):
        """mu_t and what the model's sources need."""
        su, model = self.su, self.model
        aux = {}
        if model == "lam":
            return np.zeros(self.n), aux
        nu = mu / rho
        if model == "sa":
            nt = F["nt"]
            dw = np.maximum(self.d, 1e-30)
            chi = nt / nu
            if su.ks:
                dw = self.d + 0.03 * su.ks
                chi = chi + 0.5 * su.ks / dw
            fv1 = chi**3 / (chi**3 + CV1**3)
            aux.update(d=dw, chi=chi, fv1=fv1, nu=nu)
            return rho * nt * fv1, aux
        k, p = F["k"], np.maximum(F["p"], 1e-60)           # p is omega on rough walls, phi = omega^(-1/2) otherwise
        om = p if su.ks else p**-2
        aux.update(om=om, p=p)
        if model == "kw":
            wh = np.maximum(om, 0.875 * S / math.sqrt(BSTAR))
            aux["wh"] = wh
            return rho * k / wh, aux
        d = np.maximum(self.d, 1e-30)
        nu = mu / rho
        dk = self.grad(k, self.symflag(("sym", "fixed")))
        dp = self.grad(F["p"], self.symflag(("sym", "fixed")))
        kdw = dk * dp if su.ks else -2 * dk * dp / p**3   # grad k . grad omega
        CD = np.maximum(2 * rho * SW2 * kdw / om, 1e-20)
        sk = np.sqrt(np.maximum(k, 0.0)) / (BSTAR * om * d)
        vs = 500 * nu / (d**2 * om)
        arg1 = np.minimum(np.maximum(sk, vs), 4 * rho * SW2 * k / (CD * d**2))
        F1 = np.tanh(np.minimum(arg1, 1e3) ** 4)
        F2 = np.tanh(np.minimum(np.maximum(2 * sk, vs), 1e3) ** 2)
        aux.update(F1=F1, kdw=kdw)
        return rho * A1 * k / np.maximum(A1 * om, W * F2), aux

    def wall_stress(self, name, F, g, mue):
        """(tau at x0, tau at x1), tau = mu du/dx (or mu r d(w/r)/dx), from the half-cell momentum balance."""
        su, x = self.su, self.x
        f = F[name]
        muf = 0.5 * (mue[1:] + mue[:-1])
        out = []
        G = g.get("G", su.G)
        for end, i, j, s in ((0, 0, 0, 1), (1, -1, -1, -1)):
            if x[i] == 0 and su.m:                        # the axis
                out.append(0.0)
                continue
            if name == "u":
                tf = muf[j] * (f[1] - f[0] if end == 0 else f[-1] - f[-2]) / self.dx[j]
                uf = 0.5 * (f[0] + f[1]) if end == 0 else 0.5 * (f[-1] + f[-2])
                src = (1 - f[i] ** 2) if su.sink else G
                out.append((self.af[j] * tf + s * src * self.vol[i] - su.V * (uf - f[i])) / (x[i] if su.m else 1.0))
            else:
                a, b = (0, 1) if end == 0 else (-2, -1)
                oa = f[a] / x[a] if x[a] > 0 else f[b] / x[b]
                xf = self.xf[j]
                tf = muf[j] * xf * (f[b] / x[b] - oa) / self.dx[j]
                src = G if su.mom == ("w",) else su.Gw
                out.append((xf**2 * tf + s * src * self.volr[i]) / x[i] ** 2)
        return out

    # ---- residual -----------------------------------------------------------------------------------------------
    def residual(self, F, g):
        su, x, n = self.su, self.x, self.n
        rho, mu = self.properties(F, g)
        S, W = self.rates(F)
        mut, aux = self.eddy(F, rho, mu, S, W)
        if self.frozen is not None:
            mut = self.frozen
        mue = mu + mut
        R = {}
        G = g.get("G", su.G)
        V = su.V
        diss = 0.0
        if "u" in su.mom:
            out, Fl = self.diffuse(mue, F["u"], True)
            src = su.sink * (1 - F["u"] ** 2) if su.sink else G
            R["u"] = (out + src * self.vol - (self.convect(F["u"]) if V else 0.0)) / self.vol
            E = Fl * np.diff(F["u"])
            diss = (np.r_[E, 0.0] + np.r_[0.0, E]) / (2 * self.vol)
        if "w" in su.mom:
            w = F["w"]
            om = w / np.where(x > 0, x, 1.0)
            if x[0] == 0:
                om[0] = om[1]
            muf = 0.5 * (mue[1:] + mue[:-1])
            Fl = self.xf**3 * muf * np.diff(om) / self.dx
            out = np.zeros(n)
            out[:-1] += Fl
            out[1:] -= Fl
            src = G if su.mom == ("w",) else su.Gw
            R["w"] = (out + src * self.volr) / self.volr
        if su.comp:
            gam = mu / su.comp["Pr"] + mut / PR_T
            R["th"] = self.diffuse(gam, F["th"]) / self.vol + (GAMMA - 1) * su.comp["M"] ** 2 * diss
        sym = self.symflag(("sym", "fixed"))
        if self.model == "sa":
            nt = F["nt"]
            d, chi, fv1, nu = aux["d"], aux["chi"], aux["fv1"], aux["nu"]
            ft2 = CT3 * np.exp(-CT4 * chi**2)
            if su.ks:
                fv2 = 1 - nt / (nu + nt * fv1)
            else:
                fv2 = 1 - chi / (1 + chi * fv1)
            Sbar = nt * fv2 / (KAP**2 * d**2)
            c2, c3 = 0.7, 0.9
            with np.errstate(divide="ignore", invalid="ignore"):
                alt = W + W * (c2**2 * W + c3 * Sbar) / ((c3 - 2 * c2) * W - Sbar)
            St = np.where(Sbar >= -c2 * W, W + Sbar, np.where(np.isfinite(alt), alt, 0.0))
            St = np.maximum(St, 1e-10)
            r = np.minimum(nt / (St * KAP**2 * d**2), 10.0)
            gg = r + CW2 * (r**6 - r)
            fw = gg * ((1 + CW3**6) / (gg**6 + CW3**6)) ** (1.0 / 6.0)
            dnt = self.grad(nt, sym)
            src = CB1 * (1 - ft2) * St * nt - (CW1 * fw - CB1 * ft2 / KAP**2) * (nt / d) ** 2 + CB2 / SIG * dnt**2
            out = self.diffuse(nu + nt, nt) / SIG
            R["nt"] = out / self.vol + src - (self.convect(nt) / self.vol if V else 0.0)
        elif self.model in ("kw", "sst"):
            k, p, om = F["k"], aux["p"], aux["om"]
            dk = self.grad(k, sym)
            dp = self.grad(F["p"], sym)
            if self.model == "kw":
                gk = mu + 0.6 * rho * k / om
                gw = mu + 0.5 * rho * k / om
                Pk = np.minimum(mut * S**2, 20 * BSTAR * rho * om * k)
                Pw = 13.0 / 25.0 * rho * S**2 * om / aux["wh"]
                beta = 0.0708
                Xd = 0.125 * rho / om * np.maximum(dk * dp if su.ks else -2 * dk * dp / p**3, 0.0)
            else:
                F1 = aux["F1"]
                gk = mu + (F1 * SK1 + (1 - F1) * SK2) * mut
                gw = mu + (F1 * SW1 + (1 - F1) * SW2) * mut
                Pk = np.minimum(mut * W**2, 20 * BSTAR * rho * om * k)
                Pw = (F1 * AL1 + (1 - F1) * AL2) * rho * W**2
                beta = F1 * BE1 + (1 - F1) * BE2
                Xd = 2 * (1 - F1) * rho * SW2 * aux["kdw"] / om
            decay = 2 * F["u"] * k if su.sink else 0.0
            R["k"] = self.diffuse(gk, k) / self.vol + Pk - BSTAR * rho * om * k - decay
            if V:
                R["k"] -= self.convect(k) / self.vol
            pr = F["p"]
            if su.ks:
                Rp = self.diffuse(gw, pr) / self.vol + Pw + Xd - beta * rho * om**2
            else:
                Rp = (self.diffuse(gw, pr) / self.vol - 3 * gw * self.grad_sq(pr, sym) / p - 0.5 * p**3 * (Pw + Xd)
                      + 0.5 * beta * rho / p)
            if su.sink:
                Rp = Rp + F["u"] * pr * (1 - SINK_OMEGA_FLOOR * pr**2)
            if V:
                Rp -= self.convect(pr) / self.vol
            R["p"] = Rp
        self._boundary(R, F, g, rho, mu, mue)
        return np.stack([R[v] for v in self.names], axis=1)

    def _boundary(self, R, F, g, rho, mu, mue):
        su = self.su
        tau = None
        for end, i in ((0, 0), (1, -1)):
            kind = su.bc[end]
            for name in su.mom:
                if name == "u" and kind in ("wall", "fixed", "far"):
                    R["u"][i] = su.ubc[end] - F["u"][i]
                if name == "w" and (kind == "wall" or (kind == "sym" and self.x[i] == 0)):
                    R["w"][i] = -F["w"][i]
            if su.comp and kind == "wall":
                R["th"][i] = 1.0 - F["th"][i]
            if kind in ("wall", "free"):
                if self.model == "sa":
                    if su.ks:     # Robin: d(nt)/dn = nt/(0.03 ks); the wall face carries flux -gam*nt/(0.03 ks)
                        area = self.x[i] ** su.m if su.m else 1.0
                        nt = F["nt"][i]
                        R["nt"][i] -= area * (mu[i] / rho[i] + nt) * nt / (0.03 * su.ks) / SIG / self.vol[i]
                    else:
                        R["nt"][i] = -F["nt"][i]
                elif self.model in ("kw", "sst"):
                    R["k"][i] = -F["k"][i]
                    pw = 0.0
                    if su.ks:
                        if tau is None:
                            tau = [self.wall_stress(v, F, g, mue) for v in su.mom]
                        t = math.sqrt(sum(tt[end] ** 2 for tt in tau))
                        pw = self.rough_omega(math.sqrt(t / rho[i]), mu[i] / rho[i])
                    R["p"][i] = pw - F["p"][i]
            elif kind == "far":
                if self.model == "sa":
                    R["nt"][i] = 3 * su.nu - F["nt"][i]
                elif self.model in ("kw", "sst"):
                    R["k"][i] = su.kinf - F["k"][i]
                    R["p"][i] = su.winf**-0.5 - F["p"][i]

    def rough_omega(self, ut, nu):
        """omega on a rough wall (solver_equations.md sections 3 and 4)."""
        kp = max(ut * self.su.ks / nu, 1e-10)
        if self.model == "kw":
            SR = (200 / kp) ** 2 if kp <= 5 else 100 / kp + ((200 / kp) ** 2 - 100 / kp) * math.exp(5 - kp)
        else:
            SR = (50 / kp) ** 2 if kp <= 25 else 100 / kp
        return max(ut, 1e-12) ** 2 * SR / nu

    # ---- constraints ---------------------------------------------------------------------------------------------
    def constraints(self, F, g):
        """values and partial derivatives {name: array} of the bordered equations."""
        su = self.su
        out = []
        if su.G is None:
            if su.constraint == "bulk":
                w = self.vol / self.vol.sum()
                if su.comp:
                    rho = g["P"] / F["th"]
                    out.append((float(np.sum(w * rho * F["u"]) - 1),
                                {"u": w * rho, "th": -w * rho * F["u"] / F["th"],
                                 "P": float(np.sum(w * F["u"] / F["th"]))}))
                else:
                    out.append((float(np.sum(w * F["u"]) - 1), {"u": w}))
            elif su.constraint in ("wbulk", "gapmean"):
                # 'wbulk': u_b = int w r dr / (r_c H), SPEC section 4; 'gapmean': the plain mean, a side value only
                w = self.vol if su.constraint == "wbulk" else self.len
                w = w / w.sum()
                out.append((float(np.sum(w * F["w"]) - 1), {"w": w}))
            elif su.constraint == "cheng":
                w = self.len / self.len.sum()
                u = F["u"]
                a = u[-1] / (2 * su.nu)
                b = (np.sum(w * u) - u[-1] / 2) / su.nu
                h = math.hypot(a, b)
                du = (b / h) * w / su.nu
                du[-1] += (a / h) / (2 * su.nu) - (b / h) / (2 * su.nu)
                out.append((h / su.Re_norm - 1, {"u": du / su.Re_norm}))
        if su.comp and "p" not in su.comp:
            w = self.vol / self.vol.sum()
            out.append((float(np.sum(w * g["P"] / F["th"]) - 1),
                        {"th": -w * g["P"] / F["th"] ** 2, "P": float(np.sum(w / F["th"]))}))
        return out

    # ---- Newton --------------------------------------------------------------------------------------------------
    def jacobian(self, F, g, R0, vars_, central=False):
        """one-sided differences (the iteration).  central: two-sided, for newton_correction only, which at a limiter's
        switch would otherwise take one side's slope and overstate what is left."""
        n, nv = self.n, self.nv
        rows, cols, vals = [], [], []
        idx = np.arange(n)
        for v in vars_:
            name = self.names[v]
            f = F[name]
            typ = max(np.max(np.abs(f)), 1.0 if name in ("u", "w", "th") else 1e-12)
            h = 1e-7 * (np.abs(f) + 1e-3 * typ + 1e-30)
            if name == "p":          # phi -> 0 at the wall: a step relative to the local value
                h = 1e-7 * (np.abs(f) + 1e-6 * typ + 1e-30)
            for c in range(5):
                sel = idx[c::5]
                f1 = f.copy()
                f1[sel] += h[sel]
                hh = f1 - f
                F1 = dict(F)
                F1[name] = f1
                if central:
                    f2 = f.copy()
                    f2[sel] -= h[sel]
                    F2 = dict(F)
                    F2[name] = f2
                    hh = f1 - f2
                    dR = self.residual(F1, g) - self.residual(F2, g)
                else:
                    dR = self.residual(F1, g) - R0
                for off in (-2, -1, 0, 1, 2):
                    i = sel + off
                    ok = (i >= 0) & (i < n)
                    i, j = i[ok], sel[ok]
                    for w in vars_:
                        rows.append(i * nv + w)
                        cols.append(j * nv + v)
                        vals.append(dR[i, w] / hh[j])
        N = n * nv
        cons = self.constraints(F, g)
        for q, gn in enumerate(self.gnames):
            g1 = dict(g)
            hg = 1e-7 * (abs(g[gn]) + 1e-6)
            g1[gn] += hg
            if central:
                g2 = dict(g)
                g2[gn] -= hg
                col = (self.residual(F, g1) - self.residual(F, g2)).ravel() / (2 * hg)
            else:
                col = (self.residual(F, g1) - R0).ravel() / hg
            nz = np.nonzero(col)[0]
            rows.append(nz)
            cols.append(np.full(nz.size, N + q))
            vals.append(col[nz])
        for p, (_, der) in enumerate(cons):
            for name, dv in der.items():
                if name in self.gnames:
                    rows.append(np.array([N + p]))
                    cols.append(np.array([N + self.gnames.index(name)]))
                    vals.append(np.array([dv]))
                else:
                    rows.append(np.full(n, N + p))
                    cols.append(idx * nv + self.names.index(name))
                    vals.append(dv)
        M = N + len(self.gnames)
        J = sp.csc_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(M, M))
        return J, np.array([c for c, _ in cons])

    def newton(self, F, g, vars_=None, tol=1e-8, maxit=None, cfl=1.0, source=None):
        """pseudo-transient Newton on the variables `vars_` (all by default).  Returns (converged, iterations)."""
        n, nv = self.n, self.nv
        vars_ = list(range(nv)) if vars_ is None else vars_
        N = n * nv
        keep = np.concatenate([(np.arange(n)[:, None] * nv + np.array(vars_)).ravel(), N + np.arange(len(self.gnames))])
        alpha, past = 1.0, []
        maxit = maxit or (3000 if self.su.sink else 600)      # the sink layer's free stream settles slowly
        for it in range(maxit):
            R = self.residual(F, g)
            J, cons = self.jacobian(F, g, R, vars_)
            Rs = R if source is None else R + source
            b = np.r_[Rs.ravel(), cons]
            diag = np.abs(J.diagonal()) / cfl
            diag[N:] = 0.0
            A = (sp.diags(diag) - J).tocsc()[keep][:, keep]
            # constraint rows: c + dc.delta = 0
            b = b[keep]
            try:
                delta = splu(A.tocsc()).solve(b)
            except RuntimeError as exc:
                if not numerical_failure(exc):
                    raise
                return False, it
            if not np.all(np.isfinite(delta)):
                cfl *= 0.1
                if cfl < 1e-8:
                    return False, it
                continue
            full = np.zeros(N + len(self.gnames))
            full[keep] = delta
            dF = full[:N].reshape(n, nv)
            change = 0.0
            for v in vars_:
                name = self.names[v]
                f = F[name]
                new = f + alpha * dF[:, v]
                if name in ("nt", "k", "p", "th"):
                    new = np.where((f > 0) & (new < 0.2 * f), 0.2 * f, new)
                    new = np.where(new > 5 * f + 0.2 * np.max(f), 5 * f + 0.2 * np.max(f), new)
                top = np.max(np.abs(f)) + 1e-30
                if name in ("p", "k", "nt"):
                    # against the local value: an unknown running to zero at one node is not converged, however
                    # small it is beside the field's maximum
                    scale = np.abs(f) + (1e-300 if name == "p" else 1e-6 * top)
                    free = J.diagonal()[v : n * nv : nv] != -1.0              # not a wall value
                    step = float(np.max(np.abs(new - f)[free] / scale[free])) if free.any() else 0.0
                else:
                    if name == "w":
                        top = max(top, np.max(np.abs(F.get("u", f))))
                    step = float(np.max(np.abs(new - f)) / top)
                change = max(change, step / alpha)
                F[name] = new
            for q, gn in enumerate(self.gnames):
                new = g[gn] + alpha * full[N + q]
                change = max(change, abs(full[N + q]) / (abs(g[gn]) + 1e-12))
                g[gn] = new
            if not np.isfinite(change):
                return False, it
            if change < tol and cfl >= 1e5:
                return True, it + 1
            # the min/max switches of the models can make the undamped iteration cycle: damp the step then
            if cfl >= 1e6 and len(past) >= 4:        # damp a cycle (no decrease at all), and recover when it breaks
                alpha = max(alpha * 0.5, 0.05) if change >= min(past[-4:]) else min(alpha * 2.0, 1.0)
            past.append(change)
            if change < 0.05:
                cfl = min(cfl * 4, 1e12)
            elif change < 0.3:
                cfl = min(cfl * 1.5, 1e12)
            elif change > 1.0:
                cfl = max(cfl * 0.5, 1e-3)
        return False, maxit

    def momentum(self, F, g, iters):
        """momentum (and temperature) with the eddy viscosity of the present fields held fixed."""
        mv = [self.names.index(v) for v in self.su.mom + (("th",) if self.su.comp else ())]
        rho, mu = self.properties(F, g)
        self.frozen = self.eddy(F, rho, mu, *self.rates(F))[0]
        self.newton(F, g, vars_=mv, tol=1e-8, maxit=iters, cfl=1e12)
        self.frozen = None
        if self.su.sink:
            F["u"] = np.clip(F["u"], 0.0, 1.0)

    # ---- time marching from the start -----------------------------------------------------------------------------
    def _substep(self, F, g, vars_, dt, picard):
        """one linearised implicit-Euler step of the unknowns `vars_` with a real time derivative (mass rho)."""
        n, nv = self.n, self.nv
        N = n * nv
        rho, mu = self.properties(F, g)
        if picard:                      # momentum: eddy viscosity held (a stress limiter makes the coupled matrix singular)
            self.frozen = self.eddy(F, rho, mu, *self.rates(F))[0]
        R = self.residual(F, g)
        J, cons = self.jacobian(F, g, R, vars_)
        self.frozen = None
        jd = J.diagonal()
        diag = np.zeros(N + len(self.gnames))
        algebraic = np.zeros((n, nv), bool)
        for v in vars_:
            algebraic[:, v] = jd[v:N:nv] == -1.0                  # a Dirichlet row: no time derivative
            # a positive diagonal of the source terms is left out of the implicit operator (it would cap the step)
            diag[v:N:nv] = np.where(algebraic[:, v], 0.0, rho / dt + 2 * np.maximum(jd[v:N:nv], 0.0))
        glob = np.arange(len(self.gnames)) if picard else np.arange(0)
        keep = np.concatenate([(np.arange(n)[:, None] * nv + np.array(vars_)).ravel(), N + glob])
        delta = np.zeros(N + len(self.gnames))
        try:
            delta[keep] = splu((sp.diags(diag) - J).tocsc()[keep][:, keep]).solve(np.r_[R.ravel(), cons][keep])
        except RuntimeError as exc:                                # singular matrix: the caller shortens the step
            if not numerical_failure(exc):
                raise
            delta[keep] = np.nan
        return delta[:N].reshape(n, nv), delta[N:], algebraic

    def local_change(self, name, F, old):
        """largest change of one unknown: k, omega (or omega^(-1/2)) and nu~ against their local value (an unknown
        running to zero at one node is not converged, however small it is beside the field's maximum)."""
        f, new = old[name], F[name]
        top = np.max(np.abs(f)) + 1e-30
        if name in ("p", "k", "nt"):
            walls = [i for i, kind in ((0, self.su.bc[0]), (-1, self.su.bc[1])) if kind in ("wall", "free", "far")]
            d = np.abs(new - f) / (np.abs(f) + (1e-300 if name == "p" else 1e-6 * top))
            d[walls] = 0.0                                                   # wall values are prescribed
            return float(d.max())
        if name == "w":
            top = max(top, np.max(np.abs(old.get("u", f))))
        return float(np.max(np.abs(new - f)) / top)

    def march(self, F, g, maxit=3000, tol=None):
        """from the fields given towards the steady state, in time: momentum, then the turbulence unknowns.  The step
        grows while the turbulence fields change little per step and is halved when they change much, so that the
        trajectory is followed: the zero-k state is reached only if the turbulence does decay.  Without `tol` it
        returns True when the fields have nearly stopped changing at a long step (the Newton iteration then
        finishes).  With `tol` it is itself the iteration: True when one long step changes nothing beyond `tol`.
        It does so where Newton cannot: momentum is solved with mu_t held, so no one-sided derivative is taken
        across a limiter's switch."""
        su = self.su
        T = su.L / max(max(su.utau), 1e-12)
        dt = 1e-2 * T
        mom = [self.names.index(v) for v in su.mom + (("th",) if su.comp else ())]
        turb = [i for i in range(self.nv) if i not in mom]
        for _ in range(maxit):
            old, gold = {k: v.copy() for k, v in F.items()}, dict(g)
            change = worst = 0.0
            dF, dg, _a = self._substep(F, g, mom, dt, True)
            ok = bool(np.all(np.isfinite(dF)) and np.all(np.isfinite(dg)))
            if ok:
                for v in mom:
                    name = self.names[v]
                    new = F[name] + dF[:, v]
                    if name == "th":
                        new = np.maximum(new, 0.2 * F[name])
                    if su.sink:
                        new = np.clip(new, 0.0, 1.0)
                    change = max(change, float(np.abs(new - F[name]).max() / (np.abs(F[name]).max() + 1e-30)))
                    F[name] = new
                for q, gn in enumerate(self.gnames):
                    g[gn] += dg[q]
                if turb:
                    dF, _g, algebraic = self._substep(F, g, turb, dt, False)
                    ok = bool(np.all(np.isfinite(dF)))
                    for v in turb if ok else ():
                        name = self.names[v]
                        f = F[name]
                        rel = np.abs(dF[:, v]) / (np.abs(f) + 1e-2 * np.abs(f).max() + 1e-30)
                        worst = max(worst, float(rel[~algebraic[:, v]].max()))
                        new = np.where((f > 0) & (f + dF[:, v] < 0.2 * f), 0.2 * f, f + dF[:, v])
                        change = max(change, float(np.abs(new - f).max() / (np.abs(f).max() + 1e-30)))
                        F[name] = new
            if (not ok or worst > 0.5) and dt > 1e-9 * T:
                F.update(old)
                g.update(gold)
                dt *= 0.5
                continue
            if not ok:
                return False
            if tol is None:
                if change < 2e-3 and dt > T:
                    return True
            elif dt > T and max(self.local_change(n, F, old) for n in self.names) < tol \
                    and all(abs(g[q] - gold[q]) <= tol * (abs(gold[q]) + 1e-12) for q in self.gnames):
                return True
            if worst < 0.125:
                dt *= 1.5
            elif worst < 0.3:
                dt *= 1.2
            dt = min(dt, 5 * T)          # longer steps no longer follow any trajectory and cycle on the SST switches
        return False

    # ---- starting guess -----------------------------------------------------------------------------------------
    def start(self, mult):
        su, x, n = self.su, self.x, self.n
        d = self.d if not su.sink else x.copy()
        near0 = (x - su.x0) <= (su.x1 - x)
        if not (su.bc[0] in ("wall", "free")):
            near0 = np.zeros(n, bool)
        if not (su.bc[1] in ("wall", "free")):
            near0 = np.ones(n, bool)
        ut = np.where(near0, su.utau[0], su.utau[1])
        nut = mult * np.minimum(0.41 * ut * d, 0.09 * ut * su.L)
        if su.sink:
            nut = np.where(x < su.L, nut, 3 * su.nu)
        F, g = {}, {}
        for name in su.mom:
            F[name] = np.zeros(n)
        if "u" in su.mom:
            F["u"] = su.ubc[0] + (su.ubc[1] - su.ubc[0]) * (x - su.x0) / (su.x1 - su.x0)
            if su.G is None:
                F["u"] = np.ones(n)
        if su.comp:
            F["th"] = np.ones(n)
            g["P"] = 1.0
        if su.G is None:
            g["G"] = 2 * su.utau[0] ** 2 / su.L
        if self.model == "sa":
            F["nt"] = nut.copy()
            if su.bc[0] in ("wall",) and not su.ks:
                F["nt"][0] = 0.0
            if su.bc[1] in ("wall",) and not su.ks:
                F["nt"][-1] = 0.0
            F["nt"] = np.maximum(F["nt"], 1e-3 * su.nu * (d > 0))
        elif self.model in ("kw", "sst"):
            kv = ut**2 / 0.3
            d1 = su.nu / (mult * 0.41 * np.maximum(ut, 1e-12))     # where nu_t = nu
            k = kv * np.minimum(1.0, (d / d1) ** 2)
            beta = 0.0708 if self.model == "kw" else BE1
            with np.errstate(divide="ignore", invalid="ignore"):
                om = np.where(nut > 0, k / np.where(nut > 0, nut, 1), np.inf)
                # near the wall omega is raised to the near-wall solution; a rough wall has a finite value there, so
                # the distance is offset to meet it (y0 = 0 on a smooth wall)
                y0 = 0.0
                if su.ks:
                    y0 = math.sqrt(6 * su.nu / (beta * self.rough_omega(max(su.utau), su.nu)))
                    om = np.minimum(om, 6 * su.nu / (beta * (d + y0) ** 2))
                om = np.where(d < d1, np.maximum(om, 6 * su.nu / (beta * np.maximum(d + y0, 1e-30) ** 2)), om)
                p = np.where(d > 0, om**-0.5, 0.0)
                if su.ks:
                    p = np.where(d > 0, om, self.rough_omega(max(su.utau), su.nu))
            if su.sink:
                out = x >= su.L
                k = np.where(out, su.kinf, k)
                p = np.where(out, su.winf**-0.5, p)
            F["k"] = k
            F["p"] = p
        return F, g


# -------------------------------------------------------------------------------------------------------------------
@dataclass
class Solution:
    prob: Problem
    F: dict
    g: dict
    converged: bool
    iterations: int
    tol: float
    extra: dict = field(default_factory=dict)

    def fields(self):
        P = self.prob
        rho, mu = P.properties(self.F, self.g)
        S, W = P.rates(self.F)
        mut, _ = P.eddy(self.F, rho, mu, S, W)
        return rho, mu, mut

    @property
    def nut_ratio(self):
        _, mu, mut = self.fields()
        return float(np.max(mut / mu))

    def wall_tau(self, name="u"):
        rho, mu, mut = self.fields()
        return self.prob.wall_stress(name, self.F, self.g, mu + mut)


def _finish(P, F, g, tol, cfl):
    """Newton from these fields; if it does not converge (limiter switches), the march taken to the tolerance."""
    keep, gkeep = {k: v.copy() for k, v in F.items()}, dict(g)
    ok, it = P.newton(F, g, tol=tol, cfl=cfl)
    if ok:
        return True, it
    F.update(keep)
    g.update(gkeep)
    return P.march(F, g, maxit=1500, tol=tol), it


def solve(su: Setup, model: str, n: int, mult: float = 1.0, tol: float = 1e-8, guess: Solution | None = None):
    """one solve on n intervals: continued from `guess` (a coarser grid), else from the start `mult` (1 or 10) by
    time marching and then Newton (or the march taken to the tolerance).  If a continued solve does not converge,
    the start is marched on this grid: the same start, never another one, and never chosen by the answer."""
    P = Problem(su, model, n)
    tried = []
    if guess is not None:
        x0 = guess.prob.x
        F = {k: np.interp(P.x, x0, v) for k, v in guess.F.items()}
        g = dict(guess.g)
        ok, it = P.newton(F, g, tol=tol, cfl=1e6)
        if ok:
            return Solution(P, F, g, ok, it, tol)
        tried.append("Newton from the coarser grid")
        F = {k: np.interp(P.x, x0, v) for k, v in guess.F.items()}
        g = dict(guess.g)
        if model != "lam":
            P.march(F, g)
            ok, it = _finish(P, F, g, tol, 1e2)
            if ok:
                return Solution(P, F, g, ok, it, tol)
            tried.append("time march, Newton and march to tolerance from the coarser grid")
    F, g = P.start(mult)
    if model == "lam":
        ok, it = P.newton(F, g, tol=tol, cfl=1e12)
    else:
        P.momentum(F, g, iters=30)
        P.march(F, g)
        ok, it = _finish(P, F, g, tol, 1e2)
    tried.append("time march, Newton and march to tolerance from the SPEC start")
    return Solution(P, F, g, ok, it, tol, extra=dict(tried=tried))


def refine(su, model, n_final, mult=1.0, tol=1e-8, n0=None):
    """solve on n0, 2 n0, ... n_final, each started from the one before."""
    n = n0 or min(su.nstart, n_final)
    sol = solve(su, model, n, mult, tol)
    while n < n_final:
        n *= 2
        sol = solve(su, model, n, mult, tol, guess=sol)
    return sol


def linearised(sol: Solution):
    """(fields, globals, residual, central-difference Jacobian, full Newton correction or None) at a converged state."""
    P = sol.prob
    F, g = {k: v.copy() for k, v in sol.F.items()}, dict(sol.g)
    with np.errstate(all="ignore"):
        R = P.residual(F, g)
        J, cons = P.jacobian(F, g, R, list(range(P.nv)), central=True)
        try:
            delta = splu((-J).tocsc()).solve(np.r_[R.ravel(), cons])
        except RuntimeError as exc:
            if not numerical_failure(exc):
                raise
            delta = None
    return F, g, R, J, delta


def node_scale(P, F, name):
    """what a change of one unknown is measured against, node by node."""
    f = F[name]
    top = np.max(np.abs(f)) + 1e-30
    if name == "w":
        top = max(top, np.max(np.abs(F.get("u", f))))
    if name in ("k", "nt"):
        return np.abs(f) + 1e-6 * top
    if name == "p":
        return np.abs(f) + 1e-300
    return np.full(P.n, top)


def newton_correction(sol: Solution, corrected=False):
    """a diagnostic of a converged solve, which changes nothing: the full Newton correction J^-1 R from its fields (no
    damping, clipping or pseudo-time term; J by central differences), the largest over all nodes and unknowns.  Relative
    to the local value (k and nu~ with a floor of 1e-6 of the field's maximum, omega^(-1/2) or omega with none) and, for
    u, w and theta, to the field's maximum; prescribed wall values are left out.  inf if it cannot be formed.

    corrected: return (value, the solution with the full correction added once)."""
    P = sol.prob
    n, nv = P.n, P.nv
    F, g, _, J, delta = linearised(sol)
    if delta is None:
        return (math.inf, None) if corrected else math.inf
    diag, worst = J.diagonal(), 0.0
    with np.errstate(all="ignore"):
        for v, name in enumerate(P.names):
            value = np.where(diag[v: n * nv: nv] != -1.0, np.abs(delta[v: n * nv: nv]) / node_scale(P, F, name), 0.0)
            worst = max(worst, float(np.max(value)))
    worst = worst if math.isfinite(worst) else math.inf
    if not corrected:
        return worst
    for v, name in enumerate(P.names):
        F[name] = F[name] + delta[v: n * nv: nv]
    for q, gn in enumerate(P.gnames):
        g[gn] = g[gn] + delta[n * nv + q]
    return worst, Solution(P, F, g, sol.converged, sol.iterations, sol.tol, dict(sol.extra))


HELD = 1e-5                 # SPEC section 4: a wall row with a correction above this is held for the judge


def _largest(into, new):
    for k, v in new.items():
        into[k] = max(v, into.get(k, 0.0))


# -------------------------------------------------------------------------------------------------------------------
# cases: the flows of solver_equations.md section 6
def setup(case: dict, inertial: bool = False, **over) -> Setup:
    """`case` holds a flow's inputs (solver_equations.md section 6); 'utau' is only the starting guess."""
    c = dict(case)
    f = c["flow"]
    ut = c.get("utau", 0.05)
    ut = tuple(ut) if isinstance(ut, (list, tuple)) else (ut, ut)
    if f == "channel":
        su = Setup(0, 1, ("wall", "sym"), 1.0 / c["Re_tau"], (1.0, 1.0), 1.0, G=1.0)
    elif f in ("pipe", "rough_pipe"):
        re = c["Re_b"] if f == "pipe" else c["Re_D"]
        su = Setup(0, 1, ("sym", "wall"), 2.0 / re, ut, 1.0, m=1, G=None, constraint="bulk",
                   ks=1.0 / c["r_over_k"] if f == "rough_pipe" else 0.0)
    elif f == "open_channel":
        su = Setup(0, 1, ("wall", "sym"), 1.0 / c["Re_b"], ut, 1.0, G=None, constraint="bulk")
    elif f == "couette":
        su = Setup(0, 1, ("wall", "fixed"), 1.0 / c["Re_c"], ut, 1.0, ubc=(0.0, 1.0))
    elif f == "annulus":
        ri = c["alpha"] / (1 - c["alpha"])
        su = Setup(ri, ri + 1, ("wall", "wall"), 1.0 / c["R_b"], ut, 0.5, m=1, G=None, constraint="bulk")
    elif f == "cp_kkh":
        su = Setup(0, 2, ("wall", "wall"), 1.0 / c["Re_w"], ut, 1.0, ubc=(0.0, 1.0), G=c["P"])
    elif f == "cp_flowrate":
        su = Setup(0, 1, ("wall", "wall"), 1.0 / c["Re_q"], ut, 0.5, ubc=(c["Re_w"] / c["Re_q"], 0.0), G=None,
                   constraint="bulk")
    elif f == "cp_cpqs":
        su = Setup(-1, 1, ("wall", "wall"), 1.0 / c["Re"], ut, 1.0, ubc=(-1.0, 1.0), G=c["P"])
    elif f == "cp_cheng":
        su = Setup(0, 2, ("wall", "free"), 1.0 / c["Re"], ut, 1.0, G=None, constraint="cheng", Re_norm=c["Re"])
    elif f == "rotating_channel":
        if inertial:
            su = Setup(0, 2, ("wall", "wall"), 1.0 / c["Re_b"], ut, 1.0, G=None, constraint="bulk", vort_shift=c["Ro"])
        else:
            su = Setup(0, 1, ("wall", "sym"), 1.0 / c["Re_b"], ut, 1.0, G=None, constraint="bulk")
    elif f == "rotating_pipe":
        su = Setup(0, 1, ("sym", "wall"), 2.0 / c["Re_b"], ut, 1.0, m=1, mom=("u", "w"), G=None, constraint="bulk",
                   Om=c["N"] if inertial else 0.0)
    elif f == "curved_channel":
        su = Setup(c["R"] - 0.5, c["R"] + 0.5, ("wall", "wall"), 1.0 / c["Re_b"], ut, 0.5, m=1, mom=("w",), G=None,
                   constraint="gapmean" if c.get("bulk") == "gap" else "wbulk")
    elif f == "injection":
        su = Setup(0, 2, ("wall", "wall"), 2.0 / c["Re_m"], ut, 1.0, G=None, constraint="bulk", V=c["v_over_Um"])
    elif f == "rough_channel":
        ks = c["ks_over_delta"] if "ks_over_delta" in c else c["ks_over_k"] * c["k_over_H"]
        su = Setup(0, 1, ("wall", "sym"), 1.0 / c["Re_tau"], (1.0, 1.0), 1.0, G=1.0, ks=ks)
    elif f in ("compressible_channel", "compressible_pipe"):
        pipe = f.endswith("pipe")
        su = Setup(0, 1, ("sym", "wall") if pipe else ("wall", "sym"), 2.0 / c["Re_b"], ut, 1.0, m=int(pipe), G=None,
                   constraint="bulk", comp=dict(M=c["M"], Pr=c["Pr"]))
    elif f == "sink":
        d = c.get("delta", 0.02)
        su = Setup(0, 3 * d, ("wall", "far"), c["K"], ut, d, sink=True, ubc=(0.0, 1.0), kinf=2.25e-7)
    else:
        raise ValueError(f)
    for k, v in over.items():
        setattr(su, k, v)
    return su


def outputs(case: dict, sol: Solution, inertial: bool = False) -> dict:
    """the scored quantities of one solution (rough_channel needs two: see CaseRun)."""
    P, su, F = sol.prob, sol.prob.su, sol.F
    f = case["flow"]
    tau = sol.wall_tau(su.mom[0])
    ut = [math.sqrt(abs(t)) for t in tau]                 # rho_w = 1
    w = P.vol / P.vol.sum()
    if f == "channel":
        return {"Ub_plus": float(np.sum(w * F["u"]))}
    if f == "pipe":
        return {"Ub_plus": 1.0 / ut[1], "lambda": 8 * ut[1] ** 2}
    if f == "rough_pipe":
        return {"lambda": 8 * ut[1] ** 2}
    if f == "open_channel":
        return {"Ub_plus": 1.0 / ut[0]}
    if f == "couette":
        return {"Cf": 2 * abs(tau[0])}
    if f == "annulus":
        return {"Cf_inner": 2 * abs(tau[0]), "Cf_outer": 2 * abs(tau[1])}
    if f == "cp_kkh":
        return {"Retau_fixed": ut[0] / su.nu, "Retau_moving": ut[1] / su.nu}
    if f == "cp_flowrate":
        return {"Retau_fixed": ut[1] * 0.5 / su.nu, "Retau_moving": ut[0] * 0.5 / su.nu}
    if f == "cp_cpqs":
        return {"Retau_fpg": ut[0] / su.nu}
    if f == "cp_cheng":
        return {"Retau_top": ut[0] / su.nu}
    if f == "rotating_channel":
        return {"Retau_unstable": ut[0] / su.nu, "Retau_stable": (ut[1] if inertial else ut[0]) / su.nu}
    if f == "rotating_pipe":
        return {"lambda": 8 * ut[1] ** 2}
    if f == "curved_channel":
        return {"Cf_convex": 2 * abs(tau[0]), "Cf_concave": 2 * abs(tau[1])}
    if f == "injection":
        return {"Cf_blown": 2 * abs(tau[0]), "Cf_suction": 2 * abs(tau[1])}
    if f == "compressible_channel":
        return {"Cf": 2 * abs(tau[0])}
    if f == "compressible_pipe":
        return {"Cf": 2 * abs(tau[1])}
    if f == "sink":
        u, x = F["u"], P.x
        th = float(np.trapezoid(u * (1 - u), x))
        return {"Re_theta": th / su.nu, "H": float(np.trapezoid(1 - u, x)) / th}
    raise ValueError(f)


def velocity_measure(case, sol):
    """the velocity whose smooth-minus-rough difference is Delta U+ (SPEC section 4): "band" (mean over
    0.2 <= y <= 0.3, the default), "centre" (centre-line) or "bulk" (mean over the half height)."""
    x, u, how = sol.prob.x, sol.F["u"], case.get("measure", "band")
    if how == "centre":
        return float(u[-1])
    if how == "bulk":
        return float(np.sum(sol.prob.vol * u) / np.sum(sol.prob.vol))
    y = np.linspace(0.2, 0.3, 201)
    return float(np.trapezoid(np.interp(y, x, u), y) / 0.1)


def eta99(sol):
    return float(np.interp(0.99, sol.F["u"], sol.prob.x))


class CaseRun:
    """one case, one model, one start; `level(n)` solves on n intervals, continuing from the previous level."""

    def __init__(self, case, model, mult=1.0, tol=1e-7, inertial=False, stretch=3.0, limit=None):
        self.limit = limit or (lambda name, value: 2e-4 * abs(value))
        self.case, self.model, self.mult, self.tol, self.inertial = case, model, mult, tol, inertial
        self.sol = self.smooth = None
        self.ok = True
        self.kinf, self.width, self.stretch = 2.25e-7, None, stretch
        self.note = []
        self.parts, self.nut = {}, {}
        self.newton, self.measure = {}, False   # newton_correction per solve of the last level
        self.shift = {}                          # {solve: {quantity: change on adding one correction, if > HELD}}
        self.ambient_failed = None               # which ambient value failed to iterate, on the last level
        self.ambient, self.settled, self.cannot_run = [], False, False

    def _solve(self, n, guess, **over):
        su = setup(self.case, self.inertial, **over)
        if guess is None:
            sol = refine(su, self.model, n, self.mult, self.tol, n0=min(n, su.nstart))
        else:
            sol = solve(su, self.model, n, self.mult, self.tol, guess=guess)
        self.ok = self.ok and sol.converged
        return sol

    def level(self, n):
        """solve on n intervals.  Returns the outputs; `parts` holds them per solve ('main', or 'smooth' and 'rough'
        for a roughness function), `ok` says whether every solve converged.  A level that fails is never continued
        from: the next one starts from the last converged solution, or from the SPEC start."""
        self.ok = True
        self.note = []
        self.newton, self.shift, self.ambient_failed = {}, {}, None
        keep = self.sol, self.smooth
        try:
            out = self._level(n)
        except Exception as exc:                   # noqa: BLE001  a numerical failure is a failed grid
            if not numerical_failure(exc):
                raise                                  # a machine fault or a programming error is never a status
            self.ok = False
            self.note.append(type(exc).__name__)   # no message: it may hold a value
            out = None
        if not self.ok:
            self.sol, self.smooth = keep
        return out

    def _level(self, n):
        f = self.case["flow"]
        if f == "sink":
            out = self._sink(n)
            self.parts, self.nut = {"main": out}, {"main": self.sol.nut_ratio}
            return out
        self.sol = self._solve(n, self.sol)
        self._measure("rough" if f == "rough_channel" else "main", self.sol)
        if f == "rough_channel":
            self.smooth = self._solve(n, self.smooth, ks=0.0)
            self._measure("smooth", self.smooth)
            u = {"smooth": velocity_measure(self.case, self.smooth), "rough": velocity_measure(self.case, self.sol)}
            self.parts = {k: {"dUplus": v} for k, v in u.items()}
            self.nut = {"smooth": self.smooth.nut_ratio, "rough": self.sol.nut_ratio}
            return {"dUplus": u["smooth"] - u["rough"]}
        out = outputs(self.case, self.sol, self.inertial)
        self.parts, self.nut = {"main": out}, {"main": self.sol.nut_ratio}
        return out

    def _quantities(self, sol):
        if self.case["flow"] == "rough_channel":
            return {"dUplus": velocity_measure(self.case, sol)}
        return outputs(self.case, sol, self.inertial)

    def _measure(self, solve, sol):
        if not (self.measure and sol.converged):
            return
        value, moved = newton_correction(sol, corrected=True)
        _largest(self.newton, {solve: value})
        if value > HELD:                                  # newton_shift: what one full correction does to the answer
            change = {}
            try:
                if moved is None:
                    raise ArithmeticError("no correction")
                with np.errstate(all="ignore"):
                    before, after = self._quantities(sol), self._quantities(moved)
                for q in before:
                    d = abs(after[q] - before[q])
                    change[q] = d if math.isfinite(d) else math.inf
            except Exception as exc:                       # noqa: BLE001
                if not numerical_failure(exc):
                    raise
                change = {None: math.inf}
            _largest(self.shift.setdefault(solve, {}), change)

    def _sink_at(self, n, kinf):
        """solve with the outer edge at `stretch` times eta99."""
        for _ in range(12):
            over = {"kinf": kinf}
            if self.width is not None:
                over["x1"] = self.width
            self.sol = self._solve(n, self.sol, **over)
            if not self.sol.converged:                # a failed solve must not set the next domain
                return outputs(self.case, self.sol)
            want = self.stretch * eta99(self.sol)
            have = self.sol.prob.su.x1
            if abs(want / have - 1) < 1e-3:
                self._measure("main", self.sol)          # every ambient member and grid the record rests on
                return outputs(self.case, self.sol)
            self.width = want
        self.ok = False
        self.note.append("outer edge did not settle")
        return outputs(self.case, self.sol)

    def _sink(self, n):
        if not self.settled:
            self.kinf = 2.25e-7                     # the ambient sequence starts from its first level
        out = self._sink_at(n, self.kinf)
        if not self.ok and not self.settled and self.model not in ("sa", "lam"):
            self.ambient_failed = 0                  # the first ambient value is a check solve too
        if self.model in ("sa", "lam") or self.settled or not self.ok:
            return out
        self.ambient = [dict(out)]
        for _ in range(8):
            new = self._sink_at(n, self.kinf / 10)
            self.kinf /= 10
            self.ambient.append(dict(new))
            if not self.ok:
                self.ambient_failed = len(self.ambient) - 1
                return new
            if all(abs(new[k] - out[k]) <= self.limit(k, new[k]) for k in new):
                self.settled = True
                return new
            out = new
        self.cannot_run = True                      # SPEC section 4: not settled within eight reductions
        return out

    def nut_ratio(self):
        return self.sol.nut_ratio


# -------------------------------------------------------------------------------------------------------------------
# SPEC section 4, steps 2 to 4, as raw numbers.  The statuses are worked out from them by the scorer
# (tools/b1d_score.py); there is no second set of status rules here.
NMAX = 25600
# SPEC section 4 step 2: "An iteration that fails on a coarser grid does not end the sequence: keep doubling up to the
# finest grid."
KEEP_DOUBLING_AFTER_FAILURE = True
# SPEC section 4, finer grids: after an accepted pair the solve goes on to at least this many intervals.  A later
# failure or move is a label beside the record and never changes a status.
FINE_N = 3200
FINER_FAILED, FINER_MOVED = "finer grid failed", "finer grid moved more than the limit"


def records(case, model, mult, limits, inertial=False, tol=1e-7, n0=200, nmax=NMAX, stretch=3.0,
            finer=None, newton=None, shift=None, failed=None):
    """one start of one case.  `limits`: {quantity: limit(value) -> largest change allowed}, for the quantities that
    are wanted only (another output of the case never decides them).  Returns {quantity: {solve: start record}} in the
    format of reports/turbmom_ops/b1d/scoring.md (without the status words).

    finer: a dict, if the finer grids of SPEC section 4 are wanted.  It receives {quantity: {solve: {start, grids,
    values (None: that grid failed), labels}}}; the records returned are the same with or without it.

    A check solve (tighter tolerance; sink: ambient values and doubled domain) that fails to iterate leaves that grid
    without an accepted pair and the doubling goes on (SPEC section 4 step 3); failed: a list that receives one line per
    such solve.

    newton: a dict that receives {quantity: {solve: the largest newton_correction}} over the converged solves of the
    accepted grids, their check solves and, with `finer`, the finer grids (of every grid and check if no pair was
    accepted).  shift: {quantity: {solve: the largest change of the quantity on adding one correction, in units of the
    step-2 limit, over those solves above 1e-5; 0.0 if none}}.  Diagnostics; the records are the same without them."""
    sink = case["flow"] == "sink"
    lim_sink = lambda name, value: limits.get(name, limits[next(iter(limits))])(value)
    failed = [] if failed is None else failed
    start = 1 if mult == 1.0 else 2
    run = CaseRun(case, model, mult, tol, inertial, stretch, lim_sink if sink else None)
    run.measure = newton is not None
    levels, done, checks, attempts, n = [], {}, {}, [], n0
    ambient_grid = None                      # (newton, shift) of the grid that settled the ambient sequence

    def check(b):
        """the check solves of grid b: the tighter tolerance (step 3) and, for the sink, the doubled domain."""
        again = CaseRun(case, model, mult, tol / 10, inertial, stretch, lim_sink if sink else None)
        again.sol, again.smooth, again.kinf, again.settled = b["sol"], b["smooth"], run.kinf, True
        again.measure = run.measure
        if sink:
            again.width = b["sol"].prob.su.x1
        again.level(b["n"])
        c = dict(tight=again, wide=None, other=None, bad=[])
        if not again.ok:
            c["bad"].append(("tighter tolerance", "; ".join(again.note)))
        if sink:                                                          # SPEC section 4: double the domain
            wide = CaseRun(case, model, mult, tol, inertial, 2 * stretch, lim_sink)
            wide.sol, wide.kinf, wide.settled = b["sol"], run.kinf, True
            wide.width = 2 * b["sol"].prob.su.x1
            wide.measure = run.measure
            c["other"], c["wide"] = wide.level(2 * b["n"]), wide
            if not wide.ok:
                c["bad"].append(("doubled domain", "; ".join(wide.note)))
        return c

    while n <= nmax:
        had = run.ambient
        out = run.level(n)
        if run.ambient is not had and run.settled:
            ambient_grid = (dict(run.newton), dict(run.shift))
        lv = dict(n=n, ok=run.ok and out is not None and not run.cannot_run, out=out, parts=dict(run.parts),
                  nut=dict(run.nut), sol=run.sol, smooth=run.smooth, newton=dict(run.newton), shift=dict(run.shift),
                  coarse=True, rejected=False)
        levels.append(lv)
        if run.ambient_failed is not None:
            failed.append(f"start {start}: ambient step {run.ambient_failed} failed to iterate at {n} intervals")
        if not run.ok:
            attempts.append(f"{n} intervals: " + ("; ".join(run.note) or "iteration did not converge"))
            if not KEEP_DOUBLING_AFTER_FAILURE:
                break
        if run.cannot_run:
            break
        if len(levels) > 1 and lv["ok"] and levels[-2]["ok"] and levels[-2]["coarse"]:
            a, b = levels[-2], lv
            agree = [q for q, lim in limits.items() if q not in done
                     and abs(b["out"][q] - a["out"][q]) <= lim(b["out"][q]) and all(
                         abs(b["parts"][s][q] - a["parts"][s][q]) <= lim(b["parts"][s][q]) for s in b["parts"])]
            if agree:
                c = checks[n] = check(b)
                if c["bad"]:
                    # no accepted pair on this grid; the whole procedure is repeated on the next one.  After a failed
                    # tighter solve alone, this grid's ordinary value may still be the coarse half of the next pair
                    for what, why in c["bad"]:                # named by the grid it checks, never a finer one
                        failed.append(f"start {start}: {what} failed to iterate, check of the grid of {n} intervals"
                                      + (f": {why}" if why else ""))
                    lv["rejected"] = True
                    lv["coarse"] = all(what == "tighter tolerance" for what, _ in c["bad"])
                    if sink:
                        run.settled = False                  # from the first ambient value again
                else:
                    for q in agree:
                        done[q] = (a, b)
        if len(done) == len(limits):
            break
        n *= 2

    result = {}
    names = list(levels[-1]["parts"]) or ["main"]
    if case["flow"] == "rough_channel":
        names = ["smooth", "rough"]
    for q, lim in limits.items():
        result[q] = {}
        for s in names:
            r = dict(start=start, iteration_converged=True, tol=tol, tol_tight=tol / 10)
            if sink:
                if model in ("sa", "lam"):
                    r.update(ambient_sequence=None, ambient_null=dict(reason="S-A keeps nu~ = 3 nu, self-similar",
                                                                     k=None, omega=None))
                else:
                    r["ambient_sequence"] = run.ambient
            result[q][s] = r
            if run.cannot_run:
                continue
            pair = done.get(q)
            if pair is None:
                last = levels[-1]
                if (last["ok"] and not last["rejected"] and len(levels) > 1 and levels[-2]["ok"]
                        and levels[-2]["coarse"]):                            # step 2 not met on the finest grid
                    a, b = levels[-2], last
                    r.update(grids=[a["n"], b["n"]], values=[a["parts"][s][q], b["parts"][s][q]],
                             nut_max=b["nut"][s])
                else:
                    r.update(iteration_converged=False, grid=levels[-1]["n"],
                             attempts=(attempts + [x for x in failed if x.startswith(f"start {start}:")])
                             or ["no two successive grids converged"])
                continue
            a, b = pair
            c = checks[b["n"]]
            r.update(grids=[a["n"], b["n"]], values=[a["parts"][s][q], b["parts"][s][q]], nut_max=b["nut"][s])
            r["value_tight"] = c["tight"].parts[s][q]
            if sink:
                r["domain_sequence"] = [b["out"], c["other"]]
    if finer is not None and not run.cannot_run:
        _finer_grids(run, levels, done, limits, names, start, min(FINE_N, nmax), finer)
    if newton is not None:
        for q, lim in limits.items():
            if q in done:
                first = done[q][0]["n"]
                grids = [lv for lv in levels if lv["n"] >= first]
                used = [checks[done[q][1]["n"]]]
                ref = done[q][1]["out"][q]
            else:
                grids, used = levels, list(checks.values())
                ref = next((lv["out"][q] for lv in reversed(levels) if lv["out"] is not None), None)
            basis = [(lv["newton"], lv["shift"]) for lv in grids]
            basis += [(run_.newton, run_.shift) for c in used for run_ in (c["tight"], c["wide"]) if run_ is not None]
            if ambient_grid is not None:              # the record's ambient sequence, whatever its grid
                basis.append(ambient_grid)
            worst, moved = {}, {}
            for values, changes in basis:
                _largest(worst, values)
                for s, change in changes.items():
                    d = math.inf if ref is None else change.get(q, change.get(None, 0.0)) / lim(ref)
                    _largest(moved, {s: d if math.isfinite(d) else math.inf})
            if worst:
                newton[q] = worst
                if shift is not None:
                    shift[q] = {s: moved.get(s, 0.0) for s in worst}
    return result


def _finer_grids(run, levels, done, limits, names, start, fine, out):
    """solve on to `fine` intervals if a pair was accepted, and fill `out` (see records).  Called after every status
    number is in hand."""
    if done:
        n = levels[-1]["n"]
        while n < fine:
            n *= 2
            got = run.level(n)
            levels.append(dict(n=n, ok=run.ok and got is not None and not run.cannot_run, out=got,
                               parts=dict(run.parts), nut=dict(run.nut), newton=dict(run.newton),
                               shift=dict(run.shift)))
    for q, lim in limits.items():
        out[q] = {}
        for s in names:
            values = [lv["parts"][s][q] if lv["ok"] else None for lv in levels]
            labels = []
            if q in done:
                accepted = done[q][1]
                base = accepted["parts"][s][q]                    # the scored value
                later = [v for lv, v in zip(levels, values) if lv["n"] > accepted["n"]]
                if any(v is None for v in later):
                    labels.append(FINER_FAILED)
                if any(v is not None and abs(v - base) > lim(v) for v in later):
                    labels.append(FINER_MOVED)
            out[q][s] = dict(start=start, grids=[lv["n"] for lv in levels], values=values, labels=labels)
        if names == ["smooth", "rough"]:                          # the scored Delta U+ is the difference of the two
            values = [None if a is None or b is None else a - b
                      for a, b in zip(out[q]["smooth"]["values"], out[q]["rough"]["values"])]
            labels = []
            if q in done:
                accepted = done[q][1]
                base = accepted["parts"]["smooth"][q] - accepted["parts"]["rough"][q]
                later = [v for lv, v in zip(levels, values) if lv["n"] > accepted["n"]]
                if any(v is None for v in later):
                    labels.append(FINER_FAILED)
                if any(v is not None and abs(v - base) > lim(v) for v in later):
                    labels.append(FINER_MOVED)
            out[q]["dU"] = dict(start=start, grids=[lv["n"] for lv in levels], values=values, labels=labels)
