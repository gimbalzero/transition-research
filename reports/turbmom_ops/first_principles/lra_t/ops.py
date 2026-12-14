"""Module 2: linear operators at one horizontal direction theta, in log-layer similarity units (k = 1, U = ln xi,
U' = 1/xi). State: velocity (u, v, w) on the half-line grid, stacked as a 3n vector.
- grad(phi) = (i cos th phi, D phi, i sin th phi); div(f) = i cos th f_u + D f_v + i sin th f_w.
- Leray projector of the half-space with no penetration: P f = f - grad phi, (D^2 - 1) phi = div f, D phi(0) = f_v(0),
  phi decaying.
- Eulerian inviscid linear operator: L f = P[-i cos th ln(xi) f - (1/xi) f_v e_1]."""
import numpy as np


class Ops:
    def __init__(self, grid, theta, wall="zero"):
        self.g, self.th = grid, theta
        n = grid.n
        self.n = n
        c, s = np.cos(theta), np.sin(theta)
        self.c, self.s = c, s
        I = np.eye(n); D = grid.D
        self.grad = np.vstack([1j * c * I, D, 1j * s * I])                      # 3n x n
        self.div = np.hstack([1j * c * I, D, 1j * s * I])                       # n x 3n
        H = D @ D - I
        H[0] = D[0]
        Hi = np.linalg.inv(H)
        rhs = self.div.copy(); rhs[0] = 0; rhs[0, n] = 1.0                       # wall row: D phi(0) = f_v(0)
        self.P = np.eye(3 * n) - self.grad @ Hi @ rhs
        xi = grid.xi
        lnxi = np.log(np.where(xi > 0, xi, 1.0)); lnxi[xi == 0] = 0.0
        if wall == "limit":
            # wall node: U(0) = cell average of ln y over [0, xi_1] = ln xi_1 - 1 (U -> -infinity as the grid refines)
            lnxi[xi == 0] = np.log(xi[1]) - 1.0
        inv = np.where(xi > 0, 1 / np.where(xi > 0, xi, 1.0), 0.0)
        A = np.zeros((3 * n, 3 * n), complex)
        for b in range(3):
            A[b * n:(b + 1) * n, b * n:(b + 1) * n] = np.diag(-1j * c * lnxi)
        A[0:n, n:2 * n] += np.diag(-inv)
        if wall == "limit":
            # lift-up at the wall: U' v = v / y -> v'(0), since v(0) = 0
            A[0, n:2 * n] += -D[0]
        self.lnxi, self.inv = lnxi, inv
        self.Aadv = A
        self.L = self.P @ A

    def solenoidal(self, v, eta):
        """Velocity field from wall-normal velocity v (v(0) = 0) and vorticity eta = i s u - i c w."""
        c, s, D = self.c, self.s, self.g.D
        Dv = D @ v
        u = (1j * c * Dv - 1j * s * eta)                                       # i c u + i s w = -Dv, i s u - i c w = eta
        w = (1j * s * Dv + 1j * c * eta)
        return np.concatenate([u, v, w])


def rdt_response(ops, taus):
    """Exact rapid-distortion response at lags taus, in Lagrangian (total-velocity) labels:
    G_eul(tau) = expm(L tau) P;  G_lag(tau) = e^{+i c ln(xi) tau} G_eul(tau) e^{-i c ln(xi') tau}  (fp38)."""
    from scipy.linalg import expm
    n = ops.n
    ph = np.tile(ops.lnxi, 3)
    out = []
    for t in taus:
        Ge = expm(ops.L * t) @ ops.P
        out.append(np.exp(1j * ops.c * ph * t)[:, None] * Ge * np.exp(-1j * ops.c * ph * t)[None, :])
    return np.array(out)
