import subprocess, os, numpy as np
from scipy.integrate import quad, simpson
nu=.01187;kp=4.75;A=32*np.sqrt(2/np.pi)/kp**5; E0=lambda k:A*k**4*np.exp(-2*k*k/kp**2)
Z0=quad(lambda k:k*k*E0(k),0,60)[0]; M6=quad(lambda k:k**4*E0(k),0,60)[0]
def run(c,h,env={},tmax=.86):
    o=subprocess.run(['./lra_test','run',str(c),'0','6','60',str(h),'6',str(tmax)],capture_output=True,text=True,env={**os.environ,**env}).stdout
    return np.array([[float(l.split()[i]) for i in (2,4,6,8)] for l in o.split('\n') if l.startswith('RES')])
for c in (1,2):
    r=run(c,.01)
    t,E,Z,two=r.T
    for T in (.2,.4,.6,.86):
        i=np.argmin(abs(t-T)); n=i+1
        print('c',c,'t',T,'E',E[i],'E0-2nu int Z dt',E[0]-2*nu*simpson(Z[:n],x=t[:n]))
    a=run(c,.05,{'ALTSTART':'1'}); b=run(c,.05)
    print('c',c,'other Picard start: max rel diff',np.max(abs(a-b)/abs(b)))
    # short time: two(t)=int E0 exp(-nu k^2 t - Om t^2/2), Om = d eta/dt at 0 (independent quadrature)
    I=lambda k,q:quad(lambda m:(1-m*m)**2/(k*k+q*q-2*k*q*m),-1,1,limit=200)[0]
    Om=lambda k:c*np.pi*k*k*quad(lambda q:q**4*I(k,q)*E0(q)/(8*np.pi*q*q),1e-9,30,points=[k] if k<30 else None,limit=200)[0]
    x,w=np.polynomial.legendre.leggauss(80); ks=(x+1)*10; ws=w*10; om=np.array([Om(k) for k in ks])
    for tt in (.01,.02):
        s=run(c,.01,{'T1':str(tt)},tt)[-1]
        ap=np.sum(ws*E0(ks)*np.exp(-nu*ks**2*tt-om*tt*tt/2))
        zp=Z0-2*nu*M6*tt+(4*nu*nu*quad(lambda k:k**6*E0(k),0,60)[0]+Z0**2/3)*tt*tt/2
        print('c',c,'t',tt,'two',s[3],'short-time',ap,'diff',s[3]-ap,'| Z',s[2],'series',zp,'diff',s[2]-zp)
