"""Local (homogeneous) form of the renewal statement in ../v2_rival.md. Exact linear dynamics of an eddy during a life
of random length, isotropic rebirth. Axes (r, theta, z). Used by checks.py and screen_renewal.py."""
import numpy as np


def grid(axis, n_ax=48, n_ph=64):
    """Isotropic directions, refined where k has no component along `axis` (the total-shear direction)."""
    x, w = np.polynomial.legendre.leggauss(n_ax)
    ph = (np.arange(n_ph) + 0.5) * 2 * np.pi / n_ph
    c, p = [q.ravel() for q in np.meshgrid(x**3, ph, indexing="ij")]
    W = np.repeat(3 * x**2 * w, n_ph)
    a = np.asarray(axis, float) / np.linalg.norm(axis)
    b = np.array([1.0, 0, 0])                       # radial; normal to any shear direction used here
    d = np.cross(a, b)
    s = np.sqrt(1 - c**2)
    return c[:, None] * a + (s * np.cos(p))[:, None] * b + (s * np.sin(p))[:, None] * d, W / W.sum()


def isotropic(K):
    """Two orthonormal polarisations per direction; <u_i u_i> = 2."""
    h = np.where(np.abs(K[:, :1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    a = np.cross(K, h)
    a /= np.linalg.norm(a, axis=1)[:, None]
    return np.stack([a, np.cross(K, a)])


def rates(K, U, G, Om):
    """Exact linear equations in the frame turning with the fluid at Om. G[i, j] = dU_i/dx_j in that frame."""
    f = U @ G.T + 2 * np.cross(np.broadcast_to(Om, U.shape), U)
    return -K @ G, -f + K * ((U @ G.T * K).sum(-1) + (f * K).sum(-1))[..., None] / (K**2).sum(-1)[:, None]


def life(T, G, Om, K, W, U=None, lives=14.0, dt=0.04):
    """Mean over exponentially distributed ages: stress R and birth energy k0."""
    U = isotropic(K) if U is None else U
    g = max(np.abs(G).sum(), 2 * np.linalg.norm(Om), 1 / T)
    n = int(np.ceil(lives * T * g / dt / 2)) * 2
    h = lives * T / n
    e0 = np.einsum("p,apj,apj", W, U, U)
    R = np.zeros((3, 3))
    for i in range(n + 1):
        t = i * h
        w = h / 3 / T * np.exp(-t / T) * (1 if i in (0, n) else 4 if i % 2 else 2)
        R += w * np.einsum("p,api,apj->ij", W, U, U)
        a, A = rates(K, U, G, Om)
        b, B = rates(K + h / 2 * a, U + h / 2 * A, G, Om)
        c, C = rates(K + h / 2 * b, U + h / 2 * B, G, Om)
        d, D = rates(K + h * c, U + h * C, G, Om)
        K, U = K + h / 6 * (a + 2 * b + 2 * c + d), U + h / 6 * (A + 2 * B + 2 * C + D)
    return R, e0 / 2


def life_along(T, G, Om, K, W, span=40.0, dt=0.04):
    """The same with lives ended by the velocity along the eddy's own wavevector: rate (3 n.R.n / tr R)/T, n = k/|k|,
    R the stress of all eddies, found by iteration. Constant births. Returns R with trace 2."""
    U, S = isotropic(K), np.sqrt((G**2).sum())
    h = dt / max(S, 2 * np.linalg.norm(Om))
    n = int(np.ceil(span / S / h))
    I, J = [0, 1, 2, 0, 0, 1], [0, 1, 2, 1, 2, 2]
    N, Q = np.empty((n + 1, len(W), 6)), np.empty((n + 1, len(W), 6))
    for i in range(n + 1):
        m = K / np.linalg.norm(K, axis=1)[:, None]
        N[i], Q[i] = m[:, I] * m[:, J], (U[..., I] * U[..., J]).sum(0)
        a, A = rates(K, U, G, Om)
        b, B = rates(K + h / 2 * a, U + h / 2 * A, G, Om)
        c, C = rates(K + h / 2 * b, U + h / 2 * B, G, Om)
        d, D = rates(K + h * c, U + h * C, G, Om)
        K, U = K + h / 6 * (a + 2 * b + 2 * c + d), U + h / 6 * (A + 2 * B + 2 * C + D)
    R = np.array([1, 1, 1, 0, 0, 0]) * 2 / 3
    for _ in range(300):
        r = 3 * (N @ (R * [1, 1, 1, 2, 2, 2])) / R[:3].sum() / T
        age = np.concatenate([np.zeros((1, len(W))), np.cumsum((r[1:] + r[:-1]) * h / 2, 0)])
        new = np.einsum("tp,tpc->c", np.exp(-age) * W * np.r_[.5, np.ones(n - 1), .5][:, None], Q)
        new *= 2 / new[:3].sum()
        if abs(new - R).max() < 1e-6:
            return new[[0, 3, 4, 3, 1, 5, 4, 5, 2]].reshape(3, 3)
        R = 0.5 * (R + new)
    raise RuntimeError("stress of all eddies not converged")


def mean_flow(dUz, s, om):
    """Axial shear dUz/dr, swirl shear s = r d(V/r)/dr and turning rate om = V/r (curved channel: dUz = 0)."""
    G = np.zeros((3, 3))
    G[2, 0], G[1, 0] = dUz, s
    return G, np.array([0, 0, om])
