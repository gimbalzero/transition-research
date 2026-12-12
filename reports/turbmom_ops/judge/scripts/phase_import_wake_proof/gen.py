import sympy as sp
s,D,b,t=sp.symbols('s D b t',positive=True)
# Z'=2(xi-Z), xi with autocorrelation exp(-D|tau|). Stationary C(s)=E[Z(t+s)Z*(t)].
# E[xi(t+s) Z*(t)] = exp(-D s) E[xi Z*] = exp(-Ds)*2/(2+D) for s>=0 (xi Markov, Z* past-measurable).
# dC/ds = 2(exp(-Ds) M - C), C(0)=M2=2/(2+D), M=2/(2+D)
M=2/(2+D)
Cf=sp.Function('C')
sol=None
claim=2/(2+D)*(2*sp.exp(-D*s)-D*sp.exp(-2*s))/(2-D)
print("C_D ODE residual",sp.simplify(claim.diff(s)-2*(sp.exp(-D*s)*M-claim)), "C(0)-M2",sp.simplify(claim.subs(s,0)-M))
Bint=sp.integrate(sp.exp(-2*s)*claim**2,(s,0,sp.oo))
print('B match',sp.simplify(Bint-2*(D**2+9*D+12)/(3*(D+1)*(D+2)**2*(D+4))))
Rb=b*sp.integrate(sp.exp(-b*s)*claim,(s,0,sp.oo))
print('R_b match',sp.simplify(Rb-2*b*(b+2+D)/((2+D)*(b+D)*(b+2))))
C3=-Rb.subs(b,2)/2-2*Rb.subs(b,6)/9-sp.Rational(7,50)*Rb.subs(b,10)
print('C3(0)',sp.simplify(C3.subs(D,0)) if True else '', ' initial growth rate of [eps4]T', sp.simplify(claim.subs(s,0)**2))
print('B(0)',sp.simplify(Bint.subs(D,0)))
