"""Condition 8: the judge's reference case with full answers, to .001 in all entries, both partner averages."""
from form import *
R={"C given":[[.29671,-.17883,-.11788],[-.07145,.12798,-.05653],[-.36816,.30681,.06135]],"C = [g/g] G R":[[.31577,-.18819,-.12758],[-.07442,.14163,-.06721],[-.39019,.32982,.06037]]}
q=np.array([(0,1,1),(0,-1,-1),(1,-1,0),(-1,1,0)])
for nm,c in (("C given",dict()),("C = [g/g] G R",dict(pS=1,ph=1))):
    r=[Form((1,1,1),q,shear(2.),.05,1.,J,.5,W=1,gfun=lambda t:(np.exp(-.4*t*t),-.8*t)).run(**c)[-1] for J in (40,80,160)]; x=(4*r[2]-r[1])/3
    print("%-14s largest miss: 40 ages %.1e, 80 ages %.1e, 160 ages %.1e, towards step zero %.1e"%((nm,)+tuple(abs(y-R[nm]).max() for y in r+[x])))
