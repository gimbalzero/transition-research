exec(open('run.py').read().split("for Re in (500,1140,2000):")[0])
from scipy.optimize import brentq
def pair(c,i,chi,tz0=False):
    k,eps,P=c['k'][i],c['eps'][i],c['P'][i]+c['rt'][i]*(-c['dV'][i]+c['Vr'][i])
    U,dV,Vr=c['dU'][i],c['dV'][i],c['Vr'][i]
    S=np.zeros((3,3));W=np.zeros((3,3))
    S[0,1]=S[1,0]=(dV-Vr)/2; S[0,2]=S[2,0]=U/2
    W[0,1]=-(dV+Vr)/2; W[1,0]=-W[0,1]; W[0,2]=-U/2; W[2,0]=-W[0,2]
    def res(x):
        rz,tz=x
        R=np.array([[c['rr'][i],c['rt'][i],rz],[c['rt'][i],c['tt'][i],tz],[rz,tz,c['zz'][i]]])
        b=R/(2*k)-I/3
        M=-(g1*eps+g1s*P)*b+(g3-g3s*np.sqrt((b*b).sum()))*k*S+g4*k*(b@S+S@b-2/3*np.trace(b@S)*I)+g5*k*(b@W.T+W@b.T)
        # turning terms (mean azimuthal rotation coupling rz and tz), scaled by chi
        Wr=np.zeros((3,3));Wr[0,1]=W[0,1];Wr[1,0]=W[1,0]
        Mr=g5*k*(b@Wr.T+Wr@b.T)
        e1=2*Vr*tz-U*c['rr'][i]+M[0,2]-(1-chi)*(2*Vr*tz+Mr[0,2])
        e2=-(dV+Vr)*rz-U*c['rt'][i]+M[1,2]-(1-chi)*(-(dV+Vr)*rz+Mr[1,2])
        if tz0: e2=tz
        return [e1,e2]
    return fsolve(res,[c['rz'][i],0.0])
def get(Re,N):
    orig=globals()['load']
    globals()['load']=lambda R_,n_: orig(R_,N)
    c=case(Re,float(N)); globals()['load']=orig
    return c
for Re in (500,1140,2000):
    base=None
    for N in ['0','0.25','0.5','1','2','4']:
        c=get(Re,N); sel=np.where((c['y']>=0.3)&(c['y']<=0.7))[0]
        t0=np.median([pair(c,i,1,True)[0]/c['rz'][i] for i in sel])
        if base is None: b0=np.median([pair(c,i,1)[0]/c['rz'][i] for i in sel]); base=b0; bt=t0
        def f(chi): return np.median([pair(c,i,chi)[0]/c['rz'][i] for i in sel])/base-1
        chi=np.nan
        if N!='0':
            g=np.linspace(0,1,41); v=[f(x) for x in g]
            for a,b_,va,vb in zip(g[:-1],g[1:],v[:-1],v[1:]):
                if va*vb<=0: chi=brentq(f,a,b_);break
        Om=np.median((c['Va']/c['r']*c['k']/c['eps'])[sel])
        SkE=np.median((abs(c['dU'])*c['k']/c['eps'])[sel])
        print(Re,N,f"tz=0 ratio {t0/bt:.2f}  chi_needed {chi:.3f}  no-turning(chi=0) {f(0)+1:.2f}  Om*tau {Om:.1f} chi*Om*tau {chi*Om:.2f}  Om/Sshear {Om/SkE:.2f}")
