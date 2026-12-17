"""Time-accurate 3D pseudo-spectral solver for plane channel and plane Couette flow (stage 1: no turbulence model).

Domain: walls at y = -1 and y = +1 (half-gap h = 1), periodic in x (length Lx) and z (length Lz); nu = 1/Re.

Discretisation
--------------
* Fourier in x and z. A grid of nx (nz) points keeps the modes |m| <= (nx - 1) // 2 (the Nyquist mode is dropped);
  products are formed on a 3/2-rule grid of nxp = 3 nx // 2 (nzp = 3 nz // 2) points, so quadratic terms are free of
  aliasing in x and z. nx = 1 keeps only kx = 0 (streamwise-invariant, 2D-3C flow); nz = 1 keeps only kz = 0
  (2D x-y flow). The code path is the same in every case.
* Chebyshev collocation in y on the N + 1 Gauss-Lobatto points y_j = cos(pi j / N), j = 0..N (y_0 = +1 is the upper
  wall, y_N = -1 the lower wall). Differentiation matrices by the Weideman & Reddy (2000, ACM TOMS 26, 465)
  recursion. Products in y are formed pointwise at the collocation points.
* Velocity-vorticity formulation of Kim, Moin & Moser (1987, JFM 177, 133). For every (kx, kz) != (0, 0):
      d phi / dt = h_v + nu (D^2 - k^2) phi,   phi = (D^2 - k^2) v,
      d eta / dt = h_g + nu (D^2 - k^2) eta,   eta = d u / dz - d w / dx,
  with H = u x omega + f (rotational form; f = Coriolis + optional body force),
      h_v = -D (i kx H1 + i kz H3) - k^2 H2,   h_g = i kz H1 - i kx H3,
  and v = dv/dy = 0, eta = 0 at both walls. u and w follow from continuity:
      u = i (kx Dv - kz eta) / k^2,   w = i (kz Dv + kx eta) / k^2.
  Mean modes (kx, kz) = (0, 0): dU/dt = <H1> + Px + nu U'',  dW/dt = <H3> + nu W'', with U(+-1) = +-Uw (Couette) or
  0 (channel) and Px = -dP/dx the prescribed mean pressure gradient (default 2 nu for the channel, so that the
  laminar profile is U = 1 - y^2; 0 for Couette). Option Params.drive = "shear" (Couette): the walls are driven by a
  fixed mean shear stress instead, nu dU/dy(+-1) = tau_w, and the wall speeds U(+-1) are free (a massless plate under
  a constant force; the Couette analogue of the channel's fixed pressure gradient). The mean wall shear is then
  tau_w at every sub-step and the time-mean wall speed is the measured quantity.
* The v equation is solved by the influence-matrix (Green's function) method: per mode and per sub-step,
  phi = phi_p + c+ phi_+ + c- phi_-, v = v_p + c+ v_+ + c- v_-, where phi_p (phi_+-) solve the implicit Helmholtz
  problem with phi = 0 (phi = 1 at one wall) and v_p (v_+-) the Poisson problem (D^2 - k^2) v = phi, v(+-1) = 0;
  c+- are fixed by dv/dy(+-1) = 0 through the 2 x 2 influence matrix. phi is defined at the interior points by the
  equations and at the two walls by c+-; the wall values enter the explicit viscous term of the next sub-step, so
  they are part of the state (stored and checkpointed).
* All Helmholtz and Poisson problems with Dirichlet conditions are solved by diagonalising the interior Chebyshev
  second-derivative matrix once, D2_int = Q diag(lam) Q^-1 (matrix-diagonalisation method; Haidvogel & Zang 1979,
  JCP 30, 167). One pair of dense matrices serves every wavenumber and every sub-step.
* Time stepping: the low-storage three-stage Runge-Kutta / Crank-Nicolson scheme of Spalart, Moser & Rogers
  (1991, JCP 96, 297, eq. 18 and table 1 there),
      (1 - beta_k dt L) q_{k+1} = (1 + alpha_k dt L) q_k + dt (gamma_k N(q_k) + zeta_k N(q_{k-1})),
  gamma = (8/15, 5/12, 3/4), zeta = (0, -17/60, -5/12), alpha = beta = (4/15, 1/15, 1/6)
  (alpha_k + beta_k = gamma_k + zeta_k). L is the viscous operator (implicit), N everything else (explicit).
  Sub-step times t + dt (0, 8/15, 2/3).

Hooks for stage 2
-----------------
* body_force(u, v, w, t) -> (fx, fy, fz): physical-space forcing on the dealiased grid (arrays of shape
  (ny, nzp, nxp), as returned by Solver.to_physical; y is the first axis), added to u x omega before the forward
  transform. Any of the three may be None.
* Om: spanwise frame rotation rate; the Coriolis force -2 Om e_z x u = (2 Om v, -2 Om u, 0) is added in spectral space.

Also in this module: an independent Orr-Sommerfeld / Squire eigensolver (Chebyshev collocation, clamped fourth
derivative of Huang & Sloan 1994 / Trefethen 2000 program 40), used by validation/turbmom_flow3d_check.py.
"""
from __future__ import annotations

import ast
import os
from dataclasses import dataclass, field, asdict

import numpy as np
import scipy.linalg as sla

# Spalart, Moser & Rogers (1991), table 1 / eq. (18): low-storage RK3 (explicit) + Crank-Nicolson-type (implicit)
RK_GAMMA = (8.0 / 15.0, 5.0 / 12.0, 3.0 / 4.0)
RK_ZETA = (0.0, -17.0 / 60.0, -5.0 / 12.0)
RK_ALPHA = (4.0 / 15.0, 1.0 / 15.0, 1.0 / 6.0)
RK_BETA = (4.0 / 15.0, 1.0 / 15.0, 1.0 / 6.0)
RK_CTIME = (0.0, 8.0 / 15.0, 2.0 / 3.0)


# ----------------------------------------------------------------------------------------------------------------
# Chebyshev tools
# ----------------------------------------------------------------------------------------------------------------
def chebdif(N, M):
    """Gauss-Lobatto points x_j = cos(pi j / N), j = 0..N, and derivative matrices D^(1..M) (list), computed by the
    Weideman & Reddy (2000) recursion with the trigonometric form of x_i - x_j and the negative-sum trick."""
    n = N + 1
    k = np.arange(n)
    th = k * np.pi / N
    x = np.sin(np.pi * (N - 2.0 * k) / (2.0 * N))      # = cos(th), exactly antisymmetric
    T = np.tile(th / 2, (n, 1)).T
    DX = 2 * np.sin(T.T + T) * np.sin(T.T - T)
    n1, n2 = n // 2, (n + 1) // 2
    DX = np.vstack([DX[:n1], -np.flipud(np.fliplr(DX[:n2]))])
    np.fill_diagonal(DX, 1.0)
    C = sla.toeplitz((-1.0) ** k)
    C[0, :] *= 2; C[-1, :] *= 2
    C[:, 0] /= 2; C[:, -1] /= 2
    Z = 1.0 / DX
    np.fill_diagonal(Z, 0.0)
    D = np.eye(n)
    out = []
    for ell in range(1, M + 1):
        D = ell * Z * (C * np.tile(np.diag(D), (n, 1)).T - D)
        np.fill_diagonal(D, -D.sum(axis=1))
        out.append(D.copy())
    return x, out


def clencurt(N):
    """Clenshaw-Curtis weights on x_j = cos(pi j / N) (sum = 2)."""
    th = np.pi * np.arange(N + 1) / N
    w = np.zeros(N + 1)
    ii = np.arange(1, N)
    v = np.ones(N - 1)
    if N % 2 == 0:
        w[0] = w[N] = 1.0 / (N**2 - 1)
        for k in range(1, N // 2):
            v -= 2 * np.cos(2 * k * th[ii]) / (4 * k**2 - 1)
        v -= np.cos(N * th[ii]) / (N**2 - 1)
    else:
        w[0] = w[N] = 1.0 / N**2
        for k in range(1, (N - 1) // 2 + 1):
            v -= 2 * np.cos(2 * k * th[ii]) / (4 * k**2 - 1)
    w[ii] = 2 * v / N
    return w


def cheb_interp_matrix(N, xi):
    """Barycentric interpolation matrix from the N + 1 Gauss-Lobatto points to the points xi."""
    x = np.cos(np.pi * np.arange(N + 1) / N)
    wb = (-1.0) ** np.arange(N + 1); wb[0] *= 0.5; wb[-1] *= 0.5
    xi = np.asarray(xi, float)
    d = xi[:, None] - x[None, :]
    exact = np.isclose(d, 0.0, atol=1e-15, rtol=0)
    d[exact] = 1.0
    P = wb[None, :] / d
    P /= P.sum(axis=1, keepdims=True)
    r, c = np.nonzero(exact)
    P[r] = 0.0
    P[r, c] = 1.0
    return P


# ----------------------------------------------------------------------------------------------------------------
# Independent Orr-Sommerfeld / Squire eigensolver (validation reference; not used by the time stepper)
# ----------------------------------------------------------------------------------------------------------------
def _os_ops(N):
    x, (D1, D2, D3, D4) = chebdif(N, 4)
    s = np.zeros(N + 1); s[1:-1] = 1.0 / (1.0 - x[1:-1] ** 2)
    # clamped fourth derivative: v = (1 - x^2) g, g(+-1) = 0 (so v = v' = 0 at both walls)
    D4c = (np.diag(1 - x**2) @ D4 - 8 * np.diag(x) @ D3 - 12 * D2) @ np.diag(s)
    return x, D1, D2, D4c[1:-1, 1:-1], D2[1:-1, 1:-1]


def os_eigs(N, Re, alpha, beta=0.0, U=None, dU=None, d2U=None):
    """Orr-Sommerfeld eigenproblem for the wall-normal velocity, perturbations ~ v(y) exp(i(alpha x + beta z) + lam t):
        lam (D^2 - k^2) v = [ (D^2 - k^2)^2 / Re - i alpha U (D^2 - k^2) + i alpha U''] v,  v = v' = 0 at y = +-1.
    U defaults to plane Poiseuille 1 - y^2. Returns (c, V) sorted by decreasing growth rate alpha Im(c), with
    c = i lam / alpha and V the eigenvectors on all N + 1 points (zeros at the walls)."""
    x, D1, D2, D4i, D2i = _os_ops(N)
    if U is None:
        Uv, d2 = 1 - x**2, -2.0 * np.ones_like(x)
    else:
        Uv, d2 = U(x), d2U(x)
    k2 = alpha**2 + beta**2
    I = np.eye(N - 1)
    L = D2i - k2 * I
    A = (D4i - 2 * k2 * D2i + k2**2 * I) / Re - 1j * alpha * np.diag(Uv[1:-1]) @ L + 1j * alpha * np.diag(d2[1:-1])
    lam, Vi = sla.eig(A, L)
    ok = np.isfinite(lam)
    lam, Vi = lam[ok], Vi[:, ok]
    order = np.argsort(-lam.real)
    lam, Vi = lam[order], Vi[:, order]
    V = np.zeros((N + 1, Vi.shape[1]), complex); V[1:-1] = Vi
    return 1j * lam / alpha, V


def squire_eigs(N, Re, alpha, beta, U=None):
    """Squire eigenproblem lam eta = [-i alpha U + (D^2 - k^2)/Re] eta, eta(+-1) = 0. Returns (lam, E) sorted by
    decreasing Re(lam); E on all N + 1 points."""
    x, D1, D2, D4i, D2i = _os_ops(N)
    Uv = (1 - x**2) if U is None else U(x)
    k2 = alpha**2 + beta**2
    A = -1j * alpha * np.diag(Uv[1:-1]) + (D2i - k2 * np.eye(N - 1)) / Re
    lam, Ei = sla.eig(A)
    order = np.argsort(-lam.real)
    lam, Ei = lam[order], Ei[:, order]
    E = np.zeros((N + 1, Ei.shape[1]), complex); E[1:-1] = Ei
    return lam, E


def os_mode_3d(N, Re, alpha, beta, U=None, dU=None, d2U=None):
    """Least stable Orr-Sommerfeld mode with its forced wall-normal vorticity:
    (lam, v, eta) with (lam - L_Squire) eta = -i beta U' v, eta(+-1) = 0. Arrays on all N + 1 points."""
    c, V = os_eigs(N, Re, alpha, beta, U, dU, d2U)
    lam = -1j * alpha * c[0]
    v = V[:, 0]
    x, D1, D2, D4i, D2i = _os_ops(N)
    Uv, dUv = ((1 - x**2), -2 * x) if U is None else (U(x), dU(x))
    k2 = alpha**2 + beta**2
    Lsq = -1j * alpha * np.diag(Uv[1:-1]) + (D2i - k2 * np.eye(N - 1)) / Re
    eta = np.zeros(N + 1, complex)
    eta[1:-1] = np.linalg.solve(lam * np.eye(N - 1) - Lsq, -1j * beta * dUv[1:-1] * v[1:-1])
    return lam, v, eta


# ----------------------------------------------------------------------------------------------------------------
# Solver
# ----------------------------------------------------------------------------------------------------------------
@dataclass
class Params:
    nx: int
    ny: int                      # number of Chebyshev points (N + 1)
    nz: int
    Lx: float = 2 * np.pi
    Lz: float = 2 * np.pi
    Re: float = 1000.0           # nu = 1 / Re (lengths in units of the half-gap)
    dt: float = 0.01
    flow: str = "channel"        # "channel" (walls at rest) or "couette" (U(+-1) = +-Uw)
    Uw: float = 1.0
    Px: float | None = None      # -dP/dx; None -> 2 nu (channel), 0 (couette)
    Om: float = 0.0              # spanwise frame rotation rate (Coriolis -2 Om e_z x u)
    drive: str = "speed"         # Couette only: "speed" (U(+-1) = +-Uw, default) or "shear" (walls driven by a fixed
                                 # mean shear stress tau_w = nu_mol dU/dy at both walls; the wall speed is free)
    tau_w: float = 1.0           # imposed mean wall shear stress of drive = "shear"


@dataclass
class State:
    v: np.ndarray                # (ny, nkz, nkx) complex: wall-normal velocity
    phi: np.ndarray              # (ny, nkz, nkx) complex: (D^2 - k^2) v at interior points, influence values at walls
    eta: np.ndarray              # (ny, nkz, nkx) complex: wall-normal vorticity du/dz - dw/dx
    U: np.ndarray                # (ny,) real: mean streamwise velocity
    W: np.ndarray                # (ny,) real: mean spanwise velocity
    t: float = 0.0
    step: int = 0
    meta: dict = field(default_factory=dict)

    def arrays(self):
        return {"v": self.v, "phi": self.phi, "eta": self.eta, "U": self.U, "W": self.W}

    def copy(self):
        return State(self.v.copy(), self.phi.copy(), self.eta.copy(), self.U.copy(), self.W.copy(), self.t,
                     self.step, dict(self.meta))


def save(state, path):
    """Write a checkpoint atomically (temporary file in the same directory, then os.replace)."""
    path = os.fspath(path)
    tmp = path + ".tmp"
    meta = np.array(repr(sorted(state.meta.items())))
    with open(tmp, "wb") as f:
        np.savez(f, v=state.v, phi=state.phi, eta=state.eta, U=state.U, W=state.W,
                 t=np.array(state.t, dtype=np.float64), step=np.array(state.step, dtype=np.int64), meta=meta)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def load(path):
    with np.load(os.fspath(path), allow_pickle=False) as d:
        meta = dict(ast.literal_eval(str(d["meta"])))
        return State(d["v"].copy(), d["phi"].copy(), d["eta"].copy(), d["U"].copy(), d["W"].copy(),
                     float(d["t"]), int(d["step"]), meta)


def _apply(M, X):
    """M @ X along the first axis of X, for real M and real or complex X (complex done as one real GEMM)."""
    X = np.ascontiguousarray(X)
    if np.iscomplexobj(X):
        n = X.shape[0]
        R = M @ X.reshape(n, -1).view(np.float64)
        return R.view(np.complex128).reshape((M.shape[0],) + X.shape[1:])
    return (M @ X.reshape(X.shape[0], -1)).reshape((M.shape[0],) + X.shape[1:])


class Solver:
    def __init__(self, p: Params, body_force=None):
        self.p = p
        self.body_force = body_force
        self.nu = 1.0 / p.Re
        self.Px = (2.0 * self.nu if p.flow == "channel" else 0.0) if p.Px is None else float(p.Px)
        if p.flow not in ("channel", "couette"):
            raise ValueError("flow must be 'channel' or 'couette'")
        if p.drive not in ("speed", "shear") or (p.drive == "shear" and p.flow != "couette"):
            raise ValueError("drive must be 'speed', or 'shear' with flow 'couette'")
        self.shear = p.drive == "shear"
        self.Ubc = (p.Uw, -p.Uw) if p.flow == "couette" else (0.0, 0.0)   # (y = +1, y = -1)
        N = p.ny - 1
        self.N = N
        self.y, (D1, D2) = chebdif(N, 2)
        self.D1, self.D2 = D1, D2
        self.wq = clencurt(N)
        # Fourier
        self.Mx, self.Mz = (p.nx - 1) // 2, (p.nz - 1) // 2
        self.nkx, self.nkz = self.Mx + 1, 2 * self.Mz + 1
        self.nxp = 1 if p.nx == 1 else 3 * p.nx // 2
        self.nzp = 1 if p.nz == 1 else 3 * p.nz // 2
        mz = np.r_[np.arange(self.Mz + 1), np.arange(-self.Mz, 0)]
        self.zidx = np.where(mz >= 0, mz, self.nzp + mz)
        self.kx = 2 * np.pi / p.Lx * np.arange(self.nkx)
        self.kz = 2 * np.pi / p.Lz * mz
        self.KX = np.broadcast_to(self.kx[None, None, :], (1, self.nkz, self.nkx)).copy()
        self.KZ = np.broadcast_to(self.kz[None, :, None], (1, self.nkz, self.nkx)).copy()
        self.K2 = self.KX**2 + self.KZ**2
        self.K2s = self.K2.copy(); self.K2s[0, 0, 0] = 1.0        # safe divisor
        self.mask = np.ones((1, self.nkz, self.nkx)); self.mask[0, 0, 0] = 0.0
        self.mult = np.where(self.kx[None, :] > 0, 2.0, 1.0) * np.ones((self.nkz, 1))   # conjugate multiplicity
        self.x = np.arange(self.nxp) * p.Lx / self.nxp
        self.z = np.arange(self.nzp) * p.Lz / self.nzp
        # diagonalisation of the interior Dirichlet second-derivative matrix
        A = D2[1:-1, 1:-1]
        lam, Q = np.linalg.eig(A)
        if np.max(np.abs(lam.imag)) > 1e-8 * np.max(np.abs(lam)):
            raise RuntimeError("complex eigenvalues of the Chebyshev D2 matrix")
        lam, Q = lam.real, Q.real
        o = np.argsort(lam); lam, Q = lam[o], Q[:, o]
        self.lam = lam
        self.Q, self.Qi = Q, np.linalg.inv(Q)
        self.Pinv = 1.0 / (lam[:, None, None] - self.K2)            # Poisson (D2 - k^2)^-1, interior
        self.Bc0, self.BcN = D2[1:-1, 0].copy(), D2[1:-1, -1].copy()  # boundary columns of D2
        self.dt = None
        self.set_dt(p.dt)

    # -------------------------------------------------------------------------------------------------- setup
    def _dsolve(self, R, d):
        """Q diag(d) Q^-1 R along the first axis (interior points)."""
        return _apply(self.Q, d * _apply(self.Qi, R))

    def set_dt(self, dt):
        """Build the implicit factors and the influence-matrix Green's functions for time step dt."""
        self.dt = float(dt)
        self.p.dt = self.dt
        nu, lam, K2 = self.nu, self.lam, self.K2
        self.H = []                                                  # per sub-step data
        for k in range(3):
            b = RK_BETA[k] * dt * nu
            Hinv = 1.0 / (1.0 - b * (lam[:, None, None] - K2))        # (N-1, nkz, nkx)
            shp = (self.N - 1, self.nkz, self.nkx)
            # phi_+ : phi(+1) = 1 (index 0); phi_- : phi(-1) = 1 (index N)
            rp = np.broadcast_to((b * self.Bc0)[:, None, None], shp)
            rm = np.broadcast_to((b * self.BcN)[:, None, None], shp)
            php, phm = self._dsolve(rp, Hinv), self._dsolve(rm, Hinv)
            vp, vm = self._dsolve(php, self.Pinv), self._dsolve(phm, self.Pinv)
            d0, dN = self.D1[0, 1:-1], self.D1[-1, 1:-1]
            m00 = np.tensordot(d0, vp, 1); m01 = np.tensordot(d0, vm, 1)
            m10 = np.tensordot(dN, vp, 1); m11 = np.tensordot(dN, vm, 1)
            det = m00 * m11 - m01 * m10
            det[0, 0] = 1.0
            self.H.append(dict(b=b, a=RK_ALPHA[k] * dt * nu, Hinv=Hinv, HPinv=Hinv * self.Pinv,
                               php=php, phm=phm, vp=vp, vm=vm,
                               i00=m11 / det, i01=-m01 / det, i10=-m10 / det, i11=m00 / det))

    # ---------------------------------------------------------------------------------------------- transforms
    def to_physical(self, Xh):
        """(ny, nkz, nkx) spectral -> (ny, nzp, nxp) physical on the dealiased grid."""
        ny = Xh.shape[0]
        P = np.zeros((ny, self.nzp, self.nxp // 2 + 1), complex)
        P[:, self.zidx, :self.nkx] = Xh
        P = np.fft.ifft(P, axis=1, norm="forward")
        return np.fft.irfft(P, n=self.nxp, axis=2, norm="forward")

    def to_spectral(self, X):
        """(ny, nzp, nxp) physical -> (ny, nkz, nkx) retained modes; kx = 0 plane made exactly Hermitian."""
        R = np.fft.rfft(X, axis=2, norm="forward")[:, :, :self.nkx]
        R = np.fft.fft(R, axis=1, norm="forward")[:, self.zidx, :]
        return self._hermitian(R)

    def _hermitian(self, R):
        if self.Mz > 0:
            pos = np.arange(1, self.Mz + 1); neg = self.nkz - pos
            a = 0.5 * (R[:, pos, 0] + np.conj(R[:, neg, 0]))
            R[:, pos, 0] = a
            R[:, neg, 0] = np.conj(a)
        R[:, 0, 0] = R[:, 0, 0].real
        return R

    # ------------------------------------------------------------------------------------------- state helpers
    def _meta(self):
        d = asdict(self.p)
        return {k: (float(v) if isinstance(v, (float, np.floating)) else v) for k, v in d.items()}

    def phi_of(self, v):
        """phi = (D^2 - k^2) v at all points (natural wall values)."""
        return _apply(self.D2, v) - self.K2 * v

    def make_consistent(self, s):
        """Set the wall values of phi so that the semi-discrete system is consistent: they are the two values for
        which the instantaneous tendency v_t (from (D^2 - k^2) v_t = h_v + nu (D^2 - k^2) phi at the interior points,
        v_t(+-1) = 0) keeps dv/dy = 0 at both walls. Without this, the natural wall values (D^2 - k^2) v excite a
        small transient. Modifies s in place and returns it."""
        hv = self._nonlinear(s, s.t)[0]
        nu, K2 = self.nu, self.K2
        base = hv + nu * (_apply(self.D2[1:-1, 1:-1], s.phi[1:-1]) - K2 * s.phi[1:-1])
        shp = (self.N - 1, self.nkz, self.nkx)
        g0 = self._dsolve(np.broadcast_to((nu * self.Bc0)[:, None, None], shp), self.Pinv)
        gN = self._dsolve(np.broadcast_to((nu * self.BcN)[:, None, None], shp), self.Pinv)
        v0 = self._dsolve(base, self.Pinv)
        d0, dN = self.D1[0, 1:-1], self.D1[-1, 1:-1]
        r0, rN = -np.tensordot(d0, v0, 1), -np.tensordot(dN, v0, 1)
        a, b = np.tensordot(d0, g0, 1), np.tensordot(d0, gN, 1)
        c, d = np.tensordot(dN, g0, 1), np.tensordot(dN, gN, 1)
        det = a * d - b * c; det[0, 0] = 1.0
        p0 = (d * r0 - b * rN) / det; pN = (a * rN - c * r0) / det
        s.phi[0] = p0 * self.mask[0]; s.phi[-1] = pN * self.mask[0]
        s.phi = self._hermitian(s.phi)
        return s

    def state_from_modes(self, vh=None, etah=None, U=None, W=None, t=0.0, consistent=True):
        shp = (self.p.ny, self.nkz, self.nkx)
        vh = np.zeros(shp, complex) if vh is None else np.array(vh, complex)
        etah = np.zeros(shp, complex) if etah is None else np.array(etah, complex)
        vh *= self.mask; etah *= self.mask
        vh[0] = vh[-1] = 0.0; etah[0] = etah[-1] = 0.0
        vh = self._hermitian(vh); etah = self._hermitian(etah)
        U = self.laminar_U() if U is None else np.array(U, float)
        W = np.zeros(self.p.ny) if W is None else np.array(W, float)
        st = State(vh, self.phi_of(vh) * self.mask, etah, U, W, float(t), 0, self._meta())
        return self.make_consistent(st) if consistent else st

    def state_from_physical(self, u, v, w, t=0.0):
        """From physical velocities on the dealiased grid (ny, nzp, nxp); must be divergence-free."""
        uh, vh, wh = self.to_spectral(u), self.to_spectral(v), self.to_spectral(w)
        eta = 1j * self.KZ * uh - 1j * self.KX * wh
        return self.state_from_modes(vh, eta, uh[:, 0, 0].real, wh[:, 0, 0].real, t)

    def laminar_U(self):
        y = self.y
        if self.shear:
            return self.p.tau_w / getattr(self, "nu_mol", self.nu) * y
        if self.p.flow == "couette":
            return self.p.Uw * y + 0.5 * self.Px / self.nu * (1 - y**2)
        return 0.5 * self.Px / self.nu * (1 - y**2)

    def velocity_hat(self, s):
        """(u, v, w) spectral, mean modes included."""
        Dv = _apply(self.D1, s.v)
        uh = 1j * (self.KX * Dv - self.KZ * s.eta) / self.K2s
        wh = 1j * (self.KZ * Dv + self.KX * s.eta) / self.K2s
        uh[:, 0, 0] = s.U; wh[:, 0, 0] = s.W
        return uh, s.v, wh

    # ---------------------------------------------------------------------------------------------- nonlinear
    def _nonlinear(self, s, t):
        uh, vh, wh = self.velocity_hat(s)
        Du, Dw = _apply(self.D1, uh), _apply(self.D1, wh)
        ox = Dw - 1j * self.KZ * vh
        oy = s.eta * self.mask
        oz = 1j * self.KX * vh - Du
        u, v, w = self.to_physical(uh), self.to_physical(vh), self.to_physical(wh)
        wx, wy, wz = self.to_physical(ox), self.to_physical(oy), self.to_physical(oz)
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
        hv = -_apply(self.D1, 1j * self.KX * H1 + 1j * self.KZ * H3) - self.K2 * H2
        hg = 1j * self.KZ * H1 - 1j * self.KX * H3
        hv *= self.mask; hg *= self.mask
        return hv[1:-1], hg[1:-1], H1[1:-1, 0, 0].real + self.Px, H3[1:-1, 0, 0].real

    # ---------------------------------------------------------------------------------------------- stepping
    def step(self, s):
        """Advance the state by one RK3 step (in place); returns it."""
        dt = self.dt
        prev = None
        t0 = s.t
        for k in range(3):
            Nk = self._nonlinear(s, t0 + RK_CTIME[k] * dt)
            g, zt = RK_GAMMA[k], RK_ZETA[k]
            if prev is None:
                F = [g * dt * a for a in Nk]
            else:
                F = [dt * (g * a + zt * b) for a, b in zip(Nk, prev)]
            prev = Nk
            self._implicit(s, k, F)
        s.t = t0 + dt
        s.step += 1
        return s

    def advance(self, s, nsteps, callback=None):
        for _ in range(nsteps):
            self.step(s)
            if callback is not None:
                callback(s)
        return s

    def _implicit(self, s, k, F):
        h = self.H[k]
        a, b = h["a"], h["b"]
        K2 = self.K2
        Fv, Fg, F1, F3 = F
        # --- v / phi (influence matrix)
        lap = _apply(self.D2[1:-1], s.phi) - K2 * s.phi[1:-1]
        R = s.phi[1:-1] + a * lap + Fv
        rho = _apply(self.Qi, R)
        php = _apply(self.Q, h["Hinv"] * rho)
        vpp = _apply(self.Q, h["HPinv"] * rho)
        d0 = np.tensordot(self.D1[0, 1:-1], vpp, 1)
        dN = np.tensordot(self.D1[-1, 1:-1], vpp, 1)
        cp = -(h["i00"] * d0 + h["i01"] * dN)
        cm = -(h["i10"] * d0 + h["i11"] * dN)
        cp[0, 0] = cm[0, 0] = 0.0
        phi = np.empty_like(s.phi); v = np.empty_like(s.v)
        phi[1:-1] = php + cp * h["php"] + cm * h["phm"]
        phi[0], phi[-1] = cp, cm
        v[1:-1] = vpp + cp * h["vp"] + cm * h["vm"]
        v[0] = v[-1] = 0.0
        phi *= self.mask; v *= self.mask
        # --- eta
        lap = _apply(self.D2[1:-1], s.eta) - K2 * s.eta[1:-1]
        eta = np.zeros_like(s.eta)
        eta[1:-1] = self._dsolve(s.eta[1:-1] + a * lap + Fg, h["Hinv"])
        eta *= self.mask
        # --- mean modes (Dirichlet values from the walls)
        Hm = h["Hinv"][:, 0, 0]
        U = np.empty_like(s.U); W = np.empty_like(s.W)
        for X, Xn, Fm, bc in ((s.U, U, F1, self.Ubc), (s.W, W, F3, (0.0, 0.0))):
            if self.shear and X is s.U:
                # shear-driven Couette walls: nu_mol dU/dy = tau_w at y = +-1 (the stress model vanishes at the wall,
                # k = 0), interior rows as for the Dirichlet case; dense solve, factor kept per sub-step
                if "neu" not in h:
                    M = np.eye(self.N + 1) - b * self.D2
                    M[0], M[-1] = self.D1[0], self.D1[-1]
                    h["neu"] = np.linalg.inv(M)
                g = self.p.tau_w / getattr(self, "nu_mol", self.nu)
                rhs = np.empty(self.N + 1)
                rhs[1:-1] = X[1:-1] + a * (self.D2[1:-1] @ X) + Fm
                rhs[0] = rhs[-1] = g
                Xn[:] = h["neu"] @ rhs
                self.Ubc = (float(Xn[0]), float(Xn[-1]))
                continue
            R = X[1:-1] + a * (self.D2[1:-1] @ X) + Fm + b * (self.Bc0 * bc[0] + self.BcN * bc[1])
            Xn[1:-1] = self.Q @ (Hm * (self.Qi @ R))
            Xn[0], Xn[-1] = bc
        s.v = self._hermitian(v); s.phi = self._hermitian(phi); s.eta = self._hermitian(eta)
        s.U, s.W = U, W

    # --------------------------------------------------------------------------------------------- diagnostics
    def mode_energy(self, s):
        """E(kz, kx) = 1/2 int (|u|^2 + |v|^2 + |w|^2) dy per retained mode (x conjugates included, so that the sum
        over modes is the box-averaged kinetic energy times the gap integral). Mode (0, 0) is the mean flow."""
        uh, vh, wh = self.velocity_hat(s)
        e = np.abs(uh)**2 + np.abs(vh)**2 + np.abs(wh)**2
        return 0.5 * np.tensordot(self.wq, e, 1) * self.mult

    def perturbation_energy(self, s):
        """Energy of all modes except (0, 0), summed directly (no cancellation against the mean)."""
        E = self.mode_energy(s); E[0, 0] = 0.0
        return float(E.sum())

    def wall_shear(self, s):
        """Mean wall shear: dU/dy and tau = nu dU/dy at each wall, and the same for W."""
        dU, dW = self.D1 @ s.U, self.D1 @ s.W
        return dict(dUdy_lower=float(dU[-1]), dUdy_upper=float(dU[0]), tau_lower=self.nu * float(dU[-1]),
                    tau_upper=self.nu * float(dU[0]), dWdy_lower=float(dW[-1]), dWdy_upper=float(dW[0]))

    def bulk_velocity(self, s):
        return 0.5 * float(self.wq @ s.U)

    def divergence(self, s):
        """max over modes and points of |i kx u + Dv + i kz w| (spectral, equals the physical maximum bound)."""
        uh, vh, wh = self.velocity_hat(s)
        d = 1j * self.KX * uh + _apply(self.D1, vh) + 1j * self.KZ * wh
        return float(np.max(np.abs(d)))

    def max_grad(self, s):
        """max |d u_i / d x_j| over the physical dealiased grid."""
        uh, vh, wh = self.velocity_hat(s)
        m = 0.0
        for q in (uh, vh, wh):
            for g in (1j * self.KX * q, _apply(self.D1, q), 1j * self.KZ * q):
                m = max(m, float(np.max(np.abs(self.to_physical(g)))))
        return m

    def inviscid_tendency(self, s, t=None):
        """Instantaneous d/dt of (v, eta, U, W) from the explicit terms alone (nu = 0, Px excluded): the projection
        of H onto divergence-free fields with v = 0 at the walls ((D^2 - k^2) v_t = h_v, v_t(+-1) = 0)."""
        hv, hg, h1, h3 = self._nonlinear(s, s.t if t is None else t)
        vt = np.zeros_like(s.v); et = np.zeros_like(s.eta)
        vt[1:-1] = self._dsolve(hv, self.Pinv) * self.mask
        et[1:-1] = hg
        Ut = np.zeros_like(s.U); Wt = np.zeros_like(s.W)
        Ut[1:-1] = h1 - self.Px; Wt[1:-1] = h3
        return State(vt, self.phi_of(vt), et, Ut, Wt, s.t, s.step, {})
