"""Verify the three-dimensional Gaussian Euler polarization pair kernel."""
from itertools import combinations, product

import numpy as np
import sympy as sp

X, Y, Z = (sp.eye(3)[:, i] for i in range(3))


def project(k, u):
    norm = k.dot(k)
    return u - k * k.dot(u) / norm if norm else sp.zeros(3, 1)


def outer_symmetric(a, b):
    return a * b.T + b * a.T


def route(p, e, q, f):
    b = project(p + q, q.dot(e)*f + p.dot(f)*e)
    feedback_p = project(p, p.dot(b)*f + p.dot(f)*b)
    feedback_q = project(q, q.dot(b)*e + q.dot(e)*b)
    return 4*b*b.T - 2*outer_symmetric(feedback_p, e) - 2*outer_symmetric(feedback_q, f)


def pair_kernel(p, e, q, f):
    return (route(p, e, q, f) + route(p, e, -q, f)).applyfunc(sp.factor)


def initial_tensor(modes, power):
    return sum((2*n * k.dot(k)**power * e*e.T for k, e, n in modes), sp.zeros(3))


def stress_curvature(modes):
    result = sp.zeros(3)
    for (p, e, n_p), (q, f, n_q) in combinations(modes, 2):
        result += n_p*n_q * pair_kernel(p, e, q, f)
    assert sp.simplify(result.trace()) == 0
    return result


def directional_polarization(modes):
    directions = {}
    for k, e, n in modes:
        ray = tuple(k / sp.sqrt(k.dot(k)))
        directions[ray] = directions.get(ray, sp.zeros(3)) + n*e*e.T
    return directions


fixed = ((Z, Y, 1), (X-Y-Z, X+Z, 1))
modes_a = ((X, Y, 1), (2*X, Z, 1)) + fixed
modes_b = ((X, Z, 1), (2*X, Y, 1)) + fixed
assert all(p == q and n*e.dot(e) == m*f.dot(f)
           for (p, e, n), (q, f, m) in zip(modes_a, modes_b))
assert initial_tensor(modes_a, 0) == initial_tensor(modes_b, 0)
assert directional_polarization(modes_a) == directional_polarization(modes_b)
expected_a, expected_b = sp.Rational(2020, 363), -sp.Rational(488, 363)
assert stress_curvature(modes_a)[0, 1] == expected_a
assert stress_curvature(modes_b)[0, 1] == expected_b
print("Matched wavevector energies, directional polarization and one-point stresses.")
print(f"Initial uv curvature A: {expected_a}; B: {expected_b}")

m = sp.symbols("m", positive=True)
g = sp.factor((pair_kernel(m*X, Y, X-Y-Z, X+Z) - pair_kernel(m*X, Z, X-Y-Z, X+Z))[0, 1])
assert sp.simplify(g + 24*m**2*(m**2-3)/(m**4+2*m**2+9)) == 0
assert (pair_kernel(m*X, Y, Z, Y) - pair_kernel(m*X, Z, Z, Y))[0, 1] == 0
print(f"Polarization-exchange kernel on the same ray: {g}")
weights = [sp.Rational(value, 10) for value in (5, -8, 3)]


def moment_matched(sign):
    return tuple(entry for i, weight in enumerate(weights, 1) for entry in (
        (i * X, Y, 1+sign*weight),
        (i * X, Z, 1-sign*weight),
    )) + fixed


enriched_a, enriched_b = moment_matched(1), moment_matched(-1)
for power in (0, 1):
    assert initial_tensor(enriched_a, power) == initial_tensor(enriched_b, power)
correction = stress_curvature(enriched_a)[0, 1] - stress_curvature(enriched_b)[0, 1]
assert correction == sp.Rational(16, 11)
print(f"Matching the dissipation tensor as well: curvature difference {correction}")


def independent_grid(modes):
    # Zero plus five phases, with probability 1/2 on zero, has the circular
    # Gaussian moments through degree four. Each nonzero amplitude has radius
    # sqrt(2 n). Tensor quadrature for the four independent coefficients.
    size = 16
    grid = np.fft.fftfreq(size, 1 / size)
    wave = np.array(np.meshgrid(grid, grid, grid, indexing="ij"))
    radius = np.sum(wave**2, axis=0)
    inverse = np.divide(1, radius, out=np.zeros_like(radius), where=radius > 0)
    nodes = np.r_[0, np.sqrt(2) * np.exp(2j*np.pi*np.arange(5)/5)]
    weights = np.r_[0.5, np.full(5, 0.1)]
    combinations_ = np.array(list(product(range(6), repeat=len(modes))))

    def physical(hat):
        return np.fft.ifftn(hat, axes=(-3, -2, -1), norm="forward").real

    def bilinear(first, second_hat):
        advection = sum(
            first[:, j:j+1] * physical(1j * wave[j] * second_hat) for j in range(3)
        )
        hat = -np.fft.fftn(advection, axes=(-3, -2, -1), norm="forward")
        return hat - wave * (np.sum(wave * hat, axis=1, keepdims=True) * inverse)

    total = 0.0
    for start in range(0, len(combinations_), 24):
        indices = combinations_[start:start+24]
        amplitudes = nodes[indices]
        hat = np.zeros((len(indices), 3, size, size, size), complex)
        for j, (k, e, weight) in enumerate(modes):
            i1, i2, i3 = map(int, k)
            values = amplitudes[:, j:j+1]*np.sqrt(float(weight))*np.array(e, float).ravel()
            hat[:, :, i1, i2, i3] = values
            hat[:, :, -i1, -i2, -i3] = values.conj()
        velocity = physical(hat)
        dot_hat = bilinear(velocity, hat)
        dot = physical(dot_hat)
        ddot = physical(bilinear(dot, hat) + bilinear(velocity, dot_hat))
        samples = np.mean(
            ddot[:, 0]*velocity[:, 1] + 2*dot[:, 0]*dot[:, 1] + velocity[:, 0]*ddot[:, 1],
            axis=(-3, -2, -1),
        )
        total += np.dot(samples, np.prod(weights[indices], axis=1))
    return total


for label, modes, expected in (("A", modes_a, expected_a), ("B", modes_b, expected_b)):
    direct = independent_grid(modes)
    assert abs(direct - float(expected)) < 2e-12
    print(f"Independent 3-D projected-grid calculation {label}: {direct:+.8f}")

# Explicit moment-null exchanges, then verify the scaled oblique workhorse.
for highest in (1, 2, 3):
    modes = list(range(1, highest+3))
    moment_matrix = sp.Matrix([[i**(2*j) for i in modes] for j in range(highest+1)])
    exchange = moment_matrix.nullspace()[0]
    retained_response = sum(weight*g.subs(m, i) for weight, i in zip(exchange, modes))
    assert retained_response != 0
    print(f"Moment matches through radius power {2*highest}: nonzero exact response {retained_response}")

for a in (2, 3):
    for radius in (1, 2, 4):
        oblique = a*(X-Y-Z)
        measured = (pair_kernel(radius*X, Y, oblique, X+Z)
                    - pair_kernel(radius*X, Z, oblique, X+Z))[0, 1]
        assert measured == a**2 * g.subs(m, sp.Rational(radius, a))
print("Scaled oblique-mode exchange law: exact checks passed.")
