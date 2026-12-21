"""1-D RANS solver of the 1-D benchmark (B1D): S-A (f_t2), k-omega 2006 (klim), SST 1994 (vorticity).

Specification: reports/turbmom_ops/b1d/SPEC.md; equations: reports/turbmom_ops/b1d/solver_equations.md.

One code path.  A case is a `Setup` (interval, metric, boundary conditions, what drives the flow); the residual,
Jacobian and iteration are the same for every flow and model.
  * vertex-centred second-order finite volumes on a smooth tanh-mapped grid, metric r^m;
  * two-equation models solve phi = omega^(-1/2), which is linear (and zero) at a smooth wall;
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
    constraint: str | None = None          # 'bulk' (mean u = 1), 'gapmean' (mean w = 1), 'cheng'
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
        k, p = F["k"], np.maximum(F["p"], 1e-60)
        om = p**-2
        aux.update(om=om, p=p)
        if model == "kw":
            wh = np.maximum(om, 0.875 * S / math.sqrt(BSTAR))
            aux["wh"] = wh
            return rho * k / wh, aux
        d = np.maximum(self.d, 1e-30)
        nu = mu / rho
        dk = self.grad(k, self.symflag(("sym", "fixed")))
        dp = self.grad(F["p"], self.symflag(("sym", "fixed")))
        kdw = -2 * dk * dp / p**3                         # grad k . grad omega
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
                Xd = 0.125 * rho / om * np.maximum(-2 * dk * dp / p**3, 0.0)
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
            Rp = (self.diffuse(gw, pr) / self.vol - 3 * gw * dp**2 / p - 0.5 * p**3 * (Pw + Xd)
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
                        pw = self.rough_omega(math.sqrt(t / rho[i]), mu[i] / rho[i]) ** -0.5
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
            elif su.constraint == "gapmean":
                w = self.len / self.len.sum()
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
    def jacobian(self, F, g, R0, vars_):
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
            except RuntimeError:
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
                scale = np.max(np.abs(f)) + 1e-30
                if name == "w":
                    scale = max(scale, np.max(np.abs(F.get("u", f))))
                change = max(change, float(np.max(np.abs(new - f)) / scale) / alpha)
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
            if cfl >= 1e4 and len(past) >= 3:
                alpha = max(alpha * 0.5, 0.05) if change > 0.5 * min(past[-3:]) else min(alpha * 1.3, 1.0)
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

    # ---- warm-up for the two-equation models -----------------------------------------------------------------------
    def _linear(self, gam, sink, src, left, right):
        """solve diffuse(gam, f)/vol - sink f - convect(f)/vol + src = 0; left/right: Dirichlet value or None."""
        n = self.n
        c = self.af * 0.5 * (gam[1:] + gam[:-1]) / self.dx
        V = self.su.V
        lower = c / self.vol[1:] + (V / 2 / self.vol[1:] if V else 0.0)
        upper = c / self.vol[:-1] - (V / 2 / self.vol[:-1] if V else 0.0)
        diag = -sink.copy()
        diag[:-1] -= c / self.vol[:-1]
        diag[1:] -= c / self.vol[1:]
        rhs = -src.copy()
        for i, val in ((0, left), (n - 1, right)):
            if val is not None:
                diag[i], rhs[i] = 1.0, val
                if i == 0:
                    upper = upper.copy()
                    upper[0] = 0.0
                else:
                    lower = lower.copy()
                    lower[-1] = 0.0
        A = sp.diags([lower, diag, upper], [-1, 0, 1], format="csc")
        return splu(A).solve(rhs)

    def warm(self, F, g, iters=600, tol=2e-3):
        """segregated iteration (destruction implicit, under-relaxed) to bring k and omega near the solution."""
        su = self.su
        walls = [k in ("wall", "free") for k in su.bc]
        beta0 = 0.0708 if self.model == "kw" else BE1
        d = np.where(self.d < 1e30, self.d, np.inf)
        d1 = np.min(d[d > 0])
        k = np.maximum(F["k"], 0.0)
        om = np.where(F["p"] > 0, np.maximum(F["p"], 1e-60) ** -2.0, 6 * su.nu / (beta0 * d1**2) * 10)
        for it in range(iters):
            F["k"], F["p"] = k, np.where(self.d > 0, om**-0.5, 0.0)
            rho, mu = self.properties(F, g)
            self.momentum(F, g, 20 if su.sink else (2 if su.comp else 1))   # Picard: a limited mu_t makes Newton singular
            rho, mu = self.properties(F, g)
            S, W = self.rates(F)
            mut, aux = self.eddy(F, rho, mu, S, W)
            sym = self.symflag(("sym", "fixed"))
            dk, dom = self.grad(k, sym), self.grad(np.minimum(om, 6 * su.nu / (beta0 * d1**2) * 10), sym)
            if self.model == "kw":
                gk, gw = mu + 0.6 * rho * k / om, mu + 0.5 * rho * k / om
                Pk = np.minimum(mut * S**2, 20 * BSTAR * rho * om * k)
                Pw = 13.0 / 25.0 * rho * S**2 * om / aux["wh"]
                beta = np.full(self.n, 0.0708)
                Xd = 0.125 * rho / om * np.maximum(dk * dom, 0.0)
            else:
                F1 = aux["F1"]
                gk = mu + (F1 * SK1 + (1 - F1) * SK2) * mut
                gw = mu + (F1 * SW1 + (1 - F1) * SW2) * mut
                Pk = np.minimum(mut * W**2, 20 * BSTAR * rho * om * k)
                Pw = (F1 * AL1 + (1 - F1) * AL2) * rho * W**2
                beta = F1 * BE1 + (1 - F1) * BE2
                Xd = 2 * (1 - F1) * rho * SW2 * dk * dom / om
            decay = 2 * F["u"] if su.sink else 0.0
            lo = 0.0 if walls[0] else (su.kinf if su.bc[0] == "far" else None)
            hi = 0.0 if walls[1] else (su.kinf if su.bc[1] == "far" else None)
            kn = self._linear(gk, BSTAR * rho * om + decay, Pk, lo, hi)
            omw = [6 * su.nu / (beta0 * d1**2) * 10] * 2
            y0 = 0.0
            if su.ks:
                tau = [self.wall_stress(v, F, g, mu + mut) for v in su.mom]
                omw = [self.rough_omega(math.sqrt(sum(tt[e] ** 2 for tt in tau) / rho[i]), mu[i] / rho[i]) for e, i in ((0, 0), (1, -1))]
                omw = [o if walls[e] else 0.0 for e, o in enumerate(omw)]
                y0 = math.sqrt(6 * su.nu / (beta0 * max(omw)))
            lo = omw[0] if walls[0] else None
            hi = omw[1] if walls[1] else (su.winf if su.bc[1] == "far" else None)
            wn = self._linear(gw, 2 * beta * rho * om + decay + np.maximum(-Xd, 0) / om,
                              Pw + beta * rho * om**2 + np.maximum(Xd, 0) + decay * (SINK_OMEGA_FLOOR if su.sink else 0.0), lo, hi)
            near = (self.d > 0) & (self.d < 30 * d1)
            floor = 6 * su.nu / (beta0 * (np.maximum(self.d, 1e-30) + y0) ** 2)
            kn = np.maximum(kn, 1e-3 * np.maximum(k, 0))
            wn = np.where(near, np.maximum(wn, floor), np.maximum(wn, 0.2 * om))
            a = 0.5
            knew, wnew = (1 - a) * k + a * kn, (1 - a) * om + a * wn
            ch = max(np.max(np.abs(knew - k)) / (np.max(k) + 1e-30), np.max(np.abs(knew**1 / wnew - k / om)[self.d > 30 * d1]) / (np.max((k / om)[self.d > 30 * d1]) + 1e-30))
            k, om = knew, wnew
            if ch < tol and it > 20:
                break
        F["k"], F["p"] = k, np.where(self.d > 0, om**-0.5, 0.0)
        if su.ks:
            for e, i in ((0, 0), (1, -1)):
                if walls[e]:
                    F["p"][i] = omw[e] ** -0.5
        return it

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
                om = np.where(d < d1, np.maximum(om, 6 * su.nu / (beta * np.maximum(d, 1e-30) ** 2)), om)
                p = np.where(d > 0, om**-0.5, 0.0)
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


def solve(su: Setup, model: str, n: int, mult: float = 1.0, tol: float = 1e-8, guess: Solution | None = None):
    """one solve on n intervals from the start `mult` (1 or 10), or continued from `guess`."""
    P = Problem(su, model, n)
    if guess is None:
        F, g = P.start(mult)
        if model != "lam":
            P.momentum(F, g, iters=30)
            if model in ("kw", "sst"):
                P.warm(F, g)
    else:
        x0 = guess.prob.x

        def interpolated():
            return {k: np.interp(P.x, x0, v) for k, v in guess.F.items()}, dict(guess.g)

        F, g = interpolated()
    ok, it = P.newton(F, g, tol=tol, cfl=1e6 if guess is not None else (1e12 if model == "lam" else 1.0))
    if not ok and guess is not None:
        F, g = interpolated()
        ok, it = P.newton(F, g, tol=tol, cfl=10.0)
    if not ok and model in ("kw", "sst"):
        F, g = interpolated() if guess is not None else P.start(mult)
        if guess is None:
            P.momentum(F, g, iters=30)
        P.warm(F, g, iters=1500, tol=2e-5)
        ok, it = P.newton(F, g, tol=tol, cfl=1.0)
    return Solution(P, F, g, ok, it, tol)


def refine(su, model, n_final, mult=1.0, tol=1e-8, n0=None):
    """solve on n0, 2 n0, ... n_final, each started from the one before."""
    n = n0 or min(su.nstart, n_final)
    sol = solve(su, model, n, mult, tol)
    while n < n_final:
        n *= 2
        sol = solve(su, model, n, mult, tol, guess=sol)
    return sol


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
                   constraint="gapmean")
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

    def _solve(self, n, guess, **over):
        su = setup(self.case, self.inertial, **over)
        if guess is None:
            sol = refine(su, self.model, n, self.mult, self.tol, n0=min(n, su.nstart))
        else:
            sol = solve(su, self.model, n, self.mult, self.tol, guess=guess)
        self.ok = self.ok and sol.converged
        return sol

    def level(self, n):
        self.ok = True
        f = self.case["flow"]
        if f == "sink":
            return self._sink(n)
        self.sol = self._solve(n, self.sol)
        out = None if f == "rough_channel" else outputs(self.case, self.sol, self.inertial)
        if f == "rough_channel":
            self.smooth = self._solve(n, self.smooth, ks=0.0)
            out = {"dUplus": velocity_measure(self.case, self.smooth) - velocity_measure(self.case, self.sol)}
        return out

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
                return outputs(self.case, self.sol)
            self.width = want
        self.ok = False
        self.note.append("outer edge did not settle")
        return outputs(self.case, self.sol)

    def _sink(self, n):
        out = self._sink_at(n, self.kinf)
        if self.model == "sa" or self.model == "lam" or getattr(self, "settled", False):
            return out
        for red in range(8):
            new = self._sink_at(n, self.kinf / 10)
            self.kinf /= 10
            if all(abs(new[k] - out[k]) <= self.limit(k, new[k]) for k in new):
                self.settled = True
                return new
            out = new
        self.ok = False
        self.note.append("ambient k: Re_theta, H not settled after eight reductions")
        return out

    def nut_ratio(self):
        return self.sol.nut_ratio


def converge(case, model, mult, limit, inertial=False, tol=1e-7, n0=200, nmax=25600, tight=True, stretch=3.0):
    """SPEC section 4 steps 2-3 for one start.  `limit(name, value)` is the allowed absolute change.
    Returns dict(status 'turbulent'|'laminar'|'unconverged', values, n, change, why)."""
    run = CaseRun(case, model, mult, tol, inertial, stretch, limit)
    n, prev, failed = n0, None, 0
    while n <= nmax:
        out = run.level(n)
        failed = 0 if run.ok else failed + 1
        if failed == 2:                     # "fails to converge" (SPEC section 4): two levels in a row
            n *= 2
            break
        if prev is not None and run.ok:
            ch = {k: abs(out[k] - prev[k]) for k in out}
            if all(ch[k] <= limit(k, out[k]) for k in out):
                res = dict(values=out, n=n, change=ch, run=run, status="turbulent", why="")
                if tight:
                    run.tol = tol / 10
                    again = run.level(n)
                    if not run.ok or any(abs(again[k] - out[k]) > limit(k, out[k]) / 10 for k in out):
                        res.update(status="unconverged", why="iteration tolerance (step 3)")
                if res["status"] == "turbulent" and case["flow"] == "sink" and stretch == 3.0:
                    wide = CaseRun(case, model, mult, tol, inertial, 6.0, limit)      # doubled domain (SPEC section 4)
                    # continued from the converged solution, with its ambient level and the same spacing
                    wide.sol, wide.kinf, wide.settled = run.sol, run.kinf, True
                    wide.width = 2 * run.sol.prob.su.x1
                    other = wide.level(2 * n)
                    if not wide.ok or any(abs(other[k] - out[k]) > limit(k, out[k]) for k in out):
                        res.update(status="unconverged", why="outer edge: doubling the domain changes the result")
                if res["status"] == "turbulent" and model != "lam" and run.nut_ratio() < 1:
                    res["status"] = "laminar"
                return res
        prev = out
        n *= 2
    why = "; ".join(run.note) or ("iteration did not converge" if not run.ok else "grid doubling to 25600 not met")
    return dict(status="unconverged", values=prev, n=n // 2, change=None, run=run, why=why)


def two_starts(case, model, limit, **kw):
    """SPEC section 4 step 4: the status of one case from the two starts."""
    a = converge(case, model, 1.0, limit, **kw)
    b = converge(case, model, 10.0, limit, **kw)
    st = (a["status"], b["status"])
    if "unconverged" in st:
        status = "unconverged"
    elif st == ("laminar", "laminar"):
        status = "laminar"
    elif "laminar" in st or any(abs(a["values"][k] - b["values"][k]) > limit(k, a["values"][k]) for k in a["values"]):
        status = "not unique"
    else:
        status = "turbulent"
    return dict(status=status, starts=(a, b), values=a["values"])
