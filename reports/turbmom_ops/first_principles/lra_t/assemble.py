"""Assembly of the one-time transfer T(theta) from the similarity layer (LRA-T, A2': Q = G R).
For a mode m the Lagrangian response tables are turned into Eulerian two-time quantities with the mean-advection
phase: G_eul(m; tau) = e^{-i m_x U(y) tau} G_L(m; tau), U = ln y.  G_L, the response in labels (positions at the
start time), is Galilean invariant and so self-similar; the earlier two-sided form e^{..U(y)..} G e^{..U(y')..} was
neither (fp56), and is withdrawn.  Q_eul = G_eul R.  T(theta) = int d^2 alpha  [noise + damp](k = e_theta, p = alpha, q = e_theta - alpha)."""
import numpy as np
from .transfer import triad_fast as triad, dmats


def projector(grid, m):
    n = grid.n; D = grid.D; I = np.eye(n)
    mx, mz = m
    grad = np.vstack([1j * mx * I, D, 1j * mz * I])
    div = np.hstack([1j * mx * I, D, 1j * mz * I])
    H = D @ D - (mx * mx + mz * mz) * I
    H[0] = D[0]
    rhs = div.copy(); rhs[0] = 0; rhs[0, n] = 1.0
    return np.eye(3 * n) - grad @ np.linalg.inv(H) @ rhs


class ModeCache:
    def __init__(self, field, taus, wall="zero"):
        self.F, self.taus = field, np.asarray(taus)
        xi = field.g.xi
        self.U = np.tile(np.log(np.where(xi > 0, xi, 1.0)), 3)
        self.U[np.tile(xi == 0, 3)] = (np.log(xi[1]) - 1.0) if wall == "limit" else 0.0   # as Ops(wall=...)

    def mode(self, m):
        F = self.F
        Pm = projector(F.g, m)
        R = Pm @ F.R(m) @ Pm.conj().T          # restore exact solenoidality (angle interpolation breaks it slightly)
        Gl = F.Gop(m, self.taus)
        ph = np.exp(-1j * m[0] * self.taus[:, None] * self.U[None, :])      # (L, 3n)
        G = ph[:, :, None] * Gl                    # output-side phase only: G_L = e^{+i m_x U(y) tau} G_eul (fp56)
        G = Pm @ G @ Pm                                # the Eulerian response is solenoidal: enforce it after the phases
        Q = G @ R
        return dict(R=R, G=G, Q=Q, P=Pm, D=dmats(F.g.D, m))


def triad_rate(cache, k, p, wt):
    q = (k[0] - p[0], k[1] - p[1])
    K, Pm, Qm = cache.mode(k), cache.mode(p), cache.mode(q)
    n = cache.F.g.n
    return triad(n, K["D"], K["P"], K["G"], K["Q"], Pm["D"], Pm["Q"], Qm["D"], Qm["P"], Qm["G"], Qm["Q"], wt)
