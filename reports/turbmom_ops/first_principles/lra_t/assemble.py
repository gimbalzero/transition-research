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


def smooth_projector(grid, m, M, weighted=False):
    """Projector onto the dealiased solenoidal space of mode m (general |m|): v = (1 + x)(1 - x) T_j(x), j < M - 2,
    eta = i m_z u - i m_x w = (1 - x) T_j(x), j < M - 1, x the grid's Chebyshev coordinate.  The collocation projector
    keeps the spurious v = c (1 - T_N) (T_N' = 0 at the interior Lobatto nodes, so the discrete divergence cannot see
    it: NOTES 2026-12-14); this space excludes it."""
    D = grid.D; mx, mz = m; a2 = mx * mx + mz * mz
    def col(v, eta):
        Dv = D @ v
        return np.concatenate([(1j * mx * Dv - 1j * mz * eta) / a2, v, (1j * mz * Dv + 1j * mx * eta) / a2])
    if hasattr(grid, "smooth_profiles"):                 # UniformLog: shift-invariant bump space
        Vp, Ep = grid.smooth_profiles(M); z = 0 * grid.xi
        S = np.array([col(v, z) for v in Vp] + [col(z, e) for e in Ep]).T.astype(complex)
    else:
        xf = grid.x
        T = lambda j: np.cos(j * np.arccos(np.clip(xf, -1, 1)))
        z = 0 * xf
        S = np.array([col((1 + xf) * (1 - xf) * T(j), z) for j in range(M - 2)] +
                     [col(z, (1 - xf) * T(j)) for j in range(M - 1)]).T.astype(complex)
    if weighted:      # orthogonal in the energy inner product <a, b> = sum w a^* b: needed for energy conservation
        W = np.tile(grid.w, 3)
        return S @ np.linalg.solve(S.conj().T @ (W[:, None] * S), S.conj().T * W[None, :])
    return S @ np.linalg.pinv(S)


class ModeCache:
    def __init__(self, field, taus, wall="zero", smooth=None):
        self.F, self.taus, self.smooth = field, np.asarray(taus), smooth
        xi = field.g.xi
        self.U = np.tile(np.log(np.where(xi > 0, xi, 1.0)), 3)
        self.U[np.tile(xi == 0, 3)] = (np.log(xi[1]) - 1.0) if wall == "limit" else 0.0   # as Ops(wall=...)

    def mode(self, m):
        F = self.F
        Pm = projector(F.g, m) if self.smooth is None else smooth_projector(F.g, m, self.smooth)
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
