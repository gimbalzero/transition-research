"""Reads draws_return's batches by plan_return.md, sections 2, 4 and 5 (written before any value was looked at).
python return_read.py pilot step_file ndraws            prints the error of the step change only, and the draws needed for 3 errors <= .015
python return_read.py flow file | python return_read.py main workdir [again] | python return_read.py test"""
import numpy as np,sys
F,P=.2448,.1326                                 # whole times, age 2, look-back cut (programs/logs/ret/cut_A.log, cut_P.log)
f,nu2=.03,.2;AG=np.arange(1,9)/2;LIM=min(.025,(F-P)/2-.031) if F-P<.112 else .025
FAC=2.
def jack(fn,x):
    n=len(x);S=x.sum(0);v=fn(S/n);d=np.array([fn((S-y)/(n-1)) for y in x]);assert np.isfinite(x).all(),'a draw ran off: NO WORD';return v,np.sqrt((n-1)/n*((d-d.mean(0))**2).sum(0))
Q=lambda m,o=0:m[o:o+40].reshape(5,8)            # RET, LOSS, R22, X22, R12 by age
rate=lambda m:Q(m)[0]/Q(m)[2]
change=lambda m:FAC*(Q(m,40)[0]/Q(m,40)[2]-Q(m)[0]/Q(m)[2])      # step .05 less step .025, times FAC: the main run's step error if of FIRST order (2 at step .05, 1 at .025); second order gives 4/3 and 1/3
def word(r,se,c,sc,xok):
    e=3*se+abs(c)
    if not xok: return e,"NO WORD: X22 disagrees, look for the fault"
    if 3*sc>.015: return e,"NO WORD: step too long (its change isn't resolved); nothing about the flow"
    if e>LIM: return e,"NO WORD: "+("too noisy" if 3*se>abs(c) else "step too long")+"; nothing about the flow"
    if abs(r-F)<=e+.03:
        left=lambda b:.0466/(.2+.382-b);lo=max(r-e,0);sh=lambda b:max(0,100*(left(.245)-left(b))/(left(.245)-.110))
        return e,f"the form's return isn't seen to be off by more than e + .03 = {e+.03:.3f} (a return of {r:.3f}, or as low as {lo:.3f}, put into the form's balance would take away {sh(r):.0f}%, or {sh(lo):.0f}%, of its excess of R22)"
    if abs(r-P)<=e+.03: return e,"the form gives back more than the flow, pairs aren't seen to be off"
    if P<r<F: return e,f"the form gives back too much (by {F-r:.3f}), pairs too little (by {r-P:.3f})"
    return e,f"both too {'small' if r>F else 'large'} (form by {abs(F-r):.3f}, pairs by {abs(P-r):.3f})"
def level(d,s): return "level from 2 to 3" if abs(d)+3*s<.03 else "still moving at 2: the number belongs to this age and says nothing about longer memory" if abs(d)-3*s>.03 else "can't be told"
def load(d,again):                              # exactly the runs of run_return.sh, each once
    global FAC;FAC=1. if again else 2.;dt=".025" if again else ".05";n=1000 if again else 2000;out=[]
    for f,m,h,k,s in [("step_9","step",".025",2000,9)]+[(f"main_{s}","main",dt,n,s) for s in (range(11,19) if again else range(1,9))]:
        L=open(f"{d}/{f}.log").read();assert L==f"draws_return {m} 1 .03 .10 17.5 {h} 40 16 {k} {s} {f}.txt\n{m}: {k} draws, seed {s}, step {float(h):g}, written\n",(f,L)
        x=np.loadtxt(f"{d}/{f}.txt");assert sorted(x[:,0])==list(range(k//8)),f;out.append(x[:,1:])
    st,x=out[0],np.concatenate(out[1:]);bad=[int((~np.isfinite(y).all(1)).sum()) for y in(st,x)];print(f"batches that ran off: step run {bad[0]} of {len(st)}, main run {bad[1]} of {len(x)}")
    if bad[0]: sys.exit("NO WORD: the step run ran off")
    if bad[1]: sys.exit("NO WORD from this main run: it is thrown away whole; run_return.sh workdir again" if not again else "NO WORD: ran off at step .025 too")
    print(f"largest batch R22 over the mean, any age: step {st[:,16:24].max()/st[:,16:24].mean():.1f}, main {x[:,16:24].max()/x[:,16:24].mean():.1f} (a draw that blew up and stayed finite would show here; none is taken out)");return st,x
def main(st,x):
    r,s=jack(rate,x);c,sc=jack(change,st);print(f"{8*len(x)} draws, step change from {8*len(st)}; looking back a, stirred flow, shear 1, net 17.5, viscosity .10")
    l,sl=jack(lambda m:Q(m)[1]/Q(m)[2],x);g,sg=jack(lambda m:(Q(m)[3]+Q(m)[1]-Q(m)[0])/Q(m)[2],x);le,sle=jack(lambda m:-Q(m)[0]/Q(m)[4],x);w=[jack(lambda m:Q(m)[z].mean(),x) for z in(2,3,4)]
    print("a    return/R22        step change       | beside: loss/R22        gain/R22          return/(-R12)")
    for i,A in enumerate(AG): print(f"{A:.1f}  {r[i]:.4f} +- {s[i]:.4f}  {c[i]:+.4f} +- {sc[i]:.4f} | {l[i]:.4f} +- {sl[i]:.4f}  {g[i]:.4f} +- {sg[i]:.4f}  {le[i]:.4f} +- {sle[i]:.4f}")
    # X22 at whole times against 2 nu K² R22 - f
    wh=[1,3,5,7];d,sd=jack(lambda m:Q(m)[3][wh].mean()-(nu2*Q(m)[2][wh].mean()-f),x);ref=nu2*w[0][0];ok=abs(d)<=3*sd and 3*sd<.05*ref
    print(f"R22 {w[0][0]:.4f} +- {w[0][1]:.4f}, R12 {w[2][0]:.4f} +- {w[2][1]:.4f}; X22 less (2 nu K² R22 - f): {d:+.5f} +- {sd:.5f}, 3 errors {300*sd/ref:.1f}% of 2 nu K² R22 -> {'agrees' if ok else 'DISAGREES'}")
    e,t=word(r[3],s[3],c[3],sc[3],ok);D,sD=jack(lambda m:rate(m)[5]-rate(m)[3],x);print(f"form {F}, pairs {P}; r {r[3]:.4f}, e {e:.4f} (limit {LIM})\nWORD (looking back 2 units, this flow, this net): {t}\nLevel? rate(3) - rate(2) = {D:+.4f} +- {sD:.4f}: {level(D,sD)}")
    n1,n2=2.04,1.66;print(f"beside, return over -R12: form {F/n1:.3f}, pairs {P/n2:.3f}, draws {le[3]:.3f} +- {sle[3]:.3f}")
if sys.argv[1]=="pilot":
    x=np.loadtxt(sys.argv[2])[:,1:];s=jack(change,x)[1][3];n=8*len(x);print(f"pilot, {n} draws: 3 errors of the step change at a = 2 {3*s:.4f}; at 2000 draws {3*s*(n/2000)**.5:.4f}; draws needed for .015: {n*(3*s/.015)**2:.0f}")
elif sys.argv[1]=="flow":
    x=np.loadtxt(sys.argv[2])[:,1:];R=[(2.411,.016),(-.6184,.0070),(.110,.002)]
    for n,y,(a,s) in zip(("energy","stress","R22"),x.T,R): m,e=y.mean(),y.std(ddof=1)/len(y)**.5;print(f"{n}: {m:.4f} +- {e:.4f}, R5's draws {a} +- {s}: off by {(m-a)/(e*e+s*s)**.5:+.1f} joint errors {'ok' if abs(m-a)<=3*(e*e+s*s)**.5 else 'NOT PASSED'}")
elif sys.argv[1]=="main": main(*load(sys.argv[2],len(sys.argv)>3))
else:
    for t in((.24,.004,.002,.003,1),(.245,.004,.002,.003,0),(.14,.004,.002,.003,1),(.19,.001,.001,.003,1),(.30,.004,.002,.003,1),(.05,.004,.002,.003,1),(.2,.007,.01,.003,1),(.2,.003,.02,.003,1),(.2,.004,.002,.006,1)): print(t,"->",word(*t))
    g=[(r,e) for r in np.arange(-.1,.5,.0005) for e in np.arange(0,LIM+1e-9,.0005) if abs(r-F)<=e+.03 and abs(r-P)<=e+.03];print("results near both with e allowed:",len(g))
    rng=np.random.default_rng(1);b=np.tile(np.r_[np.full(8,.02),np.full(8,.045),np.full(8,.11),np.full(8,-.008),np.full(8,-.19)],2);b=b*(1+.3*rng.normal(size=(400,80)));print('made-up values:');main(b,b)
