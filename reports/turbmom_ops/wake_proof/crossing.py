"""Exact arithmetic certificates for the finite-time crossing in Spectrum.md."""
from fractions import Fraction as F
from math import factorial
from phase_heat import CORE, S, D, mul, exact, taylor, bounds
from graph_phase import response

M = CORE + [(S,mul(F(3,2),D))]
FULL = {(6,0):F(727,48), (8,0):-F(667,8), (10,0):F(1881,32),
        (10,1):F(981,8), (12,0):-F(119,6), (12,1):F(61),
        (12,2):-F(27), (14,0):F(937,32)}
SMALL = {(6,0):20, (8,0):-60, (10,0):60, (12,0):-20}


def shifted(poly,c):
    return {(a-c,k):v for (a,k),v in poly.items()}


if __name__ == '__main__':
    for small,expected in ((True,SMALL),(False,FULL)):
        assert exact(M,3,small)==expected and exact(M,2,small)=={}
    for h in range(4):
        assert taylor(FULL,3+h)==response(M,3,h)[0]
    u = shifted(FULL,14)
    assert [taylor(u,n) for n in range(5)]==[0,0,0,-F(119,2),F(127,4)]
    assert all(taylor(u,n)*factorial(n)>8**n for n in (5,6))
    assert F(727,48)-F(667,8)*F(3,4)**7-(F(119,6)+F(27*7*6,4))*F(1,4)**7 > 1
    e4 = sum(F(4**i,factorial(i)) for i in range(19))
    assert 54<e4<e4+F(4**19,factorial(19))*F(5,4)<55
    assert 1-(sum(F(4**i,factorial(i)) for i in range(5))+F(119,16))/54 > F(1,5)
    t = F(1,5)
    assert bounds(shifted(FULL,6),t)[1] < -F(1,50)
    for m in (F(141,100),F(3,2)):
        for small in (False,True):
            poly=exact(CORE+[(S,mul(m,D))],restricted=small)
            for t in (F(1,1000), F(1,10), F(1,2), F(1), F(2)):
                lo,hi = bounds(poly,t)
                print(m,small,t,float(lo))
                assert hi-lo < F(1,10**15)
    # Error for all input scales <= 10^-9.
    eps2 = F(1,10**18)
    late = F(429*27**8,3)*eps2/(1-16*27**2*eps2)
    early = F(429*27**3*77**5,3)*eps2/(1-16*77**2*eps2)
    assert late < F(1,20000) and early < F(1,100)
    assert late*55*125*(5+8+15) < F(127,4)
    for t in (F(223,1000), F(224,1000)):
        lo,hi = bounds(shifted(FULL,6),t)
        print(t, 'full weighted enclosure', float(lo-late),float(hi+late))
        assert hi+late<0 if t<F(224,1000) else lo-late>0
