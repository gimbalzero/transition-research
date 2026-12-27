"""Known answers in the joined program, before any S > 0 run of the round start. One part per call (they run side by side); writes logs/c_<part>.json.
Start and trio from the judge's a.py/own.py, exact second order from check_bare.py; copies are made outside the repository by go_controls.sh (path in JUDGE)."""
import sys, os, json, numpy as np; sys.path.insert(0,os.environ["JUDGE"])
from joined import *; import own; from own import net,pj; from a import trio; from a_nets import Q3,v
Z=np.zeros((3,3)); Mz=np.diag([1,1,-1.]); part=sys.argv[1]; out={}
def say(name,val,ok): out[name]=[float(val),bool(ok)]; print("%-62s %.5g  %s"%(name,val,"met" if ok else "MISSED"),flush=True)
near=lambda x,y,r=.02,a=0: abs(x-y)<=r*abs(y)+a
def drift(n): w=np.trace(n.X,axis1=2,axis2=3)[1:]; return np.max(np.abs((w*n.mult).sum(1))/np.abs(w*n.mult).sum(1))
if part=="known":
    n=Net(trio(1)[0]).run(trio(1)[1],Z,0.,1.2,48,dead=0); x=n.low.min(); say("committed trio (-.0430)",x,near(x,-.0430)); say("  exchange sum, trio",drift(n),drift(n)<1e-12)
    ws,R0=net(Q3,v); n=Net(ws).run(R0,Z,0.,1.2,48,dead=0); x=n.low.min(); say("section 1's start (-.0662)",x,near(x,-.0662)); say("  exchange sum, section 1's start",drift(n),drift(n)<1e-12)
    A=shear(1.); ws,R0=net(Q3,v,full=.01)
    x=Net(ws).run(R0,A,.05,1.2,48,dead=0).low.min(); say("filled 1%, S 1, nu .05 (-.0468)",x,near(x,-.0468))
    # with the cap; printed values have two digits, so half a last digit is allowed on top of 2%
    x=Net(ws).run(R0,Z,0.,1.2,48,cap=1,dead=0).low.min(); say("capped, filled 1% (+.0022)",x,near(x,.0022,.02,5e-5))
    x=Net(ws).run(R0,A,.05,1.2,48,cap=1,dead=0).low.min(); say("capped, filled 1%, S 1, nu .05 (+.0007)",x,near(x,.0007,.02,5e-5))
    w,R=net(Q3,v,full=.1); x=Net(w).run(R,Z,0.,1.2,48,cap=1,dead=0).low.min(); say("capped, filled 10% (+.0080)",x,near(x,.0080,.02,5e-5))
    w,R=net(Q3,v); x=Net(w).run(R,Z,0.,1.2,48,cap=1,dead=0).low.min(); say("capped, empty direction (none below -1e-6)",x,x>-1e-6)
    x=min(Net(trio(i)[0]).run(trio(i)[1],Z,0.,1.2,64,cap=1,dead=0).low.min() for i in range(3)); say("capped, three committed trios (none below -1e-9)",x,x>-1e-9)
if part=="second":                                          # second order in a weak partner, any gradient, viscosity: exact equations, no closure
    from check_bare import exact
    rg=np.random.default_rng(11); e=1e-3
    for sc,nu in ((1.,0.),(2.,.1),(0.,.1)):
        k,q=rg.normal(size=(2,3)); H=rg.normal(size=(3,3)); Rq=pj(q)@H@H.T@pj(q); A=rg.normal(size=(3,3)); A-=np.eye(3)*np.trace(A)/3; A*=sc/np.linalg.norm(A)
        ex=exact(k,q,A,nu,Rq,1.,40).real; r=[]
        for N in (32,64):
            G=[]
            for a in (e,0.): n=Net([k,q]).run(np.array([Z,a*Rq]),A,nu,1.,N,dead=0); G.append(n.E[0,-1].T@n.G0[0,-1]@n.E[0,0])
            r.append((G[0]-G[1])/e)
        x=np.abs(r[1]-ex).max()/np.abs(ex).max(); say("second order against exact, |A| %.0f nu %.2f"%(sc,nu),x,x<.01)
if part.startswith("box"):                                  # box W = 1, lopsided mirror-symmetric start, S 1.5, nu .05: against the judge's program, step to zero
    dead,cap=int(part[3]),int(part[4]); b=Box(1); rg=np.random.default_rng(3); W=[]; R0=[]; Rr=[]
    for k in b.kn:
        a=rg.normal(size=(3,2)); H=a@a.T; H=H+Mz@H@Mz if k[2]==0 else H; H=.1*pj(k)@H@pj(k); Rr.append(H); W.append(k); R0.append(H)
        if k[2]!=0 and (k[0]!=0 or k[1]!=0): W.append(k*[1,1,-1]); R0.append(Mz@H@Mz)
    ii=[min(i for i,w in enumerate(W) if np.abs(w-k).max()<1e-9) for k in b.kn]; A=shear(1.5); d=[]; r=[]
    for N in (12,24):
        f=own.Form(W,A,.05); f.LV=1.-dead; _,R,_=f.run(np.array(R0),1.2,N,cap=bool(cap)); m=Box(1).run(np.array(Rr),A,.05,1.2,N,cap=cap,dead=dead).R3().transpose(1,0,2,3); r.append((R[:,ii][::N//12],m[::N//12])); d.append(np.abs(r[-1][0]-r[-1][1]).max()/np.abs(r[-1][0]).max())
    x=np.abs((4*r[1][0]-r[0][0])/3-(4*r[1][1]-r[0][1])/3).max()/np.abs(r[1][0]).max(); print("  as run, 12 and 24 steps: %.1e %.1e"%tuple(d)); say("W = 1 in shear against judge's program, dead %d cap %d, step to 0"%(dead,cap),x,x<.01 and d[1]<d[0]/3)
json.dump(out,open(f"{HERE}/logs/c_{part}.json","w"),indent=1)
