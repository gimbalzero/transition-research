from fractions import Fraction as Fr
import sympy as sp
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(c,a): return tuple(c*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def proj(k,u):
    kk=dot(k,k); return tuple(u[i]-Fr(dot(k,u),kk)*k[i] for i in range(3))
core_k=[(1,1,0),(-1,0,1),(0,1,1)]; core_a=[(2,-2,-1),(0,3,0),(1,-2,2)]
def run(ext):  # ext list of (k,a,amp)
    ks=core_k+[e[0] for e in ext]; As=core_a+[e[1] for e in ext]; amps=[1,1,1]+[e[2] for e in ext]
    M=len(ks)
    def K(h):
        v=(0,0,0)
        for i,hi in enumerate(h):
            if hi: v=add(v,sc(hi,ks[i]))
        return v
    R=[{}]
    for i in range(M):
        e=[0]*M; e[i]=1; R[0][tuple(e)]=sc(Fr(amps[i]),As[i]); e[i]=-1; R[0][tuple(e)]=sc(Fr(amps[i]),As[i])
    for n in range(1,4):
        new={}
        for j in range(n):
            for g,cg in R[j].items():
                for l,cl in R[n-1-j].items():
                    h=tuple(x+y for x,y in zip(g,l)); k=K(h)
                    if k==(0,0,0): continue
                    new[h]=add(new.get(h,(0,0,0)),proj(k,sc(dot(k,cg),cl)))
        R.append({h:sc(Fr(1,n),v) for h,v in new.items() if any(v)})
    tot=Fr(0)
    for i in range(4):
        for j in range(4-i):
            k=3-i-j
            for h1,c1 in R[i].items():
                if K(h1)!=core_k[0]: continue
                for h2,c2 in R[j].items():
                    if K(h2)!=core_k[1]: continue
                    h3=tuple(x+y for x,y in zip(h1,h2))
                    if h3 in R[k]:
                        z=(-1j)**i*(-1j)**j*(1j)**k
                        tot+=dot(core_a[0],c1)*dot(core_a[1],c2)*dot(core_a[2],R[k][h3])*Fr(round(z.imag))
    return tot/81
x=sp.symbols('x')
W=2*x*(209*x**4+206*x**3+720*x**2+475*x+388)/((1+x)*(x**2+x+1)**2)
s=(2,2,-1)
for n in [1,2,3]:
    c=run([((n,-n,0),s,1)]); print('n',n,'cubic',c,'440-W',440-W.subs(x,n*n))
cj=run([((n,-n,0),s,1) for n in [1,2,3]]); print('joint 1,2,3',cj,'claim',Fr(-17325652,41405),'additive',440-sum(W.subs(x,n*n) for n in [1,2,3]))
c2=run([((1,-1,0),s,1),((0,2,0),(1,0,1),1)]); print('S+(0,2,0)',c2,'claim',Fr(16771,75))
ca=run([((0,2,0),(1,0,1),1)]); print('(0,2,0) alone',ca,'additive', 440-222+(ca-440), 'claim additive',Fr(5882,25))
