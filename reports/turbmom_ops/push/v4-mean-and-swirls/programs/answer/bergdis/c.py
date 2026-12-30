import sympy as sp
x=sp.symbols('x0:3'); n=[1,sp.Rational(3,2),2]; F=[sp.Rational(3,2),1,sp.Rational(1,2)]; A=[1,sp.Rational(3,5),-sp.Rational(8,5)]
q=sum(a/f for a,f in zip(A,F)); k=q/sum(n); N=[A[a]*x[(a+1)%3]*x[(a+2)%3] for a in range(3)]
L0=lambda h:sp.expand(sum(n[a]*(-x[a]*sp.diff(h,x[a])+F[a]*sp.diff(h,x[a],2)) for a in range(3)))
h1=k*x[0]*x[1]*x[2]
rhs=sp.expand(sum(N[a]*sp.diff(h1,x[a]) for a in range(3))-q*x[0]*x[1]*x[2]*h1)
mon=[x[0]**i*x[1]**j*x[2]**l for i in range(7) for j in range(7) for l in range(7) if 0<i+j+l<=6]
c=sp.symbols('c0:%d'%len(mon)); h2=sum(ci*m for ci,m in zip(c,mon))
sol=sp.solve(sp.Poly(L0(h2)-rhs,*x).coeffs(),c,dict=True)[0]
h2=h2.subs(sol).subs({ci:0 for ci in c})
Phi2=sp.expand(h2-h1**2/2); print("ln P order g^2 (no constant):",Phi2)
def E0(f): 
    P=sp.Poly(sp.expand(f),*x); tot=0
    for m,co in P.terms():
        v=co
        for a,p in enumerate(m): v*=0 if p%2 else sp.factorial2(p-1)*F[a]**(p//2)
        tot+=v
    return tot
c0=-E0(h2); h2+=c0
E=[F[a]+E0(x[a]**2*h2) for a in range(3)]  # second-order parts
e2=[E0(x[a]**2*h2) for a in range(3)]
print("joint cumulants/g^2:",[float(E0(x[(a+1)%3]**2*x[(a+2)%3]**2*h2)-F[(a+1)%3]*e2[(a+2)%3]-F[(a+2)%3]*e2[(a+1)%3]) for a in range(3)])
print("x^4 cumulant/g^2:",[float(E0(x[a]**4*h2)-6*F[a]*e2[a]) for a in range(3)])
