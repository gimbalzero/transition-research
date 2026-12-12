"""Fourier polynomial and phase-uniform bounds for the driven example."""

from collections import defaultdict
from fractions import Fraction as Q

K = (0, 2, 0)


def forcing_response():
    field = {}
    for k, v, harmonic in (
        (K, (Q(1, 4), 0, 0), 0),
        ((1, 1, 0), (1, -1, 0), 0),
        ((0, 1, 1), (0, 1, -1), 0),
        ((-1, 0, -1), (0, 1, 0), 1),
    ):
        for sign in (-1, 1):
            field[tuple(sign*x for x in k), sign*harmonic] = tuple(map(Q, v))
    return field


def next_degree(terms):
    # Real coefficients after factoring out (-i)^(degree-1) exp(i harmonic phi).
    products = defaultdict(lambda: [Q(0)]*3)
    for i in range(1, len(terms)):
        for (p, j), a in terms[i].items():
            for (q, l), b in terms[len(terms)-i].items():
                dot = sum(x*y for x, y in zip(a, q))
                if not dot:
                    continue
                k = tuple(x+y for x, y in zip(p, q))
                row = products[k, j+l]
                for axis in range(3):
                    row[axis] += dot*b[axis]
    out = {}
    for (k, j), v in products.items():
        norm = sum(x*x for x in k)
        if norm == 0:
            continue
        proj = sum(x*y for x, y in zip(k, v)) / norm
        value = tuple((x-y*proj)/norm for x, y in zip(v, k))
        if any(value):
            assert sum(x*y for x, y in zip(value, k)) == 0
            out[k, j] = value
    return out


def force(terms, n):
    result = defaultdict(Q)
    for (k, j), u in terms[n].items():
        if k == K:
            assert n % 2 == 1
            result[abs(j)] += 4*(-1)**((n-1)//2)*u[0]
    return dict(result)


def certificate(terms, amplitude):
    stretch = Q(3, 2)
    norms = {n: (stretch*amplitude)**n * sum(abs(x) for u in terms[n].values() for x in u)
             for n in range(1, len(terms))}
    size = sum(norms.values())
    defect = sum(a*b for i, a in norms.items() for j, b in norms.items() if i+j >= len(terms))
    assert 2*size + 4*defect < 1
    # Solve radius^2 + (2*size - 1)*radius + defect <= 0 conservatively.
    radius = 2*defect / (1-2*size)
    assert defect + (2*size + radius)*radius <= radius
    assert 2*(size + radius) < 1
    first = len(terms)
    assert (first+1)**2 < stretch * first**2
    error = 4*radius / (stretch**first * amplitude**3)
    derivative_error = first**2 * error
    return size, error, derivative_error


def main():
    terms = [{}, forcing_response()]
    for _ in range(2, 7):
        terms.append(next_degree(terms))
    for n in (2, 4, 6):
        assert not force(terms, n)
    cubic, fifth = force(terms, 3), force(terms, 5)
    assert cubic == {0: -Q(194, 225), 1: -Q(13, 9)}
    assert set(fifth) <= {0, 1}
    for degree, row in ((3, cubic), (5, fifth)):
        print(f"degree {degree}: constant {row[0]}, cosine {row[1]}")
    # Uniform on 0 < amplitude <= 1/50. Normalized defect bounds
    # are increasing and the retained expressions are affine in amplitude^2.
    _, max_error, max_slope_error = certificate(terms, Q(1, 50))
    for endpoint in (Q(0), Q(1, 50)):
        constant = cubic[0] + endpoint**2 * fifth[0]
        gradient = cubic[1] + endpoint**2 * fifth[1]
        assert gradient + max_slope_error < -1
        assert constant - Q(602, 1000) * gradient > max_error
        assert constant - Q(592, 1000) * gradient < -max_error
    print("For all 0 < eps <= 1/50: derivative < -1, unique zero in (-0.602,-0.592).")
    for amplitude in (Q(1, 10000), Q(1, 50)):
        size, error, slope_error = certificate(terms, amplitude)
        intercept = cubic[0] + amplitude**2*fifth[0]
        slope = cubic[1] + amplitude**2*fifth[1]
        print(f"eps={float(amplitude):g} norm={float(size):.6f} "
              f"force error={float(error):.6g} derivative error={float(slope_error):.6g}")
        print(f"intercept={float(intercept):.9f} slope={float(slope):.9f}")
        print(f"zero estimate={float(-intercept/slope):.9f} radius={float(error/abs(slope)):.6g}")
        assert slope + slope_error < 0
        assert intercept - Q(61, 100)*slope > error
        assert intercept - Q(58, 100)*slope < -error
        assert error < Q(65, 10000) and slope_error < Q(32, 100)
        assert abs(intercept - Q(597, 1000)*slope) + error < abs(slope)/200


if __name__ == "__main__":
    main()
