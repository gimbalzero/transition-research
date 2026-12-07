"""Linear parabolised stability equations (PSE) for a compressible, nonparallel boundary layer
on a sharp cone (or flat plate), marched with implicit Euler.

Ansatz (Herbert 1997, Annu. Rev. Fluid Mech. 29; Chang, Malik, Erlebacher & Hussaini 1991,
AIAA 91-1636; Bertolotti, Herbert & Spalart 1992, JFM 242):
    q'(x, y, z, t) = qhat(x, y) exp(i int alpha dx + i beta z - i omega t),
with the mean flow U(x, y), V(x, y), T(x, y) (see cone_meanflow). The operator is derived
symbolically from the same compressible Navier-Stokes equations as lst.py (ideal gas, Stokes
hypothesis, constant Pr, pressure-velocity-temperature unknowns), now written in the
body-fitted axisymmetric system (x along a generator, y normal, phi azimuthal; metric
h_phi = r = x sin(theta_c) + y cos(theta_c)). The transverse-curvature terms are the
1/r terms of the divergence, the stress divergence and the convective acceleration of
cylindrical coordinates rotated into the (x, y) plane; they are switched by kap = 0/1.

Parabolisation: keep qhat, qhat_y, qhat_yy and qhat_x; drop qhat_xx, qhat_xy and d alpha/dx
(all O(1/Re^2) for a slowly varying shape function). Every mean-flow term the linearisation
produces is kept, including V and the x-derivatives.

Curvature terms are exact for axisymmetric disturbances (beta = 0, i.e. azimuthal number
n = 0, which includes the planar second mode). For beta != 0 with curvature the x-variation
of beta = n/r would be needed; that case raises instead of being approximated.

Marching stability: the x-momentum pressure gradient dqhat_p/dx makes the implicit-Euler march
ill-posed for dx < 1/|alpha_r| (Li & Malik 1996, Theor. Comput. Fluid Dyn. 8). Two options:
keep the term and respect dx > 1/|alpha_r| (default; violations are counted and reported),
or drop it (dpdx=False, Li & Malik's stabilisation, no step limit). On the Schuabb cone the
two differ by ~0.05 in extrapolated peak N (validation/schuabb_pse_convergence.py).

Normalisation: int qhat^H dqhat/dx dy = 0 (dx at fixed y), enforced by the iterative update
alpha <- alpha - i int qhat^H qhat_x dy / int |qhat|^2 dy.

The wall-normal grid is the Malik-mapped Chebyshev grid of lst.py in eta = y / L(x), so it
grows with the boundary layer. The x-difference is taken at fixed y: the previous station's
qhat is interpolated spectrally (barycentric, in the mapped coordinate) onto the current
station's physical points; above the previous y_max it is held at its top value (all
components are ~0 there). The alternative, storing qhat at fixed eta and adding
-(y dlnL/dx) d/dy to the qhat_x term, is exact but acts as inflow through the top boundary
and supports a spurious, fast-growing PSE mode trapped at y_max (found in development).
"""
from __future__ import annotations

import functools
from dataclasses import dataclass, field

import numpy as np
import scipy.linalg as sla
import sympy as sp

from . import lst

VARS = lst.VARS
KINDS = ("q", "q_y", "q_yy", "q_x")
FIELDS = ["U", "V", "T", "M0", "MT"]
PARAMS = ["beta", "omega", "Re", "Ma", "Pr", "gamma", "s", "c", "kap", "r"]


def equations(vel, p, Tt, mu, X, t, k, s, c, Re, Ma, Pr, ga):
    """Compressible Navier-Stokes residuals (continuity, x-, y-, phi-momentum, energy) in the
    body-fitted axisymmetric system. X = (x, y, z) with z the azimuthal arc length (fields are
    taken independent of it except through the Fourier factor, i.e. n = 0 when k != 0);
    k = 1/r (0 gives Cartesian), (s, c) = (dr/dx, dr/dy). The 1/r terms are those of
    cylindrical coordinates rotated into the (x, y) plane: grad e_phi = -e_r / r along phi,
    e_r = s e_x + c e_y, and (1/r) d(r A)/dx = dA/dx + s A / r."""
    x, y, z = X
    rho = ga * Ma**2 * p / Tt
    # velocity gradient (nabla u)_ij = d u_i / d x_j in the orthonormal (x, y, phi) basis
    Lg = [[sp.diff(vel[i], X[j]) for j in range(3)] for i in range(3)]
    Lg[0][2] -= k * s * vel[2]
    Lg[1][2] -= k * c * vel[2]
    Lg[2][2] += k * (s * vel[0] + c * vel[1])
    div = Lg[0][0] + Lg[1][1] + Lg[2][2]
    tau = [[mu * (Lg[i][j] + Lg[j][i]) - (sp.Rational(2, 3) * mu * div if i == j else 0)
            for j in range(3)] for i in range(3)]

    def divtau(i):
        d = sum(sp.diff(tau[i][j], X[j]) for j in range(3)) + k * (s * tau[i][0] + c * tau[i][1])
        return d + (-k * s * tau[2][2], -k * c * tau[2][2], k * (s * tau[2][0] + c * tau[2][1]))[i]

    D = lambda q: sp.diff(q, t) + sum(vel[j] * sp.diff(q, X[j]) for j in range(3))
    eqs = [sp.diff(rho, t) + sum(sp.diff(rho * vel[j], X[j]) for j in range(3))
           + k * rho * (s * vel[0] + c * vel[1])]
    for i in range(3):
        eqs.append(rho * (sp.diff(vel[i], t) + sum(Lg[i][j] * vel[j] for j in range(3)))
                   + sp.diff(p, X[i]) - divtau(i) / Re)
    Phi = sum(tau[i][j] * Lg[i][j] for i in range(3) for j in range(3))
    heat = sum(sp.diff(mu * sp.diff(Tt, X[j]), X[j]) for j in range(3)) \
        + k * mu * (s * sp.diff(Tt, x) + c * sp.diff(Tt, y))
    eqs.append(rho * D(Tt) - (ga - 1) * Ma**2 * D(p) - heat / (Re * Pr) - (ga - 1) * Ma**2 * Phi / Re)
    return eqs


@functools.lru_cache(maxsize=1)
def pse_coefficients():
    """Return (coef, mean_names): coef[eq][var][kind] is a numpy function of
    (mean..., params..., alpha) multiplying d^kind qhat_var in equation eq, or None."""
    x, y, z, t = sp.symbols("x y z t", real=True)
    al, be, om = sp.symbols("alpha beta omega")
    Re, Ma, Pr, ga = sp.symbols("Re Ma Pr gamma", positive=True)
    s, c, kap, rr = sp.symbols("s c kap r", real=True)
    eps = sp.Symbol("eps")
    Th = sp.Function("Th")(x)
    Rf = sp.Function("R")(x, y)
    mf = {n: sp.Function(n)(x, y) for n in FIELDS}
    h = {n: sp.Function(n + "h")(x, y) for n in VARS}
    E = sp.exp(sp.I * (Th + be * z - om * t))
    p = 1 / (ga * Ma**2) + eps * h["p"] * E
    vel = [mf["U"] + eps * h["u"] * E, mf["V"] + eps * h["v"] * E, eps * h["w"] * E]
    Tt = mf["T"] + eps * h["th"] * E
    mu = mf["M0"] + eps * mf["MT"] * h["th"] * E
    eqs = equations(vel, p, Tt, mu, (x, y, z), t, kap / Rf, s, c, Re, Ma, Pr, ga)

    qsym = {(n, kd): sp.Symbol(f"{n}_{kd}") for n in VARS for kd in KINDS}
    mean_syms = {}

    def msym(name):
        if name not in mean_syms:
            mean_syms[name] = sp.Symbol(name)
        return mean_syms[name]

    coef = []
    for eq in eqs:
        lin = sp.expand(sp.diff(eq, eps).subs(eps, 0) * sp.exp(-sp.I * (Th + be * z - om * t)))
        lin = sp.powsimp(lin, combine="exp")
        rep = {}
        for d in lin.atoms(sp.Derivative):
            f, cnt = d.expr, dict(d.variable_count)
            cx, cy = cnt.get(x, 0), cnt.get(y, 0)
            if f == Th:
                rep[d] = al if cx == 1 else 0          # d alpha/dx dropped
            elif f == Rf:
                rep[d] = {(1, 0): s, (0, 1): c}.get((cx, cy), 0)
            elif f in h.values():
                n = [m for m in VARS if h[m] == f][0]
                key = {(0, 1): "q_y", (0, 2): "q_yy", (1, 0): "q_x"}.get((cx, cy))
                rep[d] = qsym[(n, key)] if key else 0  # qhat_xx, qhat_xy dropped
            else:
                n = [m for m in FIELDS if mf[m] == f][0]
                rep[d] = msym(n + "x" * cx + "y" * cy)
        lin = lin.xreplace(rep)
        lin = lin.xreplace({**{h[n]: qsym[(n, "q")] for n in VARS},
                            **{mf[n]: msym(n) for n in FIELDS}, Rf: rr, Th: sp.Symbol("Th")})
        lin = sp.expand(lin)
        assert not (lin.has(x) or lin.has(y) or lin.has(z) or lin.has(t) or lin.has(sp.Symbol("Th")))
        coef.append(lin)
    names = sorted(mean_syms)
    bad = [n for n in names if n.startswith("M0") and len(n) > 3 or n.startswith("MT") and len(n) > 3]
    assert not bad, f"unexpected second derivatives of viscosity: {bad}"
    args = [mean_syms[n] for n in names] + [be, om, Re, Ma, Pr, ga, s, c, kap, rr, al]
    out = []
    for lin in coef:
        row, rest = [], lin
        for n in VARS:
            per = []
            for kd in KINDS:
                cf = lin.coeff(qsym[(n, kd)])
                rest -= cf * qsym[(n, kd)]
                per.append(sp.lambdify(args, cf, "numpy") if cf != 0 else None)
            row.append(per)
        assert sp.expand(rest) == 0
        out.append(row)
    return out, names


def viscosity_fields(gas, Te, F):
    """Add M0 = mu/mu_e, MT = dmu/dT (scaled) and their x, y derivatives to mean dict F."""
    T = F["T"]
    mue = float(gas.mu(Te))
    MT = gas.dmu_dT(T * Te) * Te / mue
    MTT = gas.d2mu_dT2(T * Te) * Te**2 / mue
    F = dict(F)
    F.update(M0=gas.mu(T * Te) / mue, MT=MT, M0x=MT * F["Tx"], M0y=MT * F["Ty"],
             MTx=MTT * F["Tx"], MTy=MTT * F["Ty"])
    return F


@dataclass
class PSEOptions:
    curvature: bool = True        # transverse-curvature (axisymmetric metric) terms
    dpdx: bool = True             # keep dp/dx in x-momentum (then need dx > 1/|alpha_r|)
    beta: float = 0.0             # spanwise wavenumber (lref units); planar only
    N: int = 100                  # Chebyshev points
    ymax_factor: float = 15.0     # domain height / y99 (in eta)
    yi_factor: float = 1.0
    tol: float = 1e-9             # alpha iteration tolerance (lref units, relative)
    maxit: int = 40


class Station:
    """Discretised PSE operator at one x station: L(alpha) qhat + B(alpha) qhat_x = 0."""

    def __init__(self, mf, x: float, omega: float, opts: PSEOptions, grid_eta):
        if opts.curvature and opts.beta != 0.0:
            raise NotImplementedError("curvature terms are implemented for axisymmetric (beta = 0) modes")
        self.x, self.opts, self.mf = x, opts, mf
        Lt = mf.L(x) / mf.lref
        self.Lt = Lt
        n = grid_eta.y.size
        self.n = n
        self.y = grid_eta.y * Lt
        self.D = [np.eye(n), grid_eta.D1 / Lt, grid_eta.D2 / Lt**2]
        F = viscosity_fields(mf.profile.gas, mf.profile.Te, mf.fields(x, grid_eta.y))
        s, c = mf.sin_cos
        gas = mf.profile.gas
        coef, names = pse_coefficients()
        self._coef = coef
        self._margs = [F[nm] for nm in names] + [opts.beta, omega, mf.Re, mf.profile.Me, gas.Pr,
                                                  gas.gamma, s, c, 1.0 if opts.curvature else 0.0, F["r"]]
        self.F = F
        # Clenshaw-Curtis weights mapped to y
        self.w = _cc_weights(grid_eta) * Lt

    def matrices(self, alpha):
        n = self.n
        Lm = np.zeros((5 * n, 5 * n), complex)
        Bm = np.zeros((5 * n, 5 * n), complex)
        args = self._margs + [alpha]
        for e in range(5):
            for q in range(5):
                blk = slice(e * n, (e + 1) * n), slice(q * n, (q + 1) * n)
                for kd in range(3):
                    fn = self._coef[e][q][kd]
                    if fn is not None:
                        cc = np.broadcast_to(np.asarray(fn(*args), complex), (n,))
                        Lm[blk] += cc[:, None] * self.D[kd]
                fn = self._coef[e][q][3]
                if fn is None or (not self.opts.dpdx and e == 1 and q == 0):
                    continue
                cc = np.broadcast_to(np.asarray(fn(*args), complex), (n,))
                Bm[blk] += np.diag(cc)
        # Dirichlet u, v, w, T = 0 at wall (index n-1) and far field (index 0)
        for e in (1, 2, 3, 4):
            for j in (0, n - 1):
                row = e * n + j
                Lm[row, :] = 0
                Bm[row, :] = 0
                Lm[row, row] = 1.0
        return Lm, Bm

    def inner(self, a, b):
        n = self.n
        return np.sum(self.w * np.sum(np.conj(a.reshape(5, n)) * b.reshape(5, n), axis=0))


def interp_matrix(grid, ratio):
    """Matrix taking values on the eta grid to points eta_j * ratio (barycentric interpolation
    in the Chebyshev variable xi of the Malik map y = a (1 + xi) / (b - xi)); points above the
    grid top are clipped to it."""
    N = grid.y.size - 1
    xi = np.cos(np.pi * np.arange(N + 1) / N)
    ymax = grid.y[0]
    y0 = grid.y[N // 2] if N % 2 == 0 else np.interp(0.0, xi[::-1], grid.y[::-1])
    b = ymax / (ymax - 2 * y0)          # from y(0) = a / b and y(1) = 2 a / (b - 1)
    a = y0 * b
    yt = np.minimum(grid.y * ratio, ymax)
    xt = (yt * b - a) / (a + yt)
    w = (-1.0) ** np.arange(N + 1)
    w[[0, -1]] *= 0.5
    d = xt[:, None] - xi[None, :]
    exact = np.abs(d) < 1e-14
    d[exact] = 1.0
    P = w[None, :] / d
    P /= P.sum(axis=1, keepdims=True)
    rows = exact.any(axis=1)
    P[rows] = exact[rows].astype(float)
    return P


def _cc_weights(grid):
    """Clenshaw-Curtis weights on the mapped Chebyshev grid (descending xi), times dy/dxi."""
    N = grid.y.size - 1
    th = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    v = np.ones(N - 1)
    if N % 2 == 0:
        w[0] = w[N] = 1.0 / (N**2 - 1)
        for k in range(1, N // 2):
            v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k**2 - 1)
        v -= np.cos(N * th[1:-1]) / (N**2 - 1)
    else:
        w[0] = w[N] = 1.0 / N**2
        for k in range(1, (N - 1) // 2 + 1):
            v -= 2 * np.cos(2 * k * th[1:-1]) / (4 * k**2 - 1)
    w[1:-1] = 2 * v / N
    # dy/dxi from the derivative matrix: D1 = Dxi / (dy/dxi) -> dy/dxi = Dxi y / (D1 y) ... use
    # D1 applied to xi(y): dxi/dy = D1 xi.
    xi = np.cos(th)
    dxi_dy = grid.D1 @ xi
    return w / np.abs(dxi_dy)


@dataclass
class March:
    f: float
    x: np.ndarray                  # m
    alpha: np.ndarray              # 1/m
    q: list = field(repr=False)    # shape functions per station
    y: list = field(repr=False)    # wall-normal grids (m)
    amp: dict = field(default_factory=dict)   # amplitude measures per station
    iters: np.ndarray = None
    warnings: list = field(default_factory=list)
    n_dx_violations: int = 0

    def N(self, measure="pw", from_min=True):
        """N(x) = int -alpha_i dx + ln(A(x)/A(x0)) for amplitude measure A. With from_min, N is
        counted from the minimum amplitude upstream of the peak. That minimum can
        track the inlet used to initialise the march, so check inlet sensitivity
        before interpreting it as a lower neutral point."""
        from scipy.integrate import cumulative_trapezoid
        A = np.asarray(self.amp[measure])
        Nv = cumulative_trapezoid(-self.alpha.imag, self.x, initial=0.0) + np.log(A / A[0])
        if from_min:
            Nv = Nv - np.min(Nv[: int(np.argmax(Nv)) + 1])
        return Nv

    def peak(self, measure="pw", from_min=True):
        Nv = self.N(measure, from_min)
        i = int(np.argmax(Nv))
        return float(Nv[i]), float(self.x[i])


def amplitudes(st: Station, q):
    """Wall pressure, max |u| and a kinetic-energy norm sqrt(int rho (|u|^2+|v|^2+|w|^2) dy)."""
    n = st.n
    Q = q.reshape(5, n)
    rho = 1.0 / st.F["T"]
    e = np.sum(st.w * rho * (abs(Q[1]) ** 2 + abs(Q[2]) ** 2 + abs(Q[3]) ** 2))
    return dict(pw=abs(Q[0, n - 1]), umax=float(np.max(abs(Q[1]))), energy=float(np.sqrt(e)))


def lst_start(mf, f: float, x0: float, alpha_guess_L: complex, opts: PSEOptions):
    """LST eigenpair at x0 on the PSE grid. alpha_guess_L is in local-L units (as lst.py).
    Returns alpha in lref units and the eigenfunction."""
    L = mf.L(x0)
    R = mf.edge.U * L / mf.edge.nu
    om = 2 * np.pi * f * L / mf.edge.U
    P = lst.build(mf.profile, R, om, opts.beta * L / mf.lref, N=opts.N,
                  ymax_factor=opts.ymax_factor, yi_factor=opts.yi_factor)
    aL, v = P.nearest(alpha_guess_L)
    return aL * mf.lref / L, v, P.grid


def march(mf, f: float, xs, alpha0: complex, q0, grid_eta, opts: PSEOptions = PSEOptions(),
          stop_N_drop: float | None = 2.0, log=None) -> March:
    """March from xs[0] (m) along xs with implicit Euler. alpha0 in lref units."""
    xs = np.asarray(xs, float)
    om = 2 * np.pi * f * mf.lref / mf.edge.U
    st = Station(mf, xs[0], om, opts, grid_eta)
    q = np.asarray(q0, complex)
    q = q / amplitudes(st, q)["pw"]
    Lt_prev = st.Lt
    alphas, qs, ys, its = [alpha0], [q], [st.y * mf.lref], [0]
    amp = {k: [v] for k, v in amplitudes(st, q).items()}
    out = March(f, xs, None, qs, ys)
    al = alpha0
    Nrun, Nmax = 0.0, 0.0
    for i in range(1, xs.size):
        dx = (xs[i] - xs[i - 1]) / mf.lref
        st = Station(mf, xs[i], om, opts, grid_eta)
        if opts.dpdx and dx * abs(al.real) < 1.0:
            if not out.n_dx_violations:
                out.warnings.append(f"x={xs[i]:.4f}: dx*alpha_r = {dx * abs(al.real):.2f} < 1 with dp/dx kept"
                                    " (further violations counted in n_dx_violations)")
            out.n_dx_violations += 1
        Pi = interp_matrix(grid_eta, st.Lt / Lt_prev)
        qp = (qs[-1].reshape(5, st.n) @ Pi.T).ravel()      # previous qhat at the current y points
        Lt_prev = st.Lt
        rhs_mask = np.ones(5 * st.n)
        for e in (1, 2, 3, 4):
            rhs_mask[[e * st.n, e * st.n + st.n - 1]] = 0
        guess = al if i < 2 else al + (al - alphas[-2]) * dx / ((xs[i - 1] - xs[i - 2]) / mf.lref)
        al = guess
        for it in range(opts.maxit):
            Lm, Bm = st.matrices(al)
            A = Lm + Bm / dx
            b = (Bm @ qp) / dx * rhs_mask
            q = sla.solve(A, b)
            qx = (q - qp) / dx
            dal = -1j * st.inner(q, qx) / st.inner(q, q)
            al = al + dal
            if abs(dal) < opts.tol * abs(al):
                break
        else:
            out.warnings.append(f"x={xs[i]:.4f}: alpha iteration did not converge (|dalpha|={abs(dal):.1e})")
        alphas.append(al)
        qs.append(q)
        ys.append(st.y * mf.lref)
        its.append(it + 1)
        for k, v in amplitudes(st, q).items():
            amp[k].append(v)
        Nrun = np.trapezoid(-np.imag(alphas[-2:]), xs[i - 1:i + 1] / mf.lref) + Nrun
        Nnow = Nrun + np.log(amp["pw"][-1] / amp["pw"][0])
        Nmax = max(Nmax, Nnow)
        if log is not None and i % 25 == 0:
            log(f"  x={xs[i]:.4f} alpha={al / mf.lref:.2f}/m N_pw={Nnow:.3f} it={it + 1}")
        if stop_N_drop is not None and Nmax - Nnow > stop_N_drop:
            break
    m = len(alphas)
    out.x = xs[:m]
    out.alpha = np.array(alphas) / mf.lref
    out.amp = {k: np.array(v) for k, v in amp.items()}
    out.iters = np.array(its)
    return out
