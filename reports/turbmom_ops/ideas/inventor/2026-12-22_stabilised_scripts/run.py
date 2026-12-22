exec(open('/tmp/claude-0/s/755704392552/scratchpad/inventor_stabilised/dpipe.py').read())
from scipy.optimize import fsolve
g1,g1s,g3,g3s,g4,g5=3.4,1.8,0.8,1.3,1.25,0.4
I=np.eye(3)
def model_pair(c,i):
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
        return [2*Vr*tz-U*c['rr'][i]+M[0,2], -(dV+Vr)*rz-U*c['rt'][i]+M[1,2]]
    return fsolve(res,[c['rz'][i],0.0])
for Re in (500,1140,2000):
    base=None
    for N in ['0','0.25','0.5','1','2','4']:
        c=case(Re,float(N)) if False else None
        import numpy as np
        c=load(Re,N); 
        nuRe={500:17000,1140:44001,2000:82500}[Re]
        c=None
        def L(Re_,N_,_s=N): return load(Re_,_s)
        g=globals(); orig=load
        g['load']=lambda R_,n_: orig(R_,N)
        c=case(Re,float(N)); g['load']=orig
        sel=np.where((c['y']>=0.3)&(c['y']<=0.7))[0]
        med=lambda q:float(np.median(q))
        Ceff=med(c['rz'][sel]/(c['rr'][sel]*abs(c['dU'][sel])*c['k'][sel]/c['eps'][sel]))
        x=np.array([model_pair(c,i) for i in sel])
        mr=med(x[:,0]/c['rz'][sel])
        r=c['r'];T=np.maximum(c['k']/c['eps'],6/np.sqrt(c['eps']))
        Drr=1+0.21/1.15*c['rr']*T
        diff=np.gradient(r*Drr*np.gradient(c['eps'],r),r)/r
        Ce2=med((1.44*c['P']/c['eps']+T*diff/c['eps'])[sel])
        Om=med((c['Va']/c['r']*c['k']/c['eps'])[sel])
        pe=med((c['P']/c['eps'])[sel])
        v=dict(Ceff=Ceff,mr=mr,Ce2=Ce2,pe=pe,rrk=med((c['rr']/c['k'])[sel]),Om=Om,
               keps=med((c['k']/c['eps'])[sel]),SkE=med((abs(c['dU'])*c['k']/c['eps'])[sel]),
               tz=med(x[:,1]/x[:,0]),lstar=med((c['k']**1.5/c['eps']/c['ReT'])[sel]),
               eps=med((c['eps']*c['ReT'])[sel]),k=med(c['k'][sel]),rz=med(c['rz'][sel]),dU=med((abs(c['dU'])*c['ReT'])[sel]))
        base=base or v
        print(f"{Re} N={N:5s} Ceff={Ceff:.3f}({Ceff/base['Ceff']:.2f}) model_rz/dns={mr:.2f}({mr/base['mr']:.2f}) Ce2eff={Ce2:.2f}({Ce2/base['Ce2']:.2f}) P/eps={pe:.2f} rr/k={v['rrk']:.2f} Om*k/eps={Om:.1f} S*k/eps={v['SkE']:.1f} k={v['k']:.2f} epsR={v['eps']:.2f} L/R={v['lstar']:.2f} rz={v['rz']:.2f} dUR={v['dU']:.1f} tz/rz={v['tz']:.2f}")
