"""Similarity layer: any horizontal mode m = (m_x, m_z) from the per-angle tables of the unit mode.
Physical (units u_tau/kappa, output |k| = 1 so y = xi):
  R(m; y, y')      = a^-2 r(phi; a y, a y'),          a = |m|, phi = angle of m
  G(m; y, y'; tau) = a g(phi; a y, a y'; a tau)       (kernel per dy')
Tables: r[j] covariance tables (3n x 3n) and gop[j][l] operators (weights of the own grid inside) at angles
theta_j = pi j / Nt (j < Nt) and lags tau_l. Angles beyond pi use R(-m) = R(m)^*, G(-m) = G(m)^* and are
interpolated trigonometrically on the full circle. Lags are interpolated barycentrically on the tau half-line grid.
As an operator on the output grid, G_m = S_a gop(phi; a tau) S_{1/a}, with S_c the rescaling f -> f(c xi)."""
import numpy as np


def _blk(S):
    return np.kron(np.eye(3), S)


class Field:
    def __init__(self, grid, tgrid, r, gop):
        self.g, self.tg = grid, tgrid
        self.r = np.asarray(r)                 # (Nt, 3n, 3n)
        self.gop = np.asarray(gop)             # (Nt, Ntau, 3n, 3n)
        self.Nt = self.r.shape[0]
        # full-circle samples for trigonometric interpolation
        self.rf = np.concatenate([self.r, self.r.conj()], 0)
        self.gf = np.concatenate([self.gop, self.gop.conj()], 0)
        self._S = {}

    def _angle_w(self, phi):
        M = 2 * self.Nt
        th = 2 * np.pi * np.arange(M) / M
        # periodic sinc (Dirichlet) weights for an even number of points
        d = phi - th
        w = np.where(np.abs(np.sin(d / 2)) < 1e-13, 1.0,
                     np.sin(M * d / 2) / (M * np.tan(d / 2) + 1e-300))
        if np.any(np.abs(np.sin(d / 2)) < 1e-13):
            w = (np.abs(np.sin(d / 2)) < 1e-13).astype(float)
        return w

    def S(self, c):
        key = round(float(c), 14)
        if key not in self._S:
            self._S[key] = _blk(self.g.scale_matrix(c))
        return self._S[key]

    def R(self, m):
        a = np.hypot(*m); phi = np.arctan2(m[1], m[0]) % (2 * np.pi)
        w = self._angle_w(phi)
        rt = np.tensordot(w, self.rf, 1)
        Sa = self.S(a)
        return Sa @ rt @ Sa.T / a**2

    def Gop(self, m, taus):
        a = np.hypot(*m); phi = np.arctan2(m[1], m[0]) % (2 * np.pi)
        w = self._angle_w(phi)
        gt = np.tensordot(w, self.gf, 1)                     # (Ntau, 3n, 3n)
        Ti = self.tg.interp_matrix(a * np.asarray(taus))     # (len(taus), Ntau)
        Sa, Si = self.S(a), self.S(1.0 / a)
        return np.array([Sa @ np.tensordot(Ti[l], gt, 1) @ Si for l in range(len(taus))])
