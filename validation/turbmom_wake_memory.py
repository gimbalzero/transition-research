"""Independent viscous wake moment and half-width checks, no fitted inputs."""

from itertools import product
from math import exp, factorial, sqrt

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import eval_hermitenorm, roots_hermitenorm


def check_transform():
    p, t = sp.symbols("p t", positive=True)
    transform = 0
    for word in product((-3, -1, 1, 3), repeat=4):
        if sum(word) or sum(abs(k) == 3 for k in word) % 2 == 0:
            continue
        terms = [word[j:] for j in range(4)]
        rates = [sum(k*k for k in tail) + sum(tail)**2 for tail in terms]
        transform += 3 / (p * sp.prod(p + rate for rate in rates))
    formula = (sp.Rational(13, 1512) - 7*sp.exp(-2*t)/400 + sp.exp(-6*t)/72
               + (sp.Rational(19, 1800) - t/30)*sp.exp(-12*t)
               - sp.exp(-14*t)/56 + sp.exp(-18*t)/432)
    assert sp.cancel(sp.laplace_transform(formula, t, p, noconds=True) - transform) == 0
    assert sp.limit(formula / t**4, t, 0) == 1
    assert sp.limit(formula, t, sp.oo) == sp.Rational(13, 1512)
    print("Exact transform, short-time coefficient 1 and long-time memory 13/1512 verified.")
    return sp.lambdify(t, formula, "numpy")


def velocity_product(values, time, a, b, rate):
    """Cosine multiplication on a zero-extended Fourier grid in z."""
    out = np.zeros_like(values)
    for k, amplitude in ((1, a), (3, b)):
        weight = 0.5 * amplitude * exp(-k*k*rate*time)
        out[..., k:] += weight * values[..., :-k]
        out[..., :-k] += weight * values[..., k:]
    return out


def moments(a, b, rate, time, degree, tolerance):
    # Forward conditional displacement moments at fixed final z.
    radius = 3 * degree
    frequencies = np.arange(-radius, radius + 1)
    initial = np.zeros((degree + 1, len(frequencies)))
    initial[0, radius] = 1

    def rhs(t, vector):
        state = vector.reshape(initial.shape)
        change = -rate * frequencies**2 * state
        change[1:] += np.arange(1, degree + 1)[:, None] * velocity_product(
            state[:-1], t, a, b, rate)
        return change.ravel()

    result = solve_ivp(rhs, (0, time), initial.ravel(), method="DOP853",
                       rtol=tolerance, atol=tolerance / 100)
    assert result.success
    return result.y[:, -1].reshape(initial.shape)[:, radius]


def half_width(profile):
    half = profile(0) / 2
    return brentq(lambda x: profile(x) - half, 0, 3, xtol=1e-13)


def direct_width(a, b, rate, time, scale, radius, nodes, tolerance):
    # Integrate the velocity PDE in Fourier y,z directly, then invert in y
    # by Gauss-Hermite quadrature with the molecular Gaussian factored out.
    wave, weights = roots_hermitenorm(nodes)
    frequencies = np.arange(-radius, radius + 1)
    initial = np.zeros((nodes, len(frequencies)), complex)
    initial[:, radius] = 1

    def rhs(t, vector):
        state = vector.reshape(initial.shape)
        advection = velocity_product(state, t, a, b, rate)
        return (-rate * frequencies**2 * state - 1j * wave[:, None] / scale * advection).ravel()

    result = solve_ivp(rhs, (0, time), initial.ravel(), method="DOP853",
                       rtol=tolerance, atol=tolerance / 100)
    assert result.success
    spectrum = result.y[:, -1].reshape(initial.shape)[:, radius]
    return half_width(lambda x: np.dot(weights, spectrum * np.exp(1j * wave * x)).real)


def main():
    memory = check_transform()
    # Nondimensional initial sigma = 1, k = 1, nu = 1/4, a = 3/5, |b| = 1.
    rate, time, a, b = 0.25, 1.0, 0.6, 1.0
    scale = sqrt(1 + 2 * rate * time)
    predicted = a**3 * b * memory(rate*time) / rate**4
    print(f"Predicted fourth-moment split at t=1: {predicted:.10f}")
    for radius, nodes, degree, tol in ((12, 24, 16, 1e-9), (20, 40, 22, 1e-11)):
        widths = []
        responses = []
        for sign in (1, -1):
            values = moments(a, sign*b, rate, time, degree, tol)
            responses.append(values)
            weights = [values[j] / (factorial(j) * scale**j) for j in range(0, degree+1, 2)]

            def profile(x):
                return exp(-x*x/2) * sum(w * eval_hermitenorm(2*i, x) for i, w in enumerate(weights))

            reduced = scale * half_width(profile)
            direct = scale * direct_width(a, sign*b, rate, time, scale, radius, nodes, tol)
            assert abs(reduced - direct) < 1e-7
            widths.append(direct)
            print(f"degree={degree} radius={radius} nodes={nodes} sign={sign:+d} "
                  f"moments={reduced:.9f} PDE={direct:.9f}")
        difference = responses[0][:5] - responses[1][:5]
        assert np.max(abs(difference[:4])) < 1e-9
        assert abs(difference[4] - predicted) < 1e-9
        assert widths[0] < widths[1]
        print(f"Fourth-moment split {difference[4]:.10f}, half-width split {widths[0]-widths[1]:.9f}")


if __name__ == "__main__":
    main()
