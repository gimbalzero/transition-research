"""Curvilinear, shock-fitted harmonic linearised Navier-Stokes (HLNS) solver.

Module B of the nose-region receptivity design (reports/Nose region design.md).

Coordinates are the orthogonal body-fitted coordinates of a body of revolution: s, the arc
length along the wall from the stagnation point; n, the distance normal to the wall; phi,
the azimuth. With the wall inclination theta_w(s) (to the axis) and the curvature
kappa(s) = -dtheta_w/ds (convex > 0),

    axial a = x_w(s) - n sin theta_w,   radius R = r_w(s) + n cos theta_w,
    scale factors h_s = 1 + kappa n, h_n = 1, h_phi = R.

Velocity components: u along e_s, v along e_n, w azimuthal. Variables and scaling as in
pse.py (pressure formulation, Stokes hypothesis, constant Pr, mu(T)): lengths by l0,
velocity, temperature, density and viscosity by the reference (edge) state, pressure by
rho_ref U_ref^2.

1. Operator (`linearised_equations`). The compressible Navier-Stokes equations are written
   exactly as in pse.linearised_equations (cylindrical form in the meridional plane) with
   the cylindrical derivatives expressed through the body-fitted ones,

       d/dz = cos(theta_w)/h_s d/ds - sin(theta_w) d/dn,
       d/dR = sin(theta_w)/h_s d/ds + cos(theta_w) d/dn,

   theta_w a function of s (dtheta_w/ds = -kappa, d2theta_w/ds2 = -dkappa/ds) and
   h_s(s, n) a function with dh_s/ds = n dkappa/ds, dh_s/dn = kappa. The mean flow is
   U, V, T and a variable mean pressure P(s, n). Disturbances are
   q(s, n) exp(i(alpha s + n_az phi - omega t)). Parameters: kap = 1/R, bet = n_az/R,
   sth, cth (of theta_w), kw = kappa, dkw = dkappa/ds, yn = n, hs = h_s. With kw = 0 and
   constant P the five equations equal pse.linearised_equations() term by term
   (tests/test_hlns_curv.py). No delta truncation by default; `truncate=True` applies the
   pse-style O(delta) truncation (for the similarity-flow adapter, as hlns.py does).

2. Grid. n = n_top(s) Y, n_top = n_s(s) - top_offset the boundary on the bow shock
   (mf.shock), Y in [0, 1] on a Malik-mapped Chebyshev grid (fixed in s). With g = n_top,
   a = g'/g, a' = g''/g - a^2 and derivatives at fixed Y written d_s, d_Y:

       d/dn       = d_Y / g
       d2/dn2     = d_YY / g^2
       d/ds|n     = d_s - a Y d_Y
       d2/dsdn    = (d_s d_Y - a Y d_YY - a d_Y) / g
       d2/ds2|n   = d_ss - 2 a Y d_s d_Y + (a^2 - a') Y d_Y + a^2 Y^2 d_YY

   (for the conical shock g = s tan(gamma) this is hlns.py's metric). The s grid may be
   non-uniform; first s derivatives are second-order upwind (backward), second central,
   the last station uses the PSE form; block elimination with lower bandwidth 2 as in
   hlns.py.

3. Shock fitting. Per station the unknowns are q at the collocation points and the shock
   displacement Z(s) (l0 units, along the mean-shock normal pointing into the shock
   layer); at the top point the five PDE rows are replaced by
     * the outgoing acoustic characteristic of the inviscid operator normal to the shock
       (one row; as hlns.HLNS._characteristics), and
     * the five linearised Rankine-Hugoniot conditions (mass, normal momentum, two
       tangential momenta, energy) of a locally plane shock at the local mean shock angle
       beta = theta_w + atan(n_s'/h_s), in the form of shock_transmission.transmit3d:
       upstream side = the incident free-stream wave (projected on the azimuthal mode),
       downstream side = the HLNS unknowns at the top point, xi_s = dZ/dsigma
       (sigma the arc length along the shock; dZ/ds by the same backward differences as
       the interior, so the coupling stays inside the lower block band), xi_z =
       i n_az Z / R_s, xi_t = -i omega Z.
   Count: 6 unknowns at the top (p, u, v, w, T, Z), 5 jump conditions + 1 characteristic.
   The mean states on both sides of the shock are the exact oblique-shock states for the
   local angle (free stream from mf.freestream, uniform along the axis); the optional
   `shock_gradient` adds Z dq_mean/dn_hat (the downstream mean gradient at the displaced
   shock, from mf.fields), absent in the locally plane model.

Boundaries: wall u = v = w = T = 0 with continuity kept (or Dirichlet data for testing);
inflow s0: q = q_in, Z = Z_in; outflow: PSE form.

The stagnation point s = 0 is a coordinate singularity (R -> 0): the domain starts at a
small s0 > 0 (see validation/hlns_curv_check.py for the sensitivity).
"""
from __future__ import annotations

import functools
import hashlib
import inspect
import os
import pickle
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import scipy.linalg as sla
import sympy as sp

from . import pse
from .lst import malik_grid
from .pse import DELTA_ORDER, DERIVS, FIELDS, VARS

MEAN_C = pse.MEAN + ["P", "P_x", "P_y"]
PARAMS_C = ["kap", "bet", "sth", "cth", "kw", "dkw", "yn", "hs", "omega", "Re", "Ma", "Pr", "gamma"]
DERIV = ["0", "y", "yy", "x", "xy", "xx"]


# --------------------------------------------------------------------------- symbolic

def _derive():
    x, y, ph, t = sp.symbols("x y phi t", real=True)
    al, om, nn = sp.symbols("alpha omega n")
    Re, Ma, Pr, ga = sp.symbols("Re Ma Pr gamma", positive=True)
    sth, cth, kap, bet = sp.symbols("sth cth kap bet")
    kw, dkw, yn, hs = sp.symbols("kw dkw yn hs")
    eps = sp.Symbol("eps")
    F = {n: sp.Function(n)(x, y) for n in FIELDS + ["P", "M0", "MT", "Rr", "H"]}
    U, V, T, P, M0, MT, Rr, H = (F[n] for n in ("U", "V", "T", "P", "M0", "MT", "Rr", "H"))
    Th = sp.Function("Theta")(x)
    h = {n: sp.Function(n + "h")(x, y) for n in VARS}
    E = sp.exp(sp.I * (al * x + nn * ph - om * t))
    p = P + eps * h["p"] * E
    u = U + eps * h["u"] * E
    v = V + eps * h["v"] * E
    w = eps * h["w"] * E
    Tt = T + eps * h["th"] * E
    mu = M0 + eps * MT * h["th"] * E
    rho = ga * Ma**2 * p / Tt
    st_, ct_ = sp.sin(Th), sp.cos(Th)

    # Cylindrical (z, R, phi) operators through the body-fitted (s, n) = (x, y) derivatives.
    dz = lambda f: ct_ / H * sp.diff(f, x) - st_ * sp.diff(f, y)
    dR = lambda f: st_ / H * sp.diff(f, x) + ct_ * sp.diff(f, y)
    dph = lambda f: sp.diff(f, ph)
    uz, uR = u * ct_ - v * st_, u * st_ + v * ct_
    div = dR(Rr * uR) / Rr + dph(w) / Rr + dz(uz)
    D = lambda f: sp.diff(f, t) + uR * dR(f) + w / Rr * dph(f) + uz * dz(f)
    eRR, ezz = dR(uR), dz(uz)
    epp = dph(w) / Rr + uR / Rr
    gRp = Rr * dR(w / Rr) + dph(uR) / Rr
    gpz = dz(w) + dph(uz) / Rr
    gzR = dz(uR) + dR(uz)
    tRR, tpp, tzz = (mu * (2 * e - sp.Rational(2, 3) * div) for e in (eRR, epp, ezz))
    tRp, tpz, tzR = mu * gRp, mu * gpz, mu * gzR
    dvR = dR(Rr * tRR) / Rr + dph(tRp) / Rr + dz(tzR) - tpp / Rr
    dvp = dR(Rr**2 * tRp) / Rr**2 + dph(tpp) / Rr + dz(tpz)
    dvz = dR(Rr * tzR) / Rr + dph(tpz) / Rr + dz(tzz)
    momR = rho * (D(uR) - w**2 / Rr) + dR(p) - dvR / Re
    momp = rho * (D(w) + uR * w / Rr) + dph(p) / Rr - dvp / Re
    momz = rho * D(uz) + dz(p) - dvz / Re
    cont = sp.diff(rho, t) + dR(Rr * rho * uR) / Rr + dph(rho * w) / Rr + dz(rho * uz)
    Phi = tRR * eRR + tpp * epp + tzz * ezz + tRp * gRp + tpz * gpz + tzR * gzR
    cond = dR(Rr * mu * dR(Tt)) / Rr + dph(mu * dph(Tt)) / Rr**2 + dz(mu * dz(Tt))
    ener = rho * D(Tt) - (ga - 1) * Ma**2 * D(p) - cond / (Re * Pr) - (ga - 1) * Ma**2 * Phi / Re
    eqs = [cont, ct_ * momz + st_ * momR, -st_ * momz + ct_ * momR, momp, ener]

    msym = {n: sp.Symbol(n) for n in MEAN_C}
    qsym, qx, qxx, qxy = {}, {}, {}, {}
    r_h = {}
    for n in VARS:
        qsym.update({(n, k): sp.Symbol(f"{n}_{k}") for k in range(3)})
        qx[n], qxx[n], qxy[n] = (sp.Symbol(f"{n}_{s}") for s in ("x", "xx", "xy"))
        r_h[sp.diff(h[n], x, 2)] = qxx[n]
        r_h[sp.diff(h[n], x, y)] = qxy[n]
        r_h[sp.diff(h[n], y, 2)] = qsym[(n, 2)]
        r_h[sp.diff(h[n], x)] = qx[n]
        r_h[sp.diff(h[n], y)] = qsym[(n, 1)]
    r_m = {}
    for n in FIELDS:
        r_m[sp.diff(F[n], x, 2)] = msym[n + "_xx"]
        r_m[sp.diff(F[n], x, y)] = msym[n + "_xy"]
        r_m[sp.diff(F[n], y, 2)] = msym[n + "_yy"]
        r_m[sp.diff(F[n], x)] = msym[n + "_x"]
        r_m[sp.diff(F[n], y)] = msym[n + "_y"]
    r_m[sp.diff(P, x)] = msym["P_x"]
    r_m[sp.diff(P, y)] = msym["P_y"]
    MTT = sp.Symbol("MTT")
    r_mu = {sp.diff(M0, x): MT * T.diff(x), sp.diff(M0, y): MT * T.diff(y),
            sp.diff(MT, x): MTT * T.diff(x), sp.diff(MT, y): MTT * T.diff(y)}
    # Metric: dR/ds = sin(th) h_s, dR/dn = cos(th); dh/ds = n dkappa/ds, dh/dn = kappa.
    r_geo2 = {sp.diff(Rr, x, 2): -kw * cth * hs + sth * dkw * y, sp.diff(Rr, x, y): sth * kw,
              sp.diff(Rr, y, 2): 0, sp.diff(H, x, y): dkw, sp.diff(H, y, 2): 0,
              sp.diff(Th, x, 2): -dkw}
    r_geo1 = {sp.diff(Rr, x): sth * hs, sp.diff(Rr, y): cth, sp.diff(H, x): dkw * y,
              sp.diff(H, y): kw, sp.diff(Th, x): -kw}
    lins = []
    for eq in eqs:
        lin = sp.diff(eq, eps).subs(eps, 0) / E
        lin = sp.expand(sp.powsimp(sp.expand(lin), combine="exp"))
        lin = lin.xreplace(r_h)
        assert not lin.has(sp.diff(P, x, 2)) and not lin.has(sp.diff(P, x, y)) \
            and not lin.has(sp.diff(P, y, 2)), "second derivative of the mean pressure"
        assert not lin.has(sp.diff(H, x, 2)), "d2h/ds2 (d2kappa/ds2) appears"
        lin = lin.subs(r_mu)
        lin = lin.xreplace(r_m).xreplace(r_geo2).xreplace(r_geo1)
        lin = lin.xreplace({st_: sth, ct_: cth})
        lin = lin.xreplace({h[n]: qsym[(n, 0)] for n in VARS})
        lin = lin.xreplace({F[n]: msym[n] for n in FIELDS + ["P", "M0", "MT"]})
        lin = lin.xreplace({H: hs, Rr: 1 / kap})
        lin = sp.expand(lin.subs(nn, bet / kap).subs(y, yn))
        assert not lin.has(x) and not lin.has(ph) and not lin.has(t) and not lin.has(nn) \
            and not lin.has(y) and not lin.has(Th)
        assert not lin.atoms(sp.Derivative) and not lin.atoms(sp.Function), "unreplaced derivative"
        lins.append(lin)
    return dict(lin=lins, al=al, q=qsym, qx=qx, qxx=qxx, qxy=qxy,
                args=[msym[n] for n in MEAN_C] + [kap, bet, sth, cth, kw, dkw, yn, hs, om, Re,
                                                   Ma, Pr, ga],
                kap=kap, Re=Re, msym=msym, kw=kw, dkw=dkw, hs=hs, yn=yn, omega=om,
                Ma=Ma, gamma=ga)


def _cache_path():
    src = inspect.getsource(_derive) + sp.__version__
    key = hashlib.sha1(src.encode()).hexdigest()[:16]
    base = Path(os.environ.get("HYPTRAN_CACHE", Path.home() / ".cache" / "hyptran"))
    return base / f"hlns_curv_ops_{key}.pkl"


@functools.lru_cache(maxsize=1)
def linearised_equations():
    """Linearised Navier-Stokes equations in body-fitted (s, n, phi) coordinates.

    Returns a dict like pse.linearised_equations(): `lin` (5 sympy expressions: continuity,
    s-, n-, azimuthal momentum, energy), `q[(var, k)]` (d^k q/dn^k), `qx`, `qxx`, `qxy`
    (d/ds, d2/ds2, d2/dsdn at fixed n), `al`, `args` (MEAN_C then PARAMS_C symbols) and
    the parameter symbols. The derivation (about a minute) is cached on disk
    ($HYPTRAN_CACHE or ~/.cache/hyptran).
    """
    path = _cache_path()
    try:
        with open(path, "rb") as fh:
            return pickle.load(fh)
    except Exception:
        pass
    S = _derive()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_suffix(f".{os.getpid()}.tmp")
        with open(tmp, "wb") as fh:
            pickle.dump(S, fh)
        os.replace(tmp, path)
    except Exception:
        pass
    return S


def sharp_cone_limit(lin, S):
    """Substitute kappa = 0, dkappa/ds = 0, h_s = 1 and P = 1/(gamma Ma^2) (constant)."""
    m = S["msym"]
    return sp.expand(lin.subs({S["kw"]: 0, S["dkw"]: 0, S["hs"]: 1,
                               m["P"]: 1 / (S["gamma"] * S["Ma"] ** 2), m["P_x"]: 0, m["P_y"]: 0}))


def truncate_delta(lin, S):
    """pse-style O(delta) truncation (as hlns.operator_coefficients(truncate=True)):
    mean-flow quantities tagged by pse.DELTA_ORDER, 1/R and 1/Re O(delta); here also
    kappa O(delta), dkappa/ds O(delta^2), P_x, P_y O(delta)."""
    dl = sp.Symbol("delta")
    m = S["msym"]
    tag = {m[k]: dl**o * m[k] for k, o in DELTA_ORDER.items()}
    tag.update({S["kap"]: dl * S["kap"], S["Re"]: S["Re"] / dl, S["kw"]: dl * S["kw"],
                S["dkw"]: dl**2 * S["dkw"], m["P_x"]: dl * m["P_x"], m["P_y"]: dl * m["P_y"]})
    lt = sp.expand(lin.subs(tag, simultaneous=True))
    return sp.expand(sum(lt.coeff(dl, k) for k in (0, 1)))


def _alpha_poly(c, al, args):
    out = []
    poly = sp.Poly(c, al) if c != 0 else None
    if poly is not None:
        assert poly.degree() <= 2
    for pw in range(3):
        cp = poly.coeff_monomial(al**pw) if poly is not None else 0
        out.append(sp.lambdify(args, cp, "numpy") if cp != 0 else None)
    return out


@functools.lru_cache(maxsize=4)
def operator_coefficients(truncate: bool = False, inviscid: bool = False):
    """coef[eq][var][d][p]: numpy function of (MEAN_C..., PARAMS_C...) multiplying
    alpha**p * D_d q_var in equation eq, D_d in DERIV order (q, dq/dn, d2q/dn2, dq/ds,
    d2q/dsdn, d2q/ds2), derivatives at fixed n / s; None marks a zero coefficient.
    inviscid: drop every term with 1/Re (Euler operator)."""
    S = linearised_equations()
    al, args = S["al"], S["args"]
    coef = []
    for lin in S["lin"]:
        if truncate:
            lin = truncate_delta(lin, S)
        if inviscid:
            lin = sp.Add(*[tt for tt in sp.Add.make_args(sp.expand(lin)) if not tt.has(S["Re"])])
        row = []
        for n in VARS:
            syms = [S["q"][(n, 0)], S["q"][(n, 1)], S["q"][(n, 2)], S["qx"][n], S["qxy"][n],
                    S["qxx"][n]]
            row.append([_alpha_poly(lin.coeff(s), al, args) for s in syms])
        coef.append(row)
    return coef


@functools.lru_cache(maxsize=1)
def _inviscid_coef():
    """Inviscid first-derivative (s, n) and time-derivative coefficient matrices (alpha = 0,
    terms without 1/Re) as lambdified functions [key][eq][var]."""
    S = linearised_equations()
    al, args, om = S["al"], S["args"], S["omega"]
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
                c = sp.Add(*[tt for tt in sp.Add.make_args(c) if not tt.has(S["Re"])])
                c = c.subs(al, 0)
                row.append(sp.lambdify(args, c, "numpy"))
            M.append(row)
        out[key] = M
    return out


# --------------------------------------------------------------------------- solver

@dataclass
class Solution:
    s: np.ndarray          # stations (l0 units)
    Y: np.ndarray          # n / n_top at the collocation points (index 0 = top, N = wall)
    n_top: np.ndarray      # top-boundary distance from the wall at each station (l0 units)
    q: np.ndarray          # (n_s, 5, N + 1) slowly varying amplitudes (p, u, v, w, theta)
    Z: np.ndarray          # (n_s,) slowly varying shock displacement amplitude (l0 units)
    alpha_ref: float
    omega: float

    @property
    def phase(self):
        return np.exp(1j * self.alpha_ref * self.s)

    @property
    def p_wall(self):
        """Complex wall pressure including the phase factor exp(i alpha_ref s)."""
        return self.q[:, 0, -1] * self.phase

    @property
    def q_top(self):
        """(n_s, 5) complex disturbance at the top (shock) point including the phase."""
        return self.q[:, :, 0] * self.phase[:, None]

    @property
    def Z_full(self):
        return self.Z * self.phase


def stretched_s(s0: float, ds0: float, s1: float, ds_max: float, ratio: float = 1.05) -> np.ndarray:
    """Stations from s0 with spacing ds0 growing geometrically by `ratio` up to ds_max."""
    xs, h = [s0], ds0
    while xs[-1] < s1 - 1e-12:
        xs.append(min(xs[-1] + h, s1) if s1 - xs[-1] - h > 0.3 * h else s1)
        h = min(h * ratio, ds_max)
    return np.array(xs)


def _fd_weights(sg, i, last):
    """Backward first-derivative weights (2nd order; 1st at i = 1 and at the last station)
    and central second-derivative weights (none at the last station)."""
    h1 = sg[i] - sg[i - 1]
    if i == 1 or last:
        wx = {-1: -1 / h1, 0: 1 / h1}
    else:
        h2 = sg[i - 1] - sg[i - 2]
        wx = {-2: h1 / (h2 * (h1 + h2)), -1: -(h1 + h2) / (h1 * h2),
              0: (2 * h1 + h2) / (h1 * (h1 + h2))}
    if last:
        wxx = {}
    else:
        hp = sg[i + 1] - sg[i]
        wxx = {-1: 2 / (h1 * (h1 + hp)), 0: -2 / (h1 * hp), 1: 2 / (hp * (h1 + hp))}
    return wx, wxx


def _fd_forward(sg, i):
    """Forward first-derivative weights at station i: second order where two stations
    follow, first order at the last but one."""
    h1 = sg[i + 1] - sg[i]
    if i + 2 >= sg.size:
        return {0: -1 / h1, 1: 1 / h1}
    h2 = sg[i + 2] - sg[i + 1]
    return {0: -(2 * h1 + h2) / (h1 * (h1 + h2)), 1: (h1 + h2) / (h1 * h2), 2: -h1 / (h2 * (h1 + h2))}


class HLNSCurv:
    """Curvilinear shock-fitted HLNS on the stations `s` (l0 units, increasing, possibly
    non-uniform) for one frequency f_hz and azimuthal mode n_az.

    mf: mean-flow object with the interface of reports/Nose region design.md (l0, edge,
    profile.gas, profile.Me, Re, geometry, fields(s, n), shock(s), freestream).
    N: Chebyshev order in Y; Yi: Malik mapping parameter (half the points below Y = Yi;
    default from the boundary-layer thickness at mid length, at most 0.4).
    c_ref: alpha_ref = omega / c_ref (phase factor exp(i alpha_ref s) taken out).
    truncate: pse-style O(delta) truncation of the operator (for similarity mean flows).
    top_offset: the top boundary is at n_s(s) - top_offset (l0 units; a number or a
    callable of s; e.g. to keep a
    captured shock outside the domain); the jump conditions are still applied there.
    shock_gradient: add Z dq_mean/dn_hat on the downstream side of the jump conditions.
    scheme: "upwind" (second-order backward s-differences for every first s-derivative,
    the original scheme) or "split" (characteristic splitting of the s-convective term:
    the part of Co[3] on characteristics running downstream, eigenvalues of
    Mt^-1 Mx > 0, takes backward differences and the part running upstream takes forward
    differences). "upwind" marches upstream-running acoustic content and becomes unstable
    when ds is small compared with the local acoustic scales (ds below ~0.15 mm at 40 mm
    on the HWT-8 cone; every ds near a blunt nose); "split" has no such restriction.
    top_inviscid: build the outgoing characteristic relation at the shock from the Euler
    operator (top_rows_inviscid) instead of the full viscous row; needed for thin shock
    layers (blunt nose) at large N.
    shock_fn: callable s -> (n_s, dn_s/ds) replacing mf.shock (e.g. the downstream edge
    or centre of a captured shock: the domain must not contain the captured shock).
    """

    def __init__(self, mf, f_hz: float, s, N: int = 100, Yi: float = None, c_ref: float = 0.88,
                 n_az: float = 0, truncate: bool = False, top_offset: float = 0.0,
                 store_single: bool = False, shock_gradient: bool = False,
                 alpha_ref: float = None, shock_fn=None, scheme: str = "upwind",
                 top_inviscid: bool = False):
        self.mf = mf
        shock_fn = mf.shock if shock_fn is None else shock_fn
        self.gas = mf.profile.gas
        self.edge = mf.edge
        self.l0 = mf.l0
        self.f_hz = f_hz
        self.omega = 2 * np.pi * f_hz * mf.l0 / mf.edge.U
        self.alpha_ref = self.omega / c_ref if alpha_ref is None else alpha_ref
        self.s = np.asarray(s, float)
        self.n_az = n_az
        self.N, self.n = N, N + 1
        self.m = 5 * self.n + 1
        self.truncate = truncate
        self.store_single = store_single
        if scheme not in ("upwind", "split"):
            raise ValueError(scheme)
        self.scheme = scheme
        self.top_inviscid = top_inviscid
        self.shock_gradient = shock_gradient
        geo = mf.geometry
        sg = self.s
        self.theta = np.asarray(geo.theta_w(sg), float) * np.ones_like(sg)
        self.kappa = np.asarray(geo.kappa(sg), float) * np.ones_like(sg)
        self.r_w = np.asarray(geo.r_w(sg), float) * np.ones_like(sg)
        self.x_w = np.asarray(geo.x_w(sg), float) * np.ones_like(sg)
        if hasattr(geo, "dkappa"):
            self.dkappa = np.asarray(geo.dkappa(sg), float) * np.ones_like(sg)
        elif sg.size > 2:
            self.dkappa = np.gradient(self.kappa, sg)
        else:
            self.dkappa = np.zeros_like(sg)
        sh = [shock_fn(float(x)) for x in sg]
        self.n_s = np.array([float(a) for a, _ in sh])
        self.dn_s = np.array([float(b) for _, b in sh])
        d2 = np.zeros_like(sg)
        for i, x in enumerate(sg):
            hh = 1e-4 * max(abs(x), 1e-3)
            d2[i] = (float(shock_fn(x + hh)[1]) - float(shock_fn(x - hh)[1])) / (2 * hh)
        self.d2n_s = d2
        self.top_offset = top_offset
        if callable(top_offset):
            off = np.array([float(top_offset(x)) for x in sg])
            doff, d2off = np.zeros_like(sg), np.zeros_like(sg)
            for i, x in enumerate(sg):
                hh = 1e-3 * max(abs(x), 1e-2)
                fp, fm = float(top_offset(x + hh)), float(top_offset(x - hh))
                doff[i] = (fp - fm) / (2 * hh)
                d2off[i] = (fp - 2 * off[i] + fm) / hh**2
        else:
            off, doff, d2off = top_offset * np.ones_like(sg), np.zeros_like(sg), np.zeros_like(sg)
        self.g = self.n_s - off
        self.dg = self.dn_s - doff
        self.a = self.dg / self.g
        self.ap = (self.d2n_s - d2off) / self.g - self.a**2
        if Yi is None:
            Yi = self._default_Yi()
        self.Yi = Yi
        grid = malik_grid(N, 1.0, Yi)
        self.Y, self.DY, self.DY2 = grid.y, grid.D1, grid.D2
        self.coef = operator_coefficients(truncate)
        self.coef_inv = operator_coefficients(truncate, True)
        self.top = [e * self.n for e in range(5)]
        self.iZ = 5 * self.n
        self.fs = mf.freestream

    # ------------------------------------------------------------------ helpers
    def _default_Yi(self):
        i = self.s.size // 2
        nn = np.linspace(0, self.g[i], 2001)
        U = np.asarray(self.mf.fields(float(self.s[i]), nn)["U"], float)
        j = np.argmax(U >= 0.99 * U[-1])
        return float(min(max(nn[j] / self.g[i], 0.02), 0.4))

    def n_points(self, i):
        return self.g[i] * self.Y

    def _args(self, i, nY, m, bet=None):
        mf = self.mf
        R = self.r_w[i] + nY * np.cos(self.theta[i])
        kap = 1.0 / R
        bet = self.n_az * kap if bet is None else bet
        kw, dkw = self.kappa[i], self.dkappa[i]
        nn = nY.size
        bc = lambda v: np.broadcast_to(np.asarray(v, float), (nn,))
        return [bc(m[k]) for k in MEAN_C] + [kap, bc(bet), np.sin(self.theta[i]), np.cos(self.theta[i]),
                                             kw, dkw, nY, 1 + kw * nY, self.omega, mf.Re,
                                             mf.profile.Me, self.gas.Pr, self.gas.gamma]

    def station_coefs(self, i, coef=None, rows=None):
        """C[d, e, v] (n-vectors): coefficient of D_d q_v in equation e (alpha_ref inserted).
        coef: coefficient table (default self.coef); rows: optional collocation indices
        (then C[..., len(rows)])."""
        coef = self.coef if coef is None else coef
        nY = self.n_points(i)
        if rows is not None:
            nY = nY[rows]
        m = self.mf.fields(float(self.s[i]), nY)
        args = self._args(i, nY, m)
        a, n = self.alpha_ref, nY.size
        C = np.zeros((6, 5, 5, n), complex)
        for e in range(5):
            for v in range(5):
                for d in range(6):
                    for pw, fn in enumerate(coef[e][v][d]):
                        if fn is not None:
                            C[d, e, v] += np.broadcast_to(np.asarray(fn(*args), complex), (n,)) * a**pw
        return C, m

    @staticmethod
    def _apply(Cd, op):
        n = op.shape[0]
        out = np.empty((5 * n, 5 * n), complex)
        for e in range(5):
            for v in range(5):
                out[e * n:(e + 1) * n, v * n:(v + 1) * n] = Cd[e, v][:, None] * op
        return out

    def split_projectors(self, i, nY, m):
        """(P+, P-), arrays (n, 5, 5): projectors on the characteristics of Mt^-1 Mx (the
        inviscid s-convective operator) with positive / non-positive eigenvalues."""
        args = self._args(i, nY, m, bet=np.zeros_like(nY))
        ic = _inviscid_coef()
        nn = nY.size
        mats = {}
        for key in ("x", "t"):
            M = np.zeros((nn, 5, 5), complex)
            for e in range(5):
                for v in range(5):
                    M[:, e, v] = np.broadcast_to(np.asarray(ic[key][e][v](*args), complex), (nn,))
            mats[key] = M
        K = np.linalg.solve(mats["t"], mats["x"])
        lam, R = np.linalg.eig(K)
        Ri = np.linalg.inv(R)
        pos = (lam.real > 0).astype(float)
        Pp = np.einsum("jab,jb,jbc->jac", R, pos, Ri)
        Pm = np.einsum("jab,jb,jbc->jac", R, 1 - pos, Ri)
        return Pp, Pm

    def interior_blocks(self, i):
        """{k: 5n x 5n block multiplying q_{i+k}} of the interior PDE at station i (no BCs),
        plus the coefficient arrays."""
        n, last = self.n, i == self.s.size - 1
        I = np.eye(n)
        DY, DY2 = self.DY, self.DY2
        YD = self.Y[:, None] * DY
        YD2 = self.Y[:, None] * DY2
        Y2D2 = (self.Y**2)[:, None] * DY2
        g, a, ap = self.g[i], self.a[i], self.ap[i]
        Co, m = self.station_coefs(i)
        wx, wxx = _fd_weights(self.s, i, last)
        ap_ = self._apply
        out = {k: np.zeros((5 * n, 5 * n), complex) for k in (-2, -1, 0, 1, 2)}
        out[0] += ap_(Co[0], I) + ap_(Co[1], DY / g) + ap_(Co[2], DY2 / g**2) + ap_(Co[3], -a * YD)
        out[0] += ap_(Co[4], -(a / g) * (YD2 + DY))
        if not last:
            out[0] += ap_(Co[5], (a**2 - ap) * YD + a**2 * Y2D2)
        if self.scheme == "split" and not last:
            Pp, Pm = self.split_projectors(i, self.n_points(i), m)
            C3p = np.einsum("evj,jvw->ewj", Co[3], Pp)
            C3m = np.einsum("evj,jvw->ewj", Co[3], Pm)
            for k, w in wx.items():
                out[k] += ap_(C3p, w * I)
            for k, w in _fd_forward(self.s, i).items():
                out[k] += ap_(C3m, w * I)
        else:
            for k, w in wx.items():
                out[k] += ap_(Co[3], w * I)
        for k, w in wx.items():
            out[k] += ap_(Co[4], (w / g) * DY)
            if not last:
                out[k] += ap_(Co[5], -2 * a * w * YD)
        for k, w in wxx.items():
            out[k] += ap_(Co[5], w * I)
        return out, Co, m, wx

    def top_rows_inviscid(self, i):
        """{k: (5, 5n)}: the Euler operator at the top collocation point (Y index 0), same
        s-discretisation as interior_blocks. The outgoing characteristic relation at the
        shock is built from these rows: with the viscous terms the boundary row is
        dominated, for large N and a thin shock layer, by d2/dn2 (~N^4 / (g^2 Re)) and
        stops being a characteristic condition (spurious layer at the top)."""
        n, last = self.n, i == self.s.size - 1
        r = [0]
        I = np.eye(n)[r]
        DY, DY2 = self.DY[r], self.DY2[r]
        Yr = self.Y[r][:, None]
        YD, YD2, Y2D2 = Yr * DY, Yr * DY2, Yr**2 * DY2
        g, a, ap = self.g[i], self.a[i], self.ap[i]
        Co, m = self.station_coefs(i, self.coef_inv, rows=r)
        wx, wxx = _fd_weights(self.s, i, last)

        def ap_(Cd, op):
            out = np.empty((5, 5 * n), complex)
            for e in range(5):
                for v in range(5):
                    out[e, v * n:(v + 1) * n] = Cd[e, v][0] * op[0]
            return out
        out = {k: np.zeros((5, 5 * n), complex) for k in (-2, -1, 0, 1, 2)}
        out[0] += ap_(Co[0], I) + ap_(Co[1], DY / g) + ap_(Co[2], DY2 / g**2) + ap_(Co[3], -a * YD)
        out[0] += ap_(Co[4], -(a / g) * (YD2 + DY))
        if not last:
            out[0] += ap_(Co[5], (a**2 - ap) * YD + a**2 * Y2D2)
        if self.scheme == "split" and not last:
            Pp, Pm = self.split_projectors(i, self.n_points(i)[r], m)
            C3p = np.einsum("evj,jvw->ewj", Co[3], Pp)
            C3m = np.einsum("evj,jvw->ewj", Co[3], Pm)
            for k, w in wx.items():
                out[k] += ap_(C3p, w * I)
            for k, w in _fd_forward(self.s, i).items():
                out[k] += ap_(C3m, w * I)
        else:
            for k, w in wx.items():
                out[k] += ap_(Co[3], w * I)
        for k, w in wx.items():
            out[k] += ap_(Co[4], (w / g) * DY)
            if not last:
                out[k] += ap_(Co[5], -2 * a * w * YD)
        for k, w in wxx.items():
            out[k] += ap_(Co[5], w * I)
        return out

    # ------------------------------------------------------------------ shock boundary
    def characteristics(self, i):
        """(l_out, lam): left eigenvector row (times Mt^-1) of the outgoing acoustic
        characteristic of the inviscid operator normal to the top boundary."""
        nY = np.array([self.g[i]])
        m = self.mf.fields(float(self.s[i]), nY)
        args = self._args(i, nY, m, bet=np.zeros(1))
        ic = _inviscid_coef()
        mats = []
        for key in ("x", "y", "t"):
            M = np.zeros((5, 5), complex)
            for e in range(5):
                for v in range(5):
                    M[e, v] = complex(np.ravel(np.asarray(ic[key][e][v](*args), complex))[0])
            mats.append(M)
        Mx, My, Mt = mats
        xs, xn = -self.dg[i], 1.0
        nrm = np.hypot(xs, xn)
        K = np.linalg.solve(Mt, (xs * Mx + xn * My) / nrm)
        lam, Rv = np.linalg.eig(K)
        Linv = np.linalg.inv(Rv)
        out = int(np.argmax(lam.real))
        assert lam.real[out] > 0 and np.sum(lam.real > 0) == 1, lam
        self._L_in = np.delete(Linv, out, axis=0)
        return Linv[out] @ np.linalg.inv(Mt), lam

    def shock_geometry(self, i):
        """Local mean-shock quantities at station i: dict with beta (angle to the axis),
        gamma (to the wall tangent), L_sigma = dsigma/ds, R_s (radius, l0) and the shock
        point (a, r) in metres."""
        th, k = self.theta[i], self.kappa[i]
        ns, dns = self.n_s[i], self.dn_s[i]
        hsh = 1 + k * ns
        gam = np.arctan2(dns, hsh)
        return dict(beta=th + gam, gamma=gam, L_sigma=np.hypot(hsh, dns),
                    R_s=self.r_w[i] + ns * np.cos(th),
                    a=(self.x_w[i] - ns * np.sin(th)) * self.l0,
                    r=(self.r_w[i] + ns * np.cos(th)) * self.l0)

    def rh_coefficients(self, i):
        """Linearised Rankine-Hugoniot rows at station i, scaled to O(1).

        Returns dict: Cq (5 x 5) on the nondimensional downstream (p, u, v, w, theta) at the
        top point; cs, cz, ct, cg (5,) on xi_s, xi_z, xi_t (dimensional, m/s) and on Z
        (l0 units; mean-gradient term, zero unless shock_gradient); Cu (5 x 6) on the
        dimensional upstream disturbance (p, rho, u_a, u_r, u_phi, T); and the geometry.
        """
        from .shock_transmission import oblique_shock
        gas, fs, ed = self.gas, self.fs, self.edge
        G = self.shock_geometry(i)
        up, dn, t2, n2 = oblique_shock(fs["M1"], fs["p1"], fs["T1"], G["beta"], gas)
        t = np.array([t2[0], t2[1], 0.0])
        nv = np.array([n2[0], n2[1], 0.0])
        zh = np.array([0.0, 0.0, 1.0])
        U1 = np.array([up.u[0], up.u[1], 0.0])
        U2 = np.array([dn.u[0], dn.u[1], 0.0])
        cp = gas.cp
        W1, W2 = U1 @ nv, U2 @ nv
        Ut1, Ut2 = U1 @ t, U2 @ t
        scale = np.array([up.rho * W1, up.rho * W1**2, np.linalg.norm(U1), np.linalg.norm(U1),
                          cp * up.T])

        def res(upf, dnf, xs=0.0, xz=0.0, xt=0.0):
            w1 = upf["u"] @ nv - xs * Ut1 - xt
            w2 = dnf["u"] @ nv - xs * Ut2 - xt
            r = np.array([
                upf["rho"] * W1 + up.rho * w1 - dnf["rho"] * W2 - dn.rho * w2,
                upf["p"] + upf["rho"] * W1**2 + 2 * up.rho * W1 * w1
                - dnf["p"] - dnf["rho"] * W2**2 - 2 * dn.rho * W2 * w2,
                upf["u"] @ t + xs * W1 - dnf["u"] @ t - xs * W2,
                upf["u"] @ zh + xz * W1 - dnf["u"] @ zh - xz * W2,
                cp * upf["T"] + W1 * w1 - cp * dnf["T"] - W2 * w2])
            return r / scale

        zero = dict(p=0j, rho=0j, u=np.zeros(3, complex), T=0j)
        th = self.theta[i]
        rs, us, Ts = ed.rho * ed.U**2, ed.U, ed.T

        def dn_from_nd(p, ua, ur, uph, T):
            pd, Td = p * rs, T * Ts
            return dict(p=pd, rho=dn.rho * (pd / dn.p - Td / dn.T),
                        u=np.array([ua, ur, uph], complex) * us, T=Td)

        Cq = np.zeros((5, 5), complex)
        for v in range(5):
            e = np.zeros(5)
            e[v] = 1
            p, u, vv, w, T = e
            Cq[:, v] = res(zero, dn_from_nd(p, u * np.cos(th) - vv * np.sin(th),
                                            u * np.sin(th) + vv * np.cos(th), w, T))
        cs = res(zero, zero, xs=1.0)
        cz = res(zero, zero, xz=1.0)
        ct = res(zero, zero, xt=1.0)
        cg = np.zeros(5, complex)
        if self.shock_gradient:
            ns = np.array([self.n_s[i]])
            mm = self.mf.fields(float(self.s[i]), ns)
            f = {k: float(np.ravel(np.asarray(mm[k], float))[0]) for k in
                 ("U", "V", "T", "P", "U_x", "U_y", "V_x", "V_y", "T_x", "T_y", "P_x", "P_y")}
            hsh = 1 + self.kappa[i] * self.n_s[i]
            sg_, cg_ = np.sin(G["gamma"]), -np.cos(G["gamma"])       # n_hat in (e_s, e_n)
            dnh = lambda k: sg_ * f[k + "_x"] / hsh + cg_ * f[k + "_y"]
            dth = -sg_ * self.kappa[i] / hsh
            dU, dV = dnh("U"), dnh("V")
            ua = np.cos(th) * dU - np.sin(th) * dV + (-f["U"] * np.sin(th) - f["V"] * np.cos(th)) * dth
            ur = np.sin(th) * dU + np.cos(th) * dV + (f["U"] * np.cos(th) - f["V"] * np.sin(th)) * dth
            dP, dT = dnh("P"), dnh("T")
            # density gradient from the field's own equation of state
            Pd, Td, rd = f["P"] * rs, f["T"] * Ts, f["P"] * rs / (gas.R * f["T"] * Ts)
            dd = dict(p=dP * rs, rho=rd * (dP * rs / Pd - dT * Ts / Td),
                      u=np.array([ua, ur, 0.0], complex) * us, T=dT * Ts)
            cg = res(zero, dd)
        Cu = np.zeros((5, 6), complex)
        for j, key in enumerate(("p", "rho", "ua", "ur", "uphi", "T")):
            f = dict(p=0j, rho=0j, u=np.zeros(3, complex), T=0j)
            if key in ("ua", "ur", "uphi"):
                f["u"][("ua", "ur", "uphi").index(key)] = 1.0
            else:
                f[key] = 1.0
            Cu[:, j] = res(f, zero)
        return dict(Cq=Cq, cs=cs, cz=cz, ct=ct, cg=cg, Cu=Cu, geo=G, up=up, dn=dn)

    def z_coefficients(self, rh, wx):
        """{k: (5,) coefficient of Z_{i+k}} in the jump conditions (xi_s by the backward
        differences wx, xi_z = i n_az Z / R_s, xi_t = -i omega Z)."""
        G = rh["geo"]
        L = G["L_sigma"]
        om_dim_l0 = self.omega * self.edge.U         # omega_dim * l0 (Z in l0 units)
        out = {k: rh["cs"] * w / L for k, w in wx.items()}
        out[0] = out.get(0, 0) + rh["cs"] * 1j * self.alpha_ref / L + rh["cz"] * 1j * self.n_az / G["R_s"] \
            + rh["ct"] * (-1j * om_dim_l0) + rh["cg"]
        return out

    # ------------------------------------------------------------------ solve
    def solve(self, incident=None, q_in=None, Z_in: complex = 0.0, ramp: float = 0.0,
              envelope=None, bottom=None, characteristic_forcing=None,
              inflow: str = "dirichlet", verbose: bool = False) -> Solution:
        """Solve the forced problem.

        incident: callable (s, a_m, r_m) -> dict(p, rho, ua, ur, uphi, T) of the dimensional
            upstream disturbance at the mean shock point (a, r in metres; physical phase;
            azimuthal-mode content already projected), e.g. plane_wave_incident(...).
        q_in: inflow amplitudes (5 (N + 1),) at s[0] (phase factor removed), default 0.
        Z_in: inflow shock displacement amplitude (phase factor removed).
        ramp: the incident wave is switched on by 0.5 (1 - cos(pi (s - s0) / ramp)).
        envelope: optional callable s -> factor on the incident wave (e.g. a cut-off).
        bottom: optional callable s -> (5,) nondimensional data imposed on u, v, w, theta at
            the bottom instead of the no-slip isothermal wall (testing; phase factor
            exp(-i alpha_ref s) included by the caller).
        inflow: "dirichlet" (q = q_in, Z = Z_in at s[0]) or "symmetry" (n_az = 0 only: the
            stagnation-point conditions u = w = 0, d(p, v, theta, Z)/ds = 0 at s[0], for a
            domain starting at small s0 on the blunt nose).
        characteristic_forcing: diagnostic alternative to shock fitting (the top boundary of
            hlns.py): a hlns.Forcing whose field(s, n) gives the post-shock data; the four
            incoming characteristics take its values, Z is set to zero and `incident` is
            ignored. Shock fitting minus this isolates the effect of the shock's reflection.
        """
        ns, n, N, m = self.s.size, self.n, self.N, self.m
        q0 = np.zeros(m, complex)
        if q_in is not None:
            q0[:5 * n] = np.asarray(q_in, complex)
        q0[self.iZ] = Z_in
        G = [None] * ns          # None = zero matrix (coupling to q_{i+1})
        G2 = [None] * ns         # coupling to q_{i+2} (scheme "split")
        gv = [None] * ns
        if inflow == "symmetry":
            # stagnation-point symmetry of an axisymmetric disturbance at s[0]:
            # u = w = 0, d/ds (p, v, theta, Z) = 0 (first order, full phase included)
            if self.n_az != 0:
                raise ValueError("symmetry inflow only for n_az = 0")
            B0 = np.zeros((m, m), complex)
            C0 = np.zeros((m, m), complex)
            e0, e1 = np.exp(1j * self.alpha_ref * self.s[0]), np.exp(1j * self.alpha_ref * self.s[1])
            even = [e * n + j for e in (0, 2, 4) for j in range(n)] + [self.iZ]
            odd = [e * n + j for e in (1, 3) for j in range(n)]
            B0[even, even] = e0
            C0[even, even] = -e1
            B0[odd, odd] = 1.0
            G[0] = np.diag(1.0 / np.diag(B0)) @ C0
            gv[0] = np.zeros(m, complex)
        elif inflow == "dirichlet":
            gv[0] = q0
        else:
            raise ValueError(inflow)
        top, iZ = self.top, self.iZ
        wall = [e * n + N for e in (1, 2, 3, 4)]
        rh_rows = top[1:] + [iZ]
        for i in range(1, ns):
            blk, Co, mtop, wx = self.interior_blocks(i)
            last = i == ns - 1
            M = {}
            for k in (-2, -1, 0, 1, 2):
                Mk = np.zeros((m, m), complex)
                Mk[:5 * n, :5 * n] = blk[k]
                M[k] = Mk
            r = np.zeros(m, complex)
            for row in wall:
                for k in M:
                    M[k][row] = 0
                M[0][row, row] = 1
                if bottom is not None:
                    r[row] = np.asarray(bottom(self.s[i]), complex)[row // n]
            l_out, _ = self.characteristics(i)
            if self.top_inviscid:
                Tr = self.top_rows_inviscid(i)
                comb = {}
                for k in M:
                    row = np.zeros(m, complex)
                    row[:5 * n] = l_out @ Tr[k]
                    comb[k] = row
            else:
                comb = {k: l_out @ M[k][top] for k in M}
            for k in M:
                M[k][top] = 0
                M[k][top[0]] = comb[k]
            if characteristic_forcing is not None:
                fo = characteristic_forcing
                s = self.s[i]
                fv = fo.field(s, self.g[i])
                rmp = 0.5 * (1 - np.cos(np.pi * min(1.0, (s - self.s[0]) / fo.ramp))) if fo.ramp > 0 else 1.0
                data = rmp * np.array([fv[k] for k in ("p", "u", "v", "w", "th")], complex)
                for k_, row in enumerate(top[1:]):
                    M[0][row, top] = self._L_in[k_]
                    r[row] = self._L_in[k_] @ data
                M[0][iZ, iZ] = 1.0
            else:
                rh = self.rh_coefficients(i)
                zc = self.z_coefficients(rh, wx)
                for j, row in enumerate(rh_rows):
                    M[0][row, top] = rh["Cq"][j]
                    for k, c in zc.items():
                        M[k][row, iZ] += c[j]
            if incident is not None and characteristic_forcing is None:
                s = self.s[i]
                G_ = rh["geo"]
                f = incident(s, G_["a"], G_["r"])
                fac = np.exp(-1j * self.alpha_ref * s)
                if ramp > 0:
                    fac *= 0.5 * (1 - np.cos(np.pi * min(1.0, (s - self.s[0]) / ramp)))
                if envelope is not None:
                    fac *= envelope(s)
                fu = np.array([f[k] for k in ("p", "rho", "ua", "ur", "uphi", "T")], complex) * fac
                r[rh_rows] = -rh["Cu"] @ fu
            A2, A1, B = M[-2], M[-1], M[0]
            Cn = None if last else M[1]
            C2 = M[2] if (i + 2 < ns and np.any(M[2])) else None
            if i >= 2:
                if G[i - 2] is not None:
                    A1 = A1 - A2 @ G[i - 2]
                if G2[i - 2] is not None:
                    B = B - A2 @ G2[i - 2]
                r = r - A2 @ gv[i - 2]
            if G2[i - 1] is not None:
                Cn = Cn - A1 @ G2[i - 1]
            if G[i - 1] is not None:
                B = B - A1 @ G[i - 1]
            r = r - A1 @ gv[i - 1]
            lu = sla.lu_factor(B, check_finite=False)
            if Cn is not None:
                G[i] = sla.lu_solve(lu, Cn, check_finite=False)
                if self.store_single:
                    G[i] = G[i].astype(np.complex64)
            if C2 is not None:
                G2[i] = sla.lu_solve(lu, C2, check_finite=False)
                if self.store_single:
                    G2[i] = G2[i].astype(np.complex64)
            gv[i] = sla.lu_solve(lu, r, check_finite=False)
            if verbose and i % 50 == 0:
                print(f"  station {i}/{ns - 1}, s = {self.s[i]:.3f}", flush=True)
        q = np.zeros((ns, m), complex)
        q[0] = q0
        q[-1] = gv[-1]
        for i in range(ns - 2, -1 if inflow == "symmetry" else 0, -1):
            q[i] = gv[i] - G[i] @ q[i + 1]
            if G2[i] is not None:
                q[i] = q[i] - G2[i] @ q[i + 2]
        return Solution(self.s, self.Y, self.g.copy(), q[:, :5 * n].reshape(ns, 5, n), q[:, iZ],
                        self.alpha_ref, self.omega)


# --------------------------------------------------------------------------- forcing

def plane_wave_incident(mf, f_hz: float, psi_deg: float = 0.0, n_az: int = 0, slow: bool = True):
    """Upstream disturbance at the shock of one plane free-stream acoustic wave, projected
    on the azimuthal mode n_az (per unit incident pressure, Pa; SI units).

    The wavevector is K (cos psi, sin psi, 0) in (axis, y, z) coordinates (psi > 0 tilted
    away from the body in the meridional plane phi = 0), phase zero at the nose tip
    (a = r = 0), as hlns.plane_wave_mode_forcing. At azimuth phi the local direction is
    (cos psi, sin psi cos phi, -sin psi sin phi) in (axial, radial, azimuthal) components
    and the phase exp(i K (cos psi a + sin psi r cos phi)); the n-th Fourier coefficients
    follow from (1/2 pi) int exp(i z cos phi - i n phi) dphi = i^n J_n(z).
    Returns a callable (s, a_m, r_m) -> dict(p, rho, ua, ur, uphi, T) for HLNSCurv.solve.
    """
    from scipy.special import jv
    gas = mf.profile.gas
    fs = mf.freestream
    p1, T1 = fs["p1"], fs["T1"]
    c1 = float(gas.sound_speed(T1))
    U1 = fs["M1"] * c1
    rho1 = p1 / (gas.R * T1)
    om = 2 * np.pi * f_hz
    ps = np.radians(psi_deg)
    sgn = -1.0 if slow else 1.0
    den = U1 * np.cos(ps) + sgn * c1
    if den <= 0:
        raise ValueError("wave does not propagate downstream with this angle")
    K = om / den
    uamp = 1.0 / (rho1 * sgn * c1)            # |u| per unit pressure, along e
    Tamp = T1 * (1 / p1 - 1 / (rho1 * c1**2))
    nn = int(n_az)

    def f(s, a, r):
        z = K * np.sin(ps) * r
        I = lambda k: 1j**k * jv(k, z)
        c0 = I(nn)
        cc = 0.5 * (I(nn - 1) + I(nn + 1))
        cs = (I(nn - 1) - I(nn + 1)) / 2j
        ph = np.exp(1j * K * np.cos(ps) * a)
        return dict(p=ph * c0, rho=ph * c0 / c1**2, ua=ph * uamp * np.cos(ps) * c0,
                    ur=ph * uamp * np.sin(ps) * cc, uphi=-ph * uamp * np.sin(ps) * cs,
                    T=ph * Tamp * c0)
    f.K = K
    return f


# --------------------------------------------------------------------------- adapter

class _ConeGeometry:
    def __init__(self, half_angle_deg):
        self.half_angle_deg = half_angle_deg
        self.Rn = 0.0
        self.s_t = 0.0
        self._th = np.radians(half_angle_deg)

    def kappa(self, s):
        return np.zeros_like(np.asarray(s, float))

    def dkappa(self, s):
        return np.zeros_like(np.asarray(s, float))

    def theta_w(self, s):
        return np.full_like(np.asarray(s, float), self._th)

    def r_w(self, s):
        return np.asarray(s, float) * np.sin(self._th)

    def x_w(self, s):
        return np.asarray(s, float) * np.cos(self._th)


class ConeSimilarityCurv:
    """Test adapter: the sharp-cone similarity mean flow (pse.ConeMeanFlow) behind the
    interface of reports/Nose region design.md: kappa = 0, theta_w = theta_c, s = x,
    constant P = 1/(gamma Me^2), conical shock n_s = s tan(beta - theta_c)."""

    def __init__(self, cmf, M1: float = 8.08, p1: float = 448.80, T1: float = 43.90,
                 cfg: pse.Config = pse.Config()):
        self.cmf = cmf
        self.l0, self.edge, self.profile, self.Re = cmf.l0, cmf.edge, cmf.profile, cmf.Re
        self.cfg = cfg
        self.geometry = _ConeGeometry(cmf.half_angle_deg)
        gas = cmf.profile.gas
        self.freestream = dict(M1=M1, p1=p1, T1=T1, U1=M1 * float(gas.sound_speed(T1)))
        self._tg = np.tan(np.radians(cmf.edge.shock_angle_deg - cmf.half_angle_deg))
        self._P = 1.0 / (gas.gamma * cmf.profile.Me**2)

    def fields(self, s, n):
        n = np.asarray(n, float)
        m = self.cmf.fields(float(s), n, self.cfg)
        m["P"] = np.full_like(n, self._P)
        m["P_x"] = np.zeros_like(n)
        m["P_y"] = np.zeros_like(n)
        return m

    def shock(self, s):
        return s * self._tg, self._tg


# --------------------------------------------------------------------------- test flows

class _Namespace:
    def __init__(self, **kw):
        self.__dict__.update(kw)


class _PlaneGeometry:
    def __init__(self, theta, R0):
        self._th, self.R0 = theta, R0
        self.Rn, self.s_t, self.half_angle_deg = 0.0, 0.0, np.degrees(theta)

    def kappa(self, s):
        return np.zeros_like(np.asarray(s, float))

    def dkappa(self, s):
        return np.zeros_like(np.asarray(s, float))

    def theta_w(self, s):
        return np.full_like(np.asarray(s, float), self._th)

    def r_w(self, s):
        return self.R0 + np.asarray(s, float) * np.sin(self._th)

    def x_w(self, s):
        return np.asarray(s, float) * np.cos(self._th)


class UniformShockFlow:
    """Test mean flow: the uniform state behind a plane oblique shock (angle beta to the
    free stream) over a wedge of the deflection angle (mean V = 0), placed at a radius R0
    (l0 units) so large that the axisymmetric terms vanish; a spanwise wavenumber k_z is
    represented by n_az = k_z R. The shock is the straight line n_s = n0 + s tan(beta -
    delta). The reference state is the post-shock state (U = T = 1, P = 1/(gamma M2^2)).
    Used to check the shock fitting against shock_transmission.transmit / transmit3d."""

    def __init__(self, M1, p1, T1, beta, gas=None, n0=4.0, R0=1e6, l0=1e-3):
        from .gas import PerfectGas
        from .shock_transmission import oblique_shock
        gas = PerfectGas() if gas is None else gas
        up, dn, _, _ = oblique_shock(M1, p1, T1, beta, gas)
        self.up, self.dn, self.beta = up, dn, beta
        self.delta = float(np.arctan2(dn.u[1], dn.u[0]))
        U2 = float(np.linalg.norm(dn.u))
        mu2 = float(gas.mu(dn.T))
        self.edge = _Namespace(U=U2, T=dn.T, rho=dn.rho, mu=mu2, nu=mu2 / dn.rho, M=U2 / dn.c,
                               p=dn.p, shock_angle_deg=np.degrees(beta))
        self.profile = _Namespace(gas=gas, Me=U2 / dn.c)
        self.l0, self.n0, self.R0 = l0, n0, R0
        self.Re = U2 * l0 / self.edge.nu
        self.geometry = _PlaneGeometry(self.delta, R0)
        self.freestream = dict(M1=M1, p1=p1, T1=T1, U1=float(up.u[0]))
        self._tg = np.tan(beta - self.delta)
        self._MT = float(gas.dmu_dT(dn.T)) * dn.T / mu2
        self._MTT = float(gas.d2mu_dT2(dn.T)) * dn.T**2 / mu2

    def fields(self, s, n):
        n = np.asarray(n, float)
        z = np.zeros_like(n)
        m = {k + d: z.copy() for k in FIELDS for d in DERIVS}
        m["U"] = z + 1.0
        m["T"] = z + 1.0
        m["P"] = z + 1.0 / (self.profile.gas.gamma * self.profile.Me**2)
        m["P_x"], m["P_y"] = z.copy(), z.copy()
        m["M0"], m["MT"], m["MTT"] = z + 1.0, z + self._MT, z + self._MTT
        return m

    def shock(self, s):
        return self.n0 + s * self._tg, self._tg

    def origin(self):
        """Shock point at s = 0 (a, r) in metres: phase origin of the transmitted waves."""
        return (-self.n0 * np.sin(self.delta) * self.l0,
                (self.R0 + self.n0 * np.cos(self.delta)) * self.l0)

    def transmitted(self, f_hz, e_inc, slow=True):
        """Exact transmitted solution for an incident plane wave of direction e_inc
        ((a, r) or (a, r, z)): returns (incident callable for HLNSCurv.solve, function
        (s, n) -> (5, len(n)) nondimensional post-shock field, function s -> Z (l0), n_az
        per unit R (k_z l0), and the Transmission3D)."""
        from .shock_transmission import _acoustic, transmit3d
        gas = self.profile.gas
        fs = self.freestream
        e = np.zeros(3)
        e[:len(e_inc)] = e_inc
        tr = transmit3d(fs["M1"], fs["p1"], fs["T1"], self.beta, e, f_hz, gas, slow)
        a0, r0 = self.origin()
        k1 = tr.k_inc
        fu = tr.fields_up
        ed, l0, th = self.edge, self.l0, self.delta
        # vorticity polarisations exactly as in transmit3d
        zh = np.array([0.0, 0.0, 1.0])
        t = np.array([np.cos(self.beta), np.sin(self.beta), 0.0])
        k_e = tr.k_ent
        v1 = np.cross(k_e, zh)
        if np.linalg.norm(v1) < 1e-12 * np.linalg.norm(k_e):
            v1 = np.cross(k_e, t)
        v1 = v1 / np.linalg.norm(v1)
        v2 = np.cross(k_e, v1)
        v2 = v2 / np.linalg.norm(v2)
        dn = tr.down
        Om = tr.omega - dn.u @ tr.k_ac
        ac = _acoustic(dn, tr.k_ac, tr.p_ac, Om)

        def incident(s, a, r):
            ph = np.exp(1j * (k1[0] * (a - a0) + k1[1] * (r - r0)))
            return dict(p=fu["p"] * ph, rho=fu["rho"] * ph, ua=fu["u"][0] * ph, ur=fu["u"][1] * ph,
                        uphi=fu["u"][2] * ph, T=fu["T"] * ph)

        def field(s, n):
            n = np.asarray(n, float)
            a = (s * np.cos(th) - n * np.sin(th)) * l0 - a0
            r = (self.R0 + s * np.sin(th) + n * np.cos(th)) * l0 - r0
            ea = np.exp(1j * (tr.k_ac[0] * a + tr.k_ac[1] * r))
            ee = np.exp(1j * (k_e[0] * a + k_e[1] * r))
            u = ac["u"][:, None] * ea + (tr.vort[0] * v1 + tr.vort[1] * v2)[:, None] * ee
            p = ac["p"] * ea
            T = ac["T"] * ea - dn.T * tr.s_rho / dn.rho * ee
            us = u[0] * np.cos(th) + u[1] * np.sin(th)
            un = -u[0] * np.sin(th) + u[1] * np.cos(th)
            return np.array([p / (ed.rho * ed.U**2), us / ed.U, un / ed.U, u[2] / ed.U, T / ed.T])

        def Zfun(s):
            a = (s * np.cos(th) - (self.n0 + s * self._tg) * np.sin(th)) * l0 - a0
            r = (self.R0 + s * np.sin(th) + (self.n0 + s * self._tg) * np.cos(th)) * l0 - r0
            return tr.Z * np.exp(1j * (k1[0] * a + k1[1] * r)) / l0

        return incident, field, Zfun, k1[2] * l0, tr


# --------------------------------------------------------------------------- verification

def manufactured_check(s0: float = 0.6, n0: float = 0.15, phi0: float = 0.4, n_az: int = 2,
                       alpha: float = 0.7, omega: float = 0.9, Re: float = 30.0, Ma: float = 1.7,
                       Pr: float = 0.72, gamma: float = 1.4, mu_exp: float = 0.7):
    """Independent check of the curvilinear operator by a manufactured solution.

    The mean flow and the disturbance are prescribed as analytic functions of the
    cylindrical coordinates (z, R) (velocity in cylindrical components, disturbance
    times exp(i (n_az phi - omega t))). Reference: the full nonlinear compressible
    Navier-Stokes residual written in Cartesian coordinates (X, Y, Z), differentiated with
    respect to the disturbance amplitude, momentum projected on e_s, e_n, e_phi. Operator:
    the linearised equations of `linearised_equations` with q(s, n) and the mean-flow
    partials obtained through the body-fitted mapping z = x_w(s) - n sin theta(s),
    R = r_w(s) + n cos theta(s) for a wall with varying curvature theta(s) =
    0.9 - 0.5 sin(1.3 s) (so kappa and dkappa/ds are both non-zero), viscosity
    mu = T^mu_exp. Returns (operator values, reference values), 5 complex numbers each.
    """
    X, Yc, Zc, t, eps = sp.symbols("X Y Zc t eps", real=True)
    z, R = sp.symbols("z R", real=True)
    I = sp.I

    def mean_cyl(z, R):
        Uz = 1 + sp.Rational(3, 10) * sp.sin(0.7 * z + 0.4 * R)
        UR = sp.Rational(1, 5) * sp.cos(0.5 * z - 0.3 * R)
        T = 1.5 + 0.4 * sp.exp(-0.3 * R) * sp.cos(0.2 * z)
        P = 0.25 + 0.05 * sp.sin(0.3 * z + 0.6 * R)
        return Uz, UR, T, P

    def pert_cyl(z, R):
        p = (0.3 + 0.2 * I) * sp.exp(0.4 * I * z - 0.2 * R)
        uz = (1 + 0.5 * I) * sp.cos(0.3 * R + 0.5 * z)
        uR = (0.4 - 0.3 * I) * sp.sin(0.2 * z + 0.7 * R)
        up = 0.4 * sp.exp(-0.1 * z + 0.3 * I * R)
        T = (0.2 - 0.6 * I) * sp.cos(0.6 * z - 0.2 * R) + 0.1 * R
        return p, uz, uR, up, T

    # ---- reference: Cartesian NS residual
    Rc = sp.sqrt(Yc**2 + Zc**2)
    cph, sph = Yc / Rc, Zc / Rc
    Eph = ((Yc + I * Zc) / Rc) ** n_az * sp.exp(-I * omega * t)
    Uz, UR, Tm, Pm = mean_cyl(X, Rc)
    pp, puz, puR, pup, pT = pert_cyl(X, Rc)
    p = Pm + eps * pp * Eph
    Tt = Tm + eps * pT * Eph
    vR = UR + eps * puR * Eph
    vp = eps * pup * Eph
    vel = [Uz + eps * puz * Eph, vR * cph - vp * sph, vR * sph + vp * cph]
    rho = gamma * Ma**2 * p / Tt
    mu = Tt**mu_exp
    xs = [X, Yc, Zc]
    d = lambda f, k: sp.diff(f, xs[k])
    divv = sum(d(vel[k], k) for k in range(3))
    tau = [[mu * (d(vel[j], i) + d(vel[i], j) - (sp.Rational(2, 3) * divv if i == j else 0))
            for j in range(3)] for i in range(3)]
    Dt = lambda f: sp.diff(f, t) + sum(vel[k] * d(f, k) for k in range(3))
    cont = sp.diff(rho, t) + sum(d(rho * vel[k], k) for k in range(3))
    mom = [rho * Dt(vel[i]) + d(p, i) - sum(d(tau[i][j], j) for j in range(3)) / Re for i in range(3)]
    Phi = sum(tau[i][j] * d(vel[i], j) for i in range(3) for j in range(3))
    cond = sum(d(mu * d(Tt, k), k) for k in range(3))
    ener = rho * Dt(Tt) - (gamma - 1) * Ma**2 * Dt(p) - cond / (Re * Pr) - (gamma - 1) * Ma**2 * Phi / Re

    th_f = lambda s: 0.9 - 0.5 * sp.sin(1.3 * s)
    ssym, nsym = sp.symbols("s n", real=True)
    th0 = float(th_f(s0))
    xw0, rw0 = 2.0, 0.8
    z0 = xw0 - n0 * np.sin(th0)
    R0 = rw0 + n0 * np.cos(th0)
    pt = {X: z0, Yc: R0 * np.cos(phi0), Zc: R0 * np.sin(phi0), t: 0.0}
    E0 = complex(sp.N(Eph.subs(pt)))
    ref_cart = []
    for ex in [cont] + mom + [ener]:
        lin = sp.diff(ex, eps).subs(eps, 0)
        ref_cart.append(complex(sp.N(lin.subs(pt))) / E0)
    e_z = np.array([1.0, 0, 0])
    e_R = np.array([0, np.cos(phi0), np.sin(phi0)])
    e_p = np.array([0, -np.sin(phi0), np.cos(phi0)])
    e_s = np.cos(th0) * e_z + np.sin(th0) * e_R
    e_n = -np.sin(th0) * e_z + np.cos(th0) * e_R
    mvec = np.array(ref_cart[1:4])
    ref = np.array([ref_cart[0], mvec @ e_s, mvec @ e_n, mvec @ e_p, ref_cart[4]])

    # ---- operator side: mapping with x_w, r_w matched to third order at s0
    th = th_f(ssym)
    ds = ssym - s0
    cth_, sth_ = sp.cos(th), sp.sin(th)
    xw = xw0 + sum(float(sp.diff(cth_, ssym, k - 1).subs(ssym, s0)) * ds**k / sp.factorial(k)
                   for k in (1, 2, 3, 4))
    rw = rw0 + sum(float(sp.diff(sth_, ssym, k - 1).subs(ssym, s0)) * ds**k / sp.factorial(k)
                   for k in (1, 2, 3, 4))
    zz = xw - nsym * sth_
    RR = rw + nsym * cth_
    Uz, UR, Tm, Pm = mean_cyl(zz, RR)
    U = Uz * cth_ + UR * sth_
    V = -Uz * sth_ + UR * cth_
    pp, puz, puR, pup, pT = pert_cyl(zz, RR)
    ph = sp.exp(-I * alpha * ssym)
    qf = {"p": pp * ph, "u": (puz * cth_ + puR * sth_) * ph, "v": (-puz * sth_ + puR * cth_) * ph,
          "w": pup * ph, "th": pT * ph}
    at = {ssym: s0, nsym: n0}
    val = lambda f: complex(sp.N(f.subs(at)))
    S = linearised_equations()
    sub = {}
    for nm, f in qf.items():
        sub[S["q"][(nm, 0)]] = val(f)
        sub[S["q"][(nm, 1)]] = val(sp.diff(f, nsym))
        sub[S["q"][(nm, 2)]] = val(sp.diff(f, nsym, 2))
        sub[S["qx"][nm]] = val(sp.diff(f, ssym))
        sub[S["qxx"][nm]] = val(sp.diff(f, ssym, 2))
        sub[S["qxy"][nm]] = val(sp.diff(f, ssym, nsym))
    ms = S["msym"]
    for nm, f in (("U", U), ("V", V), ("T", Tm)):
        sub[ms[nm]] = val(f)
        sub[ms[nm + "_x"]] = val(sp.diff(f, ssym))
        sub[ms[nm + "_y"]] = val(sp.diff(f, nsym))
        sub[ms[nm + "_xx"]] = val(sp.diff(f, ssym, 2))
        sub[ms[nm + "_xy"]] = val(sp.diff(f, ssym, nsym))
        sub[ms[nm + "_yy"]] = val(sp.diff(f, nsym, 2))
    sub[ms["P"]] = val(Pm)
    sub[ms["P_x"]] = val(sp.diff(Pm, ssym))
    sub[ms["P_y"]] = val(sp.diff(Pm, nsym))
    T0 = val(Tm).real
    sub[ms["M0"]] = T0**mu_exp
    sub[ms["MT"]] = mu_exp * T0 ** (mu_exp - 1)
    sub[ms["MTT"]] = mu_exp * (mu_exp - 1) * T0 ** (mu_exp - 2)
    kw = float(-sp.diff(th, ssym).subs(ssym, s0))
    dkw = float(-sp.diff(th, ssym, 2).subs(ssym, s0))
    names = {str(a): a for a in S["args"]}
    sub.update({names["kap"]: 1 / R0, names["bet"]: n_az / R0, names["sth"]: np.sin(th0),
                names["cth"]: np.cos(th0), S["kw"]: kw, S["dkw"]: dkw, S["yn"]: n0,
                S["hs"]: 1 + kw * n0, S["omega"]: omega, names["Re"]: Re, S["Ma"]: Ma,
                names["Pr"]: Pr, S["gamma"]: gamma, S["al"]: alpha})
    # lin is the residual divided by exp(i (alpha s + n phi - omega t)); the reference is
    # divided by exp(i (n phi - omega t)) only
    op = np.array([complex(sp.N(lin.xreplace(sub))) for lin in S["lin"]]) * np.exp(1j * alpha * s0)
    return op, ref


class _AnalyticFlow:
    """Smooth analytic mean flow, wall and shock (no physical meaning) for the discrete
    operator check: all interface quantities from sympy expressions in (s, n)."""

    def __init__(self):
        from .gas import PerfectGas
        s, n = sp.symbols("s n", real=True)
        th = 0.9 - 0.5 * sp.sin(1.3 * s)
        ex = {"U": sp.tanh(3 * n) * (1 + 0.1 * sp.sin(s)), "V": 0.05 * sp.sin(2 * n + s),
              "T": 1 + 2 * sp.exp(-4 * n) * (1 + 0.2 * sp.cos(s)), "P": 0.2 + 0.03 * sp.sin(s + n)}
        fn = {}
        for k, e in ex.items():
            fn[k] = sp.lambdify((s, n), e, "numpy")
            for dname, dd in (("_x", (s,)), ("_y", (n,)), ("_xx", (s, s)), ("_xy", (s, n)),
                              ("_yy", (n, n))):
                fn[k + dname] = sp.lambdify((s, n), sp.diff(e, *dd), "numpy")
        self._fn = fn
        geo = _Namespace(Rn=0.0, s_t=0.0, half_angle_deg=0.0)
        geo.theta_w = sp.lambdify(s, th, "numpy")
        geo.kappa = sp.lambdify(s, -sp.diff(th, s), "numpy")
        geo.dkappa = sp.lambdify(s, -sp.diff(th, s, 2), "numpy")
        geo.r_w = lambda x: 0.8 + 0.5 * np.asarray(x, float)
        geo.x_w = lambda x: 2.0 + 0.8 * np.asarray(x, float)
        self.geometry = geo
        ns = 0.5 + 0.3 * s + 0.1 * sp.sin(2 * s)
        self._ns = sp.lambdify(s, ns, "numpy")
        self._dns = sp.lambdify(s, sp.diff(ns, s), "numpy")
        gas = PerfectGas()
        self.l0 = 1e-3
        self.edge = _Namespace(U=1000.0, T=100.0, rho=0.05, mu=1e-5, nu=2e-4, shock_angle_deg=10.0)
        self.profile = _Namespace(gas=gas, Me=2.0)
        self.Re = 50.0
        self.freestream = dict(M1=8.0, p1=500.0, T1=50.0, U1=8.0 * float(gas.sound_speed(50.0)))

    def fields(self, s, n):
        n = np.asarray(n, float)
        m = {k: np.broadcast_to(f(s, n), n.shape).astype(float) for k, f in self._fn.items()}
        T = m["T"]
        m["M0"], m["MT"], m["MTT"] = T**0.7, 0.7 * T**-0.3, -0.21 * T**-1.3
        return m

    def shock(self, s):
        return float(self._ns(s)), float(self._dns(s))


def discrete_operator_check(ds: float, N: int = 40, s_c: float = 1.0, n_az: int = 2):
    """Apply the discrete interior operator at station s_c (grid spacing ds, non-uniform
    by +-20 %) to an analytic q(s, n) on the curved-shock grid of _AnalyticFlow, and compare
    with the exact operator (coefficients times exact derivatives at fixed n). Returns the
    maximum relative error over the interior points (all five equations); it should fall
    as ds^2 (second-order upwind/central s differences, spectral in Y)."""
    flow = _AnalyticFlow()
    s = s_c + ds * np.array([-2.2, -1.0, 0.0, 1.2])
    sv = HLNSCurv(flow, 1.0e5, s, N=N, Yi=0.3, n_az=n_az, alpha_ref=0.6)
    ss, nn = sp.symbols("s n", real=True)
    qex = [sp.exp(-nn) * sp.sin(ss + 2 * nn), sp.cos(1.5 * nn - ss) * nn, (1 + nn) * sp.sin(ss * nn),
           sp.exp(-0.5 * nn + 0.3 * ss), sp.cos(nn + 0.2 * ss**2)]
    q = lambda i: np.concatenate([np.broadcast_to(sp.lambdify((ss, nn), e, "numpy")(s[i], sv.n_points(i)),
                                                  (sv.n,)) for e in qex]).astype(complex)
    i = 2
    blk, Co, _, _ = sv.interior_blocks(i)
    disc = sum(blk[k] @ q(i + k) for k in (-2, -1, 0, 1))
    nY = sv.n_points(i)
    exact = np.zeros(5 * sv.n, complex)
    ders = [(), (nn,), (nn, nn), (ss,), (ss, nn), (ss, ss)]
    for e in range(5):
        for v in range(5):
            for d, dd in enumerate(ders):
                f = sp.lambdify((ss, nn), sp.diff(qex[v], *dd) if dd else qex[v], "numpy")
                exact[e * sv.n:(e + 1) * sv.n] += Co[d, e, v] * np.broadcast_to(f(s[i], nY), (sv.n,))
    inner = np.concatenate([np.arange(e * sv.n + 1, (e + 1) * sv.n - 1) for e in range(5)])
    return float(np.max(np.abs(disc - exact)[inner]) / np.max(np.abs(exact)[inner]))


def _uniform_reflected(self, f_hz, k_t, k_z=0.0):
    """Exact reflection at the shock of a unit-pressure acoustic wave arriving from the
    post-shock side (trace wavenumbers k_t along the shock, k_z spanwise, 1/m): the
    reflected acoustic, entropy and two vorticity waves and the shock displacement from the
    linearised Rankine-Hugoniot conditions (residual form of transmit3d, upstream side
    undisturbed). Returns (field(s, n) -> (5, len(n)) nondimensional, Z(s) in l0, k_z l0,
    dict of the wave amplitudes)."""
    from .shock_transmission import _acoustic
    gas = self.profile.gas
    up, dn, beta = self.up, self.dn, self.beta
    t = np.array([np.cos(beta), np.sin(beta), 0.0])
    nv = np.array([np.sin(beta), -np.cos(beta), 0.0])
    zh = np.array([0.0, 0.0, 1.0])
    U1 = np.array([up.u[0], up.u[1], 0.0])
    U2 = np.array([dn.u[0], dn.u[1], 0.0])
    dn3 = type(dn)(dn.rho, dn.p, dn.T, U2, dn.c)
    om = 2 * np.pi * f_hz
    U2t, U2n = U2 @ t, U2 @ nv
    w0 = om - U2t * k_t
    roots = np.roots([U2n**2 - dn.c**2, -2 * U2n * w0, w0**2 - dn.c**2 * (k_t**2 + k_z**2)]).astype(complex)
    waves = []
    for kn in roots:
        kv = k_t * t + kn * nv + k_z * zh
        Om = w0 - U2n * kn
        if abs(kn.imag) > 1e-9 * abs(kn):
            out = kn.imag > 0
        else:
            kmag = np.sqrt((kv @ kv).real)
            out = U2n + np.sign(Om.real) * dn.c * (kv.real @ nv) / kmag > 0
        waves.append((out, kv, Om))
    assert sum(w[0] for w in waves) == 1, "need one outgoing and one incoming acoustic root"
    (_, k_out, Om_out), = [w for w in waves if w[0]]
    (_, k_in, Om_in), = [w for w in waves if not w[0]]
    k_e = k_t * t + (w0 / U2n) * nv + k_z * zh
    v1 = np.cross(k_e, zh)
    if np.linalg.norm(v1) < 1e-12 * np.linalg.norm(k_e):
        v1 = np.cross(k_e, t)
    v1 = v1 / np.linalg.norm(v1)
    v2 = np.cross(k_e, v1)
    v2 = v2 / np.linalg.norm(v2)
    a_in = _acoustic(dn3, k_in, 1.0 + 0j, Om_in)

    def dfields(X, with_in=True):
        pa, S, V1, V2, Z = X
        ac = _acoustic(dn3, k_out, pa, Om_out)
        f = dict(p=ac["p"], rho=ac["rho"] + S, u=ac["u"] + V1 * v1 + V2 * v2,
                 T=ac["T"] - dn.T * S / dn.rho)
        if with_in:
            for k in ("p", "rho", "u", "T"):
                f[k] = f[k] + a_in[k]
        return f

    cp = gas.cp
    W1, W2 = U1 @ nv, U2 @ nv
    Ut1, Ut2 = U1 @ t, U2 @ t

    def res(X, with_in):
        dnf = dfields(X, with_in)
        Z = X[4]
        xs, xz, xt = 1j * k_t * Z, 1j * k_z * Z, -1j * om * Z
        w1 = -xs * Ut1 - xt
        w2 = dnf["u"] @ nv - xs * Ut2 - xt
        return np.array([up.rho * w1 - dnf["rho"] * W2 - dn.rho * w2,
                         2 * up.rho * W1 * w1 - dnf["p"] - dnf["rho"] * W2**2 - 2 * dn.rho * W2 * w2,
                         xs * W1 - dnf["u"] @ t - xs * W2,
                         xz * W1 - dnf["u"] @ zh - xz * W2,
                         W1 * w1 - cp * dnf["T"] - W2 * w2])

    b = -res(np.zeros(5, complex), True)
    A = np.zeros((5, 5), complex)
    for j in range(5):
        X = np.zeros(5, complex)
        X[j] = 1
        A[:, j] = res(X, False)
    X = np.linalg.solve(A, b)
    pa, S, V1, V2, Z = X
    a_out = _acoustic(dn3, k_out, pa, Om_out)
    a0, r0 = self.origin()
    ed, l0, th = self.edge, self.l0, self.delta

    def field(s, n):
        n = np.asarray(n, float)
        a = (s * np.cos(th) - n * np.sin(th)) * l0 - a0
        r = (self.R0 + s * np.sin(th) + n * np.cos(th)) * l0 - r0
        ph = lambda k: np.exp(1j * (k[0] * a + k[1] * r))
        ei, eo, ee = ph(k_in), ph(k_out), ph(k_e)
        u = a_in["u"][:, None] * ei + a_out["u"][:, None] * eo + (V1 * v1 + V2 * v2)[:, None] * ee
        p = a_in["p"] * ei + a_out["p"] * eo
        T = a_in["T"] * ei + a_out["T"] * eo - dn.T * S / dn.rho * ee
        us = u[0] * np.cos(th) + u[1] * np.sin(th)
        un = -u[0] * np.sin(th) + u[1] * np.cos(th)
        return np.array([p / (ed.rho * ed.U**2), us / ed.U, un / ed.U, u[2] / ed.U, T / ed.T])

    def Zfun(s):
        ns = self.n0 + s * self._tg
        a = (s * np.cos(th) - ns * np.sin(th)) * l0 - a0
        r = (self.R0 + s * np.sin(th) + ns * np.cos(th)) * l0 - r0
        return Z * np.exp(1j * (k_t * (t[0] * a + t[1] * r))) / l0

    return field, Zfun, k_z * l0, dict(p_reflected=pa, entropy=S, vort=(V1, V2), Z=Z,
                                       k_in=k_in, k_out=k_out)


UniformShockFlow.reflected = _uniform_reflected
