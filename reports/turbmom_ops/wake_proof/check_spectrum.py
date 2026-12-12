"""Reference convolution tests for connected enumeration and rational weights."""
from itertools import product
import sympy as sp
from graph_phase import response
from spectrum import CORE,P,Q,R,S,D,cubic,mul,dot,plus


def dense(radius):
    occupied = {max(k,mul(-1,k)) for k,v in CORE}
    for k in product(range(-radius,radius+1),repeat=3):
        if k <= (0,0,0) or k in occupied:
            continue
        x,y,z = k
        v = (y*3-z*2, z-x*3, x*2-y)
        if not any(v):
            v = (y,-x,0)
        yield k,v


def weight(x):
    return 2*x*(209*x**4+206*x**3+720*x*x+475*x+388)/((1+x)*(x*x+x+1)**2)


if __name__=='__main__':
    n = sp.Symbol('n',positive=True)
    x = sp.Symbol('x',positive=True)
    assert sp.cancel(cubic([(mul(n,S),D)],True)-440+weight(n*n)) == 0
    assert sp.limit(weight(x),x,sp.oo)==418 and weight(sp.Integer(1))==222
    assert all(c>0 for c in sp.Poly(sp.fraction(sp.cancel(weight(x).diff(x)))[0].subs(x,x+1),x).all_coeffs())
    rays = [(mul(i,S),D) for i in range(1,4)]
    resonant = [(S,D),((0,2,0),(1,0,1))]
    for ext in [[],rays,resonant,list(dense(1))]:
        g,count = response(CORE+ext)
        ref = cubic(ext)
        print('N, forests, graph, convolution:',len(ext)+3,count,g,ref,flush=True)
        assert g == ref
        assert all(response(CORE+ext,2,j)[0]==0 for j in range(3))
    assert response(CORE+rays)[0] == 440-sum(weight(sp.Integer(i)**2) for i in range(1,4))
    assert response(CORE+resonant)[0] != sum(response(CORE+[e])[0] for e in resonant)-440
    for i in (1,2,3,4,8,16,64,1024):
        assert response(CORE+[(mul(i,S),D)])[0] == 440-weight(sp.Integer(i)**2)
    for rad in (2,3,4):
        modes = CORE+list(dense(rad))
        value,count = response(modes)
        assert count<=27*len(modes)
        print('dense N, count, coefficient',len(modes),count,float(value))
