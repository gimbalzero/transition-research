"""E and the fixed words, by conditions 2 to 6 of the gate.  python verdict.py RUN [S0] ; the form is solved for the run's own setting. Prints everything."""
import sys; from read0 import *; from form import *
from scipy.interpolate import CubicSpline
st=lambda x: np.linalg.norm(x,2,axis=(-2,-1)); r3=lambda x: np.array2string(np.asarray(x),precision=3,suppress_small=True,max_line_width=200)
def reading(P,Gf,ages,num,peak,B=2000,seed=1):
    """P (pairs,ages,3,3) real; Gf (ages,3,3); num: ages where the miss is read; peak: ages where the exact peak is read"""
    n=len(P); h=n//2; rng=np.random.default_rng(seed); num,peak=np.where(num)[0],np.where(peak)[0]
    def pick(X,Y,ix):               # age and two directions of the largest stretch on X, read on Y
        i=ix[np.argmax(st(X[ix]))]; u,s,v=np.linalg.svd(X[i]); return u[:,0]@Y[i]@v[0]
    def ends(a,b):
        m=(a+b)/2; d=Gf-m; da,db=Gf-a,Gf-b; plain=st(d[num]).max(); pk=st(m[peak]).max(); two=(pick(da,db,num)+pick(db,da,num))/2; pk2=(pick(a,b,peak)+pick(b,a,peak))/2
        return two/pk,plain/pk2,plain/pk,plain,pk,pk2
    A,C=P[:h].reshape(h,-1),P[h:].reshape(n-h,-1); sh=P.shape[1:]; c=ends(A.mean(0).reshape(sh),C.mean(0).reshape(sh)); o=[]
    for _ in range(B): o.append(ends((rng.multinomial(h,np.full(h,1/h))@A/h).reshape(sh),(rng.multinomial(n-h,np.full(n-h,1/(n-h)))@C/(n-h)).reshape(sh)))
    o=np.array(o); return dict(lo=np.percentile(o[:,0],2.5),up=np.percentile(o[:,1],97.5),two=c[0],plain=c[2],peak=c[4],peak2=c[5])
def tails(P,ages,peak):
    """condition 6: ages (from 0) that count"""
    n=len(P); h=n//2; m=P.mean(0); s=st(P); ok=np.ones(len(ages),bool); a=[];b=[];c=[]; rng=np.random.default_rng(2)
    for i in range(len(ages)):
        j=np.argsort(s[:,i])[-2:]; a.append(st((m[i]*n-P[j,i].sum(0))/(n-2)-m[i])/peak); d=P[:h,i].mean(0)-P[h:,i].mean(0); A,C=P[:h,i].reshape(h,9),P[h:,i].reshape(n-h,9)
        z=(rng.multinomial(h,np.full(h,1/h),2000)@A/h-A.mean(0)-rng.multinomial(n-h,np.full(n-h,1/(n-h)),2000)@C/(n-h)+C.mean(0)).reshape(-1,3,3); b.append(st(d)); c.append(np.percentile(st(z),95))
        ok[i]=a[-1]<=.1 and b[-1]<=2*c[-1]+1e-12
    print("  two strongest pairs move the mean by (over the peak)",r3(a)); print("  halves apart",r3(b)); print("  bar of that     ",r3(c)); print("  strongest 1% of pairs, share of the mean stretch",r3([np.sort(s[:,i])[-max(1,n//100):].sum()/s[:,i].sum() for i in range(len(ages))]))
    return np.cumprod(ok).astype(bool)
def forms(k,W,S,T,e,ages,ch,J=80,Wn=5,held=True):
    f=Form(k,W,shear(S),.02,T,J,e,W=Wn,held=held); idx=np.rint(ages/f.dt).astype(int); assert abs(f.t[idx]-ages).max()<1e-9; return {n:f.run(**c)[idx] for n,c in ch.items()}
MAIN={"printed, C as given":dict(),"printed, C=[g/g]G R":dict(pS=1,ph=1)}; BESIDE={"h from (5) only":dict(sc=0),"1c's h":dict(sc=0,h=2),"linear motion":dict(sc=0,h=0)}
def word(rs,okages,ages,t0):
    lo=min(r['lo'] for r in rs); up=max(r['up'] for r in rs); bar=max((r['up']-r['lo'])/2 for r in rs)
    if ages[okages].max()<t0*(1-1e-9): return "No decision. (less than 1 tau0 of ages is left)"
    if bar>.15: return "No decision. (bar %.3f above .15; the lines alone: lower end %.3f, upper end %.3f)"%(bar,lo,up)
    if lo>=.5: return "Dead at this setting (condition 4 decides the wording)."
    if up<=.25: return "Not killed here."
    return "No decision."
if __name__=="__main__":
    t0=float(open(HERE+"/tau0.txt").read()); nm=sys.argv[1]; k=(1,0,1); n2=3 if nm.startswith("C1") else 6; W=waves(n2); e=strength(k,W); g,t=load(nm); P=g.real.mean(1); S=0. if nm=="S0" else 8/t0; ages=np.arange(17)/8*t0
    if nm=="S0": P=CubicSpline(t,P,axis=1)(ages)
    else: assert abs(t-ages).max()<1e-6
    print("##",nm,"tau0 %.4f"%t0,"S %.4f"%S,"pairs",len(P),"reruns",int(load(nm,'again')[0].sum()) if nm else 0,"imaginary part of the mean at most %.3f"%abs(g.imag.mean((0,1))).max()); m=P.mean(0); pk=st(m).max(); print("ages/tau0            ",r3(ages/t0)); print("exact, stretch       ",r3(st(m))); print("exact, half trace    ",r3(m.trace(axis1=1,axis2=2)/2))
    v=load(nm,'v2')[0]; w=v.mean(0)[::max(1,v.shape[1]//8)]; print("partners' energy over its start, mean over draws, total",r3(w.sum(1)/w[0].sum()),"\n   along x",r3(w[:,0]/w[0].sum()),"\n   along y",r3(w[:,1]/w[0].sum()),"\n   along z",r3(w[:,2]/w[0].sum()))
    if nm!="S0": gn,_=gain(W,shear(S),.02,np.linspace(0,2*t0,9)); print("the known factor g(t)",r3(gn),"; energy if not held, over its start",r3(1/gn**2))
    ok=tails(P,ages,pk); num=(ages>.2499*t0)&ok; print("ages that count, by tails:",r3(ages[num]/t0))
    for a in sys.argv[2:]:
        if a.startswith("net="): x=np.load(HERE+"/net_error.npy")/pk; print("net error, 95% upper end over the peak, by age",r3(x)); num&=np.cumprod(x<=.15).astype(bool); print("ages that count, by net:",r3(ages[num]/t0))
    G=forms(k,W,S,2*t0,e,ages,MAIN|BESIDE); G4=forms(k,W,S,2*t0,e,ages,MAIN,Wn=4); GJ=forms(k,W,S,2*t0,e,ages,MAIN,J=48)
    for n,x in G.items(): print("form %-20s"%n,"stretch",r3(st(x)),"\n     miss by age, over the peak",r3(st(x-m)/pk))
    for n in MAIN: print("form's own error over the peak, %s: waves 5 against 4 %.4f, 80 against 48 ages %.4f"%(n,st(G[n]-G4[n]).max()/pk,st(G[n]-GJ[n]).max()/pk))
    own=max(max(st(G[n]-G4[n]).max(),st(G[n]-GJ[n]).max())/pk for n in MAIN); res={}      # known answer 4 of the plan: .05. Left out of the first version by mistake; added after the main reading had been seen
    for lim,lab in ((2.001,"to 2 tau0"),(1.501,"to 1.5 tau0 (C4)")):
        q=num&(ages<=lim*t0)
        for n,x in G.items(): r=res[n,lab]=reading(P,x,ages,q,ok); print("E %-17s %-20s lower end %.3f upper end %.3f | plain %.3f two-half %.3f | exact peak plain %.3f two-half %.3f | bar %.3f"%(lab,n,r['lo'],r['up'],r['plain'],r['two'],r['peak'],r['peak2'],(r['up']-r['lo'])/2),flush=True)
        w=word([res[n,lab] for n in MAIN],q,ages,t0); print("WORD",lab+":",w if own<=.05 else "No decision. (failed check: the form's own error %.2f, line .05; the lines alone would say: %s)"%(own,w))
    np.savez(HERE+f"/logs/verdict_{nm}.npz",ages=ages,mean=m,**{n.replace(' ','_').replace('/','_'):x for n,x in G.items()})
    print("The lines .5 and .25 are our choice, made after a neighbouring case had been seen.")
