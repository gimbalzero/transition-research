"""Second setting, form ALONE (second_setting.md). One solve gives every wave. Saves the answers of the candidate waves only; prints no answer, only changes.
python settle.py solve W J dead AVG   |   python settle.py read"""
import sys,time; from verdict import *
CAND=((0,0,1),(0,1,1),(1,0,0)); t0=1.1261; D_=HERE+"/draws/settle"; os.makedirs(D_,exist_ok=True); fn=lambda W,J,d,a: f"{D_}/W{W}_J{J}_{'dead' if d else 'lin'}_{a}.npz"
AV={"given":dict(),"GR":dict(pS=1,ph=1)}
PLAN=[(8,48,0),(9,48,0),(10,48,0),(10,48,1),(10,80,0)]
if sys.argv[1]=="solve":
    ages=np.arange(17)/8*t0; W0=waves(6); e=strength((1,0,1),W0)
    for w,J,d in PLAN:
        if all(os.path.exists(fn(w,J,d,a)) for a in AV): continue
        t=time.time(); f=Form((1,0,1),W0,shear(8/t0),.02,2*t0,J,e,W=w); idx=np.rint(ages/f.dt).astype(int); sl=[[i for i in range(f.nk) if tuple(np.rint(f.wn[i]).astype(int)) in (c,tuple(-np.array(c)))][0] for c in CAND]
        for a,c in AV.items():
            if os.path.exists(fn(w,J,d,a)): continue
            G=f.run(full=True,dead=d,**c); np.savez(fn(w,J,d,a),**{"k%d%d%d"%c_:G[i,idx,:,0].reshape(-1,3,3) for c_,i in zip(CAND,sl)}); del G; print("solved",w,J,"dead" if d else "linear",a,"%.0f s"%(time.time()-t),flush=True)
        del f
else:
    for c in CAND:
        k="k%d%d%d"%c; worst=0; print("wave",c,"largest change over ages 0 to 2 tau0, in units of the answer at birth (1; the exact peak can't be smaller)")
        for a in AV:
            g=lambda *x: np.load(fn(*x,a))[k]; b=g(10,48,0)
            for nm,x,y in (("cut 8 to 9",g(9,48,0),g(8,48,0)),("cut 9 to 10",b,g(9,48,0)),("80 against 48 ages",g(10,80,0),b),("beyond linear against dead",b,g(10,48,1))): d=st(x-y); worst=max(worst,d.max()); print("  %-6s %-27s %.4f  %s | by age"%(a,nm,d.max(),"met" if d.max()<=.05 else "MISSED"),r3(d))
        print("  SETTLED" if worst<=.05 else "  NOT SETTLED",flush=True)
