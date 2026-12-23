import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
UG,UW=np.polynomial.legendre.leggauss(12); UG=(UG+1)/2; UW=UW/2
C={'ball':dict(B=4.1035,gam=0.16246,lam=0.29652),'pop':dict(B=6.5294,gam=0.10210,lam=0.47182),'local':dict(B=7.5386,gam=0.08843,lam=0.54475)}

def grid(H,d0=0.3,g=1.08,dmax=None):
    dmax=dmax or H/40
    f=[0.0];d=d0
    while f[-1]<H: f.append(f[-1]+d); d=min(d*g,dmax)
    f=np.array(f)*H/f[-1]
    return np.concatenate([f,2*H-f[::-1][1:]])

class Plane:
    """cells for bodies (R), interior faces for G and Pi.  K[i,j]: mean over control volume j seen by body i (sum_j K[i,j] w_j = 1)"""
    def __init__(s,yf,mode,walls=True,h=None):
        s.yf=yf; s.y=0.5*(yf[1:]+yf[:-1]); s.w=np.diff(yf); n=len(s.y); s.n=n
        # face control volumes: between neighbouring cell centres, end ones reach the walls
        s.fv=np.concatenate([[yf[0]],s.y,[yf[-1]]])          # edges of the n+1 face volumes
        s.wf=np.diff(s.fv); H=0.5*(yf[0]+yf[-1])
        s.d=np.minimum(s.y-yf[0],yf[-1]-s.y); s.df=np.minimum(yf-yf[0],yf[-1]-yf)
        hh=s.d if h is None else h
        K=np.zeros((n,n+1))
        for i in range(n):
            if mode=='ball':
                t=np.clip((s.fv-s.y[i])/hh[i],-1,1); F=0.75*(t-t**3/3); K[i]=np.diff(F)/s.wf
            elif mode=='pop':
                for u,wu_ in zip(UG,UW):
                    t=np.clip((s.fv-s.y[i])/(u*hh[i]),-1,1); F=0.75*(t-t**3/3); K[i]+=wu_*np.diff(F)/s.wf
            else:
                ov=np.clip(np.minimum(s.fv[1:],yf[i+1])-np.maximum(s.fv[:-1],yf[i]),0,None); K[i]=ov/(s.w[i]*s.wf)
        s.K=sp.csr_matrix(K); s.h=hh
    def feel(s,psiG): return s.K@(psiG*s.wf)
    def give(s,tau,psi): return psi*(s.K.T@(tau*s.w))

def body_step(P,R,g,nu,prm,Om=0.0,dt=None):
    dt=np.asarray(dt)
    """one implicit step of R=(R11,R22,R33,tau) at cells under felt shear g"""
    B,lam=prm['B'],prm['lam']; n=P.n; h=P.h
    q=np.maximum(R[0]+R[1]+R[2],1e-14); v=np.sqrt(q)
    D=R[1].clip(0)*lam*h/v+nu
    dfc=np.diff(P.y); Df=0.5*(D[1:]+D[:-1])
    lo=np.zeros(n); up=np.zeros(n); di=np.zeros(n)
    A=getattr(P,'area',np.ones(n-1)); vol=getattr(P,'vol',P.w); aw=getattr(P,'awall',(1.0,1.0))
    c=Df*A/dfc
    di[:-1]+=c/vol[:-1]; di[1:]+=c/vol[1:]
    up[:-1]=-c/vol[:-1]; lo[1:]=-c/vol[1:]
    di[0]+=aw[0]*nu/(0.5*P.w[0])/vol[0]; di[-1]+=aw[1]*nu/(0.5*P.w[-1])/vol[-1]     # R=0 at walls
    Lap=sp.diags([lo[1:],di,up[:-1]],[-1,0,1])
    k_ret=v/(lam*h); eps_i=v/(B*h); visc=2*nu/h**2
    Z=sp.csr_matrix((n,n)); I=sp.identity(n)
    dg=lambda a: sp.diags(a*np.ones(n))
    blocks=[[None]*4 for _ in range(4)]
    for a in range(3):
        blocks[a][a]=Lap+dg(1/dt+k_ret+visc)
        for b in range(3):
            # return to q/3 and isotropic inertial dissipation: -(k_ret)(R_a - q/3) - (2/3) eps_i q
            extra=dg(-k_ret/3+(2/3)*eps_i)
            blocks[a][b]=(blocks[a][b]+extra) if blocks[a][b] is not None else extra
    blocks[3][3]=Lap+dg(1/dt+k_ret+visc+v/(B*h))
    # production and frame turning:  dtau=(g-2Om)R22+2Om R11 ; dR11=2(g-2Om)tau ; dR22=4Om tau
    blocks[0][3]=dg(-2*(g-2*Om)); blocks[1][3]=dg(-4*Om*np.ones(n))
    blocks[3][1]=dg(-(g-2*Om)); blocks[3][0]=dg(-2*Om*np.ones(n))
    M=sp.bmat(blocks,format='csc')
    rhs=np.concatenate([R[0]/dt,R[1]/dt,R[2]/dt,R[3]/dt])
    x=splu(M).solve(rhs)
    return x.reshape(4,n)

def psi_of(P,R,nu,c):
    q=np.maximum(R[0]+R[1]+R[2],0); qf=np.concatenate([[0],0.5*(q[1:]+q[:-1]),[q[-1] if isinstance(P,Pipe) else 0]])
    X=np.sqrt(qf)*P.df/nu
    return X/(X+c)

def init(P,utau=1.0):
    q=5*utau**2*np.minimum(P.d*utau/20,1)**2+1e-6
    return np.array([q/3,q/3,q/3,0.15*q])

def apriori(P,G,c,prm,nu=1.0,R=None,itmax=600,tol=2e-6,Om=0.0):
    """G: measured shear at faces.  Returns Pi at faces"""
    R=init(P) if R is None else R; Pi=0*G; psi=0*G
    for it in range(itmax):
        psi=0.5*psi+0.5*psi_of(P,R,nu,c) if it else psi_of(P,R,nu,c)
        g=P.feel(psi*G)
        v=np.sqrt(np.maximum(R[0]+R[1]+R[2],1e-14))
        dt=np.minimum(2*prm['lam']*P.h/v,0.6/(np.abs(g)+1e-12))*(1+min(it,200)/20)
        Rn=body_step(P,R,g,nu,prm,Om,dt=dt)
        Pn=P.give(Rn[3],psi)
        err=np.max(np.abs(Pn-Pi)); R,Pi=Rn,Pn
        if err<tol and it>20: break
    return Pi,R,psi,it,err


def channel_solve(H,mode,c,prm,ftot,d0=0.3,g=1.08,dmax=None,nu=1.0,om=0.4,itmax=4000,tol=1e-5,Uw=None):
    """walls at 0 and 2H, total stress ftot(y) given (nu dU/dy + Pi = ftot); full width"""
    P=Plane(grid(H,d0,g,dmax),mode); yf=P.yf; T=ftot(yf)
    S=T/(1+0.41*P.df); S=np.where(P.df<8,T,T/(0.41*P.df+1e-9)*0+T/(1+0.41*P.df))
    R=init(P); Pi=0*yf; psi=None
    for it in range(itmax):
        p=psi_of(P,R,nu,c); psi=p if psi is None else 0.5*(psi+p)
        G=S; gb=P.feel(psi*G)
        v=np.sqrt(np.maximum(R[0]+R[1]+R[2],1e-14))
        dt=np.minimum(2*prm['lam']*P.h/v,0.6/(np.abs(gb)+1e-12))*min(1,0.05+it/200)
        R=body_step(P,R,gb,nu,prm,0.0,dt=dt)
        Pi=P.give(R[3],psi)
        res=nu*S+Pi-T; err=np.max(np.abs(res))
        if err<tol and it>50: break
        nue=np.abs(Pi)/(np.abs(S)+1e-9)
        S=S-om*res/(nu+2*nue)
    return dict(yf=yf,S=S,Pi=Pi,R=R,P=P,it=it,err=err)

class Pipe(Plane):
    """bodies are balls of radius h=wall distance; y from the wall (0) to the axis (R)"""
    def __init__(s,yf,mode,nth=240,nph=240):
        Rr=yf[-1]; s.yf=yf; s.y=0.5*(yf[1:]+yf[:-1]); s.w=np.diff(yf); n=len(s.y); s.n=n
        s.fv=np.concatenate([[yf[0]],s.y,[yf[-1]]])
        ring=lambda a,b: 0.5*((Rr-a)**2-(Rr-b)**2)
        s.vol=ring(yf[:-1],yf[1:]); s.wf=ring(s.fv[:-1],s.fv[1:]); s.area=Rr-yf[1:-1]; s.awall=(Rr,0.0)
        s.d=s.y.copy(); s.df=yf.copy(); h=s.y; s.h=h
        K=np.zeros((n,n+1))
        ug,wu=np.polynomial.legendre.leggauss(32); ug=(ug+1)/2; wu=wu/2
        xr,wr=np.polynomial.legendre.leggauss(12); xr=(xr+1)/2; wr=wr/2
        rfv=Rr-s.fv                                   # radii of the face-volume edges, decreasing
        for i in range(n):
            if mode in ('ball','pop'):
              acc=np.zeros(n+1)
              for u_,w_ in (zip(UG,UW) if mode=='pop' else [(1.0,1.0)]):
                ri=Rr-s.y[i]; hh=h[i]*u_
                lo=np.maximum(rfv[1:],max(ri-hh,0.0)); hi=np.minimum(rfv[:-1],ri+hh)
                J=np.nonzero(hi>lo)[0]
                # smooth the square-root ends of the radial integrand with a sine map on each piece
                t=0.5-0.5*np.cos(np.pi*xr); dt=0.5*np.pi*np.sin(np.pi*xr)*wr
                rp=lo[J][:,None]+(hi[J]-lo[J])[:,None]*t[None,:]; drp=(hi[J]-lo[J])[:,None]*dt[None,:]
                c0=np.clip((rp**2+ri**2-hh**2)/(2*np.maximum(rp*ri,1e-300)),-1,1); pm=np.arccos(c0)
                ph=pm[...,None]*np.sin(ug*np.pi/2); dph=pm[...,None]*np.cos(ug*np.pi/2)*np.pi/2*wu
                q=np.maximum(hh**2-rp[...,None]**2-ri**2+2*rp[...,None]*ri*np.cos(ph),0)
                inner=2*np.sum(np.sqrt(q)*np.cos(ph)*dph,axis=-1)
                part=np.zeros(n+1); part[J]=np.sum(rp*inner*drp,axis=1)*3/(2*np.pi*hh**3)
                acc+=w_*part
            else:
                acc=np.zeros(n+1); acc[i]+=0.5; acc[i+1]+=0.5
            K[i]=acc/s.wf
        s.K=sp.csr_matrix(K)
    def give(s,tau,psi): return psi*(s.K.T@(tau*s.vol))

def pipe_faces(R,d0=0.3,g=1.08,dmax=None):
    dmax=dmax or R/40
    f=[0.0];d=d0
    while f[-1]<R: f.append(f[-1]+d); d=min(d*g,dmax)
    return np.array(f)*R/f[-1]

def pipe_solve(Rr,mode,c,prm,d0=0.3,g=1.08,dmax=None,nu=1.0,om=0.4,itmax=5000,tol=1e-5):
    P=Pipe(pipe_faces(Rr,d0,g,dmax),mode); yf=P.yf; T=1-yf/Rr
    S=T/(1+0.41*yf); R=init(P); psi=None
    for it in range(itmax):
        p=psi_of(P,R,nu,c)
        qf=None
        psi=p if psi is None else 0.5*(psi+p)
        gb=P.feel(psi*S)
        v=np.sqrt(np.maximum(R[0]+R[1]+R[2],1e-14))
        dt=np.minimum(2*prm['lam']*P.h/v,0.6/(np.abs(gb)+1e-12))*min(1,0.05+it/200)
        R=body_step(P,R,gb,nu,prm,0.0,dt=dt)
        Pi=P.give(R[3],psi)
        res=nu*S+Pi-T; res[-1]=0; err=np.max(np.abs(res))
        if err<tol and it>50: break
        qq=np.maximum(R[0]+R[1]+R[2],0); ne=prm['lam']*P.h*np.sqrt(qq)/3; ne=np.concatenate([[0],0.5*(ne[1:]+ne[:-1]),[ne[-1]]])*psi
        S=S-om*res/(nu+2*ne); S[-1]=0
    U=np.concatenate([[0],np.cumsum(0.5*(S[1:]+S[:-1])*np.diff(yf))])
    Ub=2/Rr**2*np.trapezoid(U*(Rr-yf),yf)
    return dict(yf=yf,S=S,U=U,Pi=Pi,R=R,P=P,it=it,err=err,Ub=Ub,Ucl=U[-1])
