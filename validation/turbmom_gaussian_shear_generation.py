"""Check short-time nonlinear stress production for Gaussian Fourier modes."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product

import numpy as np
import sympy as sp

TRIAD = ((2, 3), (3, -2), (-5, -1))
VARIANCES = sp.symbols("n_p n_q n_r", nonnegative=True)
EXAMPLE = dict(zip(VARIANCES, (1, 2, 3)))  # Analytic choices, never inferred from data.
X = sp.symbols("xp yp xq yq xr yr", real=True)


def norm2(k):
    return k[0]**2 + k[1]**2


def neg(k):
    return (-k[0], -k[1])


def bilinear(left, right):
    """B(a,b) = -u(a)·grad(b), in Fourier vorticity coefficients."""
    out = defaultdict(lambda: sp.S.Zero)
    for p, a in left.items():
        for q, b in right.items():
            cross = p[0] * q[1] - p[1] * q[0]
            if cross:
                out[p[0] + q[0], p[1] + q[1]] -= sp.Rational(cross, norm2(p)) * a * b
    return {k: sp.expand(value) for k, value in out.items() if value != 0}


@lru_cache(None)
def gaussian_monomial(powers):
    if any(power % 2 for power in powers):
        return sp.S.Zero
    value = sp.S.One
    for power, variance in zip(powers, [v for v in VARIANCES for _ in range(2)]):
        if power:
            value *= sp.factorial2(power - 1) * (variance / 2)**(power // 2)
    return value


def expectation(polynomial):
    return sum(
        coeff * gaussian_monomial(powers)
        for powers, coeff in sp.Poly(polynomial, *X).terms()
    )


omega = {}
for i, k in enumerate(TRIAD):
    value = X[2*i] + sp.I * X[2*i+1]
    omega[k], omega[neg(k)] = value, sp.conjugate(value)

dot = bilinear(omega, omega)
left = bilinear(dot, omega)
right = bilinear(omega, dot)
generated = omega.keys() | dot.keys()
ddot_power = {}
for k in sorted(generated):
    a, b = omega.get(k, sp.S.Zero), dot.get(k, sp.S.Zero)
    c = left.get(k, sp.S.Zero) + right.get(k, sp.S.Zero)
    ddot_power[k] = expectation(2 * b * sp.conjugate(b) + 2 * sp.re(sp.conjugate(a) * c))

energy_rate_two = sum(v / (2 * norm2(k)) for k, v in ddot_power.items())
enstrophy_rate_two = sum(ddot_power.values()) / 2
shear_rate_two = sum(-sp.Rational(k[0] * k[1], norm2(k)**2) * v for k, v in ddot_power.items())
assert sp.expand(energy_rate_two) == sp.expand(enstrophy_rate_two) == 0
general_curvature = sp.factor(shear_rate_two)
print(f"general full shear curvature: {general_curvature}")
energy_rate_two = energy_rate_two.subs(EXAMPLE)
enstrophy_rate_two = enstrophy_rate_two.subs(EXAMPLE)
shear_rate_two = shear_rate_two.subs(EXAMPLE)
print(f"full Euler: energy curvature {energy_rate_two}, enstrophy curvature {enstrophy_rate_two}")
print(f"full Euler: shear covariance curvature {shear_rate_two} ({float(shear_rate_two):+.8f})")

p, q, r = TRIAD
initial_bispectrum = sp.re(omega[p]*omega[q]*omega[r])
generated_bispectrum = sp.re(dot[p]*omega[q]*omega[r] + omega[p]*dot[q]*omega[r] + omega[p]*omega[q]*dot[r])
assert expectation(initial_bispectrum) == 0
rate = sp.factor(expectation(generated_bispectrum))
assert sp.simplify(rate - VARIANCES[2] * (VARIANCES[1] - VARIANCES[0]) / 2) == 0
print(f"general original bispectrum rate: {rate}")
rate = rate.subs(EXAMPLE)
assert rate == sp.Rational(3, 2)
triad_curvature = -sp.Rational(24, 169) * rate
print(f"original triad: mean bispectrum starts at zero, rate {rate}")
print(f"original triad: shear covariance curvature contribution {triad_curvature}")
print(f"other triads: shear covariance curvature contribution {shear_rate_two - triad_curvature}")

# For the chosen geometry, keeping only the seeded triad can predict the
# opposite sign from the full equation.
reverse = dict(zip(VARIANCES, (1, sp.Rational(4, 3), 1)))
full_reverse = general_curvature.subs(reverse)
triad_reverse = -sp.Rational(24, 169) * sp.factor(expectation(generated_bispectrum)).subs(reverse)
assert full_reverse == sp.Rational(88, 12675)
assert triad_reverse == -sp.Rational(4, 169)

# Independently evaluate the quadratic velocity–vorticity advection on a
# physical grid and average using Gaussian quadrature exact for degree four.
def direct_curvature(variances):
    size = 32
    axes = np.fft.fftfreq(size, 1 / size)
    x, y = np.meshgrid(axes, axes, indexing="ij")
    radius = x**2 + y**2
    inverse = np.divide(1, radius, out=np.zeros_like(radius), where=radius > 0)
    nodes, weights = np.polynomial.hermite.hermgauss(3)
    weights /= np.sqrt(np.pi)
    samples = tuple(product(range(3), repeat=6))

    def physical(hat):
        return np.fft.ifft2(hat, norm="forward").real

    def velocity(hat):
        return physical(1j * y * inverse * hat), physical(-1j * x * inverse * hat)

    def advection(advector, scalar):
        u, v = advector
        return -u * physical(1j * x * scalar) - v * physical(1j * y * scalar)

    weighted = 0.0
    for start in range(0, len(samples), 32):
        indices = np.array(samples[start:start+32])
        values = nodes[indices] * np.repeat(np.sqrt(variances), 2)
        shape = (len(indices), size, size)
        hat = np.zeros(shape, complex)
        for i, (p, q) in enumerate(TRIAD):
            mode = values[:, 2*i] + 1j*values[:, 2*i+1]
            hat[:, p, q] = mode
            hat[:, -p, -q] = mode.conjugate()
        u, v = velocity(hat)
        dot_hat = np.fft.fft2(advection((u, v), hat), norm="forward")
        u_t, v_t = velocity(dot_hat)
        ddot_hat = np.fft.fft2(
            advection((u_t, v_t), hat) + advection((u, v), dot_hat), norm="forward"
        )
        u_tt, v_tt = velocity(ddot_hat)
        covariance_curvature = np.mean(u_tt*v + 2*u_t*v_t + u*v_tt, axis=(-2, -1))
        weighted += float(np.dot(covariance_curvature, np.prod(weights[indices], axis=1)))
    return weighted


direct = direct_curvature(np.array([1.0, 4/3, 1.0]))
assert abs(direct - float(full_reverse)) < 1e-12
print(f"sign-reversal example: original triad {triad_reverse}, full equation {full_reverse}")
print(f"independent physical-grid Gaussian quadrature: {direct:+.8f}")


def pair_response(p, q):
    """Sum the two possible third modes from conjugate-symmetric pairs."""
    curvature = sp.S.Zero
    for partner in (q, neg(q)):
        area = p[0] * partner[1] - p[1] * partner[0]
        if area == 0:
            continue
        third = (-p[0] - partner[0], -p[1] - partner[1])
        modes = (p, partner, third)
        a, b, c = (sp.Rational(1, norm2(k)) for k in modes)
        coefficients = (-area * (b - c), -area * (c - a), -area * (a - b))
        stress_weights = (-2 * sp.Rational(k[0] * k[1], norm2(k)**2) for k in modes)
        curvature += 2 * coefficients[2] * sum(w * d for w, d in zip(stress_weights, coefficients))
    return curvature


pair_total = sp.S.Zero
for i, j in combinations(range(len(TRIAD)), 2):
    response = pair_response(TRIAD[i], TRIAD[j])
    pair_total += response * VARIANCES[i] * VARIANCES[j]
    print(f"arbitrary-spectrum pair kernel for {TRIAD[i]}, {TRIAD[j]}: {response}")
assert sp.expand(pair_total - general_curvature) == 0
print("pair-kernel minus full Gaussian convolution: 0")

# Long-/short-wave expansion at fixed orientation of the short wave.
long, a, b = sp.symbols("ell a b", real=True)
Q = a**2 + b**2


def separated_route(sign, normal_difference=False):
    p, q, r = (long, 0), (sign*a, sign*b), (-long-sign*a, -sign*b)
    modes = (p, q, r)
    alpha_p, alpha_q, alpha_r = (1 / norm2(k) for k in modes)
    area = sign * long * b
    coefficients = (
        -area * (alpha_q-alpha_r), -area * (alpha_r-alpha_p), -area * (alpha_p-alpha_q)
    )
    if normal_difference:
        weights = (2*(y**2-x**2) / norm2((x, y))**2 for x, y in modes)
    else:
        weights = (-2*x*y / norm2((x, y))**2 for x, y in modes)
    return sp.factor(2 * coefficients[2] * sum(w * d for w, d in zip(weights, coefficients)))


for normal_difference, residue, finite in (
    (False, 4*b**3*(3*a**2-b**2) / Q**3, -48*a*b**3*(a**2-b**2) / Q**4),
    (True, -32*a*b**4 / Q**3, 32*b**4*(5*a**2-b**2) / Q**4),
):
    plus = separated_route(1, normal_difference)
    minus = separated_route(-1, normal_difference)
    assert sp.simplify(sp.limit(long*plus, long, 0) - residue) == 0
    assert sp.simplify(sp.limit(long*minus, long, 0) + residue) == 0
    total = sp.factor(plus + minus)
    assert sp.simplify(sp.limit(total, long, 0) - finite) == 0
    label = "normal stress difference" if normal_difference else "shear covariance"
    print(f"{label}: opposite long-wave poles cancel, finite limit {sp.factor(finite)}")
