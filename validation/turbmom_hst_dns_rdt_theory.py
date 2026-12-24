"""Exact linear (rapid distortion) theory of homogeneous shear with frame rotation, for checking hst_dns.py.

Written independently of the solver: each wavevector's amplitude obeys da/dt = M(t) a.  `theory(...)` averages over a set
of wavevector directions with isotropic initial spectrum: a quadrature of the sphere (the continuum theory) or the
solver's own finite lattice.  U = (S y, 0, 0), frame rotation Omega about z; time in units of S t (S = 1).
At Omega = 0 this is `linear_theory` of validation/turbmom_v2_broken_assumption.py (branch claude/v2-broken-assumption)."""
import numpy as np

# b11 b22 b33 b12 at S t 0.5, 1, 2 without rotation, from that script's committed log (3 decimals)
COMMITTED = {0.5: (0.012, -0.020, 0.007, -0.064), 1.0: (0.045, -0.067, 0.023, -0.117),
             2.0: (0.134, -0.171, 0.037, -0.165)}


def matrix(k0, t, omega):
    """M(t), shape (3, 3, n): shear and Coriolis, and the pressure that keeps k(t).a = 0; k(t) = k0 - t k0x y."""
    k = np.array([k0[0], k0[1] - t * k0[0], k0[2]])
    L = np.zeros((3, 3, k.shape[1]))
    L[0, 1] = 2 * omega - 1.0
    L[1, 0] = -2 * omega
    row = -np.einsum("in,ijn->jn", k, L)                                   # -k.L a
    row[1] += k[0]                                                         # +S kx v, from dk/dt
    return L + k[:, None] * row[None] / (k * k).sum(0)


def theory(k0, weight, times, omega, h=0.01):
    """at each time: b (3x3), rapid pressure-strain over k (3x3), k over its initial value."""
    n = k0.shape[1]
    unit = k0 / np.sqrt((k0 * k0).sum(0))
    A = np.broadcast_to(np.eye(3)[:, :, None], (3, 3, n)).copy()
    Q0 = np.eye(3)[:, :, None] - unit[:, None] * unit[None]
    mul = lambda t, B: np.einsum("ijn,jmn->imn", matrix(k0, t, omega), B)
    out, t = [], 0.0
    for goal in times:
        steps = int(np.ceil((goal - t) / h - 1e-9))
        for _ in range(steps):
            d = (goal - t) / steps if steps else 0.0
            a = mul(t, A)
            b = mul(t + d / 2, A + d / 2 * a)
            c = mul(t + d / 2, A + d / 2 * b)
            e = mul(t + d, A + d * c)
            A = A + d / 6 * (a + 2 * b + 2 * c + e)
            t += d
            steps -= 1
        dA = mul(t, A)
        Q = np.einsum("iln,lmn,jmn->ijn", A, Q0, A)
        D = np.einsum("iln,lmn,jmn->ijn", dA, Q0, A)
        R, dR = (Q * weight).sum(-1), (D * weight).sum(-1)
        dR = dR + dR.T
        P = np.zeros((3, 3))
        P[0] -= R[1]
        P[:, 0] -= R[1]
        W = np.array([[0, 2 * omega, 0], [-2 * omega, 0, 0], [0, 0, 0]])
        C = W @ R + R @ W.T
        kk = np.trace(R) / 2
        out.append((R / 2 / kk - np.eye(3) / 3, (dR - P - C) / kk, kk / (np.sum(weight) * 1.0)))
    return out


def sphere(n1=400, n2=96, t_end=2.0):
    """quadrature of the sphere, fine near k1 = 0 where the distortion is sharp."""
    u, wu = np.polynomial.legendre.leggauss(n1)
    c = np.arcsinh(3 * t_end)
    k1 = np.sinh(c * u) / (3 * t_end)
    w1 = wu * c * np.cosh(c * u) / (3 * t_end)
    f = 2 * np.pi * (np.arange(n2) + 0.5) / n2
    s = np.sqrt(1 - k1**2)
    k = np.array([np.repeat(k1[:, None], n2, 1), s[:, None] * np.cos(f), s[:, None] * np.sin(f)]).reshape(3, -1)
    return k, (np.repeat(w1[:, None], n2, 1) / n2 / 2).ravel()


# the lattice the solver check uses: integer wavevectors (box 2 pi) with a Gaussian shell spectrum, cut at |k| = 8
K_PEAK, K_WIDTH, K_CUT = 6.0, 1.5, 8.0


def shell(k):
    return np.where((k <= K_CUT) & (k > 0), np.exp(-(((k - K_PEAK) / K_WIDTH) ** 2)), 0.0)


def lattice():
    r = np.arange(-8, 9)
    k = np.array(np.meshgrid(r, r, r, indexing="ij"), float).reshape(3, -1)
    size = np.sqrt((k * k).sum(0))
    keep = shell(size) > 0
    k, size = k[:, keep], size[keep]
    return k, shell(size) / size**2                                        # E(k) over the shell's area


if __name__ == "__main__":
    times = (0.5, 1.0, 2.0)
    fine, half = sphere(800, 192), sphere()
    lat = lattice()
    print(f"lattice: {lat[0].shape[1]} wavevectors")
    for omega in (0.0, 0.25, 0.5, -0.25):
        a, c, d = (theory(q[0], q[1], times, omega) for q in (fine, half, lat))
        quad = max(max(abs(x[0] - y[0]).max(), abs(x[1] - y[1]).max()) for x, y in zip(a, c))
        eb = max(abs(x[0] - y[0]).max() for x, y in zip(a, d))
        ep = max(abs(x[1] - y[1]).max() for x, y in zip(a, d))
        print(f"Omega/S {omega:5.2f}: two sphere grids agree within {quad:.0e}; lattice against continuum: b {eb:.1e}, "
              f"rapid pressure / k {ep:.1e}")
        if omega == 0.0:
            d0 = max(abs(np.array([x[0][0, 0], x[0][1, 1], x[0][2, 2], x[0][0, 1]]) - COMMITTED[t]).max()
                     for t, x in zip(times, a))
            print(f"   against the committed no-rotation log: largest difference {d0:.1e} (printed there to 3 decimals)")
