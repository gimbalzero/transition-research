"""Turbulence-model host for the 3D time-accurate solver (stage 2): flow3d with a k-omega stress model.

Behind an option: RansParams(model="laminar") (the default) runs exactly the stage-1 solver (the laminar path calls
flow3d.Solver._nonlinear unchanged; with nu_imp = 0 every array operation is the stage-1 one). Nothing in flow3d.py
is changed.

Equations (the 2D-3C model of rolls.Problem.residual in full 3D, all nine gradient components, x-derivatives included)
--------------------------------------------------------------------------------------------------------------------
A_ij = d u_i / d x_j,  b = rolls.b_model(model, A, om, c_qcr)  ('boussinesq' C0, 'qcr' C1 with c = 0.3, 'rdt2' D81),
R = 2 k (b + I/3),  nu_t = k / om,  P = -R:A,
    du_i/dt + (u.grad) u_i = -dp/dx_i + nu lap u_i - d_j R_ij
    dk/dt  + u.grad k  = P - beta* k om + div((nu + sigma* nu_t) grad k)
    dom/dt + u.grad om = -2 alpha om b:A - beta om^2 + div((nu + sigma nu_t) grad om)        (sigma_d = 0)
pi-only closure (CLOS of validation/turbmom_rolls_base_check.py): alpha = 1/2, beta = beta* = 1/pi^2, sigma = sigma* = 1.
Walls: k = 0; om fixed at the wall node and at the first node off each wall to 6 nu / (beta y1^2), y1 the distance of
the first Gauss-Lobatto point from the wall (y1 = 1 - cos(pi/N)).
Units: h = 1, u_tau = 1, nu = 1/Re_tau (channel: Px = 1; Couette: walls at +-Uw).

The omega wall rule on Chebyshev nodes
--------------------------------------
Near a smooth wall k -> 0 and the om equation reduces to nu om'' = beta om^2, whose solution is om = 6 nu/(beta d^2)
(d the wall distance; Wilcox 1988, AIAA J 26, 1299; Wilcox 2006, Turbulence Modeling for CFD, 3rd ed.). komega.solve
and rolls.Problem fix om at the wall node and the first node to 6 nu/(beta y1^2); the wall-node value is used by
neither (k = 0 there, its row is replaced, and it enters no stencil of a dynamic node), so the rule is: om at the first
node off the wall takes the asymptotic value, and the singular point is removed from the unknowns.
On Chebyshev nodes the same rule needs one more step, because every derivative is global: om itself (a 1/d^2 spike
of 10^5 - 10^6 at the first node) cannot be represented by the interpolating polynomial, whose oscillation reaches
every node (tried: the first step already gave om < 0 at alternate nodes across the whole gap). The om equation is
therefore advanced for Lam = m om, m = (1 - y^2)^2 = d^2 (2 - d)^2, which is smooth: near the wall
Lam = (6 nu/beta)(2 - d)^2 (1 + O(d^2)) (the homogeneous corrections of the near-wall balance go like d^6), in the log
layer Lam ~ d. All y-derivatives of om are taken through Lam:
    d_y om = (Lam' - r1 Lam)/m,   d_y^2 om = (Lam'' - 2 r1 Lam' + (2 r1^2 - r2) Lam)/m,   r1 = m'/m, r2 = m''/m,
which is exact for any Lam (no approximation is added; R3 of the check verifies these terms to 1e-9).
Wall rows: Lam = m(y1) * 6 nu/(beta y1^2) at the first node off each wall (exactly the komega rule, om = 6 nu/(beta
y1^2) there) and Lam = 24 nu/beta at the wall node, the d -> 0 limit of m * 6 nu/(beta d^2) (the placeholder that is
smooth in Lam; the stored om at the wall node is set to the rule value 6 nu/(beta y1^2) and is never used, k = 0).
On Gauss-Lobatto nodes y1 = 1 - cos(pi/N) ~ pi^2/(2 N^2), so y1+ falls like 1/N^2; the buffer layer needs
y1+ <~ 0.3 (N >= 128 at Re_tau 2000, N >= 160 at Re_tau 500; measured in R1 of the check by N-convergence and by the
residual of the total-stress balance).

Discretisation and time stepping (design)
-----------------------------------------
* Momentum: the force -div R is added to H = u x omega in spectral space (a subclass of flow3d.Solver overrides
  _nonlinear). Reason for not using the body_force hook: the hook only receives u, v, w, but R needs all nine
  gradients (formed in spectral space, where d/dx and d/dz are exact) and k, om; and the divergence is best taken in
  spectral space: R_ij is formed pointwise on the 3/2 (dealiased) grid, transformed (truncated to the retained
  modes), and f_i = -(i kx R_i1 + D R_i2 + i kz R_i3). Truncation and differentiation commute, so this is the exact
  derivative of the truncated stress, with fewer transforms than a physical-space force. The isotropic part 2k/3 I
  enters as a gradient and is removed exactly by the velocity-vorticity formulation (h_v, h_g are curls; the mean
  y-momentum is not solved), so only the deviatoric part acts.
* Eddy-viscosity stiffness (Douglas & Dupont 1970, SIAM J Numer Anal 7, 575): a constant nu_imp (RansParams.nu_imp)
  is added to the implicit operator and the same discrete operator nu_imp (D^2 - k^2) is subtracted in the explicit
  terms (on phi with its influence-matrix wall values, eta, U, W). The nu_imp part is implicit with backward-Euler
  weights per sub-step ((alpha_k + beta_k) on the new stage, see set_dt): with the Crank-Nicolson weights of SMR91
  the explicit remainder is unstable for 0 < nu_t/nu_imp < ~0.7 (tried: blow-up within 10 steps for any nu_imp);
  with backward-Euler weights it is stable for nu_t <~ 1.2 nu_imp (nu << nu_imp). alpha_k + beta_k = gamma_k + zeta_k,
  so the two parts cancel identically at a steady state: steady states do not depend on nu_imp (R2).
* k and om live in physical space on the 3/2 grid (ny, nzp, nxp): the positivity clip acts on the stored values (a
  spectral representation would re-introduce negative values through truncation). x and z derivatives of k and om are
  spectral on that grid (Nyquist mode dropped for first derivatives, kept for second derivatives); y derivatives by
  the Chebyshev matrices D, D2. Diffusion is written Gamma f'' + Gamma' f' in each direction (the same operator in
  the tendencies and in the implicit step); in x and z this damps the Nyquist mode of k and om, which the form
  d(Gamma df) with a zero Nyquist first derivative would leave undamped (a grid-scale k-om mode, seen in R4).
* k-om advance: once per RK3 step, after the momentum step (Lie splitting, first order in time), a linearised
  backward-Euler step, column-implicit per (x, z) column with dense Chebyshev matrices (batched LU):
    k  : (1/dt + beta* om + max(-p, 0)) k' - (G D2 + G' D) k' = k/dt + max(p, 0) k + E_k,      P = p k exactly,
    Lam: (1/dt + 2 beta Lam/m + max(-m Pw, 0)/Lam) Lam' - L_y Lam' = Lam/dt + beta Lam^2/m + max(m Pw, 0) + E_Lam,
  primes the new values, Gamma = nu + sigma nu_t lagged, L_y the y-operator above times m, Pw = -2 alpha om b:A,
  E = -u.grad + (x-z diffusion) explicit (velocities and gradients at t^{n+1}); destruction
  Newton-linearised (om^2 -> 2 om^n om - (om^n)^2), negative sources implicit, positive ones explicit, so the steady
  state solves the equations exactly. Reason: om at the second node is ~ om_wall/16 ~ 10^4 - 10^5 (u_tau/h); explicit
  or Crank-Nicolson destruction (amplification -> -1) would need dt < 1/(beta om); backward Euler is L-stable and
  keeps k, om positive for positive right-hand sides.
* Positivity: after each k-om step k <- max(k, 0), om <- max(om, om_floor); the nodes changed are counted
  (Solver.nclip_k, Solver.nclip_om).
* Checkpoint: save/load write v, phi, eta, U, W, k, om, t, step and the parameters (atomic replace); a resumed run is
  bit-identical (R5 of the check).
* Backend (Solver(p, backend=..., threads=...), or the environment variables TURBMOM_FLOW3D_BACKEND and
  TURBMOM_FLOW3D_THREADS; default "python", the reference path above, unchanged). "cpp" (flow3d_fast, C++ with OpenMP
  threads) does the column solves of the k-om step (the same system; fixed rows eliminated exactly, LU with partial
  pivoting per column), the stress model (rolls.b_model with R, b:A, P, pc in one pass) and, for nx = 1, skips the
  length-1 x transform (bit-identical). It agrees with "python" to round-off, its results do not depend on the number
  of threads, and resume from a checkpoint stays bit-identical (validation/turbmom_flow3d_rans_fast_check.py).
* Time step: with nu_imp >= max nu_t / 1.2 the 1D march is stable at dt = 0.05 (h/u_tau) at Re_tau 2000; in 3D the
  advective CFL of flow3d applies. Growth rates carry the first-order splitting error (R4: -0.23% at dt = 0.005).
"""
from __future__ import annotations

import ast
import os
from dataclasses import dataclass

import numpy as np

from . import flow3d as F
from .flow3d import _apply
from .rolls import QCR_FLOOR, b_model

PI = np.pi
MODELS = ("laminar", "boussinesq", "qcr", "rdt2")
I3 = np.eye(3)


@dataclass
class RansParams(F.Params):
    model: str = "laminar"           # "laminar" (stage 1, default) or a rolls.b_model name
    c_qcr: float | None = None       # QCR coefficient (model "qcr"; C1 uses 0.3)
    nu_imp: float = 0.0              # Douglas-Dupont implicit viscosity (numerical; steady states independent of it)
    alpha: float = 0.5               # pi-only k-omega closure (chosen, CLOS of turbmom_rolls_base_check)
    beta: float = 1.0 / PI**2
    beta_s: float = 1.0 / PI**2
    sigma: float = 1.0
    sigma_s: float = 1.0
    om_floor: float = 1e-10          # positivity floor for om (numerical; every use is counted)
    hz_imp: bool = False             # Douglas-Dupont in x-z for k and om (see komega_step); default off
    hz_row: bool = False             # the same with a row-wise width a(y) = dt max_{x,z} Gamma(y) (see _hz); default off


@dataclass
class RState(F.State):
    k: np.ndarray | None = None      # (ny, nzp, nxp) physical, dealiased grid
    om: np.ndarray | None = None

    def arrays(self):
        d = super().arrays()
        if self.k is not None:
            d["k"] = self.k
            d["om"] = self.om
        return d

    def copy(self):
        return RState(self.v.copy(), self.phi.copy(), self.eta.copy(), self.U.copy(), self.W.copy(), self.t,
                      self.step, dict(self.meta), None if self.k is None else self.k.copy(),
                      None if self.om is None else self.om.copy())


def save(state, path):
    """Atomic checkpoint (temporary file in the same directory, then os.replace), k and om included."""
    path = os.fspath(path)
    tmp = path + ".tmp"
    meta = np.array(repr(sorted(state.meta.items())))
    extra = {} if getattr(state, "k", None) is None else dict(k=state.k, om=state.om)
    with open(tmp, "wb") as f:
        np.savez(f, v=state.v, phi=state.phi, eta=state.eta, U=state.U, W=state.W,
                 t=np.array(state.t, dtype=np.float64), step=np.array(state.step, dtype=np.int64), meta=meta, **extra)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def load(path):
    with np.load(os.fspath(path), allow_pickle=False) as d:
        meta = dict(ast.literal_eval(str(d["meta"])))
        k = d["k"].copy() if "k" in d.files else None
        om = d["om"].copy() if "om" in d.files else None
        return RState(d["v"].copy(), d["phi"].copy(), d["eta"].copy(), d["U"].copy(), d["W"].copy(),
                      float(d["t"]), int(d["step"]), meta, k, om)


class Solver(F.Solver):
    """flow3d.Solver with a k-omega stress-model host. RansParams.model = 'laminar' gives the stage-1 solver."""

    COL_CHUNK = 256                  # columns per batched dense solve (memory only; results independent of it)

    def __init__(self, p: RansParams, body_force=None, backend=None, threads=None):
        if p.model not in MODELS:
            raise ValueError(f"model must be one of {MODELS}")
        if p.hz_imp and p.hz_row:
            raise ValueError("hz_imp and hz_row are alternatives; set at most one")
        # backend (not a RansParams field, so states and checkpoints carry the same meta on either backend):
        # "python" (default, the reference path) or "cpp" (flow3d_fast: the column solves and the stress model in C++
        # with OpenMP threads; agrees with "python" to round-off, validation/turbmom_flow3d_rans_fast_check.py).
        # Also set by the environment (TURBMOM_FLOW3D_BACKEND, TURBMOM_FLOW3D_THREADS) for drivers that build the
        # solver themselves. Results do not depend on the number of threads.
        backend = backend or os.environ.get("TURBMOM_FLOW3D_BACKEND", "python")
        if backend not in ("python", "cpp"):
            raise ValueError("backend must be 'python' or 'cpp'")
        self.backend = backend
        self.threads = int(threads or os.environ.get("TURBMOM_FLOW3D_THREADS", "1"))
        if backend == "cpp":
            from . import flow3d_fast
            self._ff = flow3d_fast
            self._ff.lib()
        super().__init__(p, body_force)
        self.nu_mol = 1.0 / p.Re
        self.turb = p.model != "laminar"
        if p.nu_imp != 0.0:
            self.nu = self.nu_mol + p.nu_imp           # semi-discrete viscosity (make_consistent); see set_dt
            self.set_dt(p.dt)
        N = self.N
        self.y1 = float(1.0 - self.y[1])
        self.om_wall = 6.0 * self.nu_mol / (p.beta * self.y1**2)
        self.om_rows = np.array([0, 1, N - 1, N])
        self.k_rows = np.array([0, N])
        kxp = 2 * PI / p.Lx * np.arange(self.nxp // 2 + 1)
        if self.nxp > 1 and self.nxp % 2 == 0:
            kxp[-1] = 0.0
        kzp = 2 * PI / p.Lz * np.fft.fftfreq(self.nzp, d=1.0 / self.nzp)
        if self.nzp > 1 and self.nzp % 2 == 0:
            kzp[self.nzp // 2] = 0.0
        self.kxp, self.kzp = kxp, kzp
        # second derivatives keep the Nyquist mode (-k_N^2): the x-z diffusion is Gamma f_xx + Gamma_x f_x (+ z), so
        # no grid-scale mode of k or om is left undamped (with d_x(Gamma d_x f) and the Nyquist first derivative zero
        # it would be: tried, a round-off-seeded odd-even mode in z decaying only by the k-om relaxation)
        self.kxp2 = (2 * PI / p.Lx * np.arange(self.nxp // 2 + 1)) ** 2
        self.kzp2 = (2 * PI / p.Lz * np.fft.fftfreq(self.nzp, d=1.0 / self.nzp)) ** 2
        self.nclip_k = 0
        self.nclip_om = 0
        # om singularity factor m = (1 - y^2)^2 = d^2 (2 - d)^2 (d: distance to either wall), r1 = m'/m, r2 = m''/m
        y = self.y
        self.m = (1.0 - y**2) ** 2
        self.im = np.zeros_like(y); self.im[1:-1] = 1.0 / self.m[1:-1]
        self.r1 = np.zeros_like(y); self.r1[1:-1] = -4.0 * y[1:-1] / (1.0 - y[1:-1] ** 2)
        self.r2 = np.zeros_like(y); self.r2[1:-1] = (12.0 * y[1:-1] ** 2 - 4.0) / self.m[1:-1]
        self.lam_wall = 4.0 * 6.0 * self.nu_mol / p.beta       # lim_{d->0} m * 6 nu/(beta d^2)
        self.lam_rows = np.array([self.lam_wall, self.m[1] * self.om_wall, self.m[N - 1] * self.om_wall,
                                  self.lam_wall])[None, :]

    def set_dt(self, dt):
        """As flow3d.Solver.set_dt, except that with nu_imp != 0 the implicit operator of sub-step k is
        beta_k dt nu (D^2 - k^2) (Crank-Nicolson, molecular) + (alpha_k + beta_k) dt nu_imp (D^2 - k^2) (backward
        Euler on the new stage, Douglas-Dupont part), and the explicit part alpha_k dt nu (D^2 - k^2). The SMR91
        Crank-Nicolson weights alone are not L-stable: with them the explicit remainder (nu_imp - nu_t) is unstable for
        0 < nu_t/nu_imp < ~0.7 (scalar amplification up to 4); with the backward-Euler weights the scheme is stable for
        nu_t <= ~1.2 nu_imp (nu << nu_imp). alpha_k + beta_k = gamma_k + zeta_k keeps steady states independent of
        nu_imp."""
        if self.p.nu_imp == 0.0 or not hasattr(self, "nu_mol"):
            return F.Solver.set_dt(self, dt)
        self.dt = float(dt)
        self.p.dt = self.dt
        nu, ni, lam, K2 = self.nu_mol, self.p.nu_imp, self.lam, self.K2
        self.H = []
        for k in range(3):
            b = F.RK_BETA[k] * dt * nu + (F.RK_ALPHA[k] + F.RK_BETA[k]) * dt * ni
            Hinv = 1.0 / (1.0 - b * (lam[:, None, None] - K2))
            shp = (self.N - 1, self.nkz, self.nkx)
            rp = np.broadcast_to((b * self.Bc0)[:, None, None], shp)
            rm = np.broadcast_to((b * self.BcN)[:, None, None], shp)
            php, phm = self._dsolve(rp, Hinv), self._dsolve(rm, Hinv)
            vp, vm = self._dsolve(php, self.Pinv), self._dsolve(phm, self.Pinv)
            d0, dN = self.D1[0, 1:-1], self.D1[-1, 1:-1]
            m00 = np.tensordot(d0, vp, 1); m01 = np.tensordot(d0, vm, 1)
            m10 = np.tensordot(dN, vp, 1); m11 = np.tensordot(dN, vm, 1)
            det = m00 * m11 - m01 * m10
            det[0, 0] = 1.0
            self.H.append(dict(b=b, a=F.RK_ALPHA[k] * dt * nu, Hinv=Hinv, HPinv=Hinv * self.Pinv,
                               php=php, phm=phm, vp=vp, vm=vm,
                               i00=m11 / det, i01=-m01 / det, i10=-m10 / det, i11=m00 / det))

    # ------------------------------------------------------------------------------------------------- helpers
    def laminar_U(self):
        nu = self.nu_mol
        y = self.y
        if self.shear:
            return self.p.tau_w / nu * y
        if self.p.flow == "couette":
            return self.p.Uw * y + 0.5 * self.Px / nu * (1 - y**2)
        return 0.5 * self.Px / nu * (1 - y**2)

    def wall_shear(self, s):
        """Mean wall shear; tau = nu dU/dy (nu_t = 0 at the walls since k = 0)."""
        d = super().wall_shear(s)
        nu = self.nu_mol
        d["tau_lower"] = nu * d["dUdy_lower"]
        d["tau_upper"] = nu * d["dUdy_upper"]
        return d

    def set_Uw(self, s, Uw):
        """Change the Couette wall speed (used by a secant on the mean wall shear)."""
        self.p.Uw = float(Uw)
        self.Ubc = (self.p.Uw, -self.p.Uw)
        s.U[0], s.U[-1] = self.Ubc

    def to_physical(self, Xh):
        """As flow3d.Solver.to_physical; backend "cpp" with nx = 1 skips the length-1 x transform (irfft of one mode
        with norm="forward" is its real part: bit-identical, and it cost more than the z transform)."""
        if self.backend != "cpp" or self.nxp != 1:
            return F.Solver.to_physical(self, Xh)
        P = np.zeros((Xh.shape[0], self.nzp, 1), complex)
        P[:, self.zidx, :] = Xh
        return np.fft.ifft(P, axis=1, norm="forward").real.copy()

    def to_spectral(self, X):
        """As flow3d.Solver.to_spectral; backend "cpp" with nx = 1 skips the length-1 x transform (bit-identical)."""
        if self.backend != "cpp" or self.nxp != 1:
            return F.Solver.to_spectral(self, X)
        R = np.fft.fft(X.astype(complex), axis=1, norm="forward")[:, self.zidx, :]
        return self._hermitian(R)

    def ddx(self, f):
        if self.nxp == 1:
            return np.zeros_like(f)
        return np.fft.irfft(np.fft.rfft(f, axis=2) * (1j * self.kxp), n=self.nxp, axis=2)

    def ddz(self, f):
        if self.nzp == 1:
            return np.zeros_like(f)
        return np.fft.ifft(np.fft.fft(f, axis=1) * (1j * self.kzp)[None, :, None], axis=1).real

    def ddxx(self, f):
        if self.nxp == 1:
            return np.zeros_like(f)
        return np.fft.irfft(np.fft.rfft(f, axis=2) * (-self.kxp2), n=self.nxp, axis=2)

    def ddzz(self, f):
        if self.nzp == 1:
            return np.zeros_like(f)
        return np.fft.ifft(np.fft.fft(f, axis=1) * (-self.kzp2)[None, :, None], axis=1).real

    def _dxz(self, G, f, fx, fz):
        """x-z diffusion Gamma (f_xx + f_zz) + Gamma_x f_x + Gamma_z f_z."""
        if self.nxp == 1 and self.nzp == 1:
            return np.zeros_like(f)
        return G * (self.ddxx(f) + self.ddzz(f)) + self.ddx(G) * fx + self.ddz(G) * fz

    def ddy(self, f):
        return _apply(self.D1, f)

    def _pshape(self):
        return (self.p.ny, self.nzp, self.nxp)

    def _kw_fields(self, k, om):
        sh = self._pshape()
        k = np.broadcast_to(np.asarray(k, float).reshape((-1, 1, 1)) if np.ndim(k) == 1 else np.asarray(k, float),
                            sh).copy()
        om = np.broadcast_to(np.asarray(om, float).reshape((-1, 1, 1)) if np.ndim(om) == 1 else np.asarray(om, float),
                             sh).copy()
        k[self.k_rows] = 0.0
        om[self.om_rows] = self.om_wall
        return k, om

    def state_from_modes(self, vh=None, etah=None, U=None, W=None, t=0.0, consistent=True, k=None, om=None,
                         apply_bc=True):
        st = F.Solver.state_from_modes(self, vh, etah, U, W, t, consistent=False)
        rs = RState(st.v, st.phi, st.eta, st.U, st.W, st.t, st.step, st.meta)
        if self.turb:
            if k is None or om is None:
                raise ValueError("a turbulence model needs k and om")
            if apply_bc:
                rs.k, rs.om = self._kw_fields(k, om)
            else:
                rs.k, rs.om = np.array(k, float), np.array(om, float)
        return self.make_consistent(rs) if consistent else rs

    def state_from_physical(self, u, v, w, t=0.0, k=None, om=None, consistent=True, apply_bc=True):
        uh, vh, wh = self.to_spectral(u), self.to_spectral(v), self.to_spectral(w)
        eta = 1j * self.KZ * uh - 1j * self.KX * wh
        return self.state_from_modes(vh, eta, uh[:, 0, 0].real, wh[:, 0, 0].real, t, consistent, k, om, apply_bc)

    # ------------------------------------------------------------------------------------------------- model
    def _stress(self, A, k, om):
        if self.backend == "cpp" and self.p.model in self._ff.MODEL_ID:
            o = self._ff.stress(self.p.model, A, om, k, self.p.c_qcr, QCR_FLOOR, ("R", "b"), self.threads)
            return o["R"], o["b"]
        b = b_model(self.p.model, A, om, self.p.c_qcr)
        return 2.0 * k[..., None, None] * (b + I3 / 3), b

    def gradients(self, s):
        """Spectral velocities, physical velocities and the physical gradient tensor A[..., i, j] = d u_i / d x_j
        on the dealiased grid."""
        uh, vh, wh = self.velocity_hat(s)
        A = np.empty(self._pshape() + (3, 3))
        for i, q in enumerate((uh, vh, wh)):
            A[..., i, 0] = self.to_physical(1j * self.KX * q)
            A[..., i, 1] = self.to_physical(_apply(self.D1, q))
            A[..., i, 2] = self.to_physical(1j * self.KZ * q)
        vel = (self.to_physical(uh), self.to_physical(vh), self.to_physical(wh))
        return (uh, vh, wh), vel, A

    def force_hat(self, R):
        """Spectral -div R from the physical stress R (..., 3, 3) (upper triangle used: R is symmetric)."""
        Rh = {}
        for i in range(3):
            for j in range(i, 3):
                Rh[i, j] = Rh[j, i] = self.to_spectral(np.ascontiguousarray(R[..., i, j]))
        return [-(1j * self.KX * Rh[i, 0] + _apply(self.D1, Rh[i, 1]) + 1j * self.KZ * Rh[i, 2]) for i in range(3)]

    def _dd(self, s, hv, hg, h1, h3):
        """Douglas-Dupont: subtract nu_imp times the implicit discrete operator from the explicit terms."""
        ni = self.p.nu_imp
        if ni == 0.0:
            return hv, hg, h1, h3
        K2 = self.K2
        hv = hv - ni * (_apply(self.D2[1:-1], s.phi) - K2 * s.phi[1:-1]) * self.mask
        hg = hg - ni * (_apply(self.D2[1:-1], s.eta) - K2 * s.eta[1:-1]) * self.mask
        h1 = h1 - ni * (self.D2[1:-1] @ s.U)
        h3 = h3 - ni * (self.D2[1:-1] @ s.W)
        return hv, hg, h1, h3

    def _nonlinear(self, s, t):
        if not self.turb:
            return self._dd(s, *F.Solver._nonlinear(self, s, t))
        (uh, vh, wh), (u, v, w), A = self.gradients(s)
        wx = A[..., 2, 1] - A[..., 1, 2]
        wy = A[..., 0, 2] - A[..., 2, 0]
        wz = A[..., 1, 0] - A[..., 0, 1]
        H1 = v * wz - w * wy
        H2 = w * wx - u * wz
        H3 = u * wy - v * wx
        if self.body_force is not None:
            f = self.body_force(u, v, w, t)
            for Hc, fc in zip((H1, H2, H3), f):
                if fc is not None:
                    Hc += fc
        H1, H2, H3 = self.to_spectral(H1), self.to_spectral(H2), self.to_spectral(H3)
        if self.p.Om != 0.0:
            H1 += 2 * self.p.Om * vh
            H2 -= 2 * self.p.Om * uh
        R, _ = self._stress(A, s.k, s.om)
        f1, f2, f3 = self.force_hat(R)
        H1 += f1; H2 += f2; H3 += f3
        hv = -_apply(self.D1, 1j * self.KX * H1 + 1j * self.KZ * H3) - self.K2 * H2
        hg = 1j * self.KZ * H1 - 1j * self.KX * H3
        hv *= self.mask; hg *= self.mask
        return self._dd(s, hv[1:-1], hg[1:-1], H1[1:-1, 0, 0].real + self.Px, H3[1:-1, 0, 0].real)

    def _lam(self, om, lam_wall):
        """Lam = m om, m = (1 - y^2)^2; the wall nodes carry lam_wall (None: m om itself, i.e. 0 for finite om)."""
        L = self.m[:, None, None] * om
        if lam_wall is not None:
            L[[0, self.N]] = lam_wall
        return L

    def kw_terms(self, s, vel, A, lam_wall="rule"):
        """Every term of the k and om equations at the collocation points of the dealiased grid (physical), in the
        form the k-om step uses. The om terms are formed from Lam = m om (see the module docstring); they are zero
        at the two wall nodes (fixed rows). lam_wall: "rule" (the solver: 24 nu/beta, the limit of m * 6 nu/(beta
        d^2)), or a number, or None (m om, for a smooth manufactured om that is finite at the walls)."""
        p = self.p
        k, om = s.k, s.om
        if self.backend == "cpp" and p.model in self._ff.MODEL_ID:
            o = self._ff.stress(p.model, A, om, k, p.c_qcr, QCR_FLOOR, ("R", "bA", "pc", "P"), self.threads)
            R, bA, P, pc = o["R"], o["bA"], o["P"], o["pc"]
        else:
            R, b = self._stress(A, k, om)
            bA = np.einsum("...ij,...ij->...", b, A)
            P = -np.einsum("...ij,...ij->...", R, A)
            pc = -2.0 * np.einsum("...ij,...ij->...", b + I3 / 3, A)    # P = pc k (R is linear in k)
        nut = k / om
        u, v, w = vel
        T = dict(R=R, P=P, pc=pc, Pw=-2.0 * p.alpha * om * bA, k_dest=-p.beta_s * k * om, om_dest=-p.beta * om**2,
                 nut=nut)
        # k: Gamma D2 k + Gamma' D k in y
        G = self.nu_mol + p.sigma_s * nut
        kx, ky, kz = self.ddx(k), self.ddy(k), self.ddz(k)
        T["k_G"], T["k_Gy"] = G, self.ddy(G)
        T["k_adv"] = -(u * kx + v * ky + w * kz)
        T["k_dxz"] = self._dxz(G, k, kx, kz)
        T["k_dyy"] = G * _apply(self.D2, k) + T["k_Gy"] * ky
        # om through Lam = m om: d_y om = (Lam' - r1 Lam)/m, d_y^2 om = (Lam'' - 2 r1 Lam' + (2 r1^2 - r2) Lam)/m
        Lw = self.lam_wall if isinstance(lam_wall, str) else lam_wall
        L = self._lam(om, Lw)
        G = self.nu_mol + p.sigma * nut
        Gy = self.ddy(G)
        Lx, Ly, Lz, Lyy = self.ddx(L), self.ddy(L), self.ddz(L), _apply(self.D2, L)
        r1, r2, im = self.r1[:, None, None], self.r2[:, None, None], self.im[:, None, None]
        T.update(om_G=G, om_Gy=Gy, lam=L)
        T["lam_adv"] = -(u * Lx + v * (Ly - r1 * L) + w * Lz)
        T["lam_dxz"] = self._dxz(G, L, Lx, Lz)
        T["lam_dyy"] = G * (Lyy - 2 * r1 * Ly + (2 * r1**2 - r2) * L) + Gy * (Ly - r1 * L)
        T["om_adv"], T["om_dxz"], T["om_dyy"] = T["lam_adv"] * im, T["lam_dxz"] * im, T["lam_dyy"] * im
        return T

    def tendencies(self, s, lam_wall="rule"):
        """Explicit right-hand sides (no time stepping), physical on the dealiased grid: the stress force -div R
        (fx, fy, fz), P, and each term and the total of the k and om equations (om terms zero at the wall nodes)."""
        _, vel, A = self.gradients(s)
        T = self.kw_terms(s, vel, A, lam_wall)
        fx, fy, fz = (self.to_physical(f) for f in self.force_hat(T["R"]))
        out = dict(fx=fx, fy=fy, fz=fz, P=T["P"], k_dest=T["k_dest"], om_prod=T["Pw"], om_dest=T["om_dest"])
        for n in ("k", "om"):
            out[n + "_adv"] = T[n + "_adv"]
            out[n + "_diff"] = T[n + "_dxz"] + T[n + "_dyy"]
        out["k_rhs"] = out["k_adv"] + out["P"] + out["k_dest"] + out["k_diff"]
        out["om_rhs"] = out["om_adv"] + out["om_prod"] + out["om_dest"] + out["om_diff"]
        return out

    # ------------------------------------------------------------------------------------------------- k-om step
    def _columns(self, diag, G, c1, c0, rhs, rows, vals):
        """Solve (diag - G D2 - c1 D - c0) f = rhs per (x, z) column (G, c1, c0, diag pointwise); rows `rows`
        replaced by f = vals. Batched dense LU (LAPACK gesv), COL_CHUNK columns at a time. Backend "cpp": the same
        system, the fixed rows eliminated exactly, LU with partial pivoting per column in C++ (OpenMP threads)."""
        if self.backend == "cpp":
            return self._ff.columns(self.D1, self.D2, diag - c0, G, c1, rhs, rows, vals, self.threads)
        ny = self.p.ny
        C = self.nzp * self.nxp
        T = lambda a: np.ascontiguousarray(a.reshape(ny, C).T)        # noqa: E731
        d, g, e1 = T(diag - c0), T(G), T(c1)
        r = T(rhs)
        r[:, rows] = vals
        out = np.empty((C, ny))
        ii = np.arange(ny)
        for c0_ in range(0, C, self.COL_CHUNK):
            c1_ = min(C, c0_ + self.COL_CHUNK)
            M = -(g[c0_:c1_, :, None] * self.D2[None] + e1[c0_:c1_, :, None] * self.D1[None])
            M[:, ii, ii] += d[c0_:c1_]
            M[:, rows, :] = 0.0
            M[:, rows, rows] = 1.0
            out[c0_:c1_] = np.linalg.solve(M, r[c0_:c1_, :, None])[..., 0]
        out[:, rows] = vals
        return np.ascontiguousarray(out.T).reshape(self._pshape())

    def set_nu_imp(self, nu_imp):
        """Change the Douglas-Dupont viscosity during a run: p.nu_imp, the semi-discrete viscosity nu = nu_mol + nu_imp
        and the implicit factors (set_dt rebuilds every per-sub-step cache, including the shear-drive mean-mode
        inverse). Deterministic; the caller checkpoints the value and calls this again on resume."""
        if nu_imp <= 0.0:
            raise ValueError("nu_imp must be positive")
        self.p.nu_imp = float(nu_imp)
        self.nu = self.nu_mol + self.p.nu_imp
        self.set_dt(self.dt)

    def _hz(self, D, a):
        """(1 - a (d_xx + d_zz))^-1 D on the dealiased grid (spectral in x and z; Nyquist kept, as in the x-z
        diffusion). Option hz_imp: the x-z diffusion of k and Lam stays explicit in the column step, and the increment
        of the step is then passed through this operator with a = dt Gamma_max (Douglas & Dupont 1970 in x-z,
        approximate factorisation): (1 - a lap_h)(f_new - f) = f_col - f. A steady state (f_col = f) is unchanged, so
        steady states do not depend on the option; with Gamma <= Gamma_max the explicit x-z part is stable for any
        dt (amplification (1 + a' k^2 (Gamma_max - Gamma))/(1 + a' k^2 Gamma_max) in (-1, 1]). Without it the
        explicit x-z diffusion needs dt Gamma k_max^2 <~ 2 (tried, validation/turbmom_d81_k2c_pre.py history: the
        channel at Re_tau 2000, beta h 20, ended in LinAlgError at dt 0.01 and gave growth rates 12-14, against
        1.25, at dt 0.005).
        Option hz_row (alternative to hz_imp): a is an array over y, a(y) = dt max_{x,z} Gamma(y), applied row by row.
        The stability argument is the same row by row (Gamma <= a/dt on every row, so the frozen-coefficient
        amplification stays in [0, 1], without sign oscillation), and steady states are unchanged. Reason: with the
        global a the near-wall rows (Gamma ~ nu, about 0.4% of Gamma_max) are smoothed over one to two z cells,
        which moves the negative increments of neighbouring nodes onto nodes with almost no k and clips k there
        (data/d81_k2c_diag/REPORT.md); with a(y) each row is smoothed only as much as its own x-z diffusion needs.
        Check: validation/turbmom_flow3d_hz_fix_check.py."""
        if self.nxp == 1 and self.nzp == 1:
            return D
        H = np.fft.rfftn(D, axes=(1, 2))
        if np.ndim(a):
            a = np.asarray(a, float).reshape(-1, 1, 1)
        H /= 1.0 + a * (self.kzp2[:, None] + self.kxp2[None, :])
        return np.fft.irfftn(H, s=(self.nzp, self.nxp), axes=(1, 2))

    def komega_step(self, s):
        p, dt = self.p, self.dt
        _, vel, A = self.gradients(s)
        T = self.kw_terms(s, vel, A)
        k = s.k
        zero = np.zeros_like(k)
        # k: (1/dt + beta* om + max(-p, 0)) k - (G D2 + G' D) k = k/dt + max(p, 0) k + E_k
        pc = T["pc"]
        rhs = k / dt + np.maximum(pc, 0.0) * k + T["k_adv"] + T["k_dxz"]
        dg = 1.0 / dt + p.beta_s * s.om + np.maximum(-pc, 0.0)
        kn = self._columns(dg, T["k_G"], T["k_Gy"], zero, rhs, self.k_rows, 0.0)
        # Lam = m om: d Lam/dt = m Pw - beta Lam^2/m + L_y Lam + E_Lam, Newton-linearised destruction
        L, G, Gy = T["lam"], T["om_G"], T["om_Gy"]
        r1, r2, im = self.r1[:, None, None], self.r2[:, None, None], self.im[:, None, None]
        mPw = self.m[:, None, None] * T["Pw"]
        rhs = L / dt + p.beta * L**2 * im + np.maximum(mPw, 0.0) + T["lam_adv"] + T["lam_dxz"]
        Ls = np.where(L > 0, L, 1.0)
        dg = 1.0 / dt + 2.0 * p.beta * L * im + np.maximum(-mPw, 0.0) / Ls
        c1 = Gy - 2.0 * G * r1
        c0 = G * (2.0 * r1**2 - r2) - Gy * r1
        Ln = self._columns(dg, G, c1, c0, rhs, self.om_rows, self.lam_rows)
        if p.hz_imp:
            kn = k + self._hz(kn - k, dt * float(np.max(T["k_G"])))
            Ln = L + self._hz(Ln - L, dt * float(np.max(G)))
        elif p.hz_row:
            kn = k + self._hz(kn - k, dt * np.max(T["k_G"], axis=(1, 2)))
            Ln = L + self._hz(Ln - L, dt * np.max(G, axis=(1, 2)))
        on = Ln * im
        on[[0, self.N]] = self.om_wall
        on[self.om_rows] = self.om_wall
        ck, co = kn < 0.0, on < p.om_floor
        self.nclip_k += int(ck.sum()); self.nclip_om += int(co.sum())
        s.k = np.where(ck, 0.0, kn)
        s.om = np.where(co, p.om_floor, on)

    def step(self, s):
        F.Solver.step(self, s)
        if self.turb:
            self.komega_step(s)
        return s

    # ------------------------------------------------------------------------------------------------- diagnostics
    def max_nut(self, s):
        return float(np.max(s.k / s.om)) if self.turb else 0.0
