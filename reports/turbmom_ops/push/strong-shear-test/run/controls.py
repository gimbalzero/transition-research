"""python controls.py net : condition 3 from runs MAIN (pairs 0-19) and NET32.   python controls.py C3 : two exact answers with the same pair averages."""
import sys; from verdict import *
if sys.argv[1]=="net":
    a,t=load('MAIN'); b,_=load('NET32'); d=(a[:len(b)]-b).real.mean(1); n=len(d); pk=st(a.real.mean((0,1))).max(); rng=np.random.default_rng(3); z=st((rng.multinomial(n,np.full(n,1/n),2000)@d.reshape(n,-1)/n).reshape(2000,*d.shape[1:]))
    up=np.percentile(z,95,axis=0); np.save(HERE+"/net_error.npy",up); print("## net 24 against 32, same",n,"pairs, by age"); print("mean difference over the peak",r3(st(d.mean(0))/pk)); print("95% upper end                ",r3(up/pk)); print("single draws, rms            ",r3(np.sqrt((st(d)**2).mean(0))/pk)); print("reruns",load('NET32','again')[0].sum())
else:
    a,t=load('MAIN'); b,_=load('C3'); t0=float(open(HERE+"/tau0.txt").read()); A,B=a.real.mean(1),b.real.mean(1); h=len(A)//2; rng=np.random.default_rng(4); sh=A.shape[1:]; num=np.where(t>.2499*t0)[0]; pk=st(A.mean(0)).max(); print("## C3: amplitudes of fixed size. exact, stretch",r3(st(B.mean(0))),"\n   Gaussian        ",r3(st(A.mean(0))))
    ok=tails(B,t,pk)&tails(A,t,pk); num=np.where((t>.2499*t0)&ok)[0]
    def ends(x,y):
        d1,d2=x[0]-y[0],x[1]-y[1]
        def pick(X,Y): i=num[np.argmax(st(X[num]))]; u,_,v=np.linalg.svd(X[i]); return u[:,0]@Y[i]@v[0]
        return (pick(d1,d2)+pick(d2,d1))/2/st((x[0]+x[1])/2).max(), st((d1+d2)/2)[num].max()/st((x[0]+x[1])/2).max()
    H=lambda X: [X[:h],X[h:2*h]]; m=lambda X: [y.mean(0) for y in H(X)]; r=lambda X: [(rng.multinomial(h,np.full(h,1/h))@y.reshape(h,-1)/h).reshape(sh) for y in H(X)]
    c=ends(m(A),m(B)); o=np.array([ends(r(A),r(B)) for _ in range(2000)]); print("difference by age over the peak",r3(st(A.mean(0)-B.mean(0))/pk)); print("largest: two-half %.3f plain %.3f, lower end (2.5%% of two-half) %.3f, upper end (97.5%% of plain) %.3f"%(*c,np.percentile(o[:,0],2.5),np.percentile(o[:,1],97.5)))
    print("SENTENCE:", "No rule that sees only pair averages comes within .25 of both kinds of partners." if np.percentile(o[:,0],2.5)>=.5 else "none (needs a lower end of .5)")
