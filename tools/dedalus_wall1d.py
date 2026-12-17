"""Independent check of the 1-D fully developed wall-flow RANS solutions (src/turbmom/sa.py, komega.py) with Dedalus.

Runs in the Dedalus environment made by tools/dedalus_env.sh (Python 3.12, Dedalus 3.0.5), NOT in the project .venv:

    OMP_NUM_THREADS=1 <env>/bin/python tools/dedalus_wall1d.py            # all rows, writes data/dedalus_wall1d/results.csv
    OMP_NUM_THREADS=1 <env>/bin/python tools/dedalus_wall1d.py --only channel550 --models sa
    OMP_NUM_THREADS=1 <env>/bin/python tools/dedalus_wall1d.py --resume       # continue a stopped run

It imports nothing from src/turbmom: the equations below are written out again from the solvers' docstrings and code,
and the only link to the project side is the CSV (read by validation/turbmom_dedalus_wall1d.py).

Method (Burns et al. 2020, Phys. Rev. Research 2, 023068): Chebyshev tau, Newton-Kantorovich (Dedalus NLBVP) on the
half domain 0 <= y+ <= Re_tau, stacked Chebyshev elements [0, 1], [1, 4], [4, 16], ... (ratio 4) up to Re_tau, value and
first derivative continuous at each interface. Same continuous equations as the project solvers (wall units, nu = 1):

  momentum      (1 + nu_t) S = tau(y),  tau = 1 - y/Re (channel, pipe, open channel), 1 (Couette);  U = int S dy
  S-A           0 = cb1 St nu~ - cw1 fw (nu~/y)^2 + (1/sigma)[(1/r^m)(r^m (1 + nu~) nu~')' + cb2 nu~'^2],  nu_t = nu~ fv1
  k-omega 2006  0 = nu_t S^2 - b* k w + (1/r^m)(r^m (1 + s* k/w) k')'
                0 = a (w/w^) S^2 - b w^2 + (1/r^m)(r^m (1 + s k/w) w')' + (sd/w) max(k' w', 0),  nu_t = k/w^
                w^ = w (no limiter: komega.solve) or max(w, C_lim S/sqrt(b*)) (reading only, Wilcox 2006 limiter)
  zero flux at y = Re (symmetry plane, free-slip surface or Couette mid-plane), r = Re - y and m = 1 for the pipe.

Wall singularities are removed analytically in the wall element [0, 1]:
  S-A   nu~ = y m(y): m is smooth and the y-weighted equation is regular-singular at y = 0 (exponents 0, -1), so the
        bounded (polynomial) solution needs no wall condition; nu~(0) = 0 holds exactly.
  k-w   w = (6/(b y^2)) W(y), k = y^n q(y), n = (1 + sqrt(1 + 24 b*/b))/2 (= 3.3066 for the 2006 constants):
        the leading balance w'' = b w^2 gives 6/(b y^2), and k'' = b* w k gives k ~ y^n. In these variables both
        equations (multiplied by y^4/(6/b) and y^(2-n)) are regular-singular at y = 0 with exponents (0, 7) for W
        and (0, 1-2n) for q; the polynomial solution has W(0) = 1 (the Wilcox wall value, set by the equation itself)
        and q(0) free; no wall condition is imposed, one tau per equation. (The free W ~ y^6 coefficient is fixed by
        the outer solution, as in the continuum problem.)
  Pipe axis: each equation is multiplied by r (conservative form (r D f')' + r src = 0); at r = 0 it reduces to
        -D f' = 0, so regularity (f'(axis) = 0) is natural, the last element carries one tau and no condition.
  Cross diffusion: max(k'w', 0) switches where k' = 0 (the peak of k; w' < 0 throughout). That point is made an element
        edge y_p (the source is C^0 there; with the edge on the switch point each element is smooth), updated by a
        secant iteration (plain iteration alternates: the map's slope is near -1). If k' has no + to - change on the
        outer elements (Couette: k rises to the mid-plane), the term is off everywhere (y_p = none), and that solution
        is checked to have no change either. Sign consistency of k'w' is checked a posteriori on every element.
  S-A clips, exactly as sa.py: St = max(St, 0.3 S) enters as R + relu(Q - R), Q = 0.3 kappa^2 y^2 S/nu~, with the
        Heaviside derivative in the Newton matrix (active only in a sliver at the centre where S -> 0 and fv2 < 0,
        e.g. y+ > 179.81 at Re_tau = 180; its start is reported); r = min(r, 10) is fw(max(R, 1/10)).
"""
from __future__ import annotations

import argparse
import csv
import os
import sys
import time
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
import logging  # noqa: E402

import numpy as np  # noqa: E402
import dedalus  # noqa: E402
import dedalus.public as d3  # noqa: E402

logging.disable(logging.WARNING)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "dedalus_wall1d" / "results.csv"

# ---- rows: every channel, pipe, open-channel and Couette row of turbmom.data.load_all(), at its Re_tau (repr), plus the
# scorecard's channel186 (load_all(channel_re_from_grid=True)); validation/turbmom_dedalus_wall1d.py checks this list
ROWS = [
    ("channel180", "channel", 180.0), ("channel186", "channel", 186.33725), ("channel550", "channel", 550.0),
    ("channel934", "channel", 934.0), ("channel2000", "channel", 2000.0), ("channel4179", "channel", 4179.0),
    ("couette170", "couette", 170.4466092609367), ("couette258", "couette", 258.42455958459306),
    ("couette509", "couette", 509.47434029483685), ("couette989", "couette", 989.3925269269909),
    ("couette1033", "couette", 1033.13149884), ("couette1975", "couette", 1975.308761),
    ("open_channel181", "open_channel", 180.686005), ("open_channel541", "open_channel", 540.578308),
    ("open_channel994", "open_channel", 994.435486), ("open_channel1996", "open_channel", 1995.78223),
    ("open_channel3009", "open_channel", 3008.95728), ("open_channel6010", "open_channel", 6010.12207),
    ("pipe496", "pipe", 495.6), ("pipe1132", "pipe", 1132.2), ("pipe1972", "pipe", 1972.0), ("pipe3027", "pipe", 3027.3),
    ("pipe6008", "pipe", 6007.9), ("pipe12055", "pipe", 12054.6),
]

# ---- constants (as in src/turbmom/sa.py and komega.py W06)
CB1, SIG, CB2, KAP = 0.1355, 2.0 / 3.0, 0.622, 0.41
CW1 = CB1 / KAP**2 + (1 + CB2) / SIG
CW2, CW3, CV1 = 0.3, 2.0, 7.1
A_, B_, BS, SG, SGS, SD = 13 / 25, 0.0708, 0.09, 0.5, 0.6, 0.125
CLIM = 7 / 8
CSTAR = 6 * BS / B_
NEXP = 0.5 * (1 + np.sqrt(1 + 4 * CSTAR))
CW = 6.0 / B_                                    # w = CW y^-2 W

NCC_CUTOFF = 1e-13
TOL = 1e-11


def edges_for(Re, extra=()):
    e = [0.0, 1.0]
    v = 1.0
    while v * 4 < Re / 1.5:
        v *= 4
        e.append(v)
    for k in (2, 3, 4, 5):                      # finer elements toward the centre (S-A fw layer near the centre)
        x = Re * (1 - 2.0**-k)
        if x > e[-1] * 1.25:
            e.append(x)
    e.append(float(Re))
    for yp in extra:
        j = int(np.argmin([abs(np.log(yp / x)) if x > 0 else np.inf for x in e]))
        if 0 < j < len(e) - 1 and abs(np.log(yp / e[j])) < np.log(1.6) and j > 1:
            e[j] = float(yp)
        else:
            e = sorted(e + [float(yp)])
    return e


class Problem1D:
    """Stacked-Chebyshev NLBVP for one row and one model."""

    def __init__(self, model, geom, Re, N, edges, yp=None, limiter=False):
        self.model, self.geom, self.Re, self.N, self.edges = model, geom, float(Re), int(N), list(edges)
        self.yp, self.limiter = yp, limiter
        self.pipe = geom == "pipe"
        self.xc = d3.Coordinate("y")
        self.dist = d3.Distributor(self.xc, dtype=np.float64)
        self.el = []
        self.variables, self.eqs = [], []
        # pseudo-time (implicit Euler) continuation terms -ptc * rate * (u - u_prev), used only to reach the basin of
        # Newton's method; ptc is set exactly to 0 for the final iterations, so the solution satisfies the steady equations
        self.ptc = self.dist.Field(name="ptc")
        self.ptc["g"] = 0.0
        self.pt = []
        (self._build_sa if model == "sa" else self._build_kw)()
        prob = d3.NLBVP(self.variables)
        for lhs, rhs in self.eqs:
            prob.add_equation((lhs, rhs))
        self.solver = prob.build_solver(ncc_cutoff=NCC_CUTOFF)
        self._eval_id = 10**9

    # -------------------------------------------------------------------------------------------- helpers
    def _field(self, b, values, name=None):
        f = self.dist.Field(bases=b, name=name)
        f["g"] = values
        return f

    def _element(self, j):
        a, c = self.edges[j], self.edges[j + 1]
        b = d3.Chebyshev(self.xc, size=self.N, bounds=(a, c), dealias=2)
        yg = self.dist.local_grid(b)
        tau = np.ones_like(yg) if self.geom == "couette" else 1.0 - yg / self.Re
        rho = (1.0 - yg / self.Re) if self.pipe else np.ones_like(yg)
        E = dict(j=j, a=a, c=c, b=b, yg=yg, y=self._field(b, yg), tau=self._field(b, tau), rho=self._field(b, rho),
                 last=(j == len(self.edges) - 2))
        E["ntau"] = 1 if (j == 0 or (self.pipe and E["last"])) else 2
        return E

    def _taus(self, E, tag):
        ts = [self.dist.Field(name=f"t{tag}{E['j']}_{i}") for i in range(E["ntau"])]
        self.variables += ts
        lift = sum(d3.Lift(t, E["b"].derivative_basis(2), -1 - i) for i, t in enumerate(ts))
        return lift

    def _pt(self, E, var, kind):
        prev, rate = self.dist.Field(bases=E["b"]), self.dist.Field(bases=E["b"])
        self.pt.append(dict(E=E, var=var, prev=prev, rate=rate, kind=kind))
        return -self.ptc * rate * (var - prev)

    def _var(self, E, name):
        f = self.dist.Field(name=f"{name}{E['j']}", bases=E["b"])
        self.variables.append(f)
        E[name] = f
        return f

    def dy(self, A):
        return d3.Differentiate(A, self.xc)

    @staticmethod
    def _at(A, yv):
        return A(y=yv)

    # -------------------------------------------------------------------------------------------- S-A
    @staticmethod
    def _fw(R):
        """fw as a function of R = 1/r, applied pointwise (Dedalus UnaryGridFunction) with its exact derivative, so the
        Newton matrix holds dfw/dR as one coefficient field. fw = g (65/(g^6 + 64))^(1/6), g = r + cw2 (r^6 - r) =
        h/R^6 with h = cw2 + (1 - cw2) R^5, i.e. fw = (65 h^6/(h^6 + 64 R^36))^(1/6): no overflow for small R."""
        return d3.UnaryGridFunction(_fw_np, R, deriv=lambda x: d3.UnaryGridFunction(_dfw_np, x))

    def _build_sa(self):
        """Auxiliary unknowns per element: S = dU/dy, R = 1/r = kappa^2 y^2 St / nu~ (= kappa^2 y^2 S/nu~ + fv2, O(1)
        everywhere, unlike St, which falls to ~1e-8 at the centre), fw(R). Destruction - production =
        (nu~/y)^2 (cw1 fw - cb1 R / kappa^2)."""
        dy, drho = self.dy, (-1.0 / self.Re if self.pipe else 0.0)
        for j in range(len(self.edges) - 1):
            E = self._element(j)
            self.el.append(E)
            y, tau, rho = E["y"], E["tau"], E["rho"]
            S, R, fw = self._var(E, "S"), self._var(E, "R"), self._var(E, "fw")
            if j == 0:                                   # nu~ = y m
                m = self._var(E, "m")
                nu = y * m
                fv1 = nu**3 / (nu**3 + CV1**3)
                fv2 = 1 - nu / (1 + nu * fv1)
                N1 = m + y * dy(m)                         # nu~'
                D2 = 2 * dy(m) + y * dy(dy(m))             # nu~''
                Rc = R + relu(0.3 * KAP**2 * y * S / m - R)         # St = max(St, 0.3 S)
                F = ((1 / SIG) * (rho * (1 + nu) * D2 + (1 + CB2) * rho * N1 * N1 + drho * (1 + nu) * N1)
                     + rho * m * m * (CB1 * Rc / KAP**2 - CW1 * fw))
                self.eqs += [(self._taus(E, "m") + F + self._pt(E, m, "sa_w"), 0), (S * (1 + nu * fv1) - tau, 0),
                             (R * m - KAP**2 * y * S - fv2 * m, 0), (fw - self._fw(Rc), 0)]
                E["nu_expr"] = nu
            else:
                n = self._var(E, "n")
                iy2 = self._field(E["b"], 1.0 / E["yg"] ** 2)
                y2 = self._field(E["b"], E["yg"] ** 2)
                fv1 = n**3 / (n**3 + CV1**3)
                fv2 = 1 - n / (1 + n * fv1)
                Rc = R + relu(0.3 * KAP**2 * y2 * S / n - R)        # St = max(St, 0.3 S)
                F = ((1 / SIG) * (rho * (1 + n) * dy(dy(n)) + (1 + CB2) * rho * dy(n) * dy(n) + drho * (1 + n) * dy(n))
                     + rho * n * n * iy2 * (CB1 * Rc / KAP**2 - CW1 * fw))
                self.eqs += [(self._taus(E, "n") + F + self._pt(E, n, "sa_o"), 0), (S * (1 + n * fv1) - tau, 0),
                             (R * n - KAP**2 * y2 * S - fv2 * n, 0), (fw - self._fw(Rc), 0)]
                E["nu_expr"] = n
        # interfaces
        for j in range(len(self.el) - 1):
            A, C = self.el[j], self.el[j + 1]
            e = A["c"]
            if j == 0:
                self.eqs += [(C["n"](y=e) - e * A["m"](y=e), 0),
                             (dy(C["n"])(y=e) - A["m"](y=e) - e * dy(A["m"])(y=e), 0)]
            else:
                self.eqs += [(A["n"](y=e) - C["n"](y=e), 0), (dy(A["n"])(y=e) - dy(C["n"])(y=e), 0)]
        if not self.pipe:
            self.eqs.append((dy(self.el[-1]["n"])(y=self.Re), 0))

    # -------------------------------------------------------------------------------------------- k-omega 2006
    def _build_kw(self):
        dy, n = self.dy, NEXP
        yp = self.yp
        for j in range(len(self.edges) - 1):
            E = self._element(j)
            self.el.append(E)
            y, tau, rho = E["y"], E["tau"], E["rho"]
            S = self._var(E, "S")
            if j == 0:
                q, W = self._var(E, "q"), self._var(E, "W")
                yn2 = self._field(E["b"], E["yg"] ** (n + 2))
                y4 = self._field(E["b"], E["yg"] ** 4)
                y2 = self._field(E["b"], E["yg"] ** 2)
                if self.limiter:                       # W^ = max(W, (b/6) y^2 C_lim S/sqrt(b*)); inactive at the wall
                    lim = (B_ / 6) * y2 * CLIM * S / np.sqrt(BS)
                    Wh = 0.5 * (W + lim + abs_(W - lim)) if E.get("lim_on") else W
                else:
                    Wh = W
                nutd = (B_ / 6) * yn2 * q / W
                Eq, EW = y * dy(q), y * dy(W)
                E2q, E2W = y * y * dy(dy(q)) + Eq, y * y * dy(dy(W)) + EW
                K1 = n * q + Eq
                K2 = n * (n - 1) * q + (2 * n - 1) * Eq + E2q
                W1 = EW - 2 * W
                W2 = E2W - 5 * EW + 6 * W
                Dk, Dw = rho * (1 + SGS * nutd), rho * (1 + SG * nutd)
                Fk = Dk * K2 + y * dy(Dk) * K1 + rho * ((B_ / 6) * y4 * q * S * S / Wh - CSTAR * q * W)
                Fw = Dw * W2 + y * dy(Dw) * W1 + rho * ((B_ / 6) * y4 * A_ * S * S * W / Wh - 6 * W * W)
                self.eqs += [(self._taus(E, "q") + Fk + self._pt(E, q, "q"), 0),
                             (self._taus(E, "W") + Fw + self._pt(E, W, "W"), 0),
                             (S * (1 + (B_ / 6) * yn2 * q / Wh) - tau, 0)]
            else:
                k, w = self._var(E, "k"), self._var(E, "w")
                if self.limiter and E.get("lim_on"):
                    wh = CLIM * S / np.sqrt(BS)
                else:
                    wh = w
                cd = (yp is not None) and (E["a"] >= yp * (1 - 1e-12))
                E["cd"] = cd
                Fk = dy(rho * (1 + SGS * k / w) * dy(k)) + rho * (k / wh * S * S - BS * k * w)
                Fw = dy(rho * (1 + SG * k / w) * dy(w)) + rho * (A_ * S * S * w / wh - B_ * w * w)
                if cd:
                    Fw = Fw + rho * SD * dy(k) * dy(w) / w
                self.eqs += [(self._taus(E, "k") + Fk + self._pt(E, k, "k"), 0),
                             (self._taus(E, "w") + Fw + self._pt(E, w, "w"), 0),
                             (S * (1 + k / wh) - tau, 0)]
        for j in range(len(self.el) - 1):
            A, C = self.el[j], self.el[j + 1]
            e = A["c"]
            if j == 0:
                q, W = A["q"], A["W"]
                self.eqs += [(C["k"](y=e) - e**n * q(y=e), 0),
                             (dy(C["k"])(y=e) - e ** (n - 1) * (n * q(y=e) + e * dy(q)(y=e)), 0),
                             (C["w"](y=e) - CW * e**-2 * W(y=e), 0),
                             (dy(C["w"])(y=e) - CW * e**-3 * (e * dy(W)(y=e) - 2 * W(y=e)), 0)]
            else:
                self.eqs += [(A["k"](y=e) - C["k"](y=e), 0), (dy(A["k"])(y=e) - dy(C["k"])(y=e), 0),
                             (A["w"](y=e) - C["w"](y=e), 0), (dy(A["w"])(y=e) - dy(C["w"])(y=e), 0)]
        if not self.pipe:
            L = self.el[-1]
            self.eqs += [(dy(L["k"])(y=self.Re), 0), (dy(L["w"])(y=self.Re), 0)]

    # -------------------------------------------------------------------------------------------- solve
    def set_guess(self, prof):
        """prof(y) -> dict of primary profiles on the element grid: sa: nu (with m = nu/y in the wall element given as
        'm'), kw: k, w (and 'q', 'W' in the wall element)."""
        for E in self.el:
            g = prof(E["yg"], E["j"] == 0)
            for name, v in g.items():
                if name in E:
                    E[name].preset_scales(1)
                    E[name]["g"] = v

    def admissible(self):
        """Newton iterates must keep the quantities the equations divide by positive (nu~, St, W, k, w)."""
        for E in self.el:
            names = (("m",) if E["j"] == 0 else ("n",)) if self.model == "sa" else \
                (("W",) if E["j"] == 0 else ("w",))
            for nm in names:
                f = E[nm]
                f.change_scales(2)
                ok = np.all(f["g"] > 0)
                f.change_scales(1)
                if not ok:
                    return False
        return True

    def residual(self):
        if not self.admissible():
            return np.inf
        self._eval_id += 1
        self.solver.evaluator.evaluate_scheduled(iteration=self._eval_id)
        return float(np.sqrt(sum(np.sum(f["c"] ** 2) for f in self.solver.F)))

    def _set_rates(self):
        """rate * weight for the pseudo-time terms, from the current state (wall units): inverse time scales of the
        S-A and k-omega source terms plus a diffusion rate (1 + nu_t)/(1 + y)^2, times the equation's weight."""
        for d in self.pt:
            E, kind = d["E"], d["kind"]
            y = E["yg"]
            rho = (1.0 - y / self.Re) if self.pipe else np.ones_like(y)
            for f in [E[n] for n in ("S", "m", "n", "q", "W", "k", "w") if n in E]:
                f.change_scales(1)
            S = E["S"]["g"]
            if kind == "sa_w":
                nu = y * E["m"]["g"]
                v = rho * y * (np.abs(S) + (1 + nu) / (SIG * (1 + y) ** 2))
            elif kind == "sa_o":
                nu = E["n"]["g"]
                v = rho * (np.abs(S) + (1 + nu) / (SIG * (1 + y) ** 2) + CW1 * nu / y**2)
            elif kind in ("q", "W"):
                Wv = E["W"]["g"]
                bw = (BS if kind == "q" else B_) * CW * Wv          # y^2 * (b w)
                v = rho * (bw + y**2 * (np.abs(S) + 1.0 / (1 + y) ** 2))
            else:
                k, w = E["k"]["g"], E["w"]["g"]
                v = rho * ((BS if kind == "k" else B_) * w + np.abs(S) + (1 + k / w) / (1 + y) ** 2)
            d["rate"].preset_scales(1)
            d["rate"]["g"] = np.maximum(v, 0.0)

    def _set_prev(self):
        for d in self.pt:
            d["prev"]["c"] = d["var"]["c"]

    def newton(self, maxit=200, verbose=False, ptc0=None):
        if ptc0 == 0.0:
            saved = [v["c"].copy() for v in self.solver.state]
            r = self._newton(maxit=25, verbose=verbose, ptc0=0.0)
            if r[2]:
                return r
            for v, o in zip(self.solver.state, saved):
                v["c"] = o
            ptc0 = None
        return self._newton(maxit=maxit, verbose=verbose, ptc0=ptc0)

    def _newton(self, maxit=200, verbose=False, ptc0=None):
        """Newton-Kantorovich (Dedalus NLBVP matrices) with pseudo-transient continuation (switched evolution
        relaxation: the pseudo-time coefficient falls with the residual and is set to exactly 0 once it is below 1e-8 of
        its start) and a backtracking line search; converged when a full pure-Newton step is below TOL relative."""
        s = self.solver
        self._set_rates()
        self._set_prev()
        ptc = (1.0 if ptc0 is None else ptc0)
        self.ptc["g"] = ptc
        ptc_ref = ptc if ptc > 0 else 1.0
        R0 = self.residual()
        Rstart = R0
        for it in range(maxit):
            old = [v["c"].copy() for v in s.state]
            self.residual()                         # fresh F at the current state for the Newton matrix
            s.newton_iteration(damping=0.0)
            pert = [p["c"].copy() for p in s.perturbations]
            lam = 1.0
            while True:
                for v, o, p in zip(s.state, old, pert):
                    v["c"] = o - lam * p
                R = self.residual()
                if np.isfinite(R) and (ptc > 0 or R <= (1 - 1e-4 * lam) * R0 or R < 1e-10 or lam < 1.0 / 256):
                    break
                lam *= 0.5
                if lam < 1.0 / 256:
                    break
            if not np.isfinite(R):
                for v, o in zip(s.state, old):
                    v["c"] = o
                if ptc == 0.0:
                    return it + 1, R, False
                ptc *= 10.0
                self.ptc["g"] = ptc
                R = self.residual()
                if verbose:
                    print(f"    newton {it:3d} rejected, ptc -> {ptc:.3g}", flush=True)
                if ptc > 1e8:
                    return it + 1, R, False
                continue
            step = lam * np.sqrt(sum(np.sum(p**2) for p in pert))
            size = np.sqrt(sum(np.sum(o**2) for o in old)) + 1.0
            # steady residual (ptc = 0) for the SER update
            self.ptc["g"] = 0.0
            Rs = self.residual()
            if verbose:
                print(f"    newton {it:3d} ptc {ptc:.3g} lam {lam:.3g} steady resid {Rs:.3e} step {step / size:.3e}",
                      flush=True)
            if ptc == 0.0 and lam == 1.0 and step / size < TOL:
                return it + 1, Rs, True
            if not np.isfinite(Rstart):
                Rstart = Rs                         # the start state was inadmissible: measure from the first step
            if ptc > 0:
                ptc = ptc * min(max(Rs / R0, 0.1), 2.0) if np.isfinite(Rs) else ptc * 10
                if ptc < 1e-8 * ptc_ref or Rs < 1e-9 * Rstart:
                    ptc = 0.0
                self._set_prev()
                self._set_rates()
            self.ptc["g"] = ptc
            R0 = self.residual() if ptc > 0 else Rs
        return maxit, R0, False

    # -------------------------------------------------------------------------------------------- outputs
    def integral(self, fun):
        tot = 0.0
        for E in self.el:
            tot += float(d3.Integrate(fun(E), self.xc).evaluate()["g"].ravel()[0])
        return tot

    def outputs(self):
        Re = self.Re
        if self.pipe:
            Ub = self.integral(lambda E: E["S"] * (Re - E["y"]) * (Re - E["y"])) / Re**2
        else:
            Ub = self.integral(lambda E: E["S"] * (Re - E["y"])) / Re
        Uc = self.integral(lambda E: E["S"])
        return Ub, Uc

    def sample(self, name_or_fun, scale=4):
        """Values on a fine Gauss grid of every element: list of (y, values)."""
        out = []
        for E in self.el:
            f = (name_or_fun(E) if callable(name_or_fun) else E[name_or_fun])
            f = f.evaluate() if not hasattr(f, "change_scales") else f
            f.change_scales(scale)
            yy = self.dist.local_grid(E["b"], scale=scale)
            out.append((yy.copy(), f["g"].copy()))
            f.change_scales(1)
        return out

    def sample_el(self, E, name, scale=4):
        f = E[name]
        f.change_scales(scale)
        out = (self.dist.local_grid(E["b"], scale=scale).copy(), f["g"].copy())
        f.change_scales(1)
        return out

    def value_at(self, expr_fun, j, yv):
        return float(expr_fun(self.el[j])(y=yv).evaluate()["g"].ravel()[0])


def abs_(A):
    return d3.UnaryGridFunction(np.absolute, A)


RMIN = 0.1                      # r = min(nu~/(St kappa^2 d^2), 10) in sa.py, i.e. R >= 1/10


def _relu_np(x, out=None):
    v = np.maximum(x, 0.0)
    if out is None:
        return v
    out[...] = v
    return out


def _step_np(x, out=None):
    v = (x > 0).astype(float)
    if out is None:
        return v
    out[...] = v
    return out


def relu(A):
    """max(A, 0) pointwise, with its (Heaviside) derivative for the Newton matrix: the clip max(St, 0.3 S) of sa.py."""
    return d3.UnaryGridFunction(_relu_np, A, deriv=lambda x: d3.UnaryGridFunction(_step_np, x))


def _fw_np(R, out=None):
    R = np.maximum(R, RMIN)
    h6 = (CW2 + (1 - CW2) * R**5) ** 6
    v = ((1 + CW3**6) * h6 / (h6 + CW3**6 * R**36)) ** (1 / 6)
    if out is None:
        return v
    out[...] = v
    return out


def _dfw_np(R, out=None):
    act = R > RMIN
    R = np.maximum(R, RMIN)
    h = CW2 + (1 - CW2) * R**5
    h6, R36 = h**6, R**36
    D = h6 + CW3**6 * R36
    fw = ((1 + CW3**6) * h6 / D) ** (1 / 6)
    # d ln fw/dR = (1/6) [6 h'/h - (6 h^5 h' + 36 c R^35)/D],  h' = 5 (1 - cw2) R^4
    hp = 5 * (1 - CW2) * R**4
    v = act * fw / 6 * (6 * hp / h - (6 * h**5 * hp + 36 * CW3**6 * R**35) / D)
    if out is None:
        return v
    out[...] = v
    return out


# ------------------------------------------------------------------------------------------------ guesses
def sa_guess(geom, Re):
    c = 0.5 if geom == "couette" else 0.78

    def prof(y, wall):
        m = KAP * (1 - c * y / Re)
        nu = y * m
        tau = np.ones_like(y) if geom == "couette" else 1 - y / Re
        f1 = nu**3 / (nu**3 + CV1**3)
        f2 = 1 - nu / (1 + nu * f1)
        S = tau / (1 + nu * f1)
        R = KAP**2 * y * S / m + f2
        d = dict(S=S, R=R, fw=fw_of(1 / R))
        d.update(m=m) if wall else d.update(n=nu)
        return d
    return prof


def fw_of(r):
    return _fw_np(1.0 / r)


def kw_guess(geom, Re, A0=9.0):
    n = NEXP

    def prof(y, wall):
        tau = np.ones_like(y) if geom == "couette" else 1 - y / Re
        W = np.sqrt(1 + (B_ * y / (6 * np.sqrt(BS) * KAP)) ** 2)
        q = (0.15 + 0.85 * tau) / np.sqrt(BS) / (A0**n + y**n)
        with np.errstate(divide="ignore", invalid="ignore"):
            k = y**n * q
            w = CW * W / y**2
            S = tau / (1 + np.where(y > 0, k / w, 0.0))
        if wall:
            return dict(q=q, W=W, S=S)
        return dict(k=k, w=w, S=S)
    return prof


def guess_from(P):
    """Initial guess from a solved Problem1D: cubic splines of its fine samples, the wall element [0, 1] (whose edges
    never change) and the outer elements separately; positive quantities are interpolated in log."""
    from scipy.interpolate import CubicSpline
    pos = {"m", "n", "R", "fw", "q", "W", "k", "w"}

    def spline(name, elems):
        smp = [P.sample_el(E, name) for E in elems]
        y = np.concatenate([a for a, _ in smp])
        v = np.concatenate([b for _, b in smp])
        i = np.argsort(y)
        y, v = y[i], v[i]
        keep = np.concatenate([[True], np.diff(y) > 1e-13 * y[-1]])
        y, v = y[keep], v[keep]
        lg = name in pos and np.all(v > 0)
        sp = CubicSpline(y, np.log(v) if lg else v)
        return (lambda x: np.exp(sp(x))) if lg else sp

    wall, outer = P.el[:1], P.el[1:]
    names_w = [nm for nm in ("S", "R", "fw", "m", "q", "W") if nm in P.el[0]]
    names_o = [nm for nm in ("S", "R", "fw", "n", "k", "w") if nm in P.el[1]]
    fw_ = {nm: spline(nm, wall) for nm in names_w}
    fo_ = {nm: spline(nm, outer) for nm in names_o}

    def prof(y, is_wall):
        return {nm: f(y) for nm, f in (fw_ if is_wall else fo_).items()}
    return prof


# ------------------------------------------------------------------------------------------------ k-omega switch point
def kprime_root(P):
    """y where k' changes sign from + to - (the peak of k): first such change over the outer elements, located on fine
    samples (element end points included, so a change exactly at an element edge, the converged state of the y_p
    iteration, is found) and refined by bisection-secant on that element's Chebyshev interpolant."""
    Y, V, J = [], [], []
    for E in P.el:
        if "k" not in E:
            continue
        f = P.dy(E["k"]).evaluate()
        f.change_scales(8)
        y = np.concatenate([[E["a"]], P.dist.local_grid(E["b"], scale=8), [E["c"]]])
        v = np.concatenate([[P.value_at(lambda X: P.dy(X["k"]), E["j"], E["a"])], f["g"],
                            [P.value_at(lambda X: P.dy(X["k"]), E["j"], E["c"])]])
        f.change_scales(1)
        if E["c"] >= P.Re * (1 - 1e-12):
            v[-1] = v[-2]       # k' = 0 at the centre is the symmetry condition, not a switch
        Y.append(y); V.append(v); J.append(np.full(len(y), E["j"]))
    Y, V, J = np.concatenate(Y), np.concatenate(V), np.concatenate(J)
    idx = np.where((V[:-1] > 0) & (V[1:] <= 0))[0]
    # a pair across an element edge (same y, value continuous) with a tiny jump counts once, at the edge
    if len(idx) == 0:
        # the change may sit exactly on an edge where both one-sided values are ~0 (|k'| at round-off)
        scale = np.max(np.abs(V))
        edge = np.where((J[:-1] != J[1:]) & (np.abs(V[:-1]) < 1e-9 * scale) & (np.abs(V[1:]) < 1e-9 * scale))[0]
        for i in edge:
            if i > 0 and i + 2 < len(V) and V[i - 1] > 0 and V[i + 2] < 0:
                return float(Y[i]), 1
        return None, 0
    i = idx[0]
    if J[i] != J[i + 1]:
        return float(Y[i]), len(idx)
    j, a_, b_, fa, fb = J[i], Y[i], Y[i + 1], V[i], V[i + 1]
    for _ in range(100):
        c = b_ - fb * (b_ - a_) / (fb - fa)
        if not (min(a_, b_) < c < max(a_, b_)):
            c = 0.5 * (a_ + b_)
        fc = P.value_at(lambda X: P.dy(X["k"]), j, c)
        if fc > 0:
            a_, fa = c, fc
        else:
            b_, fb = c, fc
        if abs(b_ - a_) < 1e-14 * c or fc == 0:
            break
    return ((a_ * fb - b_ * fa) / (fb - fa) if fb != fa else 0.5 * (a_ + b_)), len(idx)


def cd_sign_check(P):
    """Max of the CD switch argument k'w' where the CD term is off (should be <= 0) and min where it is on (>= 0),
    relative to max |k'w|; also the ratio max(C_lim S / (sqrt(b*) w)) for the limiter."""
    off, on, scale, lim = 0.0, 0.0, 0.0, 0.0
    for E in P.el:
        if "k" in E:
            arg = (P.dy(E["k"]) * P.dy(E["w"])).evaluate()
            rat = (CLIM * E["S"] / (np.sqrt(BS) * E["w"])).evaluate()
        else:   # wall element: k' w' = (CW y^(n-4)) K1 W1, sign of K1 W1
            y = E["y"]
            arg = ((NEXP * E["q"] + y * P.dy(E["q"])) * (y * P.dy(E["W"]) - 2 * E["W"])).evaluate()
            rat = (CLIM * E["S"] * (B_ / 6) * y * y / (np.sqrt(BS) * E["W"])).evaluate()
        arg.change_scales(8); rat.change_scales(8)
        g = arg["g"]
        if "k" in E:
            scale = max(scale, float(np.max(np.abs(g))))
        if E.get("cd"):
            on = min(on, float(np.min(g)))
        else:
            off = max(off, float(np.max(g)))
        lim = max(lim, float(np.max(rat["g"])))
    return off / max(scale, 1e-300), on / max(scale, 1e-300), lim


def sa_clip_margin(P):
    """Where the clip St = max(St, 0.3 S) of sa.py acts (solved here exactly, as R + relu(Q - R)): returns (y_from,
    margin), y_from the smallest sampled y with St < 0.3 S (inf if none) and margin = min St/(0.3 S) below it."""
    ys, rs = [], []
    for E in P.el:
        y, S = P.sample_el(E, "S")
        R = P.sample_el(E, "R")[1]
        nu = y * P.sample_el(E, "m")[1] if E["j"] == 0 else P.sample_el(E, "n")[1]
        ok = (S > 0) & (y > 0)
        ys.append(y[ok]); rs.append(R[ok] * nu[ok] / (0.3 * KAP**2 * y[ok] ** 2 * S[ok]))
    y, r = np.concatenate(ys), np.concatenate(rs)
    act = r < 1
    y_from = float(np.min(y[act])) if np.any(act) else np.inf
    below = y < y_from
    return y_from, float(np.min(r[below])) if np.any(below) else np.nan


def element_tails(P):
    """Per element: largest relative size of the last three Chebyshev coefficients over its unknowns."""
    out = []
    for E in P.el:
        t = 0.0
        for nm in ("S", "R", "fw", "m", "n", "q", "W", "k", "w"):
            if nm in E:
                c = np.abs(E[nm]["c"])
                t = max(t, float(np.max(c[-3:]) / max(np.max(c), 1e-300)))
        out.append(t)
    return out


# ------------------------------------------------------------------------------------------------ drivers
TAILTOL = 1e-11          # element refinement: split an element while its last coefficients exceed this (relative)


def _refine(edges, tails, keep):
    """Bisect every outer element whose tail exceeds TAILTOL (the wall element [0, 1] and edges in keep stay)."""
    new = [edges[0], edges[1]]
    for j in range(1, len(edges) - 1):
        a, c = edges[j], edges[j + 1]
        if tails[j] > TAILTOL:
            new.append(0.5 * (a + c))
        new.append(c)
    return sorted(set(new) | set(keep))


def solve_adaptive(model, geom, Re, N, guess, edges, yp=None, limiter=False, verbose=False, maxref=8, warm=False):
    its = 0
    for ref in range(maxref + 1):
        P = Problem1D(model, geom, Re, N, edges, yp=yp, limiter=limiter)
        P.set_guess(guess)
        n_it, R, ok = P.newton(verbose=verbose, ptc0=(0.0 if (warm or ref > 0) else None))
        its += n_it
        if not ok:
            raise RuntimeError(f"Newton failed: {model} {geom} {Re} N {N} edges {len(edges)} resid {R}")
        tails = element_tails(P)
        if verbose:
            print(f"   refine {ref}: {len(P.el)} elements, newton {n_it}, max tail {max(tails):.1e}", flush=True)
        if max(tails[1:]) <= TAILTOL or ref == maxref:
            return P, its, max(tails)
        edges = _refine(edges, tails, keep=([yp] if yp is not None else []))
        guess = guess_from(P)


def rescale(prof, Re1, Re2):
    """Guess at Re2 from a solution at Re1 (continuation along a geometry's rows). Outer variables are mapped at equal
    y/Re with their outer scalings (nu~ ~ Re, S ~ w ~ 1/Re; k, R, fw unchanged), which is also exact in the log layer
    (nu~ = kappa y, S = 1/(kappa y), w ~ 1/y); below y+ = 30 the profile is kept in wall units, blended in log up to 60."""
    a = Re1 / Re2
    fac = dict(n=1 / a, S=a, w=a)

    def out(y, wall):
        if wall:
            return prof(y, True)
        inner, outer = prof(np.minimum(y, 60.0), False), prof(y * a, False)
        t = np.clip((np.log(np.maximum(y, 1e-300)) - np.log(30.0)) / np.log(2.0), 0.0, 1.0)
        d = {}
        for k, vi in inner.items():
            vo = outer[k] * fac.get(k, 1.0)
            if np.all(vi > 0) and np.all(vo > 0):
                d[k] = np.exp((1 - t) * np.log(vi) + t * np.log(vo))
            else:
                d[k] = (1 - t) * vi + t * vo
        return d
    return out


def solve_row(model, geom, Re, Nlo, Nhi, verbose=False, limiter=False, guess0=None, yp0=None):
    """Solve one row at N_lo (with element refinement and, for k-omega, the cross-diffusion switch point as an element
    edge), then at N_hi on the same elements. Returns the two result dicts."""
    t0 = time.time()
    if model == "sa":
        Plo, its_lo, tail = solve_adaptive("sa", geom, Re, Nlo, guess0 or sa_guess(geom, Re), edges_for(Re),
                                           verbose=verbose)
        yp, yp_it = None, 0
    else:
        yp, guess, edges = (yp0 or 12.0), (guess0 or kw_guess(geom, Re)), None
        its_lo, hist = 0, []                     # (y_p, g(y_p) = root(y_p) - y_p)
        for yp_it in range(1, 40):
            e = edges_for(Re, extra=(yp,)) if edges is None else \
                sorted(set(x for x in edges if x not in hist_edges) | ({yp} if yp is not None else set()))
            Plo, n_it, tail = solve_adaptive("kw", geom, Re, Nlo, guess, e, yp=yp, limiter=limiter, verbose=verbose,
                                             warm=yp_it > 1)
            its_lo += n_it
            new, nroots = kprime_root(Plo)
            if new is None:
                # k' >= 0 on every outer element: the CD term is off everywhere (consistent iff the solve with CD off
                # also shows no + to - change of k'); the a posteriori sign check covers the wall element
                if yp is None:
                    break
                if verbose:
                    print(f"   y_p {yp:.14g} -> none (k' has no + to - change): CD off everywhere", flush=True)
                hist.append((yp, None))
                guess, edges, hist_edges, yp = guess_from(Plo), list(Plo.edges), {yp}, None
                continue
            if yp is None:
                raise RuntimeError(f"CD off everywhere gives a k' sign change at {new}: no consistent switch")
            if verbose:
                print(f"   y_p {yp:.14g} -> {new:.14g} ({nroots} sign changes)", flush=True)
            hist.append((yp, new - yp))
            guess, edges, hist_edges = guess_from(Plo), list(Plo.edges), {yp}
            if abs(new - yp) <= 1e-9 * yp:
                break
            # fixed point of y_p -> root(y_p): plain iteration first, then secant on g (the map's slope is near -1 once
            # the switch is close, so plain iteration alternates between two values)
            if len(hist) >= 2 and hist[-2][1] is not None and abs(hist[-1][1] - hist[-2][1]) > 0:
                (y0, g0), (y1, g1) = hist[-2], hist[-1]
                yp = y1 - g1 * (y1 - y0) / (g1 - g0)
            else:
                yp = new
    t1 = time.time()
    Phi = Problem1D(Plo.model, geom, Re, Nhi, Plo.edges, yp=yp, limiter=limiter)
    Phi.set_guess(guess_from(Plo))
    its_hi, Rhi, ok = Phi.newton(verbose=verbose, ptc0=0.0)
    if not ok:
        raise RuntimeError(f"Newton failed at N_hi: {model} {geom} {Re}")
    out = []
    for P, its, secs in ((Plo, its_lo, t1 - t0), (Phi, its_hi, time.time() - t1)):
        Ub, Uc = P.outputs()
        d = dict(Ub=Ub, Uc=Uc, iters=its, n_el=len(P.el), tail=max(element_tails(P)), secs=secs, yp=yp, yp_iters=yp_it)
        if model == "sa":
            d["clip"] = sa_clip_margin(P)
        else:
            d["cd_off"], d["cd_on"], d["limratio"] = cd_sign_check(P)
        out.append(d)
    return out[0], out[1], Plo, Phi


def write_csv(path, out):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    cols = []
    for r in out:
        cols += [c for c in r if c not in cols]
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in out:
            w.writerow({c: r.get(c, "") for c in cols})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default=None, help="comma-separated row names")
    ap.add_argument("--models", default="sa,kw")
    ap.add_argument("--N", default="32,48", help="two resolutions per element (low, high)")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("-v", action="store_true")
    ap.add_argument("--resume", action="store_true", help="keep the records already in --out and solve the rest")
    a = ap.parse_args()
    Nlo, Nhi = (int(x) for x in a.N.split(","))
    rows = [r for r in ROWS if a.only is None or r[0] in a.only.split(",")]
    models = a.models.split(",")
    print(f"dedalus {dedalus.__version__}, python {sys.version.split()[0]}, numpy {np.__version__}, "
          f"N per element {Nlo}/{Nhi}, n = {NEXP:.12f}", flush=True)
    out = []
    T0 = time.time()
    prev = {}
    done = {}
    if a.resume and Path(a.out).exists():
        with open(a.out) as fh:
            done = {(r["row"], r["model"]): r for r in csv.DictReader(fh)}
    for i, (name, geom, Re) in enumerate(rows):
        for model in models:
            tag = "komega2006" if model == "kw" else "sa"
            if (name, tag) in done:
                out.append(done[(name, tag)])
                continue
            if a.resume and (model, geom) not in prev:
                # seed the continuation: re-solve the previous row of this geometry (not recorded again)
                pr = [r for r in rows[:i] if r[1] == geom]
                if pr:
                    pv = solve_row(model, geom, pr[-1][2], Nlo, Nlo, verbose=a.v)
                    prev[(model, geom)] = (pr[-1][2], pv[2], pv[0].get("yp"))
            # continuation along the geometry's rows (ascending Re): the previous row's solution, rescaled, is the
            # guess; the converged solution does not depend on it (Newton to 1e-11), only the cost and robustness do
            pv = prev.get((model, geom))
            g0 = rescale(guess_from(pv[1]), pv[0], Re) if pv else None
            yp0 = pv[2] if pv else None
            lo, hi, Plo, _ = solve_row(model, geom, Re, Nlo, Nhi, verbose=a.v, guess0=g0, yp0=yp0)
            prev[(model, geom)] = (Re, Plo, lo.get("yp"))
            key = "Uc" if geom == "couette" else "Ub"
            d1 = abs(hi[key] / lo[key] - 1)
            kw = model == "kw"
            rec = dict(row=name, geometry=geom, Re_tau=repr(float(Re)), model=("komega2006" if kw else "sa"),
                       N_lo=Nlo, N_hi=Nhi, n_elements=hi["n_el"], Ub_lo=repr(lo["Ub"]), Ub_hi=repr(hi["Ub"]),
                       Uc_lo=repr(lo["Uc"]), Uc_hi=repr(hi["Uc"]), D1_rel=f"{d1:.3e}",
                       tail_lo=f"{lo['tail']:.1e}", tail_hi=f"{hi['tail']:.1e}",
                       y_switch=("" if not kw else ("none" if hi["yp"] is None else repr(float(hi["yp"])))),
                       sa_clip_from=("" if kw else repr(hi["clip"][0])),
                       sa_clip_margin=("" if kw else f"{hi['clip'][1]:.6g}"),
                       cd_sign_off=(f"{hi['cd_off']:.3e}" if kw else ""),
                       cd_sign_on=(f"{hi['cd_on']:.3e}" if kw else ""),
                       limiter_ratio_max=(f"{hi['limratio']:.6g}" if kw else ""),
                       newton_iters=lo["iters"] + hi["iters"], secs=f"{lo['secs'] + hi['secs']:.1f}")
            if kw:
                # reading: Wilcox (2006) stress limiter w^ = max(w, C_lim S/sqrt(b*)), Dedalus only. Where the
                # no-limiter solution has C_lim S/(sqrt(b*) w) < 1 everywhere, it is also the limiter solution.
                if hi["limratio"] < 1.0:
                    rec.update(Ub_lim=repr(hi["Ub"]), Uc_lim=repr(hi["Uc"]), lim_note="inactive")
                else:
                    rec.update(Ub_lim="", Uc_lim="", lim_note="active: not solved")
            out.append(rec)
            print(f"{name:17s} {rec['model']:10s} {key} lo {lo[key]:.12f} hi {hi[key]:.12f} D1 {d1:.2e} "
                  f"el {hi['n_el']} newton {rec['newton_iters']} {rec['secs']} s", flush=True)
            write_csv(a.out, out)                   # after every row, so a stopped run keeps what it has
    print(f"wrote {a.out} ({len(out)} rows), total {time.time() - T0:.0f} s")


if __name__ == "__main__":
    main()
