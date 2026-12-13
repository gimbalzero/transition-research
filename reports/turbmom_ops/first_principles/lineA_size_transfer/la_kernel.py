"""la_kernel: the triad pair-exchange kernel of LOOPA1_FREEZE.md (isotropic theory only; no shear number).
Library used by fpA1 (isotropic self-checks) and by the shear solvers. Sandbox line A, screen-grade.

Units: eps = 1, parent wavenumber p = 1. Daughter k = rho, catalyst q = s, catalyst polar angle gamma from the parent.
"""
import numpy as np
from scipy.interpolate import RegularGridInterpolator


def A_of(x, n=400):
    mu, w = np.polynomial.legendre.leggauss(n)
    return np.array([np.sum(w * (1 - mu**2)**2 / (1 + xi**2 - 2 * xi * mu)) for xi in x])


def solve_ghat(ns=4801, nx=2400, s_max=40.0):
    """LRA response function for c*K_o = 1: ghat' = -h ghat, h(s) = (1/4) int x^(-1/3) A(x) I(s x^(2/3)) dx
    (Yoshida, Ishihara & Kaneda 2003, eq. 23, isotropic inertial range). g(xi) = ghat(sqrt(c K_o) xi)."""
    s = np.linspace(0.0, s_max, ns)
    lx = np.linspace(np.log(1e-6), np.log(1e6), nx)
    x = np.exp(lx)
    kern = 0.25 * x**(-1 / 3) * A_of(x) * x
    g = np.exp(-0.3 * s**2)
    for it in range(800):
        I = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(s))])
        Iz = np.interp(np.outer(s, x**(2 / 3)), s, I, right=I[-1])
        h = np.sum(0.5 * (kern[1:] * Iz[:, 1:] + kern[:-1] * Iz[:, :-1]) * np.diff(lx), 1)
        H = np.concatenate([[0.0], np.cumsum(0.5 * (h[1:] + h[:-1]) * np.diff(s))])
        new = np.exp(-H)
        d = np.max(np.abs(new - g))
        g = 0.5 * g + 0.5 * new
        if d < 1e-12:
            break
    I = np.concatenate([[0.0], np.cumsum(0.5 * (g[1:] + g[:-1]) * np.diff(s))])
    return s, g, I[-1]


class ThetaLRA:
    """Theta-hat(r1, r2, r3) = int_0^inf ghat(r1 u) ghat(r2 u) ghat(r3 u) du, homogeneous of degree -1.
    Tabulated on the two smaller rates divided by the largest. The physical Theta is Theta-hat / sqrt(c K_o)."""

    def __init__(self, ns=4801, nx=2400, ntab=161):
        self.s, self.g, self.Ihat = solve_ghat(ns, nx)
        t = np.linspace(0.0, 1.0, ntab)**2                     # ratio grid, refined near zero
        u = self.s
        gu = self.g
        ga = np.interp(np.outer(t, u), u, gu, right=0.0)        # ghat(t_i u)
        wu = np.gradient(u); wu[0] *= 0.5; wu[-1] *= 0.5
        self.tab = np.einsum("u,iu,ju->ij", gu * wu, ga, ga, optimize=True)
        self.itp = RegularGridInterpolator((np.sqrt(t), np.sqrt(t)), self.tab, bounds_error=False, fill_value=None)

    def __call__(self, r1, r2, r3):
        r = np.sort(np.stack(np.broadcast_arrays(r1, r2, r3), -1), -1)
        rm = r[..., 2]
        pts = np.stack([np.sqrt(r[..., 0] / rm), np.sqrt(r[..., 1] / rm)], -1)
        return self.itp(pts) / rm


class ThetaEDQNM:
    """Theta = 1 / (mu (r1 + r2 + r3)); with rates r = k^(2/3) this is the EDQNM relaxation time."""

    def __init__(self, mu):
        self.mu = mu

    def __call__(self, r1, r2, r3):
        return 1.0 / (self.mu * (r1 + r2 + r3))


def a_coef(k, p, q):
    """x y + z^3 with x, y, z the cosines of the interior angles opposite k, p, q (z opposite the catalyst)."""
    x = (p * p + q * q - k * k) / (2 * p * q)
    y = (k * k + q * q - p * p) / (2 * k * q)
    z = (k * k + p * p - q * q) / (2 * k * p)
    return np.clip(x, -1, 1) * np.clip(y, -1, 1) + np.clip(z, -1, 1)**3


def catalyst_nodes(ns, ng, ls_min=np.log(1e-5), ls_max=np.log(1e4)):
    """Quadrature in ln s (trapezoid) and cos(gamma) (Gauss-Legendre on the two sides of rho = 1)."""
    ls = np.linspace(ls_min, ls_max, ns)
    wls = np.gradient(ls); wls[0] *= 0.5; wls[-1] *= 0.5
    s = np.exp(ls)
    xg, wg = np.polynomial.legendre.leggauss(ng)
    cstar = np.where(s < 2, -s / 2, 0.0)                         # rho = 1 at cos(gamma) = -s/2
    lo = np.stack([np.full(ns, -1.0), cstar], 1)
    hi = np.stack([cstar, np.full(ns, 1.0)], 1)
    c = lo[:, :, None] + 0.5 * (hi - lo)[:, :, None] * (xg[None, None, :] + 1)
    w = 0.5 * (hi - lo)[:, :, None] * wg[None, None, :] * wls[:, None, None]
    S = np.broadcast_to(s[:, None, None], c.shape)
    return S.reshape(-1), c.reshape(-1), w.reshape(-1)


def kernel_density(theta, S, C):
    """Theta * a * rho * s^(-2/3) per d(ln s) d(cos gamma), without K_o. Returns the density, rho and a."""
    rho = np.sqrt(1 + S * S + 2 * S * C)
    a = a_coef(rho, 1.0, S)
    th = theta(rho**(2 / 3), 1.0, S**(2 / 3))
    return th * a * rho * S**(-2 / 3), rho, a


def flux_integrals(theta, ns=1201, ng=48):
    """J+ and J- with F+- = K_o^2 J+- for a Theta that does not itself contain K_o."""
    S, C, w = catalyst_nodes(ns, ng)
    d, rho, a = kernel_density(theta, S, C)
    lr = np.log(rho)
    up = lr > 0
    out = dict(Jp=np.sum((w * d * lr)[up]), Jm=np.sum((w * d * -lr)[~up]))
    out["Jp_neg"] = np.sum((w * d * lr)[up & (a < 0)])
    out["Jm_neg"] = np.sum((w * d * -lr)[(~up) & (a < 0)])
    return out
