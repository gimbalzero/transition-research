"""Made-up answers through verdict3.decide, with the word expected (condition G)."""
from verdict3 import *
rng=np.random.default_rng(0); X=lambda i,j: np.outer(np.eye(3)[i],np.eye(3)[j]); late=lambda a: (AG>=a*T0-1e-9)[:,None,None]
b0=np.exp(-AG)[:,None,None]*np.diag([1,0,1.]); k1=(0,1,0)     # untilted made-up wave k=y: the plane is x,z; fed entry x from z
base=np.exp(-AG)[:,None,None]*np.diag([0.,1,1]); kt=(1,0,0); noise=lambda s: s*rng.normal(size=(200,17,3,3))*(AG/2)[:,None,None]
T=[]; q=lambda *a: None
def go(name,want,k,ex,form,sig=.2,net=.003,settle=.005,half=1e-4,checks=None,S0={"given":.1,"GR":.1,"form":.001},meta=(),P=None,riv=None,drop=None,saywant=None):
    P=ex+noise(sig) if P is None else P; F={"given":form,"GR":form,"linear motion":ex*0+3*ex[:1],"h from (5), given":ex*0,"1c's h":ex*0}; F.update(riv or {})
    se={(n,a):np.full((17,1,1),settle)*X(1,1) for n in SETTLE for a in AV}
    if drop: se.pop(drop)
    pk=st(ex).max(); D=None if net is None else (np.full((20,1,1,1),net*pk)*X(1,1)[None,None]*np.ones((1,17,1,1))); out=[]
    x,e=decide(k,P,F,se,D,half,checks if checks is not None else {"known":(0.,1)},S0,list(meta),say=lambda *a: out.append(" ".join(map(str,a)))); w=[s for s in out if s.startswith("WORD")][0]
    good=x==want and (saywant is None or saywant in w+" ".join(e)+" ".join(out)); T.append(good); print("%-44s %-24s %s"%(name,x,"as it should be" if good else "WRONG, should be "+want+" "+w))
bad=lambda a,i=1,j=2,f=1.: base+a*late(f)*X(i,j)
fed=b0+4.3*np.clip(AG/T0,0,1)[:,None,None]*X(0,2)
go("right","nk",kt,base,base); go("a .6 miss, net 0","miss",kt,base,bad(.6),net=0.,sig=.1); go("the same, net .1","none",kt,base,bad(.6),net=.1,sig=.1)
go("fed case: wrong by .9 where shear doesn't feed","none",k1,fed,fed+.9*late(1)*X(2,2),saywant="doesn't feed directly"); go("fed case, form right","nk",k1,fed,fed)
go("bar above .15","none",kt,base,base+.35*late(1)*X(1,2),sig=4.); P=base+noise(.2); P[:2,14:]+=60*X(1,2); go("late ages lost by tails, form right before","nk",kt,base,base+.9*late(1.75)*X(1,2),P=P)
go("steps that never agree","none",kt,base,bad(.9),checks={"reruns that never agree":(1.,0)}); go("a known answer absent","none",kt,base,bad(.9),checks={"known":(None,1)}); go("wrong e","none",kt,base,bad(.9),meta=["B_MAIN other settings e"])
go("S = 0 absent, good form","none",kt,base,base,S0=None); go("S = 0, form not settled there","none",kt,base,base,S0={"given":.1,"GR":.1,"form":.2}); go("linear motion passes","none",kt,base,base,riv={"linear motion":base},saywant="linear motion passes too"); go("h alone passes","nk",kt,base,base,riv={"1c's h":base},saywant="So does h alone")
go("miss, S = 0 misses too","miss at this strength",kt,base,bad(.9),S0={"given":.4,"GR":.1,"form":.001}); go("right, S = 0 misses","nk",kt,base,base,S0={"given":.4,"GR":.1,"form":.001},saywant="Without shear"); go("wrong only after 1.5 tau0","miss",kt,base,bad(.9,f=1.75)); go("wrong by .4","none",kt,base,bad(.4))
go("form not settled","none",kt,base,bad(.9),settle=.079); go("one settling number absent","none",kt,base,bad(.9),drop=("cut 8 to 9","given")); go("no net check","none",kt,base,bad(.9),net=None); go("half step missed","none",kt,base,bad(.9),half=.02); go("half step absent","none",kt,base,bad(.9),half=None)
print("%d of %d as they should be"%(sum(T),len(T)))
