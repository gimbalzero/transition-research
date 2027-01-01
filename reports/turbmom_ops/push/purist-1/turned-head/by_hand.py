"""E = G^2 f(nu/G), G = sqrt(1+s^2) (turned shear). Parabola in nu/G through s = .25, .5, .75, carried to s = 0.  Errors of the exact values only."""
import numpy as np
s=np.array([.25,.5,.75]);G=np.sqrt(1+s*s);x=.04/G
P=lambda E:np.polyfit(x,np.log(E/G**2),2)
at=lambda E,z:np.exp(np.polyval(P(np.array(E)),z))
lin=lambda E,z:np.exp(np.polyval(np.polyfit(x[:2],np.log((np.array(E)/G**2)[:2]),1),z))
th=(.8162,1.2148,1.6525);ex=(.8730,1.1119,1.4380);er=(.0090,.0146,.0097)
print("nu/G",x.round(5),"theory E/G^2",(np.array(th)/G**2).round(4),"exact",(np.array(ex)/G**2).round(4))
r=np.random.default_rng(1);d=[at(np.array(ex)+r.normal(size=3)*er,.04) for _ in range(20000)]
print("exact, carried to s=0: parabola %.3f +- %.3f, line through the two nearest %.3f ; measured .767 +- .015"%(at(ex,.04),np.std(d),lin(ex,.04)))
print("theory, carried to s=0: parabola %.3f, line %.3f"%(at(th,.04),lin(th,.04)))
G=np.sqrt(1+s*s/2);x=.04/G
print("with the mean square of the slope instead: exact %.3f, theory %.3f (parabola)"%(at(ex,.04),at(th,.04)))
