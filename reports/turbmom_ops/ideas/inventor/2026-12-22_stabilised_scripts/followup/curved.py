import numpy as np
D='/home/user/transition-research/data/'
h=np.loadtxt(D+'channel_dns/hoyas_jimenez_Re950.prof',comments='%')
yo,yp,U,u,v,w,uv=h[:,0],h[:,1],h[:,2],h[:,3],h[:,4],h[:,5],h[:,10]
g=np.gradient(U,yp); m=(yo>=.2)&(yo<=.6)
uv_=-np.abs(uv); k=.5*(u*u+v*v+w*w); P=-uv_*g
A=(-v*v*g)*k/(P*uv_)
A0=np.median(A[m]); print("plane 950 A=%.2f"%A0)
for nm,Rc in (("R40",40.5),("R20",20),("R10",10),("R6",6)):
    a=np.loadtxt(D+f'curved_channel_dns/{nm}_Re40000_stats_out.dat',comments="#")
    y,U,uu,vv,ww,uv=a[:,1],a[:,2],a[:,5]**2,a[:,6]**2,a[:,7]**2,-a[:,8]
    r=Rc-.5+y; G=a[:,9]; Vr=U/r; dU=a[:,10]
    tau_t=a[:,9]/40000+a[:,8]; j=np.where((tau_t[:-1]>0)&(tau_t[1:]<=0)&(y[:-1]>.1)&(y[:-1]<.9))[0][0]
    y0=np.interp(0,[-tau_t[j],-tau_t[j+1]],[y[j],y[j+1]])
    P=-uv*G; k=.5*(uu+vv+ww)
    src=2*Vr*uu-(dU+Vr)*vv
    A=src*k/(P*uv); tau=k/P; N2=2*Vr*(dU+Vr); Nt=np.sqrt(np.maximum(N2,0))*tau
    m=(y>=.2*y0)&(y<=.6*y0)
    ex=np.median(A[m])-A0
    print(f"convex r_c/H {Rc:4}: A={np.median(A[m]):.2f} extra={ex:+.2f} Ntau={np.median(Nt[m]):.2f} extra/Ntau={ex/np.median(Nt[m]):+.2f} N/g={np.median((np.sqrt(np.maximum(N2,0))/G)[m]):.2f} N2>0 frac={np.mean(N2[m]>0):.2f}")
