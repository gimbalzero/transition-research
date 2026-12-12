"""Verify an exact equal-radius triad stress tendency from 2-D Euler."""
from collections import defaultdict
from fractions import Fraction

import numpy as np

TRIAD = ((2, 1), (2, -1), (-4, 0))


def neg(mode):
    return (-mode[0], -mode[1])


def radius_sq(mode):
    return mode[0]**2 + mode[1]**2


def cross(left, right):
    return left[0] * right[1] - left[1] * right[0]


def exact_rates(sign):
    omega = {k: sign for a in TRIAD for k in (a, neg(a))}
    tendency = defaultdict(Fraction)
    for a, va in omega.items():
        for b, vb in omega.items():
            target = (a[0] + b[0], a[1] + b[1])
            tendency[target] -= Fraction(cross(a, b) * va * vb, radius_sq(a))
    return tuple(2 * omega[k] * tendency[k] / radius_sq(k) for k in TRIAD)


def grid_check(sign):
    n = 32
    shape = (n, n)
    omega_hat = np.zeros(shape, complex)
    for mode in TRIAD:
        for k in (mode, neg(mode)):
            omega_hat[k] = sign
    axis = np.fft.fftfreq(n, 1 / n)
    kx, ky = np.meshgrid(axis, axis, indexing="ij")
    inverse_radius_sq = np.zeros(shape)
    radius_squared = kx**2 + ky**2
    np.divide(1, radius_squared, out=inverse_radius_sq, where=radius_squared > 0)

    def physical(coefficient):
        return np.fft.ifft2(coefficient, norm="forward").real

    u = physical(1j * ky * inverse_radius_sq * omega_hat)
    v = physical(-1j * kx * inverse_radius_sq * omega_hat)
    omega_dot = -u * physical(1j * kx * omega_hat) - v * physical(1j * ky * omega_hat)
    omega_dot_hat = np.fft.fft2(omega_dot, norm="forward")
    u_dot = physical(1j * ky * inverse_radius_sq * omega_dot_hat)
    v_dot = physical(-1j * kx * inverse_radius_sq * omega_dot_hat)
    return np.mean(u * v), np.mean(u_dot * v + u * v_dot)


for sign in (+1, -1):
    rates = exact_rates(sign)
    shell_rates = defaultdict(Fraction)
    stress_rate = Fraction(0)
    for k, rate in zip(TRIAD, rates):
        shell_rates[radius_sq(k)] += rate
        stress_rate += Fraction(-2 * k[0] * k[1], radius_sq(k)) * rate
    enstrophy_rate = sum(radius_sq(k) * rate for k, rate in zip(TRIAD, rates))
    assert rates == (Fraction(11 * sign, 50), Fraction(-11 * sign, 50), 0)
    assert all(rate == 0 for rate in shell_rates.values())
    assert enstrophy_rate == 0
    assert stress_rate == Fraction(-44 * sign, 125)
    grid_c, grid_rate = grid_check(sign)
    assert abs(grid_c) < 1e-13
    assert abs(grid_rate - float(stress_rate)) < 1e-13
    print(f"sign {sign:+}: pair energy rates {', '.join(map(str, rates))}")
    print(f"sign {sign:+}: every shell energy rate zero, enstrophy rate {enstrophy_rate}")
    print(f"sign {sign:+}: stress rate {stress_rate}; grid check {grid_rate:+.6f}")
