"""Rational enclosure of the two viscous half-widths at t=1, nu=1/4."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial

# The conditional moments have a finite basis t^p exp(-r t/4).
# For frequency k, each forcing term gives a scalar ODE with decay k^2/4.
def advance(previous, order, sign):
    forcing = defaultdict(Q)
    for (k, rate, power), value in previous.items():
        for jump, amplitude in ((1, Q(3, 5)), (3, Q(sign))):
            for direction in (-1, 1):
                key = k + direction*jump, rate + jump**2, power
                forcing[key] += order * amplitude * value / 2

    result = defaultdict(Q)
    for (k, rate, power), value in forcing.items():
        gap = Q(k*k - rate, 4)
        if gap == 0:
            result[k, rate, power+1] += value / (power+1)
        else:
            coefficient = value / gap
            for j in range(power, -1, -1):
                result[k, rate, j] += coefficient
                if j:
                    coefficient *= -j / gap
            result[k, k*k, 0] -= coefficient
    return {key: value for key, value in result.items() if value}


@lru_cache(None)
def exp_bounds(x):
    """Alternating Taylor bounds at x/2^k, then outward-rounded squaring."""
    assert x >= 0
    if x > 1:
        lower, upper = exp_bounds(x/2)
        unit = 2**160
        return Q((lower**2 * unit) // 1, unit), Q(-((-upper**2 * unit) // 1), unit)
    term = total = Q(1)
    for i in range(1, 49):
        term *= -x / i
        total += term
    return total - term, total


def moment_bounds(sign, degree):
    state = {(0, 0, 0): Q(1)}
    values = [(Q(1), Q(1))]
    for order in range(1, degree + 1):
        state = advance(state, order, sign)
        if order % 2:
            continue
        lo = hi = Q(0)
        for (k, rate, power), weight in state.items():
            if k == 0:
                left, right = exp_bounds(Q(rate, 4))
                lo += min(weight*left, weight*right)
                hi += max(weight*left, weight*right)
        assert 0 <= lo <= hi and hi - lo < Q(1, 10**20)
        values.append((lo, hi))
    return values


def profile_bounds(y, moments):
    variance = Q(3, 2)
    # Coefficients of exp(y d / L² - d²/(2 L²)) by differentiation.
    previous, current = Q(0), Q(1)
    lo = hi = Q(0)
    degree = 2 * (len(moments)-1)
    for j in range(degree + 1):
        if j % 2 == 0:
            left, right = moments[j//2]
            lo += min(current*left, current*right)
            hi += max(current*left, current*right)
        previous, current = current, (y*current - previous) / ((j+1)*variance)
    lower, upper = exp_bounds(y*y / (2*variance))
    assert lo > 0
    # |B| <= a t + |b|/(9 nu) and the Gaussian derivative bound at degree+2.
    half = degree//2 + 1
    rho_squared = (Q(3, 5) + Q(4, 9))**2 / variance
    assert rho_squared < 1
    error = rho_squared**half / (2**half * factorial(half))
    return lower*lo - error, upper*hi + error


def main():
    for sign, base in ((1, 15251024), (-1, 15299088)):
        moments = moment_bounds(sign, 16)
        centre_lo, centre_hi = profile_bounds(Q(0), moments)
        lower, upper = Q(base, 10**7), Q(base+1, 10**7)
        assert 2*profile_bounds(lower, moments)[0] > centre_hi
        assert 2*profile_bounds(upper, moments)[1] < centre_lo
        print(f"sign {sign:+d}: {base}/10000000 < h < {base+1}/10000000")


if __name__ == "__main__":
    main()
