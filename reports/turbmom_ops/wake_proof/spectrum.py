"""Independent enumeration of unordered children for cubic response."""
from collections import defaultdict
from itertools import combinations, product
from fractions import Fraction as F
import sympy as sp

P, Q, R, S = (1,1,0), (-1,0,1), (0,1,1), (1,-1,0)
CORE = [(P,(2,-2,-1)), (Q,(0,3,0)), (R,(1,-2,2))]
D = (2,2,-1)


def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))


def mul(c,a):
    return tuple(c*x for x in a)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def cubic(extra, symbolic=False):
    modes = CORE + extra

    zero = (0,0,0)
    first = {}
    for i,(k,v) in enumerate(modes):
        assert dot(k,v) == 0
        for sign in (1,-1):
            h = tuple(int(j == i)*sign for j in range(len(modes)))
            first[(mul(sign,k), h)] = v
    assert len({k for k,h in first}) == 2*len(modes)
    fields = [first]
    targets = (P,Q,R)
    parents = {plus(t,k) for t in targets for k,_ in first}
    for n in range(1,4):
        out = defaultdict(lambda:zero)
        for i in range((n-1)//2+1):
            j = n-1-i
            pairs = (combinations(fields[i].items(),2) if i==j else
                     product(fields[i].items(),fields[j].items()))
            for ((k,h),a),((l,g),b) in pairs:
                u = plus(k,l)
                if u == zero or (n==3 and u not in targets) or (n==2 and u not in parents and u not in targets):
                    continue
                z = plus(h,g)
                if sum(map(abs,z)) > 5-n:
                    continue
                w = plus(mul(dot(u,a),b),mul(dot(u,b),a))
                if w == zero:
                    continue
                ratio = (-dot(u,w)/sp.sympify(dot(u,u)) if symbolic
                                  else -F(dot(u,w),dot(u,u)))
                proj = plus(w,mul(ratio,u))
                key = (u,z)
                out[key] = plus(out[key],mul(F(1,n),proj))
        fields.append({k:tuple(map(sp.cancel,v)) if symbolic else v
                       for k,v in out.items() if v != zero})
    def obs(n,i):
        target, pol = CORE[i]
        return [(h,dot(pol,v)) for (k,h),v in fields[n].items() if k==target]
    total = 0
    for i in range(4):
        for j in range(4-i):
            k = 3-i-j
            for (h,x),(g,y),(r,z) in product(obs(i,0),obs(j,1),obs(k,2)):
                if plus(h,g)==r:
                    total += F((-1)**k,81)*x*y*z
    return sp.factor(total) if symbolic else total


if __name__ == '__main__':
    n = sp.Symbol('n', positive=True)
    print(cubic([]),cubic([(S,D)]))
    print(sp.factor(cubic([(mul(n,S),D)],True)-440))
