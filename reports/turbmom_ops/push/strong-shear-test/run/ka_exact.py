"""Known answers of the exact program that need no form: no partners -> linear motion; uniform random wind; energy gain; time per draw."""
import time; from exact import *
rng=np.random.default_rng(1); r=lambda x: np.array2string(np.asarray(x),precision=3,suppress_small=False)
# 1 no partners
for A,k in ((shear(3.),(1,1,1)),(np.array([[.5,2,-.3],[.7,-.9,.4],[.1,.6,.4]]),(1,0,2))):
    qn=waves(2); s=Setup(k,qn,A,.02,2.,160,4,16); G,F,ed,_=s.draw(np.zeros((len(qn),3),complex)); L=Y([k],A,.02,s.trec)[0]@pj(k)
    print("no partners: miss path %.1e fixed %.1e"%(abs(G-L).max(),abs(F-L).max()))
# 2 uniform random wind along (1,1,1)/sqrt3-ish, S=0, nu=0, U0 Gaussian: path 1, fixed exp(-(k u t)^2/2)
k=np.array([1,0,1]); q0=np.array([[0,0,0]]); s=Setup(k,q0,np.zeros((3,3)),0.,1.6,320,8,12); acc=0; bad=0
x,w=np.polynomial.hermite_e.hermegauss(24); w=w/w.sum(); u=.7
for xi,wi in zip(x,w):
    a=np.array([[u*xi/np.sqrt(2),.3,u*xi/np.sqrt(2)]],complex); G,F,_,_=s.draw(a); bad=max(bad,abs(G-pj(k)).max()); acc=acc+wi*F
print("uniform wind: path miss %.1e, fixed miss %.1e"%(bad,abs(acc-pj(k)*np.exp(-(np.sqrt(2)*u*s.trec)**2/2)[:,None,None]).max()))
# 3 time and size of steps
qn=waves(6); print("pairs",len(qn)//2); e=strength((1,1,1),waves(2)); print("strength for k=(1,1,1), n2<=2 (Gudrun's log .21226):",e)
for N,nst in ((16,60),(24,60),(24,120)):
    s=Setup((1,1,1),waves(2),shear(3.),.03,2.,nst,4,N); a=amps(waves(2),e,np.random.default_rng(5)); t=time.time(); G,F,ed,_=s.draw(a); print(N,nst,"s %.2f"%(time.time()-t),"stretch",r(np.linalg.norm(G.real,2,axis=(1,2))),"edge",r(ed))
