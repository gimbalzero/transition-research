"""Module 3b: the alpha-quadrature for the one-time transfer at k = e_theta.
T(k) = int d^2p  t(k, p, k - p) over the whole horizontal plane, t the ordered triad.  Since p -> k - p maps the plane
to itself, T = int_H [t(k, p, k - p) + t(k, k - p, p)] d^2p over the half-plane H = {p.k < 1/2} (|p| < |k - p|), so
q = 0 is outside H and the only singular point, p = 0, is the polar origin.  Polar p = rho (cos(theta + psi),
sin(theta + psi)); Gauss-Legendre in psi and in s = ln rho (d^2p = rho^2 ds dpsi):
  arc 1, |psi| < psi_c:          rho in (rho_min, 1/(2 cos psi))    (psi_c = arccos(1/(2 rho_cap)))
  arc 2, psi_c < psi < 2pi-psi_c: rho in (rho_min, rho_cap).
The parts rho < rho_min and rho > rho_cap are cut; their size is measured by varying the cuts."""
import numpy as np


def _gl(a, b, n):
    x, w = np.polynomial.legendre.leggauss(n)
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


def alpha_quadrature(theta, npsi, nrho, rho_min=1e-2, rho_cap=1e2):
    """Nodes p (N, 2) and weights (N,) on the half-plane H for k = e_theta."""
    psic = np.arccos(1.0 / (2 * rho_cap))
    P, W = [], []
    for (a, b), bounded in (((-psic, psic), True), ((psic, 2 * np.pi - psic), False)):
        ps, wps = _gl(a, b, npsi)
        for psi, wp in zip(ps, wps):
            rmax = 1.0 / (2 * np.cos(psi)) if bounded else rho_cap
            s, ws = _gl(np.log(rho_min), np.log(rmax), nrho)
            rho = np.exp(s)
            ang = theta + psi
            P.append(np.stack([rho * np.cos(ang), rho * np.sin(ang)], 1))
            W.append(wp * ws * rho**2)
    return np.concatenate(P), np.concatenate(W)


def transfer_theta(cache, theta, quad, wt):
    """noise, damping (3n x 3n) at k = e_theta, summed over the alpha nodes and both orders."""
    from .assemble import triad_rate
    k = (np.cos(theta), np.sin(theta))
    P, W = quad
    noise = damp = 0.0
    for p, w in zip(P, W):
        q = (k[0] - p[0], k[1] - p[1])
        for x in ((p[0], p[1]), q):
            nz, dp = triad_rate(cache, k, x, wt)
            noise = noise + w * nz; damp = damp + w * dp
    return noise, damp
