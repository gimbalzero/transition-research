"""Known answer 1 of plan_return.md: return and loss for a given weak streak, by quadrature over linear answers (no draws). python return_weak.py [draws' file]
Rest: stirred linear motion on the moving net, averages C_m(t,r) = G_m(t,r) R_m(r). Ripple of the push s_j(r) e_j at age t - r, read at the streak K = (0,0,1):
  part_j(t) = 2 Re s2*(t) (-i)² sum_q int dr s_j(r) [ ((K.w) u_p2 + (K.u_p) w_2 ]   with w = G_q(t,r) P_q [ (q.u_m) e_j + q_j u_m ], u_p = conj u_m, m = q - K"""
import numpy as np,sys
S,f,nu,K2,T0,T,h=1.,.03,.10,17.5,16.,40.,.025
s1=lambda t:.1*np.exp(1j*(2*t+.3));s2=lambda t:.07*np.exp(1j*(2*t-.3))
I=np.eye(3);kv=lambda n,t:np.array([n[0],n[1]-S*t*n[0],n[2]],float);ok=lambda k:1e-9<k@k<=K2
def A(k):                                      # du/dt = A u
    a=-nu*(k@k)*I.copy();a[:,1]+=2*S*k[0]*k/(k@k);a[0,1]-=S;return a
def G1(n,t,d):                                 # fourth order
    a,b,c=A(kv(n,t)),A(kv(n,t+d/2)),A(kv(n,t+d));x=a;y=b@(I+d/2*x);z=b@(I+d/2*y);w=c@(I+d*z);return I+d/6*(x+2*y+2*z+w)
F=lambda k:f*(I-np.outer(k,k)/(k@k)) if k@k<=3.2 else 0*I
def part(ages,starts):
    out={(j,a,t0):0. for j in(1,2) for a in ages for t0 in starts};B=5;K=np.array([0.,0,1])
    # periodic in t with period 1/S: labels at window start t0 = 0 mod 1 give the same q path, so do one window and vary only s
    N=round(max(ages)/h);rng=range(-B,B+1);ker={}
    for a in rng:
        for z in rng:
            for y in range(-B-1-int(B*max(ages)),B+2+int(B*max(ages))):
                q=(a,y,z);m=(a,y,z-1);ts=np.arange(N+1)*h;inq=np.array([ok(kv(q,t)) for t in ts]);inm=np.array([ok(kv(m,t)) for t in ts]);both=inq&inm
                if a==0 and y==0: continue     # collinear with the streak
                if not both.any(): continue
                # R_m(r): from its entry (before the window: march from entry or from the far past)
                t=0.
                if a==0: r0=-60.
                else:
                    r0=0.
                    while ok(kv(m,r0-h)): r0-=h
                    if not inm[0]: r0=None
                R=np.zeros((N+1,3,3));cur=np.zeros((3,3))
                if inm[0]:
                    n0=round(-r0/h);tt=r0
                    if a==0: k=kv(m,0);cur=F(k)/(2*nu*(k@k)) if k[1]==0 else None
                    if a!=0 or cur is None:
                        cur=np.zeros((3,3))
                        for i in range(n0): g=G1(m,tt,h);cur=g@(cur+h/2*F(kv(m,tt)))@g.T+h/2*F(kv(m,tt+h));tt+=h
                    R[0]=cur
                Gs=[None]*N;Gq=[None]*N
                for i in range(N):
                    if inm[i] and inm[i+1]: Gs[i]=G1(m,ts[i],h);R[i+1]=Gs[i]@(R[i]+h/2*F(kv(m,ts[i])))@Gs[i].T+h/2*F(kv(m,ts[i+1]))
                    elif inm[i+1]: R[i+1]=h/2*F(kv(m,ts[i+1]))*0
                    if inq[i] and inq[i+1]: Gq[i]=G1(q,ts[i],h)
                for age in ages:
                    n=round(age/h)
                    if not both[n]: continue
                    gm,gq=I.copy(),I.copy()
                    for i in range(n,-1,-1):
                        if i<n:
                            if Gs[i] is None or Gq[i] is None: break
                            gm=gm@Gs[i];gq=gq@Gq[i]
                        C=gm@R[i];k=kv(q,ts[i]);P=I-np.outer(k,k)/(k@k);w=h*(.5 if i in(0,n) else 1)
                        for j in(1,2):
                            e=I[j-1];D=np.outer(e,k)+k[j-1]*I     # w_source = P D u_m
                            M=gq@P@D@C.T                          # <w_a u_p,b> , C.T: <u_m(r)_c u_m(t)_b>
                            ker[j,age,i]=ker.get((j,age,i),0)-2*w*(K@M[:,1]+M[1]@K)
    for (j,age,i),v in ker.items():
        for t0 in starts: out[j,age,t0]+=v*(np.conj(s2(t0+age))*(s1,s2)[j-1](t0+i*h)).real
    return {(j,a):np.mean([out[j,a,t0] for t0 in starts]) for j in(1,2) for a in ages}
if __name__=="__main__":
    ages=[1.,2.,4.];st=np.arange(T0,T,4.);res=part(ages,st);d=np.loadtxt(sys.argv[1],ndmin=2) if len(sys.argv)>1 else None;bad=0
    for (j,a),v in res.items():
        v=v if j==1 else -v;line=f"{'return' if j==1 else 'loss  '} age {a:g}: quadrature {v:+.4e}"
        if d is not None:
            x=d[:,1+8*(j-1)+round(2*a)-1];m,s=x.mean(),x.std(ddof=1)/len(x)**.5;g=abs(m-v)<=3*s and 3*s<.02*abs(v);bad+=not g;line+=f" | draws {m:+.4e} +- {s:.1e}, off by {(m-v)/s:+.1f} errors, 3 errors {300*s/abs(v):.1f}% {'ok' if g else 'NOT PASSED'}"
        print(line)
    print("KNOWN ANSWER 1:","pass" if d is not None and not bad else "not passed" if bad else "quadrature only")
