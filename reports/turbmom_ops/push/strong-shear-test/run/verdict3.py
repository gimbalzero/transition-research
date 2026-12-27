"""Reading of the second setting, conditions A to H of judge/push_strong_shear_second_gate.md. Every check is printed as met / MISSED / ABSENT; no word unless all are met.
python verdict3.py s0 kx ky kz | main kx ky kz | test"""
import sys,re; from verdict import *
T0=1.1261; S_=7.1042; E_=.030604; TL=2.2522; AG=np.arange(17)/8*T0; SET=HERE+"/draws/settle"; AV=("given","GR")
CH3={"given":{}, "GR":dict(pS=1,ph=1),"linear motion":dict(sc=0,h=0),"h from (5), given":dict(sc=0),"h from (5), GR":dict(sc=0,ph=1),"1c's h":dict(sc=0,h=2)}
SETTLE=("cut 8 to 9","cut 9 to 10","80 against 48 ages","beyond linear against dead")
BESIDE="The first setting, k = (1,0,1), ended with no decision. This is a second wave of the same flow, taken because the form settles there; lines .5 and .25 are our choice, made after a neighbouring case and the first setting's small cuts had been seen."
def unfed(G,k): n=np.cross(k,[1.,0,0]); n/=np.linalg.norm(n); x=np.array([1.,0,0]); return G-np.einsum('...j,j->...',G[...,0,:],n)[...,None,None]*np.outer(x,n)
def up95(d,B=2000): n=len(d); return np.percentile(st((np.random.default_rng(3).multinomial(n,np.full(n,1/n),B)@d.reshape(n,-1)/n).reshape(B,*d.shape[1:])),95,axis=0)
def lines(R,bar): lo=min(x[0] for x in R); up=max(x[1] for x in R); return "none" if bar>.15 else "miss" if lo>=.5 else "nk" if up<=.25 else "none"
def decide(k,P,F,settle,D,half,checks,S0,meta,say=print):
    """P (200,17,3,3) real, pair means; F {name: (17,3,3)}; settle {(name,average): (17,3,3) difference}; D: net differences (20,17,3,3) or None; checks {name: (value,line)}; S0 {average: upper end, 'form': own error} or None; meta: list of faults"""
    C={}
    def put(n,v,l): C[n]="ABSENT" if v is None else "met" if v<=l else "MISSED"; say("  check %-62s %-7s %s"%(n,C[n],"" if v is None else "%.2e (line %g)"%(v,l)))
    m=P.mean(0); pk=st(m).max(); tilt=k[0]!=0
    for n in SETTLE:
        for a in AV: x=settle.get((n,a)); put(f"form settled: {n}, {a}",None if x is None else st(x).max(),.05)
    put("settings of every run as on the page (faults)",float(len(meta)),0); [say("    fault:",x) for x in meta]
    put("half the step, pairs 0 to 7, largest entry",half,.01)
    for n,(v,l) in checks.items(): put(n,v,l)
    put("S = 0: form's own error (cut 5/4, ages 80/48)",None if S0 is None else S0.get('form'),.05)
    ok=tails(P,AG,pk); net=np.zeros(17) if D is None else up95(D)/pk; put("net check there (0 = yes)",None if D is None else 0.,0); ok=ok&np.cumprod(net<=.15).astype(bool); num=(AG>.2499*T0)&ok
    say("  net error by age over the peak",r3(net)); say("  ages that count",r3(AG[num]/T0)); put("1 tau0 of ages left (tau0 short)",max(0.,1-AG[ok].max()/T0),1e-9)
    if any(v!="met" for v in C.values()): say("WORD: No decision. Reason: check missed or absent: "+"; ".join(n for n,v in C.items() if v!="met")); say(BESIDE); return "none",[]
    def read(U,lab):                          # U: which part; returns words by the lines for the form, with ends moved, and the ends of the rivals
        PP=U(P); pkk=st(PP.mean(0))[ok].max(); nt=up95(U(D))[num].max()/pkk; se=max(st(U(settle[n,a])).max() for n in SETTLE for a in AV); mv=nt+se; say("  %s: exact stretch"%lab,r3(st(PP.mean(0)))); say("  %s: ends moved both ways by %.3f = net %.3f + form %.3f"%(lab,mv,nt,se)); w={}; riv={}
        for n,x in F.items(): d=st(U(x)-PP.mean(0)); say("   %-18s stretch"%n,r3(st(U(x))),"\n      miss by age, over the peak",r3(d/pkk),"\n      over the stretch then     ",r3(d/st(PP.mean(0))))
        for l,lim in (("2 tau0",2.001),("1.5 tau0",1.501)):
            q=num&(AG<=lim*T0); R={n:reading(PP,U(x),AG,q,ok) for n,x in F.items()}
            for n,r in R.items(): say("   %s to %-8s %-18s lower end %.3f upper end %.3f | plain %.3f two-half %.3f | peak %.3f / %.3f | bar %.3f"%(lab,l,n,r['lo'],r['up'],r['plain'],r['two'],r['peak'],r['peak2'],(r['up']-r['lo'])/2))
            bar=max((R[a]['up']-R[a]['lo'])/2 for a in AV); v={lines([(R[a]['lo']+s,R[a]['up']+s) for a in AV],bar) for s in (0,mv,-mv)}; w[l]=v.pop() if len(v)==1 else "none"; say("   by the lines, ends moved too, %s to %s: %s"%(lab,l,{"nk":"at most .25","miss":"at least .5","none":"neither"}[w[l]]))
            if l=="2 tau0": riv={n:r['up'] for n,r in R.items()}
        return w,riv,se
    w,riv,_=read(lambda x:x,"E"); extra=[]; x="none"; why="neither line is met"
    if not tilt: wu,rivu,seu=read(lambda x:unfed(x,k),"E_u")
    if w["2 tau0"]=="miss": x="miss" if max(S0[a] for a in AV)<=.25 else "miss at this strength"
    elif w["2 tau0"]=="nk":
        x="nk"
        if w["1.5 tau0"]!="nk": x,why="none","C4: it doesn't hold to 1.5 tau0"
        if not tilt and (wu["2 tau0"]!="nk" or wu["1.5 tau0"]!="nk" or seu>.05): x,why="none","the part that shear doesn't feed isn't within .25"
        if x=="nk" and riv["linear motion"]<=.25: x,why="none","linear motion passes too"
        if x=="nk":
            if any(riv[n]<=.25 and (tilt or rivu[n]<=.25) for n in riv if "h" in n and n not in AV and n!="linear motion"): extra.append("So does h alone; the scattered part isn't tested by this.")
            if max(S0[a] for a in AV)>.25: extra.append("Without shear the form isn't shown to be within .25 at this wave.")
    if not tilt and x not in ("miss","miss at this strength") and wu["2 tau0"]=="miss": x,why="none","in the unfed part the form misses"; extra.append("In the part that shear doesn't feed directly, the form misses by at least half that part's largest stretch.")
    say("  S = 0, upper ends:",{a:round(S0[a],3) for a in AV})
    say("WORD:",{"none":"No decision. Reason: "+why,"nk":"Not killed here: one wave, one shear, one strength, given partners, up to age 2 tau0; the wave was taken because the form settles there.","miss at this strength":"Misses at this strength; shear not shown to be the cause.",
        "miss":"On 40 given partner pairs, at one strength and at wave k = (%d,%d,%d), the answer equation (3) to (8) as printed, without cap, misses the exact average answer at S = 7.1042 (S tau0 = 8 by the flow's tau0, OWN by this wave's own) by at least half its largest stretch. As a general rule for strong shear this choice is dead."%tuple(k)}[x]); [say(s) for s in extra]; say(BESIDE); return x,extra
def meta_faults(k):
    want={"B_MAIN":(S_,24,96,200,9001,16),"B_NET32":(S_,32,96,20,9001,24),"B_HALF":(S_,24,192,8,9001,16),"B_S0":(0.,24,96,100,9000,16)}; o=[]
    for r,(S,N,n,p,sd,M) in want.items():
        try: x=load(r,'meta')[0]; c=len(load(r,'again')[0])
        except (IndexError,FileNotFoundError): o.append(r+" absent"); continue
        if not np.allclose(x,[*k,S,E_,TL,N,n,sd,6,1,0,M,0,16,1],rtol=1e-9): o.append(r+" other settings "+str(x))
        if c!=p: o.append("%s has %d pairs, not %d"%(r,c,p))
    return o
def known(k):
    """every known answer, from the committed logs"""
    L=lambda f: open(HERE+"/logs/"+f).read() if os.path.exists(HERE+"/logs/"+f) else ""; f=lambda p,s,n: (lambda v: max(v) if len(v)==n else None)([float(y) for x in re.findall(p,s,re.M) for y in ((x,) if isinstance(x,str) else x)])
    ex,se,fo,rf,wk=L("known_exact.log"),L("known_second.log"),L("known_form.log"),L("known_reference.log"),L("known_weak_B_%d%d%d.log"%tuple(k)); num=r"([\d.]+e[-+]\d+)"
    sh=re.findall(r"^S t\^3.*?1\.765 1\): (.*)$",fo,re.M); v=[float(z) for z in re.findall(r"-?\d+\.\d*",sh[0])] if sh else []; ref=[.418,2.833,1,2,2.2,1,3.088,1.765,1]
    return {"known: no partners, linear motion":(f(r"^no partners: miss path "+num+" fixed "+num,ex,4),1e-6),"known: uniform wind, paths and fixed places":(f(r"^uniform wind: path miss "+num+", fixed miss "+num,ex,2),1e-6),
      "known: one pair, second order, three forms, 7 cases":(f(r"linear inside "+num+r"  printed "+num+r"  GR "+num,se,21),1e-4),"known: S = 0, nu = 0, dG/dt = -hG, 80 ages":(f(r"^   80 ages: "+num,fo,1),1e-3),"known: S t^3, three shells":(max(abs(a-b) for a,b in zip(v,ref)) if len(v)==9 else None,.01),
      "known: reference case, 80 ages, both averages":(f(r"80 ages "+num,rf,2),.001),"known: weak strength at this wave, both averages":(f(r"^(?:mix 1110|printed, C=GR all) +miss (\S+)",wk,2),.01)}
def agree(k):
    o={}
    for r in ("B_MAIN","B_NET32","B_HALF","B_S0"):
        try: a=load(r,'again')[0]; o["reruns that never agree, "+r]=(float((a>=100).sum()+(~np.isfinite(load(r)[0])).any()),0)
        except (IndexError,FileNotFoundError): o["reruns that never agree, "+r]=(None,0)
    return o
def slot(f,k): return [i for i in range(f.nk) if tuple(np.rint(f.wn[i]).astype(int)) in (tuple(k),tuple(-np.array(k)))][0]
def solve(k,S,W,J,ch): f=Form((1,0,1),waves(6),shear(S),.02,2*T0,J,E_,W=W); i=slot(f,k); return {n:f.run(full=True,**c)[i,::J//16,:,0].reshape(-1,3,3) for n,c in ch.items()}
def szero(k,say=print):
    if not os.path.exists(HERE+"/draws/B_S0/b000.npz"): return None
    g,t=load('B_S0'); P=g.real.mean(1); m=P.mean(0); pk=st(m).max(); a=solve(k,0.,5,80,CH3); two={n:CH3[n] for n in AV}; b=solve(k,0.,4,80,two); c=solve(k,0.,5,48,two); o={'form':max(max(st(a[n]-b[n]).max(),st(a[n]-c[n]).max()) for n in AV)/pk}
    h=np.trace(m,axis1=1,axis2=2)/2; own=cross(h,AG)/T0 if h.min()<np.exp(-1) else None; o['own']=own; say("## S = 0 at wave",k,"pairs",len(P)); say("own lifetime:","above 2 tau0" if own is None else "%.3f tau0; S times it %.2f; last age over it %.2f"%(own,S_*own*T0,2/own)); say("exact, stretch",r3(st(m)),"\nhalf trace",r3(h)); ok=tails(P,AG,pk); say("form's own error %.1e (line .05)"%o['form'])
    for n,x in a.items(): r=reading(P,x,AG,ok&(AG>.2499*T0),ok); o[n]=r['up']; say("E at S = 0  %-18s lower end %.3f upper end %.3f plain %.3f | stretch"%(n,r['lo'],r['up'],r['plain']),r3(st(x)))
    return o
if __name__=="__main__" and sys.argv[1]=="s0": szero(tuple(map(int,sys.argv[2:5])))
elif __name__=="__main__" and sys.argv[1]=="main":
    k=tuple(map(int,sys.argv[2:5])); g,t=load('B_MAIN'); P=g.real.mean(1); fm=meta_faults(k)
    f=lambda W,J,d,a: np.load(f"{SET}/W{W}_J{J}_{d}_{a}.npz")["k%d%d%d"%k]; se={}
    for a in AV:
        for n,x,y in zip(SETTLE,((9,48,'lin'),(10,48,'lin'),(10,80,'lin'),(10,48,'lin')),((8,48,'lin'),(9,48,'lin'),(10,48,'lin'),(10,48,'dead'))):
            if os.path.exists(f"{SET}/W%d_J%d_%s_{a}.npz"%x) and os.path.exists(f"{SET}/W%d_J%d_%s_{a}.npz"%y): se[n,a]=f(*x,a)-f(*y,a)
    F=solve(k,S_,4,80,{n:c for n,c in CH3.items() if n not in AV+("h from (5), GR",)}); F={"given":f(10,80,'lin','given'),"GR":f(10,80,'lin','GR'),**F}; S0=szero(k); has=lambda r: os.path.exists(f"{HERE}/draws/{r}/b000.npz")
    D=(g[:20]-load('B_NET32')[0]).real.mean(1) if has('B_NET32') else None; half=float(abs(g[:8]-load('B_HALF')[0]).max()) if has('B_HALF') else None
    v=load('B_MAIN','v2')[0].mean(0); print("## wave",k); [print("energy, "+n,r3(v[::2,i]/v[0].sum())) for i,n in enumerate(("x","y","z"))]; print("reruns at finer steps",{r:int(load(r,'again')[0].sum()) for r in ("B_MAIN","B_NET32","B_HALF","B_S0") if has(r)}); print("fixed places, stretch",r3(st(load('B_MAIN','fixed')[0].real.mean((0,1)))))
    x,ex=decide(k,P,F,se,D,half,{**known(k),**agree(k)},S0,fm); print("OWN = %s"%("above 16" if S0 is None or S0['own'] is None else "%.2f"%(S_*S0['own']*T0)))
