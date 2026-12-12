"""A posteriori steady NS force enclosures with integer Fourier arithmetic.

All iterates are rounded for speed. The final residual includes every
frequency of the quadratic convolution, including the discarded modes.
"""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product

SCALE = 10**20


def inputs(sign, amplitude):
    values = {}
    for k, v in (
        ((0, 2, 0), (Q(1, 4), 0, 0)),
        ((1, 1, 0), (1, -1, 0)),
        ((0, 1, 1), (0, 1, -1)),
        ((-1, 0, -1), (0, sign, 0)),
    ):
        for d in (1, -1):
            coefficients = [SCALE*amplitude*x for x in v]
            assert all(x.denominator == 1 for x in coefficients)
            values[tuple(d*x for x in k)] = tuple(map(int, coefficients))
    return values


def parity(k):
    # The phase is real for odd leaf count, imaginary for even leaf count.
    # Each input mode has odd half-sum of coordinates modulo two.
    return ((k[0] + k[1] + k[2]) // 2) % 2


def projected_terms(field):
    advection = defaultdict(lambda: [0, 0, 0])
    entries = [(k, v, parity(k)) for k, v in field.items()]
    for (p, a, odd_p), (q, b, odd_q) in product(entries, repeat=2):
        dot = sum(x*(y+z) for x, y, z in zip(a, p, q))
        if dot == 0:
            continue
        # -i times two reals is -i. The other three products have sign +.
        if odd_p and odd_q:
            dot = -dot
        row = advection[p[0]+q[0], p[1]+q[1], p[2]+q[2]]
        for j in range(3):
            row[j] += dot*b[j]
    for k, row in advection.items():
        norm = sum(x*x for x in k)
        if norm == 0:
            continue
        dot = sum(x*v for x, v in zip(k, row))
        numerator = tuple(norm*v - x*dot for x, v in zip(k, row))
        yield k, numerator, norm*norm*SCALE


def iterate(base, cutoff):
    field = base
    for _ in range(16):
        updated = base.copy()
        for k, numerator, denominator in projected_terms(field):
            if max(map(abs, k)) > cutoff:
                continue
            # Round each component symmetrically to preserve conjugacy.
            vector = tuple(x + round(Q(y, denominator))
                           for x, y in zip(base.get(k, (0, 0, 0)), numerator))
            if any(vector):
                updated[k] = vector
            else:
                updated.pop(k, None)
        if updated == field:
            break
        field = updated
    return field


def enclosure(base, field, amplitude):
    # Projection is contractive in Euclidean norm. Use the larger component
    # 1-norm for computable upper bounds. Rounded iterates may have divergence,
    # so compute the residual with the conservative multiplier k, not q.
    for k, v in field.items():
        assert sum(k) % 2 == 0 and any(k)
        conjugate = v if parity(k) else tuple(-x for x in v)
        assert field[tuple(-x for x in k)] == conjugate
    size = Q(sum(abs(x) for v in field.values() for x in v), SCALE)
    residual = {k: tuple(x-y for x, y in zip(v, base.get(k, (0, 0, 0))))
                for k, v in field.items()}
    for k in base.keys() - field.keys():
        residual[k] = tuple(-x for x in base[k])
    error = Q(0)
    for k, num, den in projected_terms(field):
        values = residual.pop(k, (0, 0, 0))
        error += Q(sum(abs(den*x-y) for x, y in zip(values, num)), den*SCALE)
    error += Q(sum(abs(x) for v in residual.values() for x in v), SCALE)
    radius = 2*error
    assert 2*size + 2*radius < Q(1, 2)
    centre = 4*Q(field[0, 2, 0][0] - base[0, 2, 0][0], SCALE)/amplitude**3
    return centre, 4*radius/amplitude**3


def main():
    for amplitude in (Q(1, 10000), Q(1, 50)):
        for sign in (1, -1):
            base = inputs(sign, amplitude)
            prediction = -Q(13, 9)*sign - Q(194, 225)
            centres = []
            for cutoff in (3, 5):
                field = iterate(base, cutoff)
                centre, radius = enclosure(base, field, amplitude)
                centres.append(centre)
                print(f"a={float(amplitude):g} sign={sign:+d} cutoff={cutoff}"
                      f" modes={len(field)} cubic={float(prediction):.8f}"
                      f" centre={float(centre):.8f} radius={float(radius):.3e}", flush=True)
                if cutoff == 5:
                    assert abs(centres[0]/centres[1] - 1) < Q(1, 50)
                    assert centre * sign < -radius
                    assert radius < Q(1, 20000)
                    assert abs(centre-prediction) + radius < Q(1, 400)



if __name__ == "__main__":
    main()
