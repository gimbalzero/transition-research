"""Connected opposite-pair construction, for a fixed triad on the 3-torus."""
from functools import cache
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction as F

ZERO = (0,0,0)


def minus(k):
    return tuple(-x for x in k)


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def forests(keys, targets, pairs=3):
    """Enumerate each admissible triple of signed leaf multisets once."""
    seen = set()
    for root in range(3):
        ends = [i for i in range(3) if i != root]
        # Choose one spanning star. All remaining edges are free.
        chords = [(a,b,k) for a,b in combinations_with_replacement(range(3),2)
                  for k in keys if a != b or k > ZERO]
        for extra in combinations_with_replacement(chords,pairs-2):
            leaves = [[],[],[]]
            for a,b,k in extra:
                leaves[a].append(k)
                leaves[b].append(minus(k))
            for i in ends:
                k = targets[i]
                for j in leaves[i]:
                    k = add(k,minus(j))
                if k not in keys:
                    break
                leaves[i].append(k)
                leaves[root].append(minus(k))
            else:
                key = tuple(tuple(sorted(g)) for g in leaves)
                if key not in seen:
                    seen.add(key)
                    yield key


def response(modes, pairs=3, heat=0):
    """Coefficient of t^(2*pairs-3+heat) nu^heat in the projected triple.
    First three modes are p, q, p+q. Probes are their supplied vectors.
    Normalization 81 is specific to the example. Real transverse vectors.
    """
    assert pairs >= 2 and heat >= 0
    p,q,r = [v[0] for v in modes[:3]]
    assert add(p,q)==r
    targets = (p,q,minus(r))
    values = {}
    for k,v in modes:
        assert k != ZERO and k not in values and dot(k,v)==0
        values[k] = values[minus(k)] = v

    @cache
    def term(leaves,h):
        # Remove (-i)^(leaves-1) and nu^h from each tree.
        if len(leaves)==1 and h==0:
            return values[leaves[0]]
        k = tuple(map(sum,zip(*leaves)))
        kk = dot(k,k)
        if not kk:
            return ZERO
        out = [-kk*x for x in term(leaves,h-1)] if h else [0,0,0]
        for size in range(1,len(leaves)):
            for left in set(combinations(leaves,size)):
                rest = list(leaves)
                for u in left:
                    rest.remove(u)
                for j in range(h+1):
                    a = term(left,j)
                    b = term(tuple(rest),h-j)
                    scale = dot(k,a)
                    if scale:
                        pr = F(dot(k,b),kk)
                        for i in range(3):
                            out[i] += scale*(b[i]-pr*k[i])
        return tuple(F(z,len(leaves)-1+h) for z in out)

    result = F(0)
    count = 0
    for groups in forests(values,targets,pairs):
        count += 1
        for a in range(heat+1):
            for b in range(heat-a+1):
                x = 1
                for i,h in enumerate((a,b,heat-a-b)):
                    x *= dot(modes[i][1],term(groups[i],h))
                result += x
    return (-1)**(pairs-1)*result/81, count
