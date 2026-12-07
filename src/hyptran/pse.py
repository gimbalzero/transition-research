"""Linear parabolised stability equations (PSE) on a sharp cone or flat plate.

Coordinates are body fitted: x along the cone generator, y normal to the wall, phi the
azimuth. The local cylindrical radius is R = x sin(theta_c) + y cos(theta_c). The operator
is derived symbolically from the compressible Navier-Stokes equations in cylindrical form
(ideal gas, Stokes hypothesis, constant Pr). The derivation follows lst.py: pressure
formulation; lengths scaled by a fixed reference length l0; velocity by U_e;
density, temperature and viscosity by edge values; pressure by rho_e U_e^2.

The mean flow is two dimensional: U(x, y), V(x, y), T(x, y) with constant pressure.
Disturbances are q(x, y) exp(i(int alpha dx + n phi - omega t)). Terms with d2q/dx2,
d2q/dxdy and dalpha/dx are dropped (standard PSE ordering), which gives

    A(alpha) q + B(alpha) dq/dx = 0,

marched with first-order backward differences and closed by the normalisation
int (u* du/dx + v* dv/dx + w* dw/dx) dy = 0 (Herbert 1997).

Switches (see `Config`) turn the nonparallel effects on separately:
  * nonparallel: mean V and streamwise mean-flow derivatives
  * curvature:   the 1/R terms of the axisymmetric equations (transverse curvature and
                 the divergence of the generators), with V taken from axisymmetric
                 continuity when nonparallel is also on.
With nonparallel off and curvature off, A is exactly the operator of lst.py, so the local
eigenvalue problem reproduces local LST.

Notation in code: `kap` = 1/R (zero with curvature off); `bet` = n/R, the local azimuthal
wavenumber, or a fixed spanwise wavenumber beta in the planar case.
"""
from __future__ import annotations

import functools
from dataclasses import dataclass, field

import numpy as np
import scipy.linalg as sla
import sympy as sp
from scipy.integrate import cumulative_trapezoid
from scipy.interpolate import CubicSpline

from .lst import LocalProblem, malik_grid

VARS = ["p", "u", "v", "w", "th"]
FIELDS = ["U", "V", "T"]
DERIVS = ["", "_x", "_y", "_xx", "_xy", "_yy"]
MEAN = [f + d for f in FIELDS for d in DERIVS] + ["M0", "MT", "MTT"]
PARAMS = ["kap", "bet", "sth", "cth", "omega", "Re", "Ma", "Pr", "gamma"]


# Order of each mean-flow quantity in the PSE small parameter delta ~ 1/R ~ d/dx ~ V
# (Bertolotti, Herbert & Spalart 1992). Unlisted quantities are O(1).
DELTA_ORDER = {"V": 1, "V_y": 1, "V_yy": 1, "U_x": 1, "T_x": 1, "U_xy": 1, "T_xy": 1,
               "V_x": 2, "V_xy": 2, "U_xx": 2, "T_xx": 2, "V_xx": 2}


@functools.lru_cache(maxsize=1)
def linearised_equations():
    """Linearised axisymmetric-frame Navier-Stokes equations about a 2-D cone mean flow.

    Returns a dict with the five linearised equations (`lin`: sympy expressions, linear in
    the disturbance symbols) and the symbols they use: `al` (alpha), `q[(var, k)]` for
    d^k q/dy^k, `qx`, `qxx`, `qxy` for the streamwise derivatives of the slowly varying
    amplitude, `args` (MEAN then PARAMS symbols), and `kap`, `Re`, `msym` for truncation.
    Disturbances are q(x, y) exp(i(alpha x + n phi - omega t)), alpha a constant.
    """
    x, y, ph, t = sp.symbols("x y phi t", real=True)
    al, om, nn = sp.symbols("alpha omega n")
    Re, Ma, Pr, ga = sp.symbols("Re Ma Pr gamma", positive=True)
    sth, cth, kap, bet = sp.symbols("sth cth kap bet")
    eps = sp.Symbol("eps")
    F = {n: sp.Function(n)(x, y) for n in FIELDS + ["M0", "MT", "Rr"]}
    U, V, T, M0, MT, Rr = (F[n] for n in ("U", "V", "T", "M0", "MT", "Rr"))
    h = {n: sp.Function(n + "h")(x, y) for n in VARS}
    E = sp.exp(sp.I * (al * x + nn * ph - om * t))
    p = 1 / (ga * Ma**2) + eps * h["p"] * E
    u = U + eps * h["u"] * E
    v = V + eps * h["v"] * E
    w = eps * h["w"] * E
    Tt = T + eps * h["th"] * E
    mu = M0 + eps * MT * h["th"] * E
    rho = ga * Ma**2 * p / Tt

    # Cylindrical (z, R, phi) operators written in the rotated meridional frame (x, y).
    dz = lambda f: cth * sp.diff(f, x) - sth * sp.diff(f, y)
    dR = lambda f: sth * sp.diff(f, x) + cth * sp.diff(f, y)
    dph = lambda f: sp.diff(f, ph)
    uz, uR = u * cth - v * sth, u * sth + v * cth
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
    eqs = [cont, cth * momz + sth * momR, -sth * momz + cth * momR, momp, ener]

    msym = {n: sp.Symbol(n) for n in MEAN}
    repl_h = {}
    qsym, qx, qxx, qxy = {}, {}, {}, {}
    for n in VARS:
        qsym.update({(n, k): sp.Symbol(f"{n}_{k}") for k in range(3)})
        qx[n], qxx[n], qxy[n] = (sp.Symbol(f"{n}_{s}") for s in ("x", "xx", "xy"))
        repl_h[sp.diff(h[n], x, 2)] = qxx[n]
        repl_h[sp.diff(h[n], x, y)] = qxy[n]
        repl_h[sp.diff(h[n], y, 2)] = qsym[(n, 2)]
        repl_h[sp.diff(h[n], x)] = qx[n]
        repl_h[sp.diff(h[n], y)] = qsym[(n, 1)]
    repl_m = {}
    for n in FIELDS:
        repl_m[sp.diff(F[n], x, 2)] = msym[n + "_xx"]
        repl_m[sp.diff(F[n], x, y)] = msym[n + "_xy"]
        repl_m[sp.diff(F[n], y, 2)] = msym[n + "_yy"]
        repl_m[sp.diff(F[n], x)] = msym[n + "_x"]
        repl_m[sp.diff(F[n], y)] = msym[n + "_y"]
    repl_mu = {sp.diff(M0, x): MT * F["T"].diff(x), sp.diff(M0, y): MT * F["T"].diff(y),
               sp.diff(MT, x): sp.Symbol("MTT") * F["T"].diff(x),
               sp.diff(MT, y): sp.Symbol("MTT") * F["T"].diff(y)}
    repl_R = {sp.diff(Rr, x, 2): 0, sp.diff(Rr, x, y): 0, sp.diff(Rr, y, 2): 0,
              sp.diff(Rr, x): sth, sp.diff(Rr, y): cth}
    psyms = [kap, bet, sth, cth, om, Re, Ma, Pr, ga]
    args = [msym[n] for n in MEAN] + psyms
    lins = []
    for eq in eqs:
        lin = sp.diff(eq, eps).subs(eps, 0) / E
        lin = sp.expand(sp.powsimp(sp.expand(lin), combine="exp"))
        lin = lin.subs(repl_h).subs(repl_R).subs(repl_mu)
        lin = lin.subs(repl_m)
        lin = lin.subs({h[n]: qsym[(n, 0)] for n in VARS})
        lin = lin.subs({F[n]: msym[n] for n in FIELDS + ["M0", "MT"]}).subs(Rr, 1 / kap)
        lin = sp.expand(lin.subs(nn, bet / kap))
        assert not lin.has(x) and not lin.has(ph) and not lin.has(t) and not lin.has(nn)
        assert not lin.atoms(sp.Derivative) and not lin.atoms(sp.Function), "unreplaced derivative"
        lins.append(lin)
    return dict(lin=lins, al=al, q=qsym, qx=qx, qxx=qxx, qxy=qxy, args=args, kap=kap, Re=Re,
                msym=msym)


def truncate_delta(lin, S, tag_x: bool):
    """Keep terms up to first order in delta (see operator_coefficients). Mean-flow
    quantities are tagged by DELTA_ORDER, 1/R and 1/Re count as O(delta); with tag_x the
    streamwise derivatives of the disturbance amplitude count as O(delta) too (PSE)."""
    dl = sp.Symbol("delta")
    tag = {S["msym"][k]: dl**o * S["msym"][k] for k, o in DELTA_ORDER.items()}
    tag.update({S["kap"]: dl * S["kap"], S["Re"]: S["Re"] / dl})
    if tag_x:
        tag.update({S["qx"][n]: dl * S["qx"][n] for n in VARS})
        tag.update({S["qxx"][n]: dl**2 * S["qxx"][n] for n in VARS})
        tag.update({S["qxy"][n]: dl * S["qxy"][n] for n in VARS})
    lt = sp.expand(lin.subs(tag, simultaneous=True))
    return sp.expand(sum(lt.coeff(dl, k) for k in (0, 1)))


@functools.lru_cache(maxsize=2)
def operator_coefficients(truncate: bool = True):
    """Return (coefA, coefB).

    truncate=True keeps terms up to first order in delta, counting 1/Re, 1/R (curvature),
    V, streamwise mean derivatives and dq/dx as O(delta) (local LST terms are all O(1) or
    O(delta), so the parallel limit is unchanged). This drops products such as
    rho' V dV/dy in the y-momentum equation, which the boundary-layer mean flow (with
    constant pressure) does not balance; outside the boundary layer on a cone, where
    V ~ -y/x, keeping them produces a spurious far-field instability.
    truncate=False keeps every term of the linearised equations.

    coefA[eq][var][k][p]: numpy function of (MEAN..., PARAMS...) multiplying
    alpha**p * d^k q_var/dy^k in equation eq; coefB[eq][var][p] multiplies
    alpha**p * dq_var/dx. Equations: 0 continuity, 1 x-, 2 y-, 3 azimuthal momentum,
    4 energy. None marks a zero coefficient. d2q/dx2 and d2q/dxdy are dropped.
    """
    S = linearised_equations()
    al, qsym, qx, args = S["al"], S["q"], S["qx"], S["args"]
    zero = {s: 0 for n in VARS for s in (S["qxx"][n], S["qxy"][n])}
    coefA, coefB = [], []
    for lin in S["lin"]:
        lin = sp.expand(lin.subs(zero))
        if truncate:
            lin = truncate_delta(lin, S, tag_x=True)
        assert all(e.exp >= 0 for e in lin.atoms(sp.Pow) if e.base == S["kap"]), "negative power of 1/R"
        rowA, rowB = [], []
        for n in VARS:
            rowA.append([_alpha_poly(lin.coeff(qsym[(n, k)]), al, args) for k in range(3)])
            rowB.append(_alpha_poly(lin.coeff(qx[n]), al, args))
        coefA.append(rowA)
        coefB.append(rowB)
    return coefA, coefB


def _alpha_poly(c, al, args):
    out = []
    poly = sp.Poly(c, al) if c != 0 else None
    for pw in range(3):
        cp = poly.coeff_monomial(al**pw) if poly is not None else 0
        out.append(sp.lambdify(args, cp, "numpy") if cp != 0 else None)
    if poly is not None:
        assert poly.degree() <= 2
    return out


# --------------------------------------------------------------------------- mean flow

@dataclass(frozen=True)
class Config:
    nonparallel: bool = True
    curvature: bool = True
    v_axisym: bool = True    # mean V from axisymmetric (True) or planar continuity
    truncate: bool = True    # consistent O(delta) PSE operator (see operator_coefficients)


@dataclass
class ConeMeanFlow:
    """Similarity (Mangler) mean flow on a sharp cone, evaluated in l0 units.

    x_m and y are in units of l0 (metres / l0). The profile's length L(x) =
    sqrt(nu_e x / (3 U_e)) (cone) or sqrt(nu_e x / U_e) (plate) sets eta = y l0 / L.
    """
    profile: object
    edge: object
    half_angle_deg: float
    l0: float
    cone: bool = True

    def __post_init__(self):
        p = self.profile
        self.Re = self.edge.U * self.l0 / self.edge.nu
        self._eta_end = float(p.y[-1])
        self._sth = np.sin(np.radians(self.half_angle_deg)) if self.cone else 0.0
        self._cth = np.cos(np.radians(self.half_angle_deg)) if self.cone else 1.0

    def Lt(self, x):
        """Profile length scale L(x) / l0, x in l0 units."""
        k = 3.0 if self.cone else 1.0
        return np.sqrt(self.edge.nu * x * self.l0 / (k * self.edge.U)) / self.l0

    def dlnL_dx(self, x):
        """d ln L / dx (l0 units); the y grid of each station scales with L."""
        return 0.5 / x

    def _G(self, eta):
        p = self.profile
        inside = eta <= self._eta_end
        e = np.clip(eta, 0, self._eta_end)
        vals = [p.U(e), p.dU(e), p.dU(e, 1), p.T(e), p.dT(e), p.dT(e, 1)]
        fill = [1.0, 0, 0, 1.0, 0, 0]
        return [np.where(inside, v, f) for v, f in zip(vals, fill)]

    def _UT(self, x, y):
        """U and T with all derivatives up to second order (similarity in eta)."""
        L = self.Lt(x)
        eta = y / L
        U, U1, U2, T, T1, T2 = self._G(eta)
        out = {}
        for n, (G, G1, G2) in (("U", (U, U1, U2)), ("T", (T, T1, T2))):
            out[n] = G
            out[n + "_y"] = G1 / L
            out[n + "_yy"] = G2 / L**2
            out[n + "_x"] = -eta * G1 / (2 * x)
            out[n + "_xy"] = -(G1 + eta * G2) / (2 * x * L)
            out[n + "_xx"] = (3 * eta * G1 + eta**2 * G2) / (4 * x**2)
        return out

    def _V_profile(self, x, ymax, axisym):
        """V(y) on a fine grid from continuity: d(Rw rho V)/dy = -d(Rw rho U)/dx."""
        yf = np.linspace(0.0, ymax, 6001)
        m = self._UT(x, yf)
        rho = 1.0 / m["T"]
        rhoU_x = (m["U_x"] * m["T"] - m["U"] * m["T_x"]) / m["T"] ** 2
        if axisym:
            Rw, Rw_x = x * self._sth + yf * self._cth, self._sth
        else:
            Rw, Rw_x = np.ones_like(yf), 0.0
        flux = Rw_x * rho * m["U"] + Rw * rhoU_x
        return yf, -cumulative_trapezoid(flux, yf, initial=0.0) / (Rw * rho)

    def fields(self, x, y, cfg: Config):
        """Mean-flow arrays (dict keyed by MEAN) at station x on the points y."""
        gas = self.profile.gas
        m = self._UT(x, y)
        for d in DERIVS:
            m["V" + d] = np.zeros_like(y)
        if cfg.nonparallel:
            ymax = float(np.max(y)) * 1.001
            hx = 1e-3 * x
            sp_ = []
            for xx in (x - hx, x, x + hx):
                yf, Vf = self._V_profile(xx, ymax, cfg.curvature and cfg.v_axisym and self.cone)
                sp_.append(CubicSpline(yf, Vf))
            Vm, V0, Vp = (s(y) for s in sp_)
            m["V"] = V0
            m["V_y"] = sp_[1](y, 1)
            m["V_yy"] = sp_[1](y, 2)
            m["V_x"] = (Vp - Vm) / (2 * hx)
            m["V_xy"] = (sp_[2](y, 1) - sp_[0](y, 1)) / (2 * hx)
            m["V_xx"] = (Vp - 2 * V0 + Vm) / hx**2
        else:
            for n in ("U", "T"):
                for d in ("_x", "_xy", "_xx"):
                    m[n + d] = np.zeros_like(y)
        Te = self.profile.Te
        mue = float(gas.mu(Te))
        T = m["T"] * Te
        m["M0"] = gas.mu(T) / mue
        m["MT"] = gas.dmu_dT(T) * Te / mue
        m["MTT"] = gas.d2mu_dT2(T) * Te**2 / mue
        return m

    def kap(self, x, y, cfg: Config):
        if not (cfg.curvature and self.cone):
            return np.zeros_like(y)
        return 1.0 / (x * self._sth + y * self._cth)


# --------------------------------------------------------------------------- operators

@dataclass
class Station:
    x: float
    grid: object         # physical y (l0 units) and derivative matrices
    A: list              # A0, A1, A2 (5n x 5n)
    B: list              # B0, B1, B2
    n: int
    inflow_top: bool = False   # mean V < 0 at the far-field boundary

    def Aal(self, al):
        return self.A[0] + al * self.A[1] + al**2 * self.A[2]

    def Bal(self, al):
        return self.B[0] + al * self.B[1] + al**2 * self.B[2]


def build_station(mf: ConeMeanFlow, x: float, omega: float, cfg: Config, n_az: float = 0.0,
                  beta: float = 0.0, N: int = 100, ymax_factor: float = 15.0,
                  yi_factor: float = 1.0) -> Station:
    """Assemble A and B at station x (l0 units). omega is nondimensional by l0/U_e.

    The y grid scales with the local profile length so that it covers the same eta
    range at every station.
    """
    L = mf.Lt(x)
    y99 = mf.profile.y99 * L
    grid = malik_grid(N, ymax_factor * y99, yi_factor * y99)
    y = grid.y
    m = mf.fields(x, y, cfg)
    kap = mf.kap(x, y, cfg)
    bet = n_az * kap if (cfg.curvature and mf.cone) else np.full_like(y, beta)
    gas = mf.profile.gas
    args = [m[k] for k in MEAN] + [kap, bet, mf._sth, mf._cth, omega, mf.Re, mf.profile.Me,
                                    gas.Pr, gas.gamma]
    coefA, coefB = operator_coefficients(cfg.truncate)
    n = N + 1
    Ds = [np.eye(n), grid.D1, grid.D2]
    A = [np.zeros((5 * n, 5 * n), complex) for _ in range(3)]
    B = [np.zeros((5 * n, 5 * n), complex) for _ in range(3)]
    for e in range(5):
        for q in range(5):
            blk = (slice(e * n, (e + 1) * n), slice(q * n, (q + 1) * n))
            for pw in range(3):
                for k in range(3):
                    fn = coefA[e][q][k][pw]
                    if fn is not None:
                        c = np.broadcast_to(np.asarray(fn(*args), complex), (n,))
                        A[pw][blk] += c[:, None] * Ds[k]
                fn = coefB[e][q][pw]
                if fn is not None:
                    c = np.broadcast_to(np.asarray(fn(*args), complex), (n,))
                    B[pw][blk] += np.diag(c)
    return Station(x, grid, A, B, n, bool(m["V"][0] < 0))


def _bc_rows(n, N, inflow_top=False):
    """(row, column) pairs of the Dirichlet conditions on u, v, w, T at wall and far field.

    Where the mean flow enters through the far-field boundary (V < 0 there, as in the
    inviscid flow over a cone, V ~ -y/x), continuity carries density, and hence pressure,
    inwards from that boundary, so it needs an inflow condition: p = 0 replaces the
    continuity equation at the far-field point. Without it the discrete operator has a
    spurious mode at the boundary whose growth rate increases with resolution.
    """
    rows = [(e * n + j, e * n + j) for e in (1, 2, 3, 4) for j in (0, N)]
    if inflow_top:
        rows.append((0, 0))
    return rows


def local_problem(st: Station) -> LocalProblem:
    """Local eigenvalue problem A(alpha) q = 0 at a station (B dropped)."""
    A = [M.copy() for M in st.A]
    N = st.n - 1
    for row, col in _bc_rows(st.n, N, st.inflow_top):
        for M in A:
            M[row, :] = 0
        A[0][row, col] = 1.0
    return LocalProblem(A, st.grid, st.n)


def _weights(y):
    """Trapezoidal quadrature weights on the (descending) grid points."""
    w = np.zeros_like(y)
    dy = np.abs(np.diff(y))
    w[:-1] += dy / 2
    w[1:] += dy / 2
    return w


# --------------------------------------------------------------------------- marching

@dataclass
class PSEResult:
    x: np.ndarray            # l0 units
    alpha: np.ndarray        # l0 units
    p_wall: np.ndarray       # |p_hat| at the wall
    energy: np.ndarray       # int (|u|^2 + |v|^2 + |w|^2) dy
    T_max: np.ndarray        # max |T_hat|
    iters: np.ndarray
    sigma_p: np.ndarray = field(default=None)   # growth of wall pressure, per l0
    sigma_E: np.ndarray = field(default=None)   # growth of kinetic energy (amplitude), per l0
    sigma_alpha: np.ndarray = field(default=None)  # -alpha_i alone

    def finish(self):
        phase = cumulative_trapezoid(-self.alpha.imag, self.x, initial=0.0)
        lnp = phase + np.log(self.p_wall)
        lnE = phase + 0.5 * np.log(self.energy)
        self.lnA_p, self.lnA_E = lnp, lnE
        self.sigma_p = np.gradient(lnp, self.x)
        self.sigma_E = np.gradient(lnE, self.x)
        self.sigma_alpha = -self.alpha.imag
        return self

    def nfactor(self, which="p", x_from=None):
        """N factor from the amplitude history (wall pressure "p" or kinetic energy "E").

        With x_from=None: N = ln(A / A_min), A_min the running minimum upstream.
        With x_from given: N = ln(A(x) / A(x_from)) for x >= x_from (NaN upstream); use the
        local branch-I location, since the PSE amplitude can grow upstream of it and the
        running minimum then depends on where the march started.
        """
        lnA = self.lnA_p if which == "p" else self.lnA_E
        if x_from is None:
            return lnA - np.minimum.accumulate(lnA)
        N = lnA - np.interp(x_from, self.x, lnA)
        N[self.x < x_from] = np.nan
        return N


def march(mf: ConeMeanFlow, f_hz: float, xs, alpha0: complex, cfg: Config, n_az: float = 0.0,
          beta: float = 0.0, tol: float = 1e-9, max_iter: int = 30, **kw) -> PSEResult:
    """March linear PSE along the stations xs (l0 units).

    The initial condition is the local eigenmode of the parallel operator (same
    curvature setting) nearest alpha0 at xs[0].
    """
    xs = np.asarray(xs, float)
    omega = 2 * np.pi * f_hz * mf.l0 / mf.edge.U
    cfg_loc = Config(nonparallel=False, curvature=cfg.curvature, truncate=cfg.truncate)
    st0 = build_station(mf, xs[0], omega, cfg_loc, n_az, beta, **kw)
    al, q = local_problem(st0).nearest(alpha0)
    n = st0.n
    N = n - 1
    vel = slice(n, 4 * n)

    q = q / q[n + int(np.argmax(np.abs(q[n:2 * n])))]   # u peak = 1; fixes the phase
    out_al, out_pw, out_E, out_T, out_it = [al], [abs(q[N])], [], [], [0]
    w0 = np.tile(_weights(st0.grid.y), 3)
    out_E.append(float(np.real(np.sum(w0 * abs(q[vel]) ** 2))))
    out_T.append(float(np.max(abs(q[4 * n:]))))
    for i in range(1, xs.size):
        x, dx = xs[i], xs[i] - xs[i - 1]
        st = build_station(mf, x, omega, cfg, n_az, beta, **kw)
        rows = _bc_rows(n, N, st.inflow_top)
        y = st.grid.y
        Dy = np.kron(np.eye(5), st.grid.D1)
        # The grid is fixed in eta = y / L(x): d/dx|_y = d/dx|_eta - y (dlnL/dx) d/dy.
        Ycorr = np.kron(np.eye(5), np.diag(y * mf.dlnL_dx(x))) @ Dy
        wq = np.tile(_weights(y), 3)
        it = 0
        for it in range(1, max_iter + 1):
            Bm = st.Bal(al)
            M = st.Aal(al) + Bm / dx - Bm @ Ycorr
            rhs = Bm @ q / dx
            for row, col in rows:
                M[row, :] = 0
                M[row, col] = 1.0
                rhs[row] = 0
            qn = np.linalg.solve(M, rhs)
            dq = (qn - q) / dx - Ycorr @ qn
            num = np.sum(wq * np.conj(qn[vel]) * dq[vel])
            den = np.sum(wq * abs(qn[vel]) ** 2)
            dal = -1j * num / den
            al = al + dal
            if abs(dal) < tol * abs(al):
                break
        # recompute with the converged alpha
        Bm = st.Bal(al)
        M = st.Aal(al) + Bm / dx - Bm @ Ycorr
        rhs = Bm @ q / dx
        for row, col in rows:
            M[row, :] = 0
            M[row, col] = 1.0
            rhs[row] = 0
        q = np.linalg.solve(M, rhs)
        out_al.append(al)
        out_pw.append(abs(q[N]))
        out_E.append(float(np.real(np.sum(wq * abs(q[vel]) ** 2))))
        out_T.append(float(np.max(abs(q[4 * n:]))))
        out_it.append(it)
    return PSEResult(xs, np.array(out_al), np.array(out_pw), np.array(out_E), np.array(out_T),
                     np.array(out_it)).finish()


# --------------------------------------------------------------------------- helpers

def local_track(mf: ConeMeanFlow, f_hz: float, xs, alpha0: complex, cfg: Config,
                n_az: float = 0.0, beta: float = 0.0, **kw) -> np.ndarray:
    """Follow one local eigenvalue along xs (l0 units), each solve seeded by the last."""
    omega = 2 * np.pi * f_hz * mf.l0 / mf.edge.U
    out, a = [], alpha0
    for x in xs:
        a, _ = local_problem(build_station(mf, x, omega, cfg, n_az, beta, **kw)).nearest(a)
        out.append(a)
    return np.array(out)


def branch_one(mf: ConeMeanFlow, f_hz: float, x_seed: float, alpha_seed: complex, cfg: Config,
               step: float = 0.98, x_min: float = None, **kw):
    """Step the local mode upstream from x_seed (where it is unstable) until it is damped.

    Returns (x_I, x_d, alpha_d): the neutral point (alpha_i = 0, linearly interpolated)
    and the first damped station with its eigenvalue (l0 units). At fixed frequency the
    second-mode alpha changes slowly with x, so each step reuses the previous eigenvalue
    as its guess.
    """
    omega = 2 * np.pi * f_hz * mf.l0 / mf.edge.U
    x, a = x_seed, alpha_seed
    x_min = x_seed * 0.05 if x_min is None else x_min
    xp = ap = None
    while x > x_min:
        a, _ = local_problem(build_station(mf, x, omega, cfg, **kw)).nearest(a)
        if a.imag > 0:
            if xp is None:
                raise RuntimeError("mode is damped at x_seed")
            xI = x + (xp - x) * a.imag / (a.imag - ap.imag)
            return xI, x, a
        xp, ap = x, a
        x *= step
    raise RuntimeError("no branch I found above x_min")
