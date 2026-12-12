"""Check the nonlinear half-width acceleration of paired periodic wakes."""
from collections import defaultdict
from fractions import Fraction as F

import numpy as np

TRIAD = ((2, 3), (3, -2), (-5, -1))
ENVELOPE = {-1: F(1, 8), 0: F(1), 1: F(1, 8)}
EXPECTED_LIMIT = F(36, 169)


def initial_vorticity(n):
    omega = {}
    for carrier in TRIAD:
        for sign in (-1, 1):
            px, py = carrier
            radius_squared = px**2 + py**2
            for sideband, amplitude in ENVELOPE.items():
                kx, ky = (sign * n * px, sign * n * py + sideband)
                omega[kx, ky] = amplitude * F(kx**2 + ky**2, n * radius_squared)
    return omega


def vorticity_tendency(omega):
    values = defaultdict(F)
    for (ax, ay), first in omega.items():
        for (bx, by), second in omega.items():
            wave = (ax + bx, ay + by)
            values[wave] -= F(ax * by - ay * bx, ax**2 + ay**2) * first * second
    return values


def shear_tendency_coefficients(omega, tendency):
    # Products of two factors of i give the sign in the coefficient below.
    result = defaultdict(F)
    for (ax, ay), old in omega.items():
        for (bx, by), new in tendency.items():
            if ax + bx != 0:
                continue
            result[ay + by] += F(ay * bx + ax * by, (ax**2 + ay**2) * (bx**2 + by**2)) * old * new
    return result


def half_width_response(n):
    omega = initial_vorticity(n)
    coefficients = shear_tendency_coefficients(omega, vorticity_tendency(omega))
    nonzero = {j: value for j, value in coefficients.items() if value}
    assert all(nonzero.get(-j) == value for j, value in nonzero.items())
    # Two initial conditions are negatives of one another in the fluctuations.
    # Their cubic shear tendencies have opposite signs. The derivative at the
    # centre vanishes. At h = pi/2 the base deficit gradient is -1.
    sine = (0, 1, 0, -1)
    return 2 * sum(-j * value * sine[j % 4] for j, value in nonzero.items())


def direct_check(n):
    size = 128
    omega_hat = np.zeros((size, size), complex)
    for mode, value in initial_vorticity(n).items():
        omega_hat[mode] = float(value)
    grid = np.fft.fftfreq(size, 1 / size)
    kx, ky = np.meshgrid(grid, grid, indexing="ij")
    radius_squared = kx**2 + ky**2
    inverse = np.zeros_like(radius_squared)
    np.divide(1, radius_squared, out=inverse, where=radius_squared > 0)

    def physical(hat):
        return np.fft.ifft2(hat, norm="forward").real

    u = physical(1j * ky * inverse * omega_hat)
    v = physical(-1j * kx * inverse * omega_hat)
    advection = u * physical(1j * kx * omega_hat) + v * physical(1j * ky * omega_hat)
    tendency = np.fft.fft2(-advection, norm="forward")
    u_dot = physical(1j * ky * inverse * tendency)
    v_dot = physical(-1j * kx * inverse * tendency)
    shear_rate = np.mean(u_dot * v + u * v_dot, axis=0)
    gradient = np.fft.ifft(1j * grid * np.fft.fft(shear_rate)).real
    return 2 * gradient[size // 4], gradient[0]


print(f"predicted limiting width-acceleration difference divided by N: {EXPECTED_LIMIT}")
last_error = float("inf")
for n in (2, 4, 8, 16, 32, 64):
    acceleration = half_width_response(n)
    ratio = acceleration / n
    error = abs(ratio - EXPECTED_LIMIT)
    assert acceleration > 0
    assert error < last_error
    last_error = error
    print(f"N={n:2d}: difference {float(acceleration):.8f}, ratio {float(ratio):.8f}, error {float(error):.3e}")
direct_width, direct_centre = direct_check(4)
assert abs(direct_centre) < 1e-11
assert abs(direct_width - float(half_width_response(4))) < 1e-11
print(f"N=4 physical-grid check: difference {direct_width:.8f}, centre derivative zero within tolerance")

# Enumerate allowed zero-sums for simple finite supports. Absence through 9 is
# a finite check of the translation-symmetry examples, not the general proof.
for support, expected in (((2, 3, 5), 3), ((1, 4), 5), ((2, 5), 7), ((1, 3, 5), None)):
    signed = support + tuple(-k for k in support)
    achievable = {0}
    first_odd = None
    for order in range(1, 10):
        achievable = {a + b for a in achievable for b in signed}
        if order % 2 and 0 in achievable:
            first_odd = order
            break
    assert first_odd == expected
    print(f"positive modes {support}: first allowed odd order through 9 = {first_odd}")
