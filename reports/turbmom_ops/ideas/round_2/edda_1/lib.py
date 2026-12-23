import sys, re, numpy as np
from pathlib import Path
from scipy.optimize import brentq
R='/home/user/transition-research'
sys.path.insert(0,R+'/tools'); sys.dont_write_bytecode=True
from b1d_row_guard import RowGuard
D=Path(R)/'data'
KAP,P,Q,A1=0.401,0.639,0.352,25.2

def lm(tag):
    m=np.loadtxt(D/f'wall_budget_dns/channel_lee_moser/LM_Channel_{tag}_mean_prof.dat',comments='%')
    f=np.loadtxt(D/f'wall_budget_dns/channel_lee_moser/LM_Channel_{tag}_vel_fluc_prof.dat',comments='%')
    y,U,S=m[:,1],m[:,2],m[:,3]; Re=y[-1]/m[-1,0]; uv=-f[:,5]
    return dict(geo='ch',Re=Re,y=y,U=U,S=S,uv=uv)
def pipe(n):
    t=np.loadtxt(D/f'wall_budget_dns/pipe_el_khoury/pipe_{n}.dat',comments='#')
    y=t[:,1]; Re=y[-1]/t[-1,0]; S=-t[:,6]; uv=t[:,5]
    U=np.r_[0,np.cumsum((S[1:]+S[:-1])/2*np.diff(y))]
    return dict(geo='pipe',Re=Re,y=y,U=U,S=S,uv=uv)
def kasagi(wl):
    L=open(D/f'sources/kasagi/CH12__PG.{wl}').read().split('\n')
    head='\n'.join(l for l in L if l.startswith('#'))
    Re=float(re.search(r'Re_tau = delta\*u_tau/nu = *([\d.]+)',head).group(1))
    Rem=float(re.search(r'Re_m = 2\*delta\*Um/nu = *([\d.]+)',head).group(1))
    blocks={}; sec=None
    for l in L:
        if l.startswith('#'):
            if re.match(r'# *(\d+(\.\d+)* |Budget for)',l): sec=l
        elif l.strip():
            blocks.setdefault(sec,[]).append([float(x) for x in l.split()])
    rows=next(v for k,v in blocks.items() if k and '4.1.1 Mean' in k)
    mean=np.array([r for r in rows if len(r)==10]); extra=np.array([r for r in rows if len(r)==5])
    y,U=mean[:,2],mean[:,3]; uv=extra[:,3]; S=extra[:,4]
    bud=np.array(blocks[next(k for k in blocks if k and 'Budget for k' in k)])
    Sg=np.gradient(U,y,edge_order=2)
    return dict(geo='ch',Re=Re,y=y,U=U,S=S,Sg=Sg,uv=uv,Pk=bud[:,3],Rem=Rem)

def ub_data(d):
    y,U,Re=d['y'],d['U'],d['y'][-1] if d['geo']=='pipe' else d['Re']
    w=(1-y/Re) if d['geo']=='pipe' else 1
    f=U*w; ya=y; 
    v=np.sum((f[1:]+f[:-1])/2*np.diff(ya))
    if ya[-1]<Re: v+=f[-1]*(Re-ya[-1])
    return (2 if d['geo']=='pipe' else 1)*v/Re
def reb(geo,Re,ub): return (2 if geo=='pipe' else 1)*Re*ub

# ---- laws: law(y, Re, geo, tau_fun) -> l+ ; breaks(Re,geo) -> kink heights
def trat(y,Re): return np.clip(1-y/Re,0,None)
def rfac(y,Re,geo): return np.clip(1-y/Re,0,None)**Q if geo=='pipe' else 1.0
def v1(A):
    def law(y,Re,geo,tau=None):
        t=trat(y,Re) if tau is None else tau(y)
        return (1-np.exp(-y*np.sqrt(t)/A))*KAP*y*rfac(y,Re,geo)*np.minimum(t,1)**P
    return law,(lambda Re,geo:[])
def cardR(A):
    def ye(Re,tau):
        g=lambda y: y*np.sqrt(tau(y))
        ys=np.linspace(0,min(Re,2000),200001); gv=g(ys); tgt=min(A,gv.max())
        i=np.argmax(gv>=tgt*(1-1e-12))
        if tgt<A: return ys[np.argmax(gv)]
        return brentq(lambda y:g(y)-A,ys[i-1],ys[i])
    def law(y,Re,geo,tau=None):
        tf=(lambda z:trat(z,Re)) if tau is None else tau
        e=ye(Re,tf); ysd=np.maximum(y,e); ts=tf(ysd)
        return KAP*y*rfac(ysd,Re,geo)*np.minimum(ts,1)**P*(1-np.exp(-y*np.sqrt(ts)/A))
    return law,(lambda Re,geo:[ye(Re,lambda z:trat(z,Re))])
def prof_l(d,mode):
    y,S=d['y'][1:],d['S'][1:]
    if mode=='meas': uv=d['uv'][1:]
    elif mode=='prod': uv=d['Pk'][1:]/S
    else:
        Re=d['Re']; uv=1-y/Re-S
    l=np.sqrt(np.clip(uv,0,None))/np.maximum(S,1e-12)
    bad=(y>0.95*d['Re'])
    l[bad]=l[~bad][-1]
    return np.r_[0,y],np.r_[0,l]
def simlaw(d,mode):
    y0,l0=prof_l(d,mode)
    def law(y,Re,geo,tau=None):
        return np.interp(y*d['Re']/Re,y0,l0)
    return law,(lambda Re,geo:[])
def tablaw(T,join,Aout=A1,kout=1.0,fac=1.0):
    y0,l0=prof_l(T,'bal')
    vl,_=v1(Aout)
    def yj(Re,geo):
        if join[0]=='y+': return join[1]
        if join[0]=='yh': return join[1]*Re
        ys=np.linspace(60,min(1000,0.98*Re),4000) if Re>60 else None
        if ys is None: return Re
        diff=np.interp(ys,y0,l0)-vl(ys,Re,geo); c=np.where(np.diff(np.sign(diff))!=0)[0]
        return ys[c[0]] if len(c) else Re
    def law(y,Re,geo,tau=None):
        j=yj(Re,geo)
        return fac*np.where(y<=j,np.interp(y,y0,l0),kout*vl(y,Re,geo,tau))
    return law,(lambda Re,geo:[yj(Re,geo)])

# ---- the only solver: every call is inside a guard block
GL={n:np.polynomial.legendre.leggauss(n) for n in (8,16)}
LOG=[]
_F=open(f'guard_live_{sys.argv[1] if len(sys.argv)>1 else "x"}.log','a',buffering=1)
G=RowGuard('edda',log=lambda s:(LOG.append(s),_F.write(s+'\n')))
def bulk(law,geo,Re,method,res,rebar):
    """U_b+ at Re_tau; method A: composite Gauss in ln(1+y), closed root. B: bisection root, trapezoid U then bulk."""
    name='pipe' if geo=='pipe' else 'plane'
    with G.solve(name,Re_tau=float(Re),Re_b=float(rebar)) as s:
        f,br=law
        kinks=[k for k in br(Re,geo) if 0<k<Re]
        if method=='A':
            pts=np.unique(np.r_[0,kinks,Re]); x,w=GL[8]; tot=0.0
            for a,b in zip(pts[:-1],pts[1:]):
                e=np.linspace(np.log1p(a),np.log1p(b),(40 if res==1 else 80)+1)
                h=np.diff(e)/2; z=((e[:-1]+e[1:])/2)[:,None]+h[:,None]*x[None,:]
                y=np.expm1(z); l=f(y,Re,geo); t=1-y/Re
                S=2*t/(1+np.sqrt(1+4*l*l*t)); m=2 if geo=='pipe' else 1
                tot+=np.sum(h[:,None]*w[None,:]*np.exp(z)*S*(1-y/Re)**m)
            ub=tot
        else:
            n=4000 if res==1 else 8000
            z=np.linspace(0,np.log1p(Re),n+1); y=np.expm1(z); y[-1]=Re
            y=np.unique(np.r_[y,kinks,np.array(kinks)+1e-7])
            y=y[y<=Re]; l=f(y,Re,geo); t=1-y/Re
            lo=np.zeros_like(y); hi=t.copy()
            for _ in range(60):
                mid=(lo+hi)/2; over=mid+(l*mid)**2>t
                hi=np.where(over,mid,hi); lo=np.where(over,lo,mid)
            S=(lo+hi)/2
            U=np.r_[0,np.cumsum((S[1:]+S[:-1])/2*np.diff(y))]
            F=U*(1-y/Re) if geo=='pipe' else U
            ub=np.sum((F[1:]+F[:-1])/2*np.diff(y))/Re*(2 if geo=='pipe' else 1)
        s.result(Re_b=float(reb(geo,Re,ub)))
    return ub
def friction(law,d,method,res):
    """C_f model / C_f data - 1 at the data's Re_b"""
    ubd=ub_data(d); Rd=d['Re']; target=reb(d['geo'],Rd,ubd)
    last={}
    def g(Re):
        ub=bulk(law,d['geo'],Re,method,res,target*Re/Rd); last[Re]=ub
        return reb(d['geo'],Re,ub)/target-1
    r0,r1=Rd,Rd*1.015; g0,g1=g(r0),g(r1)
    for _ in range(20):
        if abs(g1)<1e-7: break
        r0,r1,g0=r1,r1-g1*(r1-r0)/(g1-g0),g1; g1=g(r1)
    assert abs(g1)<1e-5,g1
    return (ubd/last[r1])**2-1
def close():
    G.close()
    return LOG

def flat(n):
    L=open(D/f'bl_dns/vel_{n}_dns.prof').read().split('\n')
    Re=float(re.search(r'Re_\{\\tau\} *= *([\d.]+)','\n'.join(L)).group(1))
    t=np.array([[float(x) for x in l.split()] for l in L if l.strip() and not l.startswith('%')])
    y,U,uv,S=t[:,1],t[:,2],-t[:,6],t[:,12]
    return dict(Re=Re,y=y,U=U,uv=uv,S=S)
def shear(law,Re,tau,y,rebar):
    """S+ at heights y for a given stress; inside a guard block (entered as a plane flow: the guard has no boundary layer)"""
    with G.solve('plane',Re_tau=float(Re),Re_b=float(rebar)) as s:
        l=law[0](y,Re,'ch',tau); t=tau(y); S=2*t/(1+np.sqrt(1+4*l*l*t))
        s.result(Re_b=float(rebar))
    return S
