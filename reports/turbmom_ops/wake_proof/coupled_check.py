"""Exact untruncated time derivatives via phase Fourier coefficients.
An order n array stores the coefficient after removing (-i)^n.
Viscosity is split off analytically, as in Coupled.md.
"""
from fractions import Fraction as F
from itertools import product

K = [(1, 1, 0), (-1, 0, 1), (0, 1, 1), (1, -1, 0)]
A = [(2, -2, -1), (0, 3, 0), (1, -2, 2), (2, 2, -1)]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def wave(h):
    return tuple(dot(h, col) for col in zip(*K))


def series(amplitudes, depth=2, restricted=False):
    base = {}
    for j, (k, a, amp) in enumerate(zip(K, A, amplitudes)):
        assert dot(k, a) == 0
        for sign in (-1, 1):
            base[tuple(sign*int(j == i) for i in range(4))] = tuple(amp*x for x in a)
    coeff = [base]
    for n in range(1, depth+1):
        out = {}
        for j in range(n):
            for (h, u), (g, v) in product(coeff[j].items(), coeff[n-1-j].items()):
                r = tuple(x+y for x, y in zip(h, g))
                k = wave(r)
                if not any(k) or (restricted and k not in K and tuple(-x for x in k) not in K):
                    continue
                scale = F(dot(wave(g), u), n)
                pressure = F(dot(k, v), dot(k, k))
                w = out.setdefault(r, [0, 0, 0])
                for i in range(3):
                    w[i] += scale*(v[i]-pressure*k[i])
        assert all(dot(wave(h), v) == 0 for h, v in out.items())
        coeff.append({h: v for h, v in out.items() if any(v)})
    return coeff


def check(amps):
    c = series(amps)
    def stress(n, x, y):
        return (-1)**(n//2)*sum(
            u[x]*c[n-j].get(tuple(-a for a in h), (0, 0, 0))[y]
            for j in range(n+1) for h, u in c[j].items())
    assert sum(stress(2, i, i) for i in range(3)) == 0
    assert sum(stress(0, i, i) for i in range(3)) == 18*sum(x*x for x in amps)
    def projected(n, j):
        return [(h, dot(A[j], u)) for h, u in c[n].items() if wave(h) == K[j]]
    terms = []
    for orders in ((1,0,0), (0,1,0), (0,0,1)):
        val = 0
        for (h,x), (g,y), (r,z) in product(*(projected(n,j) for j,n in enumerate(orders))):
            if tuple(a+b for a,b in zip(h,g)) == r:
                val += F(x*y*z,81)
        terms.append(val if orders[2] else -val)
    assert all(terms)
    return stress(0,0,1), sum(terms), stress(2,0,1)


if __name__ == '__main__':
    for amps, expected in [((2,2,1,1), (-10,135,34)), ((2,1,2,1), (-10,-54,-398))]:
        result = tuple(F(a+b, 2) for a,b in zip(check(amps),check(tuple(3-x for x in amps))))
        print(amps, 'S(0), T slope, nonlinear S coefficient:', *result)
        assert result == expected
    # Reproduce the two geometric tail estimates using rational majorants.
    t = F(1,10**6)
    b = 102
    ratio = 16*b*b*t*t
    for m, cap in [(2, 6), (3, 1)]:
        scale = 36**m / F(3 if m == 3 else 1)
        err = scale * (5*b**(4-m)*16*t*t + 42*b**(6-m)*t*t/(1-ratio))
        print('order', m, 'normalized error <', cap, float(err))
        assert err < cap


def cubic(restricted, fourth=1):
    c = series((1, 1, 1, fourth), depth=3, restricted=restricted)
    def values(j, n):
        return [(h, dot(A[j], v)) for h, v in c[n].items() if wave(h) == K[j]]
    terms = []
    for i in range(4):
        for j in range(4-i):
            k = 3-i-j
            # (-i)^3 = i, conjugation supplies (-1)^k.
            val = sum(F(x*y*z, 81) for (h,x), (g,y), (r,z) in
                      product(values(0,i), values(1,j), values(2,k))
                      if tuple(a+b for a,b in zip(h,g)) == r)
            terms.append((-1)**k * val)
    print("restricted", restricted, "terms", *terms, "sum", sum(terms))
    return sum(terms)


if __name__ == '__main__':
    assert check((1,1,1,1)) == (-4,0,-32)
    assert cubic(True) == 160
    assert cubic(False) == 218
    t = F(1, 20_000_000)
    err = 4608*(42*68**3*36*F(1, 10**6)*t + 429*68**5*t*t/(1-16*68**2*t*t))
    print("normalized cubic error", float(err))
    assert err < 8
    # Out-of-plane amplitude sweep. Degree at most one in its energy.
    for amplitude in (0, F(7,5), F(3,2), 2):
        assert cubic(False, amplitude) == 440 - 222*amplitude**2
        assert cubic(True, amplitude) == 160
    t = F(1, 100_000_000)
    err = 9000*(42*85**3*36*F(1, 10**6)*t + 429*85**5*t*t/(1-16*85**2*t*t))
    print('uniform amplitude-sweep error', float(err))
    assert err < 2
