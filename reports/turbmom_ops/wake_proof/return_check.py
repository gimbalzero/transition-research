"""Unforced shear. Exact enclosures and a phase-averaged finite Fourier replay."""
from fractions import Fraction as F
from math import factorial
import numpy as np
from scipy.integrate import solve_ivp


def partial(n, m):
    return sum((-1)**k * F(3, 2)**(2*k+n) /
               (factorial(k)*factorial(n+k)) for k in range(m+1))


def evolve(N):
    # Midpoint-equivalent periodic quadrature exact for phase powers -1,0,1.
    n = np.arange(-N, N+1)
    theta, phi = np.meshgrid(2*np.pi*np.arange(4)/4, 2*np.pi*np.arange(4)/4)
    z = np.exp(1j*theta.reshape(-1, 1))
    init = (n == 0) + np.exp(1j*phi.reshape(-1, 1)) * (n == 1)
    nu = 1e-4

    def nonlinear(t, w):
        v = z*np.exp(-nu*t)/2
        a = np.pad(w, ((0, 0), (1, 1)))
        return -1j*(v*a[:, :-2] + v.conj()*a[:, 2:])

    def rhs(t, y):
        w = y.reshape(init.shape)
        return (nonlinear(t, w)-nu*(1+n*n)*w).ravel()

    sol = solve_ivp(rhs, (0, 3), init.ravel(), method='DOP853', rtol=1e-12,
                    atol=1e-14, t_eval=[0.1, 3])
    assert sol.success
    for t, y in zip(sol.t, sol.y.T):
        w = y.reshape(init.shape)
        mean = w[:, N].mean()
        force = nonlinear(t, w)[:, N].mean()
        tri = (z[:, 0]*w[:, N+1]*w[:, N+2].conj()).mean().imag
        assert max(abs(mean.imag), abs(force.imag)) < 1e-12
        print(N, t, 'triple, mean, force', *(f'{x:.10f}' for x in
                                           (tri, mean.real, force.real)))
        if t < 1:
            assert (mean.conjugate()*force).real < 0
        else:
            assert tri > .06 and mean.real < -.24 and force.real < -.32
    return np.array([tri, mean.real, force.real])


if __name__ == '__main__':
    assert partial(0, 10) < F(-26, 100)
    assert partial(1, 9) > F(339, 1000)
    assert 2*F(339, 1000)**2/3 - F(2*(21+33), 10000) > F(6, 100)
    assert F(339, 1000) - F(21+3, 10000) > F(32, 100)
    assert np.max(abs(evolve(12)-evolve(20))) < 1e-10
