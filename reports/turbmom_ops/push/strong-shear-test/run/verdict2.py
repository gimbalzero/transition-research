"""Reading of the second setting. Every frozen check is coded, printed as met / MISSED / ABSENT; no word unless all are met.
python verdict2.py kx ky kz     needs draws/B_MAIN, B_NET32, B_HALF, B_S0, (B_C3) and draws/settle.   python verdict2.py test : made-up answers"""
import sys; from verdict import *
T0=1.1261; AG=np.arange(17)/8*T0; SET=HERE+"/draws/settle"; AVN={"given":{}, "GR":dict(pS=1,ph=1)}; LINE="The lines .5 and .25 are our choice, made after a neighbouring case had been seen."
def neterr(a,b,B=2000):
    d=(a[:len(b)]-b).real.mean(1); n=len(d); z=st((np.random.default_rng(3).multinomial(n,np.full(n,1/n),B)@d.reshape(n,-1)/n).reshape(B,*d.shape[1:])); return np.percentile(z,95,axis=0)
def lines(ends,bar):
    lo=min(x[0] for x in ends); up=max(x[1] for x in ends)
    return "none" if bar>.15 else "miss" if lo>=.5 else "not killed" if up<=.25 else "none"
def decide(P,Gf,settle,net,half,again_ok,known,S0,say=print):
    """P (pairs,ages,3,3); Gf {average: (ages,3,3)}; settle {name: number}; net by age (absolute) or None; half: largest entry; S0: {average: upper end}"""
    m=P.mean(0); pk=st(m).max(); C={}; put=lambda n,v,line: C.__setitem__(n,"ABSENT" if v is None else "met" if v<=line else "MISSED") or say("  check %-58s %-7s %s"%(n,C[n],"" if v is None else "%.4f (line %g)"%(v,line)))
    for n in ("cut 8 to 9","cut 9 to 10","80 against 48 ages","beyond linear against dead"):
        for a in AVN: put(f"form settled, {n}, {a}",settle.get((n,a)),.05)
    put("exact: half the step, largest entry",half,.01); put("exact: reruns that don't agree",again_ok,0); 
    for n,(v,l) in known.items(): put("known answer: "+n,v,l)
    put("net error known (1 = no)",None if net is None else 0,0)
    ok=tails(P,AG,pk); nx=np.zeros(17) if net is None else net/pk; ok2=ok&np.cumprod(nx<=.15).astype(bool); num=(AG>.2499*T0)&ok2; say("  ages that count",r3(AG[num]/T0)); put("at least 1 tau0 of ages left (tau0 short)",max(0.,1-AG[ok2].max()/T0),1e-9)
    if any(v!="met" for v in C.values()): say("WORD: No decision. (check missed or absent: %s)"%"; ".join(k for k,v in C.items() if v!="met")); return "none"
    move=nx[num].max()+max(settle.values()); say("  E's ends are moved both ways by %.3f = net %.3f + form %.3f"%(move,nx[num].max(),max(settle.values()))); w={}
    for lab,lim in (("2 tau0",2.001),("1.5 tau0",1.501)):
        q=num&(AG<=lim*T0); R=[reading(P,Gf[a],AG,q,ok2) for a in AVN]; bar=max((r['up']-r['lo'])/2 for r in R)
        for a,r in zip(AVN,R): say("  E to %-8s %-6s lower end %.3f upper end %.3f | plain %.3f two-half %.3f | peak %.3f / %.3f | bar %.3f"%(lab,a,r['lo'],r['up'],r['plain'],r['two'],r['peak'],r['peak2'],(r['up']-r['lo'])/2))
        v={lines([(r['lo']+s,r['up']+s) for r in R],bar) for s in (0,move,-move)}; w[lab]=v.pop() if len(v)==1 else "none"; say("  by the lines, ends moved too, to %s: %s"%(lab,w[lab]))
    x=w["2 tau0"]
    if x=="not killed" and w["1.5 tau0"]!="not killed": x="none"; say("  C4 cancels 'not killed'")
    if x=="miss":
        if S0 is None: say("WORD: No decision. (condition 4 absent)"); return "none"
        x="miss, shear" if max(S0.values())<=.25 else "miss, strength"; say("  condition 4: upper ends at S = 0",S0)
    say("WORD:",{"none":"No decision.","not killed":"Not killed here: one wave, one shear, one strength, given partners, up to age 2 tau0.","miss, shear":"On 40 given partner pairs, at one strength and one wave, the answer equation (3) to (8) as printed, without cap, misses the exact average answer at S tau0 = 8 by at least half its largest stretch. As a general rule for strong shear this choice is dead.","miss, strength":"Misses at this strength; shear not shown to be the cause."}[x]); say(LINE); return x
def settled(k):
    o={}; f=lambda W,J,d,a: np.load(f"{SET}/W{W}_J{J}_{d}_{a}.npz")["k%d%d%d"%k]
    for a in AVN:
        for n,x,y in (("cut 8 to 9",(9,48,'lin'),(8,48,'lin')),("cut 9 to 10",(10,48,'lin'),(9,48,'lin')),("80 against 48 ages",(10,80,'lin'),(10,48,'lin')),("beyond linear against dead",(10,48,'lin'),(10,48,'dead'))):
            try: o[n,a]=st(f(*x,a)-f(*y,a)).max()
            except FileNotFoundError: pass
    return o
if __name__=="__main__" and sys.argv[1]=="test":
    rng=np.random.default_rng(0); I3=np.eye(3); base=np.exp(-AG)[:,None,None]*np.diag([1,1,0.]); P=base+.3*rng.normal(size=(200,17,3,3))*(AG/2)[:,None,None]; bad=base.copy(); bad[8:]+=.9*np.outer([1,0,0],[0,1,0]); some=base.copy(); some[14:]+=.9*np.outer([1,0,0],[0,1,0]); mid=base.copy(); mid[8:]+=.4*np.outer([1,0,0],[0,1,0])
    S={(n,a):.01 for n in ("cut 8 to 9","cut 9 to 10","80 against 48 ages","beyond linear against dead") for a in AVN}; kn={"x":(0.,1)}; net=np.full(17,.01); q=lambda *a: None; go=lambda G,**c: decide(P,{a:G for a in AVN},**{**dict(settle=S,net=net,half=1e-4,again_ok=0,known=kn,S0={"a":.1}),**c},say=q)
    import contextlib,io
    T=[("right",go(base),"not killed"),("wrong by .9",go(bad),"miss, shear"),("wrong, S=0 wrong too",go(bad,S0={"a":.4}),"miss, strength"),("wrong late only",go(some),"miss, shear"),("wrong by .4",go(mid),"none"),("not settled",go(bad,settle={**S,("cut 8 to 9","given"):.079}),"none"),("one settling number absent",go(bad,settle=dict(list(S.items())[1:])),"none"),("no net check",go(bad,net=None),"none"),("half step missed",go(bad,half=.02),"none"),("no half step",go(bad,half=None),"none"),("known answer missed",go(bad,known={"x":(2.,1)}),"none"),("large net error moves the ends",go(bad,net=np.full(17,.14),settle={k:.05 for k in S}) if 0 else go(mid,net=np.full(17,.1)),"none"),("S=0 absent",go(bad,S0=None),"none")]
    for n,x,y in T: print("%-34s %-16s %s"%(n,x,"as it should be" if x==y else "WRONG, should be "+y))
elif __name__=="__main__":
    k=tuple(int(x) for x in sys.argv[1:4]); W0=waves(6); e=strength((1,0,1),W0); has=lambda n: os.path.exists(f"{HERE}/draws/{n}/b000.npz")
    g,t=load('B_MAIN'); P=g.real.mean(1); m=P.mean(0); assert len(P)==200 and abs(t-AG).max()<1e-3; print("## wave",k,"pairs",len(P)); print("exact, stretch",r3(st(m)),"\nhalf trace",r3(m.trace(axis1=1,axis2=2)/2)); F=load('B_MAIN','fixed')[0].real.mean((0,1)); print("fixed places, stretch",r3(st(F)))
    net=neterr(g,load('B_NET32')[0]) if has('B_NET32') else None; half=float(abs(g[:len(load('B_HALF')[0])]-load('B_HALF')[0]).max()) if has('B_HALF') else None; Gf={a:np.load(f"{SET}/W10_J80_lin_{a}.npz")["k%d%d%d"%k] for a in AVN}; S0=None
    if has('B_S0'):
        p=load('B_S0')[0].real.mean(1); f0=Form((1,0,1),W0,shear(0.),.02,2*T0,80,e,W=5); i=[j for j in range(f0.nk) if tuple(np.rint(f0.wn[j]).astype(int)) in (k,tuple(-np.array(k)))][0]; ok0=tails(p,AG,st(p.mean(0)).max()); S0={a:reading(p,f0.run(full=True,**c)[i,::5,:,0].reshape(-1,3,3),AG,(AG>.2499*T0)&ok0,ok0)['up'] for a,c in AVN.items()}; h=np.trace(p.mean(0),axis1=1,axis2=2)/2; print("this wave's own lifetime without shear: %s tau0"%(("%.3f"%(cross(h,AG)/T0)) if h.min()<np.exp(-1) else "above 2"))
    import re; ref=[float(x) for x in re.findall(r"80 ages (\S+),",open(HERE+"/logs/known_reference.log").read())]; weak=[float(x) for x in re.findall(r"^mix.*miss (\S+)",open(HERE+"/logs/known_weak.log").read(),re.M)]
    o=load('B_MAIN','again')[0]; 
    for a in AVN: print("form",a,"stretch",r3(st(Gf[a])),"\n   miss by age over the peak",r3(st(Gf[a]-m)/st(m).max()))
    decide(P,Gf,settled(k),net,half,float((o>=100).sum()+(~np.isfinite(g)).any()),{"reference case, both averages":(max(ref) if len(ref)==2 else None,.001),"weak strength, all choices":(max(weak) if len(weak)==16 else None,.01)},S0); print("reruns at finer steps",o.sum())
