"""Stationary phase generation by the full pressure-projected Fourier equations."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import combinations_with_replacement, permutations, product
from math import prod

import sympy as sp

K = (0, 2, 0)
MODES = {
    1: ((1, 1, 0), (1, -1, 0)),
    2: ((0, 1, 1), (0, 1, -1)),
    3: ((-1, 0, -1), (0, 1, 0)),
    4: (K, (Q(1, 4), 0, 0)),
}


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


@cache
def leaf(index):
    k, v = MODES[abs(index)]
    if index < 0:
        k = tuple(-x for x in k)
    return k, tuple(map(Q, v)), (index,), 0


def mean(k):
    return k[0] == 0 and k[2] == 0


@cache
def interactions(word):
    # Strip (-i)^(n-1). Symmetric bilinear vertex with 1/2 since all
    # permutations and binary bracketings of the input word are included.
    if len(word) == 1:
        return (leaf(word[0]),)
    terms = []
    for pos in range(1, len(word)):
        for first, second in product(interactions(word[:pos]), interactions(word[pos:])):
            p, a, left, count_p = first
            q, b, right, count_q = second
            k = add(p, q)
            rate = dot(k, k)
            if not rate:
                continue
            ab, ba = dot(k, a), dot(k, b)
            raw = tuple((ab*y+ba*x)/2 for x, y in zip(a, b))
            pressure = dot(k, raw) / rate
            vector = tuple(x-pressure*y for x, y in zip(raw, k))
            if not any(vector):
                continue
            assert dot(k, vector) == 0
            count = count_p + count_q + int(not any(map(mean, (p, q, k))))
            terms.append((k, vector, (rate, left, right), count))
    return tuple(terms)


@cache
def charge(tree):
    if len(tree) == 1:
        return tuple(int(tree[0] == i) - int(tree[0] == -i) for i in (1, 2, 3))
    return add(charge(tree[1]), charge(tree[2]))


def phase_decay(net, reset):
    return sum(i != 0 for i in net) if reset else dot(net, net)


def moment_solver(diffusion, reset=False):
    @cache
    def solve(forest):
        if not forest:
            return Q(1)
        # The bare phase factors already exposed have charge equal and
        # opposite to that of the remaining filtered fields.
        net = tuple(map(sum, zip(*(charge(tree) for tree in forest))))
        denominator = diffusion * phase_decay(net, reset)
        numerator = Q(0)
        for i, tree in enumerate(forest):
            rest = forest[:i] + forest[i+1:]
            if len(tree) == 1:
                k = leaf(tree[0])[0]
                rate = dot(k, k)
                numerator += rate * solve(rest)
            else:
                rate, left, right = tree
                numerator += solve(tuple(sorted(rest + (left, right))))
            denominator += rate
        return numerator / denominator
    return solve


def balanced_words(degree):
    # At K with zero phase charge the mean count is +1. All remaining
    # letters have to occur in conjugate pairs, including any extra means.
    for pairs in combinations_with_replacement(MODES, (degree-1)//2):
        word = (4,) + pairs + tuple(-i for i in pairs)
        yield from sorted(set(permutations(word)))


@cache
def weights(degree):
    combined = defaultdict(Q)
    for word in balanced_words(degree):
        for k, vector, tree, count in interactions(word):
            assert k == K
            if vector[0]:
                combined[tree, count] += 4*(-1)**((degree-1)//2)*vector[0]
    return combined


def mean_force(degree, solve):
    contributions = defaultdict(Q)
    for (tree, count), weight in weights(degree).items():
        if weight:
            contributions[count] += weight * solve((tree,))
    return {n: value for n, value in contributions.items() if value}


def generated_triple(diffusion):
    # Integrate the squared autocorrelation of two independent unit filters
    # against the heat propagator of p+r.
    if diffusion == 2:
        return (Q(1, 6) + Q(4, 36) + Q(8, 216)) / 4
    d = Q(diffusion)
    return (2/(2+d)/(2-d))**2 * (4/(2+2*d) - 4*d/(4+d) + d*d/6)


@cache
def denominator_factors(forest, reset):
    """Common denominator for the stationary recurrence, including multiplicity."""
    if not forest:
        return Counter()
    net = tuple(map(sum, zip(*(charge(tree) for tree in forest))))
    gamma = phase_decay(net, reset)
    decay = 0
    factors = Counter()
    for i, tree in enumerate(forest):
        rest = forest[:i] + forest[i+1:]
        if len(tree) == 1:
            k = leaf(tree[0])[0]
            decay += dot(k, k)
        else:
            decay += tree[0]
            rest = tuple(sorted(rest + tree[1:]))
        factors |= denominator_factors(rest, reset)
    if gamma:
        factors[Q(decay, gamma)] += 1
    return factors


def phase_polynomials(reset=False, vertices=2):
    # The recurrence only sums lower terms and divides by a positive
    # affine factor. A common denominator of degree N gives a numerator
    # of degree at most N. N+1 rational evaluations recover it exactly.
    factors = Counter()
    for tree, count in weights(5):
        if count == vertices:
            factors |= denominator_factors((tree,), reset)
    d = sp.Symbol("D")
    denominator = sp.Poly(prod((d+x)**m for x, m in factors.items()), d)
    values = []
    for i in range(denominator.degree()+1):
        solve = moment_solver(i, reset)
        values.append(denominator.eval(i) * mean_force(5, solve)[vertices])
        solve.cache_clear()
    numerator = sp.Poly(0, d, domain=sp.QQ)
    basis = sp.Poly(1, d, domain=sp.QQ)
    for i in range(len(values)):
        numerator += basis.mul_ground(values[0])
        basis *= sp.Poly(d-i, d, domain=sp.QQ).mul_ground(sp.Rational(1, i+1))
        values = [b-a for a, b in zip(values, values[1:])]
    return numerator, denominator


def compare_drivers(numerator, denominator):
    d = numerator.gens[0]

    def expression(reset, vertices):
        p, q = phase_polynomials(reset, vertices)
        return p.as_expr() / q.as_expr()

    feedback = expression(True, 2) - numerator.as_expr()/denominator.as_expr()
    total = feedback + expression(True, 0) - expression(False, 0)
    for name, gap, bound in (("feedback", feedback, Q(23, 100)), ("total", total, Q(3, 4))):
        top, bottom = sp.fraction(sp.cancel(gap*(d+2)**4/d))
        assert all(c > 0 for c in sp.Poly(bottom, d).all_coeffs())
        assert all(c > 0 for c in sp.Poly(top-bound*bottom, d).all_coeffs())
        assert bound*Q(10, 144) > Q(8, 1000)
        print(f"Reset minus diffusion fifth-order {name} > {bound} D/(D+2)^4 for D>0.")


def certify():
    numerator, denominator = phase_polynomials()
    d = numerator.gens[0]
    assert all(c > 0 for c in (numerator*sp.Poly((d+2)**2, d)-denominator).all_coeffs())
    assert all(c < 0 for c in (numerator.diff()*denominator-denominator.diff()*numerator).all_coeffs())
    assert numerator.degree()+2 == denominator.degree()
    for value in (Q(1, 3), Q(105, 2)):
        assert numerator.eval(value)/denominator.eval(value) == mean_force(5, moment_solver(value))[2]
    print(f"Rational degrees {numerator.degree()}/{denominator.degree()}. "
          "Proved C5 > 1/(D+2)^2 and C5' < 0 for D >= 0.")
    print(f"Limit D^2 C5: {numerator.LC()/denominator.LC()}")

    compare_drivers(numerator, denominator)

    # Weighted tail bounds for all nonnegative D. The three independent
    # forcing harmonics have squared length 2. See Generated.md.
    eps = Q(1, 10**6)
    geometric = 8*9**2 * eps**2
    force_tail = 4*132*9**7*12*eps**2 / (8*(1-geometric))
    triple_tail = 42*9**6*12*eps**2 / (1-geometric)
    total_tail = 4*14*9**5*2*eps**2 / (4*(1-geometric))
    assert force_tail < Q(4, 1000)
    assert triple_tail < Q(3, 10000)
    assert total_tail < Q(2, 10**6)
    print("Uniform normalized tail bounds at eps <= 1e-6: feedback < 0.004, "
          "triple < 0.0003, total force < 0.000002.")


def main():
    for diffusion in (0, 1, 2, 10):
        solve = moment_solver(diffusion)
        # The conjugate generated branch uses the two negative input modes.
        triple = solve(((1,), (3,), (2, (-1,), (-3,))))
        assert triple == generated_triple(diffusion) and triple > 0
        cubic = mean_force(3, solve)
        fifth = mean_force(5, solve)
        assert set(cubic) == {0} and set(fifth) == {0, 2}
        # Integrate the linear filter covariance against each mean sideband.
        d = Q(diffusion)
        ratios = {k: 2*k*(k+2+d)/((2+d)*(k+d)*(k+2)) for k in (2, 6, 10)}
        assert cubic[0] == -(ratios[2]/2 + 2*ratios[6]/9 + 7*ratios[10]/50)
        print(f"D={diffusion} triple={triple} cubic={cubic[0]}")
        for n, value in sorted(fifth.items()):
            print(f"  fifth with {n} eddy vertices: {value} ({float(value):+.9f})")
        if diffusion == 0:
            assert cubic[0] == -Q(194, 225)
            assert sum(fifth.values()) == Q(154723248919, 83587140000)
        reset = moment_solver(diffusion, reset=True)
        assert reset(((1,), (3,), (2, (-1,), (-3,)))) == triple
        assert mean_force(3, reset) == cubic
        fifth_reset = mean_force(5, reset)
        print(f"  reset minus diffusion: feedback {float(fifth_reset[2]-fifth[2]):+.9f}, "
              f"total {float(sum(fifth_reset.values())-sum(fifth.values())):+.9f}")
        solve.cache_clear()
        reset.cache_clear()


if __name__ == "__main__":
    main()
    certify()
