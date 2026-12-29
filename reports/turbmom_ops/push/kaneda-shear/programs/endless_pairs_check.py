"""Memory kernel Sig and source D of the pair closure, all four functions: full tensors at finite shear in the P_iab form, with the judge's class for moving waves (judge_endless/full_tensors.py), against endless_pairs.cpp.
python endless_pairs_check.py endless_pairs_test_binary"""
import numpy as np,subprocess,sys,os
prog=sys.argv[1];here=os.path.dirname(os.path.abspath(__file__));src=open(here+"/judge_endless/full_tensors.py").read()
sys.argv=['x','0.07','x','3'];exec(src.split("o=subprocess")[0]+"def fU"+src.split("def fU")[1].split("def rhs")[0])
o=subprocess.run([prog,"0.07",str(N),str(dk),str(nt),str(dt)],capture_output=True,text=True,check=True).stdout.split("\n");print(o[0]);K={}
for l in o[1:]:
    w=l.split()
    if w: K[int(w[1]),int(w[2])]=np.array(list(map(float,w[3:])))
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
