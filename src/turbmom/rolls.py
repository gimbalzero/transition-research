"""Streamwise-invariant (2D-3C) linear stability of fully developed plane wall flows: solver infrastructure.

No rule lives here: the stress models are passed in by name and nothing in the default code paths of the package
uses this module.  Built for D81 (reports/turbmom_derivations.md, section 5): the operator is validated on problems
with known answers (validation/turbmom_rolls_operator_check.py) before any turbulent base is used.

Units: wall units, nu = 1, u_tau = 1 (for the laminar checks: any consistent units, nu = 1). Full gap 0 <= y <= 2h.

Fields (index order): u (streamwise velocity), psi (cross-plane stream function, v = d psi/dz, w = -d psi/dy),
Om (streamwise vorticity, Om = dw/dy - dv/dz = -lap psi), and for turbulent models k and om (specific dissipation).
State arrays have shape (nf, ny, nz).  The flow is periodic in z with period 2 pi / beta (nz points, spectral
derivatives); the base is z-invariant.

Equations (A_ij = dU_i/dx_j, S = (A + A^T)/2, W = (A - A^T)/2, R = 2k (b + I/3), b = b(A, om) per model):
    du/dt  = -(v d_y + w d_z) u + lap u - d_y R12 - d_z R13 + G
    dOm/dt = -(v d_y + w d_z) Om + lap Om + (d_z^2 - d_y^2) R23 - d_y d_z (R33 - R22)
    0      = Om + lap psi
    dk/dt  = -(V.grad) k + P - bs k om + div((1 + ss nut) grad k)
    dom/dt = -(V.grad) om + a (om/k) P - b om^2 + div((1 + s nut) grad om),   P = -R:A = -2k b:A,  nut = k/om
(the curl removes pressure and the isotropic part of R; in a streamwise-invariant flow the stretching terms of the
streamwise vorticity cancel exactly).  Since b depends on A and om only, (om/k) P = -2 om b:A: no division by k.

Discretisation (y):
  * node first derivative: three-point Lagrange on the non-uniform grid, one-sided three-point at the two walls;
  * conservative second derivative D2 f = [(f_{j+1}-f_j)/dy_+ - (f_j-f_{j-1})/dy_-] / ((dy_+ + dy_-)/2);
  * the shear-stress divergence d_y R_i2 of the momentum equation is conservative: R at the faces from face
    gradients (d_y as a face difference; z-derivatives and field values averaged to the face), divided by the cell
    width; this keeps the base (where only R12 acts) compact;
  * diffusion of k and om conservative with face-averaged nut;
  * second order needs k = 0 at the walls (always true here): the stress at the wall node is then exactly zero and
    the one-sided wall gradients do not enter the vorticity forcing at the first interior node
    (validation/turbmom_rolls_manufactured_check.py);
  * walls: u = wall speed, psi = 0, Om = -d_y^2 psi from the Woods cubic through psi_0 = 0, psi'_0 = 0, psi_1,
    psi_2 (so d psi/dy = 0 enters through Om); k = 0; om fixed at the wall node and the first node off it, at
    6 / (b y_1^2) (komega.solve's wall rule).
Rows: dynamic rows (interior u, Om, k, om; om interior except the two fixed nodes per wall) carry d/dt; all other
rows are algebraic (wall values, psi constraint, wall Om).  The linear operator is reduced exactly to the dynamic
unknowns by a Schur complement (the algebraic block is invertible), giving a standard eigenproblem with no
infinite eigenvalues.

Linearisation: L(beta) column j = (2/nz) sum_m e^{-i beta z_m} [r(q0 + eps_j e_j cos(beta z)) -
r(q0 - eps_j e_j cos(beta z))]_m / (2 eps_j), with eps_j = EPS_REL * (|q0_j| + floor_f) per node and field; the
factor 2/nz is the exact projection of the cosine response onto e^{i beta z}.  Columns are perturbed in colour
groups (nodes j = c mod STRIDE), which is exact because a residual row depends on unknowns at most RADIUS nodes away
(checked against uncoloured, untruncated columns in the operator check).
"""
from __future__ import annotations

import numpy as np
import scipy.linalg as sla

STRIDE = 9          # colour stride in y (numerical; > 2 RADIUS + 1)
RADIUS = 3          # rows attributed to a perturbed node: |i - j| <= RADIUS (stencil radius is 2; margin 1)
EPS_REL = 1e-6      # relative finite-difference step (numerical; checked by halving)
QCR_FLOOR = 1e-8    # floor in sqrt(A:A + floor^2) for the QCR normalisation (numerical; only the channel centre node)


# ----------------------------------------------------------------------------------------------------------- grid
def half_grid(h, n, y1):
    """Half-domain grid 0..h with n cells: first cell y1, constant growth ratio (solved so that the cells sum to h).
    (rans1d.grid is not used: its first cell jumps 18:1 to the second.)"""
    from scipy.optimize import brentq
    if abs(n * y1 - h) < 1e-12 * h:
        return np.linspace(0.0, h, n + 1)
    f = lambda r: y1 * (r**n - 1) / (r - 1) - h
    r = brentq(f, 1 + 1e-12, 2.0)
    y = np.concatenate([[0.0], np.cumsum(y1 * r ** np.arange(n))])
    y[-1] = h
    return y


def full_gap(yp_half):
    """Mirror a half-domain grid 0..h (h = yp_half[-1]) to the full gap 0..2h."""
    yp_half = np.asarray(yp_half, float)
    h = yp_half[-1]
    return np.concatenate([yp_half, 2 * h - yp_half[-2::-1]])


class Grid:
    def __init__(self, y, nz=8):
        self.y = np.asarray(y, float); self.ny = len(self.y); self.nz = nz
        d = np.diff(self.y); self.d = d
        n = self.ny
        # node first derivative
        D = np.zeros((n, n))
        for j in range(1, n - 1):
            h1, h2 = d[j - 1], d[j]
            D[j, j - 1] = -h2 / (h1 * (h1 + h2)); D[j, j] = (h2 - h1) / (h1 * h2); D[j, j + 1] = h1 / (h2 * (h1 + h2))
        for j, s in ((0, 1), (n - 1, -1)):
            h1 = abs(self.y[j + s] - self.y[j]); h2 = abs(self.y[j + 2 * s] - self.y[j + s])
            c0 = -(2 * h1 + h2) / (h1 * (h1 + h2)); c1 = (h1 + h2) / (h1 * h2); c2 = -h1 / (h2 * (h1 + h2))
            D[j, j] = s * c0; D[j, j + s] = s * c1; D[j, j + 2 * s] = s * c2
        self.Dy = D
        self.vol = np.empty(n); self.vol[1:-1] = 0.5 * (d[1:] + d[:-1]); self.vol[0] = self.vol[-1] = np.nan
        # Woods: psi'' at the wall from psi_1, psi_2 with psi_0 = psi'_0 = 0 (cubic a y^2 + b y^3)
        self.woods = []
        for j, s in ((0, 1), (n - 1, -1)):
            d1 = abs(self.y[j + s] - self.y[j]); d2 = abs(self.y[j + 2 * s] - self.y[j])
            M = np.array([[d1**2, d1**3], [d2**2, d2**3]])
            a_row = np.linalg.solve(M.T, np.array([1.0, 0.0]))     # a = a_row . (psi_1, psi_2)
            self.woods.append((j, j + s, j + 2 * s, 2 * a_row))    # psi''(wall) = 2a

    def dy(self, f):                       # node derivative along axis 0 of (ny, nz)
        return np.einsum("ij,j...->i...", self.Dy, f)

    def face_diff(self, f):                # (ny-1, nz)
        return np.diff(f, axis=0) / self.d[:, None]

    def face_avg(self, f):
        return 0.5 * (f[1:] + f[:-1])

    def div_face(self, F):                 # conservative divergence of a face flux, interior nodes (ny-2, nz)
        return (F[1:] - F[:-1]) / self.vol[1:-1, None]


def dz(f, beta, order=1):
    """Spectral z-derivative along the last axis (period 2 pi / beta)."""
    nz = f.shape[-1]
    kz = np.fft.fftfreq(nz, d=1.0 / nz) * beta
    if nz % 2 == 0:
        kz[nz // 2] = 0.0 if order % 2 else kz[nz // 2]
    return np.real(np.fft.ifft(np.fft.fft(f, axis=-1) * (1j * kz) ** order, axis=-1))


# ----------------------------------------------------------------------------------------------------------- models
def b_model(name, A, om, c=None):
    """Anisotropy b (shape (..., 3, 3)) from the gradient A (..., 3, 3) and om (...).  Models:
       'boussinesq' : b = -S/om                                           (control C0)
       'qcr'        : b = bB - c_cr1 (O bB - bB O), bB = -S/om, O = 2W/sqrt(A:A + floor^2)   (control C1, c_cr1 = c)
       'rdt2'       : b = -S/om - (75/28)(S.S)*/om^2 - (15/8)(S.W - W.S)/om^2                 (D81 section 2)
       'test'       : a smooth synthetic nonlinear relation, for the operator check only."""
    S = 0.5 * (A + np.swapaxes(A, -1, -2)); W = 0.5 * (A - np.swapaxes(A, -1, -2))
    I = np.eye(3)
    o = om[..., None, None]
    bB = -S / o
    if name == "boussinesq":
        return bB
    if name == "qcr":
        nA = np.sqrt(np.sum(A * A, axis=(-1, -2)) + QCR_FLOOR**2)[..., None, None]
        O = 2 * W / nA
        return bB - c * (O @ bB - bB @ O)
    if name == "rdt2":
        SS = S @ S; SS = SS - I * (np.trace(SS, axis1=-2, axis2=-1)[..., None, None] / 3)
        return bB - (75 / 28) * SS / o**2 - (15 / 8) * (S @ W - W @ S) / o**2
    if name == "test":
        AA = A @ np.swapaxes(A, -1, -2); AA = AA - I * (np.trace(AA, axis1=-2, axis2=-1)[..., None, None] / 3)
        return bB + 0.05 * AA / (o**2 + np.sum(A * A, axis=(-1, -2))[..., None, None]) + 0.02 * (S @ W - W @ S) / o**2
    raise ValueError(name)


# ----------------------------------------------------------------------------------------------------------- problem
class Problem:
    """model: 'laminar' (fields u, psi, Om; R = 0) or a b_model name (fields u, psi, Om, k, om).
    walls: (U at y = 0, U at y = 2h).  G: streamwise forcing (pressure gradient) per unit mass.
    closure: dict(a, b, bs, s, ss) of the k-om equations (sd = 0: no cross-diffusion).
    rotation: spanwise frame rotation rate (Coriolis force), used only by the laminar saturation check
    (rotating plane Couette, which has an unstable trivial root and saturated rolls); 0 leaves the residual unchanged."""

    def __init__(self, grid, model, walls=(0.0, 0.0), G=0.0, closure=None, c_qcr=None, rotation=0.0):
        self.g = grid; self.model = model; self.walls = walls; self.G = G
        self.rot = rotation                # spanwise frame rotation rate (validation only; default 0 adds nothing)
        self.turb = model != "laminar"
        self.c = closure; self.cq = c_qcr
        self.nf = 5 if self.turb else 3
        n = grid.ny
        if self.turb:
            self.w_wall = 6.0 / (closure["b"] * (grid.y[1] - grid.y[0]) ** 2)
            assert abs((grid.y[-1] - grid.y[-2]) - (grid.y[1] - grid.y[0])) < 1e-12 * grid.y[-1]
        # dynamic mask per (field, node)
        dyn = np.zeros((self.nf, n), bool)
        dyn[0, 1:-1] = True; dyn[2, 1:-1] = True
        if self.turb:
            dyn[3, 1:-1] = True; dyn[4, 2:-2] = True
        self.dyn = dyn

    # stresses ------------------------------------------------------------------------------------
    def _R(self, A, k, om):
        b = b_model(self.model, A, om, self.cq)
        return 2 * k[..., None, None] * (b + np.eye(3) / 3), b

    def residual(self, q, beta):
        g = self.g; n, nz = g.ny, q.shape[-1]
        u, psi, Om = q[0], q[1], q[2]
        r = np.zeros_like(q)
        dzf = (lambda f, o=1: dz(f, beta, o)) if beta > 0 else (lambda f, o=1: np.zeros_like(f))
        v = dzf(psi); w = -g.dy(psi)
        lap = lambda f: np.vstack([np.zeros((1, nz)), g.div_face(g.face_diff(f)), np.zeros((1, nz))]) + dzf(f, 2)
        # node gradient tensor (x-derivatives vanish)
        A = np.zeros((n, nz, 3, 3))
        A[..., 0, 1] = g.dy(u); A[..., 0, 2] = dzf(u)
        dpsi_y = g.dy(psi)
        A[..., 1, 1] = g.dy(v); A[..., 1, 2] = dzf(psi, 2)
        A[..., 2, 1] = Om + dzf(psi, 2); A[..., 2, 2] = -dzf(dpsi_y)
        conv = lambda f: v * g.dy(f) + w * dzf(f)
        # momentum u
        ru = -conv(u) + lap(u) + self.G
        rOm = -conv(Om) + lap(Om)
        if self.rot:                       # Coriolis -2 Om_f e_z x u = (2 Om_f v, -2 Om_f u, 0); its x-curl is 2 Om_f d_z u
            ru = ru + 2 * self.rot * v
            rOm = rOm + 2 * self.rot * dzf(u)
        if self.turb:
            k, om = q[3], q[4]
            R, b = self._R(A, k, om)
            # face tensor for the conservative shear-stress divergence
            Af = np.zeros((n - 1, nz, 3, 3))
            Af[..., 0, 1] = g.face_diff(u); Af[..., 0, 2] = g.face_avg(dzf(u))
            Af[..., 1, 1] = g.face_diff(v); Af[..., 1, 2] = g.face_avg(dzf(psi, 2))
            Af[..., 2, 1] = g.face_avg(Om + dzf(psi, 2)); Af[..., 2, 2] = -dzf(g.face_diff(psi))
            kf, omf = g.face_avg(k), g.face_avg(om)
            Rf, _ = self._R(Af, kf, omf)
            ru[1:-1] -= g.div_face(Rf[..., 0, 1])
            ru -= dzf(R[..., 0, 2])
            R23, dN = R[..., 1, 2], R[..., 2, 2] - R[..., 1, 1]
            rOm += dzf(R23, 2) - np.vstack([np.zeros((1, nz)), g.div_face(g.face_diff(R23)), np.zeros((1, nz))]) \
                - dzf(g.dy(dN))
            P = -2 * k * np.einsum("...ij,...ij->...", b, A)
            Pw = -2 * om * np.einsum("...ij,...ij->...", b, A)
            nut = k / om; nutf = g.face_avg(nut)
            c = self.c

            def diff(f, sig):
                Fy = (1 + sig * nutf) * g.face_diff(f)
                out = np.vstack([np.zeros((1, nz)), g.div_face(Fy), np.zeros((1, nz))])
                return out + dzf((1 + sig * nut) * dzf(f))
            rk = -conv(k) + P - c["bs"] * k * om + diff(k, c["ss"])
            rw = -conv(om) + c["a"] * Pw - c["b"] * om**2 + diff(om, c["s"])
        # psi constraint and wall rows
        rpsi = Om + lap(psi)
        for (j0, j1, j2, cw) in g.woods:
            rOm[j0] = Om[j0] + cw[0] * psi[j1] + cw[1] * psi[j2]     # Om_wall = -psi''(wall)
            rpsi[j0] = psi[j0]
        ru[0] = u[0] - self.walls[0]; ru[-1] = u[-1] - self.walls[1]
        r[0], r[1], r[2] = ru, rpsi, rOm
        if self.turb:
            rk[0] = k[0]; rk[-1] = k[-1]
            for j in (0, 1, n - 2, n - 1):
                rw[j] = om[j] - self.w_wall
            r[3], r[4] = rk, rw
        return r

    # linear operator --------------------------------------------------------------------------------
    def jacobian(self, q0, beta, eps_rel=EPS_REL, colour=True):
        """Complex matrix L(beta) of shape (nf*ny, nf*ny): rows/cols ordered (field, node)."""
        g = self.g; n = g.ny; nz = g.nz; nf = self.nf
        z = np.arange(nz) * (2 * np.pi / beta) / nz
        cz = np.cos(beta * z); proj = (2.0 / nz) * np.exp(-1j * beta * z)
        Q0 = np.repeat(q0[:, :, None], nz, axis=2)
        L = np.zeros((nf * n, nf * n), complex)
        groups = [np.arange(c, n, STRIDE) for c in range(STRIDE)] if colour else [np.array([j]) for j in range(n)]
        for f in range(nf):
            epsn = self._step(q0, f, eps_rel)
            for js in groups:
                dq = np.zeros((nf, n, nz))
                dq[f, js, :] = epsn[js, None] * cz[None, :]
                rp = self.residual(Q0 + dq, beta); rm = self.residual(Q0 - dq, beta)
                resp = ((rp - rm) @ proj)                      # (nf, n)
                for j in js:
                    rad = RADIUS if colour else n          # uncoloured: the whole column (checks RADIUS)
                    lo, hi = max(0, j - rad), min(n, j + rad + 1)
                    col = f * n + j
                    for fr in range(nf):
                        L[fr * n + lo: fr * n + hi, col] = resp[fr, lo:hi] / (2 * epsn[j])
        return L

    def reduced(self, L):
        """Exact Schur reduction to the dynamic unknowns: lambda q_d = (Ldd - Lda Laa^-1 Lad) q_d."""
        d = self.dyn.ravel(); a = ~d
        Laa = L[np.ix_(a, a)]
        rs = 1.0 / np.max(np.abs(Laa), axis=1)            # row equilibration (wall rows ~1, Laplacian rows ~1/dy^2)
        X = sla.solve(rs[:, None] * Laa, rs[:, None] * L[np.ix_(a, d)])
        return L[np.ix_(d, d)] - L[np.ix_(d, a)] @ X, X

    def eigs(self, q0, beta, **kw):
        L = self.jacobian(q0, beta, **kw)
        M, X = self.reduced(L)
        lam, V = sla.eig(M)
        return lam, V, X

    def full_vector(self, vd, X):
        d = self.dyn.ravel(); out = np.zeros(d.size, complex)
        out[d] = vd; out[~d] = -X @ vd
        return out.reshape(self.nf, self.g.ny)

    def wall_shear(self, q):
        """Total wall shear (1 + nut) dU/dy (magnitudes) at both walls from the one-sided node derivative (nut = 0 at the wall)."""
        dU = self.g.Dy @ q[0]
        return abs(float(dU[0])), abs(float(dU[-1]))

    def roll_share(self, qhat, beta):
        """E_roll / (E_roll + E_streak) of a mode: v = i beta psi, w = -d psi/dy; trapezoid weights."""
        g = self.g; wts = np.zeros(g.ny); wts[1:] += 0.5 * g.d; wts[:-1] += 0.5 * g.d
        u, psi = qhat[0], qhat[1]
        v = 1j * beta * psi; w = -(g.Dy @ psi)
        Er = np.sum(wts * (np.abs(v) ** 2 + np.abs(w) ** 2)); Es = np.sum(wts * np.abs(u) ** 2)
        return float(Er / (Er + Es))

    @staticmethod
    def _step(q, f, eps_rel):
        """Per-node finite-difference step: eps_rel (|q| + 1) for u, psi, Om; eps_rel |q| for om (> 0); for k a
        uniform eps_rel * 1e3 * max|k|.  Every residual row is at most quadratic in k (k enters R, P and nut
        linearly, the k diffusion bilinearly), so central differences in k are exact for any step and the larger
        step only removes round-off where k -> 0."""
        a = np.abs(q[f])
        if f <= 2:
            return eps_rel * (a + 1.0)
        if f == 3:
            return np.full_like(a, eps_rel * 1e3 * max(a.max(), 1e-300))
        return eps_rel * a

    # base -----------------------------------------------------------------------------------------
    def newton_base(self, q0, tol=1e-10, maxit=60):
        """Converge the z-invariant base with this discrete residual (u, k, om; psi = Om = 0).
        Converged: max |update_j| <= tol * (|q_j| + floor_f) with floor 1 for u and 1e-12 max for k, om.
        Returns (q, iterations, history) or raises RuntimeError (VOID)."""
        g = self.g; n = g.ny; nf = self.nf
        fields = [0, 3, 4] if self.turb else [0]
        q = q0.copy(); hist = []
        dmask = np.zeros((nf, n), bool)
        for f in fields:
            dmask[f] = True
        idx = np.flatnonzero(dmask.ravel())
        for it in range(maxit):
            Q = q[:, :, None]
            r0 = self.residual(Q, 0.0)[:, :, 0]
            J = np.zeros((nf * n, idx.size))
            groups = [np.arange(c, n, STRIDE) for c in range(STRIDE)]
            colpos = {v: i for i, v in enumerate(idx)}
            for f in fields:
                epsn = self._step(q, f, EPS_REL)
                for js in groups:
                    dq = np.zeros((nf, n, 1)); dq[f, js, 0] = epsn[js]
                    rp = self.residual(Q + dq, 0.0)[:, :, 0]; rm = self.residual(Q - dq, 0.0)[:, :, 0]
                    resp = (rp - rm)
                    for j in js:
                        lo, hi = max(0, j - RADIUS), min(n, j + RADIUS + 1)
                        for fr in range(nf):
                            J[fr * n + lo: fr * n + hi, colpos[f * n + j]] = resp[fr, lo:hi] / (2 * epsn[j])
            rows = idx
            dx = -np.linalg.solve(J[rows], r0.ravel()[rows])
            upd = np.zeros(nf * n); upd[idx] = dx; upd = upd.reshape(nf, n)
            lam = 1.0
            q = q + lam * upd
            if self.turb:
                q[3] = np.maximum(q[3], 0.0); q[3, 0] = 0.0; q[3, -1] = 0.0
            rel = 0.0
            for f in fields:
                rel = max(rel, float(np.max(np.abs(upd[f]) / (np.abs(q[f]) + (1.0 if f == 0 else 1e-12 * np.abs(q[f]).max())))))
            hist.append(rel)
            if rel <= tol:
                return q, it + 1, hist
        raise RuntimeError(f"newton_base VOID: no convergence in {maxit} iterations (last relative update {hist[-1]:.2e})")
