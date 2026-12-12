"""Check the exact moment matches and direct Fourier wake response."""

from collections import defaultdict

import numpy as np
import sympy as sp

RADII = (1, 2, 3, 4)
EXCHANGE = tuple(map(sp.Rational, ("-7/162", "28/81", "-1/2", "16/81")))
SIDEBANDS = {-1: 0.125, 0: 1.0, 1: 0.125}
TARGET = (0, 1, 0)


def sum_wavevectors(a, b):
    return tuple(x + y for x, y in zip(a, b))


def bilinear(first, second):
    """Fourier coefficients of minus the projected advective derivative."""
    advected = defaultdict(lambda: np.zeros(3, complex))
    for p, a in first.items():
        for q, b in second.items():
            k = sum_wavevectors(p, q)
            advected[k] += -1j * np.dot(k, a) * b
    for k, v in advected.items():
        k_array = np.array(k)
        norm_sq = k_array @ k_array
        if norm_sq:
            v -= k_array * (k_array @ v) / norm_sq
    return advected


def add_conjugate(field, k, amplitude):
    field[k] = np.array(amplitude, complex)
    field[tuple(-x for x in k)] = field[k].conj()


def stress_coefficient(first, second):
    return sum(a[0] * second.get(tuple(t - p for t, p in zip(TARGET, k)), (0, 0, 0))[1]
               for k, a in first.items())


def direct_response(scale, radius, y_polarization):
    field = {}
    for j, amplitude in SIDEBANDS.items():
        k = (scale * radius, j, 0)
        polarization = np.array((-j / k[0], 1, 0) if y_polarization else (0, 0, 1))
        add_conjugate(field, k, amplitude * polarization)
    add_conjugate(field, (scale, -scale, -scale), (1, 0, 1))
    assert all(abs(np.dot(k, a)) < 1e-13 for k, a in field.items())
    first = bilinear(field, field)
    left = bilinear(first, field)
    right = bilinear(field, first)
    second = {k: left[k] + right[k] for k in left.keys() | right.keys()}
    # Pure ray contributions vanish by x reflection. The single oblique
    # carrier has zero self-advection. Horizontal averaging cancels each
    # carrier's phase, so the mixed fourth moment equals the unit-mode result.
    return (stress_coefficient(second, field) + 2 * stress_coefficient(first, first)
            + stress_coefficient(field, second))


def main():
    for power in (-2, 0, 2):
        assert sum(delta * sp.Rational(m)**power for m, delta in zip(RADII, EXCHANGE)) == 0
    assert max(map(abs, EXCHANGE)) < 1
    print("Stress and dissipation matches: moments at powers -2, 0 and 2 vanish exactly.")

    homogeneous = sum(-48 * delta * m**2 * (m**2 - 3) / (m**4 + 2*m**2 + 9)
                      for m, delta in zip(RADII, EXCHANGE))
    assert homogeneous == sp.Rational(24080, 8019)
    expected = homogeneous / 4
    print(f"Predicted normalized Fourier coefficient: {expected}.")

    errors = []
    for scale in (8, 16, 32, 64, 128):
        result = sum(2 * float(delta) * (direct_response(scale, m, True)
                                        - direct_response(scale, m, False))
                     for m, delta in zip(RADII, EXCHANGE)) / scale**2
        assert abs(result.imag) < 1e-10
        error = abs(result.real - float(expected))
        errors.append(error)
        print(f"N={scale:3d}  direct {result.real:.9f}  absolute error {error:.3e}")
    assert all(fine < coarse for coarse, fine in zip(errors, errors[1:]))
    assert errors[-1] < 0.002 * abs(float(expected))


if __name__ == "__main__":
    main()
