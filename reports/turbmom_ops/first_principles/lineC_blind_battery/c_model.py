"""c_model: the LOOP4/LOOP11/LOOP12 replacement model for a general mean velocity gradient, as frozen in
LOOPC2_FREEZE.md sections 1 to 4. Line C sandbox, screen-grade. Written anew; imports nothing from fp9/fp15."""
import numpy as np
from scipy.linalg import expm

A_SHEAR = np.array([[0.0, 1.0, 0.0], [0.0, 0.0, 0.0], [0.0, 0.0, 0.0]])
S_STAR = 0.45                       # LOOP4, maximum growth on straight shear
EPS_SQ2 = 0.0886                    # eps/(S q^2), Rogers & Moin, borrowed in LOOP5 and LOOP7
A_RATE = S_STAR / (2 * EPS_SQ2)     # Rule E constant, 2.540
GRIDS = {"base": (17, 34, 0.05), "fine": (24, 48, 0.025)}


class Pop:
    """Cohorts of modes on a fixed grid of birth directions; each mode carries its wave vector and covariance."""

    def __init__(self, ntheta, nphi):
        mu, wmu = np.polynomial.legendre.leggauss(ntheta)
        phi = (np.arange(nphi) + 0.5) * 2 * np.pi / nphi
        MU, PH = np.meshgrid(mu, phi, indexing="ij")
        self.wt = (np.repeat(wmu[:, None], nphi, 1) / (2 * nphi)).ravel()
        st = np.sqrt(1 - MU**2)
        self.k0 = np.stack([st * np.cos(PH), MU, st * np.sin(PH)], -1).reshape(-1, 3)
        self.P0 = 0.5 * (np.eye(3)[None] - self.k0[:, :, None] * self.k0[:, None, :])
        self.k = self.k0.copy()
        self.C = self.wt[:, None, None] * self.P0

    def R(self):
        R = self.C.sum(0)
        return R / np.trace(R)

    @staticmethod
    def _rhs(k, A, C):
        k2 = np.sum(k * k, 1)
        B = -A[None] + 2 * k[:, :, None] * (k @ A)[:, None, :] / k2[:, None, None]
        BC = B @ C
        return BC + BC.transpose(0, 2, 1)

    def step(self, A, sigma0, dt):
        """One step with constant gradient A and rate sigma0: exact wave vectors, RK4 covariances, then replacement."""
        Rhat = self.R()
        n = self.k / np.linalg.norm(self.k, axis=1)[:, None]
        h = 3 * sigma0 * np.einsum("ni,ij,nj->n", n, Rhat, n)
        kh = self.k @ expm(-A.T * dt / 2).T
        kn = self.k @ expm(-A.T * dt).T
        C = self.C
        a = self._rhs(self.k, A, C); b = self._rhs(kh, A, C + dt / 2 * a)
        c = self._rhs(kh, A, C + dt / 2 * b); d = self._rhs(kn, A, C + dt * c)
        C = C + dt / 6 * (a + 2 * b + 2 * c + d)
        e = np.trace(C, axis1=1, axis2=2)
        keep = np.exp(-h * dt)
        removed = np.sum(e * (1 - keep))
        C = C * keep[:, None, None]
        kn = kn / np.linalg.norm(kn, axis=1)[:, None]
        if removed > 0:
            alive = e * keep > 1e-6 * removed * self.wt.mean()
            self.C = np.concatenate([C[alive], removed * self.wt[:, None, None] * self.P0])
            self.k = np.concatenate([kn[alive], self.k0])
        else:
            self.C, self.k = C, kn
        self.C /= np.trace(self.C.sum(0))

    def copy(self):
        p = Pop.__new__(Pop)
        p.wt, p.k0, p.P0 = self.wt, self.k0, self.P0
        p.k, p.C = self.k.copy(), self.C.copy()
        return p


def axisymmetric_start(pop, target):
    """Assumption I1: exact rapid axisymmetric strain along x1 until (R11 - (R22 + R33)/2) = target (q^2 = 1)."""
    if target == 0:
        return pop
    A = np.sign(target) * np.diag([-1.0, 0.5, 0.5])
    f = lambda p: p.R()[0, 0] - 0.5 * (p.R()[1, 1] + p.R()[2, 2])
    d = 0.002
    while True:
        prev, v0 = pop.copy(), f(pop)
        pop.step(A, 0.0, d)
        v1 = f(pop)
        if abs(v1) >= abs(target):
            pop = prev
            for _ in range(3):                      # land on the target (secant on the last partial step)
                trial = prev.copy()
                frac = (target - v0) / (v1 - v0)
                trial.step(A, 0.0, d * frac)
                v1, d = f(trial), d * frac
            return trial


def march(pop, t_out, A_of_t, sigma_of_t, cfl):
    """Advance through the output times; returns the 3x3 stress ratios at each. Midpoint values within a step."""
    out = [pop.R()]
    for t0, t1 in zip(t_out[:-1], t_out[1:]):
        tm = 0.5 * (t0 + t1)
        rate = max(np.sqrt(np.sum(A_of_t(tm) ** 2)), 3 * sigma_of_t(tm), 1e-12)
        n = max(1, int(np.ceil((t1 - t0) * rate / cfl)))
        dt = (t1 - t0) / n
        for i in range(n):
            ts = t0 + (i + 0.5) * dt
            pop.step(A_of_t(ts), sigma_of_t(ts), dt)
        out.append(pop.R())
    return np.array(out)
