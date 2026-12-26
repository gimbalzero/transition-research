"""Can W5 be met in A?  Made-up runs without any step error, no flow.  python step_check_power.py"""
import numpy as np, words as W
W.RESAMPLES=500
def rate(slope,sd,nh,ntr=128,ngd=16,n=150):
    ok=0
    for i in range(n):
        r=np.random.default_rng([5,i]); sg=1+.02*slope/.4*r.standard_normal((16,1))
        mk=lambda m,s,k:W.Draws(m*(1+sd*r.standard_normal((s,k))),s)
        g=W.Slope(mk(.8**slope,1,ntr),mk(1.25**slope,1,ntr),r)
        x,iv=W.change(mk(sg,16,nh//16),mk(1,1,nh),mk(sg,16,ngd),mk(1,1,ntr),g,r,True); ok+=W.inside(iv,.05)
    return ok/n
print("made-up runs, no step error; share that passes W5 in A (limit 0.05). columns: scatter of h per draw .015 .02 .025 .03 .035")
for lab,a in (("halved 64 (plan)",(64,)),("halved 256",(256,)),("halved 512",(512,)),("halved 512, full true 512, guarded 512",(512,512,32))):
    for s in (.4,.3): print(f"{lab}, slope {s}:",[float(round(rate(s,v,*a),2)) for v in (.015,.02,.025,.03,.035)],flush=True)
