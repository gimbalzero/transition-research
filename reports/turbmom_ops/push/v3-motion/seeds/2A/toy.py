# Toy lineage on rungs n (= ln y / ln b), in local clock units. Made-up numbers; no flow data.
import numpy as np
from scipy.optimize import minimize_scalar
p,q=0.4,1.6                    # p: n-1 -> n (climbing), q: n+1 -> n
def lam(g,d): return p*np.exp(g)+q*np.exp(-g)-d
def vstar(d):                   # least speed over decay rates of the tip
    r=minimize_scalar(lambda g: lam(g,d)/g,bounds=(1e-4,8),method='bounded'); return r.fun,r.x
def front(a_rhs,N=400,T=60.,dt=0.02,n0=200):
    a=np.where(np.arange(N)<n0,1.0,0.0)*1.0; pos=[];t=[]
    for k in range(int(T/dt)):
        a=a+dt*a_rhs(a)
        if k%int(2/dt)==0:
            h=0.5*a[5]; i=np.argmax(a<h); 
            x=i-1+(a[i-1]-h)/(a[i-1]-a[i]); pos.append(x); t.append(k*dt)
    pos=np.array(pos);t=np.array(t); m=len(t)//2
    return np.polyfit(t[m:],pos[m:],1)[0]
def pulled(d):
    def f(a):
        am=np.r_[a[0],a[:-1]]; ap=np.r_[a[1:],0]
        return p*am+q*ap-d*a-a*a
    return front(f)
print("1. PULLED chain p=%g q=%g: speed zero expected at d=2sqrt(pq)=%g; neutral-uniform (no carrying) at d=p+q=%g"%(p,q,2*np.sqrt(p*q),p+q))
for d in [1.2,1.4,1.6,1.8]:
    v,g=vstar(d); print("   d=%.2f  v*=%+.3f (gamma=%.3f)   marched front speed %+.3f"%(d,v,g,pulled(d)))
print("2. FINITE ladder of N rungs: largest growth zero needs d_N = 2sqrt(pq)cos(pi/(N+1))")
def top(N,d,end=0.0):
    M=np.diag(-d*np.ones(N))+np.diag(p*np.ones(N-1),-1)+np.diag(q*np.ones(N-1),1); M[0,0]+=end
    return max(np.linalg.eigvals(M).real)
for N in [3,5,8,16,64]:
    print("   N=%2d  d_N/d_inf: plain ends %.4f (cos %.4f)   wall rung +0.5: %.4f   +1.5: %.4f"%(N,top(N,0)/1.6,np.cos(np.pi/(N+1)),top(N,0,.5)/1.6,top(N,0,1.5)/1.6))
print("3. PUSHED chain (needs finite amplitude to spread): a'=D(a_{n+1}-2a_n+a_{n-1})+a(a-al)(1-a)")
for D in [1.0,0.05]:
    out=[]
    for al in [0.1,0.3,0.4,0.5,0.6,0.7]:
        def f(a,al=al,D=D):
            am=np.r_[a[0],a[:-1]]; ap=np.r_[a[1:],0]
            return D*(am+ap-2*a)+a*(a-al)*(1-a)
        out.append("al=%.1f v=%+.4f"%(al,front(f,N=200,n0=100,T=200,dt=0.05)))
    print("   D=%g: "%D+"; ".join(out))
print("4. Slope from the toy if drain d=d0*c (c = yU'/u*), p=P*A, q=Q*A: kappa=1/c")
d0=1.0;A=1.0
for P,Q in [(0.4,1.6),(0.2,1.8),(1.0,1.0),(0.1,0.3)]:
    print("   P=%.1f Q=%.1f  kappa pulled=%.3f   kappa neutral=%.3f"%(P,Q,d0/(2*np.sqrt(P*Q)*A),d0/((P+Q)*A)))
