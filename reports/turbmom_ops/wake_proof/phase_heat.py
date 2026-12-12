"""Exact Duhamel response for arbitrary time. Unit diffusion, z=exp(-t)."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import factorial
from graph_phase import add, minus, dot, forests, ZERO
from spectrum import CORE, S, D, mul


def heat(b, a, n):
    # (d_t+b)y=t^n exp(-at), y(0)=0
    if b==a:
        yield (b,n+1), F(1,n+1)
    else:
        c = F(1,b-a)
        for i in range(n,-1,-1):
            yield (a,i),c
            if not i:
                yield (b,0),-c
            c *= F(-i,b-a)


def exact(modes, pairs=3, restricted=False):
    data = {mul(sign,k):v for k,v in modes for sign in (1,-1)}
    p,q,r = (item[0] for item in modes[:3])
    assert add(p,q)==r and len(data)==2*len(modes)
    assert all(dot(k,v)==0 and k!=ZERO for k,v in modes)

    @cache
    def field(leaves):
        k = tuple(map(sum,zip(*leaves)))
        b = dot(k,k)
        if len(leaves)==1:
            return {(b,0):data[k]}
        if b==0 or (restricted and k not in data):
            return {}
        out = defaultdict(lambda:ZERO)
        for n in range(1,len(leaves)):
            for left in set(combinations(leaves,n)):
                right = list(leaves)
                for h in left:
                    right.remove(h)
                for (a,i),u in field(left).items():
                    for (d,j),v in field(tuple(right)).items():
                        proj = add(v,mul(-F(dot(k,v),b),k))
                        for key,c in heat(b,a+d,i+j):
                            out[key] = add(out[key],mul(c*dot(k,u),proj))
        return {k:v for k,v in out.items() if any(v)}

    result = defaultdict(F)
    for group in forests(data,(p,q,minus(r)),pairs):
        for t in product(*(field(g).items() for g in group)):
            val = F((-1)**(pairs-1),81)
            for i,(_,v) in enumerate(t):
                val *= dot(v,modes[i][1])
            result[tuple(map(sum,zip(*(key for key,v in t))))] += val
    return {k:v for k,v in sorted(result.items()) if v}


def taylor(poly,n):
    return sum(c*F((-b)**(n-j),factorial(n-j)) for (b,j),c in poly.items() if j<=n)


def bounds(poly,t):
    # Consecutive Taylor bounds for exp(-t), t in [0,2].
    assert 0<=t<=2
    z = sum((-t)**i / factorial(i) for i in range(41))
    lo = z - t**41/factorial(41)
    assert 0<lo<=z
    low, high = 0,0
    for (b,j),c in poly.items():
        v = c*t**j
        low += v*(lo if v>=0 else z)**b
        high += v*(z if v>=0 else lo)**b
    return low,high


if __name__=='__main__':
    for m in (F(141,100),F(3,2)):
        modes = CORE+[(S,mul(m,D))]
        assert not exact(modes,2)
        for restricted in (False,True):
            poly = exact(modes,restricted=restricted)
            print(m,restricted,poly)
            print([taylor(poly,j) for j in range(5)])
            for t in (F(1,1000),F(1,10),F(1,2),F(1),F(2)):
                l,h = bounds(poly,t)
                print(t,float(l),float(h))
