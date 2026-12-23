import sympy as sp
x,y,z,W,R=sp.symbols('x y z W R',positive=True); X=[x,y,z]
D=sp.Function('D')(x,y,z); u=[sp.Function(n)(x,y,z) for n in 'uvw']
curl=lambda a:[sp.diff(a[2],y)-sp.diff(a[1],z), sp.diff(a[0],z)-sp.diff(a[2],x), sp.diff(a[1],x)-sp.diff(a[0],y)]
om=curl(u); f=[-c for c in curl([D*o for o in om])]
ev=[sum(sp.diff(D*(sp.diff(u[i],X[j])+sp.diff(u[j],X[i])),X[j]) for j in range(3)) for i in range(3)]
div=sum(sp.diff(u[i],X[i]) for i in range(3))
for i in range(3):
    r=ev[i]-f[i]-2*sum(sp.diff(D,X[j])*sp.diff(u[j],X[i]) for j in range(3))-D*sp.diff(div,X[i])
    print('identity residual',sp.simplify(r))
# torque in a rotating pipe: force -curl(D 2W e_z), D=D(r): f_theta = 2W*(-D'(r))*(-1)
r=sp.symbols('r'); Dr=1-r**2/R**2
ft=sp.diff(Dr*2*W,r)   # f = -curl(D w_z e_z) = +d(D w_z)/dr e_theta
print('net torque per length/2pi on solid-body rotation:',sp.integrate(r**2*ft,(r,0,R)))
# exact identity: -d<uv>/dy = <v om_z> - <w om_y> for periodic x,z, div-free modes
a,b,c_,ya=sp.symbols('a b c ya')
t,s=sp.symbols('t s'); U=sp.Function('U')(y); V=sp.Function('V')(y); Wm=sp.Function('W')(y)
def avg(e): return sp.simplify(sp.integrate(sp.integrate(sp.expand(e.doit()),(x,0,2*sp.pi)),(z,0,2*sp.pi))/(4*sp.pi**2))
p1,p2,p3=sp.Function('p1')(y),sp.Function('p2')(y),sp.Function('p3')(y)
uu=p1*sp.cos(x+z)+p3*sp.sin(x+z); vv=p2*sp.sin(x+z)
ww=-sp.integrate(sp.diff(uu,x)+sp.diff(vv,y),z)
o=curl([uu,vv,ww])
print('Taylor identity residual',sp.simplify(avg(vv*o[2]-ww*o[1])+sp.diff(avg(uu*vv),y)))
