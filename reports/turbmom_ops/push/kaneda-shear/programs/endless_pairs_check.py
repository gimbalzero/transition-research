"""Memory kernel Sig and source D of the pair closure, all four functions: full tensors at finite shear in the P_iab form, with the judge's class for moving waves (judge_endless/full_tensors.py), against endless_pairs.cpp.
python endless_pairs_check.py endless_pairs_test_binary"""
import numpy as np,subprocess,sys,os
prog=sys.argv[1];here=os.path.dirname(os.path.abspath(__file__));src=open(here+"/judge_endless/full_tensors.py").read()
sys.argv=['x','0.07','x','3'];exec(src.split("o=subprocess")[0]+"def fU"+src.split("def fU")[1].split("def rhs")[0])
o=subprocess.run([prog,"0.07",str(N),str(dk),str(nt),str(dt)],capture_output=True,text=True,check=True).stdout.split("\n");print(o[0]);K={}
for l in o[1:]:
    w=l.split()
    if w: K[("" if w[0]=="K" else "A",int(w[1]),int(w[2])) if w[0]=="A" else (int(w[1]),int(w[2]))]=np.array(list(map(float,w[3:])))
def kern(ik,r,S):
    Kw=W(ik*dk*u,S);k0=ik*dk*u;s=np.zeros((3,3));d=s.copy();Pk=Pv(Kw.P[nt],Kw.k[nt]);Pr=Pv(Kw.P[r],Kw.k[r])
    for im in range(1,N+1):
        for iq in range(1,N+1):
            if not abs(im-iq)<=ik<=im+iq: continue
            kk,q,m=ik*dk,iq*dk,im*dk;c=np.clip((m*m-kk*kk-q*q)/(2*kk*q),-1,1);st=np.sqrt(1-c*c);wt=2*np.pi/kk*q*m*dk*dk*(.5 if ik in(abs(im-iq),im+iq) else 1)/naz
            for f in np.arange(naz)*2*np.pi/naz:
                q0=q*(c*u+st*(np.cos(f)*x+np.sin(f)*y));Q=W(q0,S);M=W(k0+q0,S)
                s+=wt*np.einsum('iab,cde,ac,bd->ie',Pk,Pv(M.P[r],M.k[r]),M.G[nt,r],Q.C[nt,r],optimize=True);d+=wt*.5*np.einsum('iab,jcd,ac,bd->ij',Pk,Pr,M.C[nt,r],Q.C[nt,r],optimize=True)
    return Kw.P[nt]@s@Kw.P[r],Kw.P[nt]@d@Kw.P[r]
P=I-np.outer(u,u);Bs=np.array([(P@e@P).ravel(),((u@e@u)*P).ravel(),(P@wm@P).ravel()]).T;ep=1e-5;worst=[0,0];left=0
for ik in(1,3,6):
    for r in range(nt+1):
        a=kern(ik,r,ep);b=kern(ik,r,-ep)
        for j in(0,1):
            z=np.trace(P@(a[j]+b[j])@P)/4;c,_,_,_=np.linalg.lstsq(Bs,(P@(a[j]-b[j])@P).ravel()/(2*ep),rcond=None);v=np.concatenate([[z],c]);p=K[ik,r][4*j:4*j+4];worst[j]=max(worst[j],abs(v-p).max()/abs(p).max());left=max(left,abs(Bs@c-(P@(a[j]-b[j])@P).ravel()/(2*ep)).max()/abs(p).max())
print(f"four functions each, waves 1, 3, 6, all times: Sig {worst[0]:.1e}, D {worst[1]:.1e}, left outside the functions {left:.1e}")
# the whole first-order rates of C(t,s) and G(t,s), s < t: finite-shear tensors put together from Sig, D, the linear operator and the made-up C and G (Gate judge: this assembly had no check)
def whole(ik,S):
    k0=ik*dk*u;Kw=W(k0,S);ks=[kern(ik,r,S) for r in range(nt+1)];kt=Kw.k[nt];nu0=0.07;L=-S*A+2*np.outer(kt,kt@(S*A))/(kt@kt)-nu0*(kt@kt)*I;out=[]
    for s in range(nt):
        w=trap(0,nt);ws=trap(0,s);wg=trap(s,nt)
        c=L@Kw.C[nt,s]-sum(w[r]*ks[r][0]@Kw.C[r,s] for r in range(nt+1))+sum((ws[r]*ks[r][1]@Kw.G[s,r].T for r in range(s+1)),np.zeros((3,3)))
        g_=L@Kw.G[nt,s]-sum(wg[r]*ks[r][0]@Kw.G[r,s] for r in range(s,nt+1));out.append((Kw.P[nt]@c@Kw.P[s],Kw.P[nt]@g_@Kw.P[s],Kw.P[nt]@Kw.C[nt,s]@Kw.P[s],Kw.P[nt]@Kw.G[nt,s]@Kw.P[s]))
    return out
w2=[0,0]
for ik in(1,3,6):
    a,b=whole(ik,ep),whole(ik,-ep);v2=0.07*(ik*dk)**2
    for s in range(nt):
        for j in(0,1):
            X=[a[s][j]+v2*a[s][j+2],b[s][j]+v2*b[s][j+2]]                # the program's rates leave -nu k^2 (label) out
            z=np.trace(P@(X[0]+X[1])@P)/4;c,_,_,_=np.linalg.lstsq(Bs,(P@(X[0]-X[1])@P).ravel()/(2*ep),rcond=None);p=K["A",ik,s][4*j:4*j+4];w2[j]=max(w2[j],abs(np.concatenate([[z],c])-p).max()/abs(p).max())
print(f"whole rates at first order, waves 1, 3, 6, all earlier times: dC/dt {w2[0]:.1e}, dG/dt {w2[1]:.1e}")
