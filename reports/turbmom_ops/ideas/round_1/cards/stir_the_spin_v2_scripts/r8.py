from v2 import *
chs=list(CH.values())
tied=lambda a,cd,A: [a,cd,0.312/a,A]
def F5p(p,q):   # ball-spread viscosity acting on the point strain
    a,cd,ct,A=p; rad,Sm,Q=radius(q,cd,ct); sk=np.sqrt(np.maximum(q['k0'],0))
    nt=a*rad*sk*(1-np.exp(-sk*q['d0']/q['nu']/A))
    ntb=spread(q,rad,nt,q['yv'])
    return ntb*q['Sv']
def F5w(p,q):   # soft-edged (Wendland) ball, gathered and spread
    import v2
    a,cd,ct,A=p; rad,_,_=radius(q,cd,ct)   # radius from the same life rule
    s=np.linspace(-1,1,121); r1=np.abs(s)
    # slab projection of the 3-D Wendland ball (1-rho)^4 (4 rho+1)
    t=np.linspace(0,1,400); rho=lambda z: t*0
    w=np.array([np.trapezoid(np.where(np.hypot(z,t*np.sqrt(1-z*z))<1,(1-np.minimum(np.hypot(z,t*np.sqrt(1-z*z)),1))**4*(4*np.hypot(z,t*np.sqrt(1-z*z))+1),0)*t*(1-z*z),t) for z in s]); w/=w.sum()
    fac=1.6     # support radius / uniform-ball radius: same second moment as (1-s^2)
    fac=np.sqrt(0.2/np.sum(w*s*s))
    R=np.minimum(fac*rad,q['d0'])
    V=np.interp(q['y0'][:,None]+R[:,None]*s[None,:],q['ye'],q['Se']); Sm=V@w
    sk=np.sqrt(np.maximum(q['k0'],0)); nt=a*rad*sk*(1-np.exp(-sk*q['d0']/q['nu']/A))
    z=(q['yv'][:,None]-q['y0'][None,:])/R[None,:]
    Gw=np.interp(z,s,w/(s[1]-s[0]),left=0,right=0)/R[None,:]
    return (Gw*np.gradient(q['y0']))@(nt*Sm)
for n,f in [('F5 ball/ball',F5),('F5p spread nu, point strain',F5p),('F5w soft ball',F5w)]:
    g=lambda p,q,f=f: f(tied(p[0],1.0,p[1]),q)
    s=least_squares(res,[0.27,57],bounds=([0.05,5],[1.0,300]),args=(g,chs),x_scale=[0.3,30])
    p=tied(s.x[0],1.0,s.x[1]); print(n,np.round(p,3),'ch',round(rms(s.fun),3),[round(rms(res(p,f,[q])),3) for q in chs],'|',bl_line(f,p),flush=True)
from load import rows,R
b=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_RSTE_k_prof.dat')
v=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_vel_fluc_prof.dat')
m=rows(R+'wall_budget_dns/channel_lee_moser/LM_Channel_1000_mean_prof.dat')
Re=1000.5; y=m[:,0]; q=prep_ch(dict(Re=Re,y=y,dU=m[:,3],uv=-v[:,5],uu=v[:,2],vv=v[:,3],ww=v[:,4])); ball_tables(q)
a,A=0.268,56.8; ct=0.312/a; Ce=a*ct**2/1.55
rad,_,_=radius(q,1.0,ct); k=v[:,8]; yp=y*Re; r=np.interp(y,q['y0'],rad); eps=np.abs(b[:,7])
f=1-np.exp(-np.sqrt(k)*np.minimum(y,2-y)*Re/A)
turb=Ce*k**1.5/np.maximum(r,1e-12)/Re*f; vis=2*k/np.maximum(yp,1e-9)**2
print('eps = max(turb f, visc): ',' '.join(f"{yp[i]:.0f}:{(np.maximum(turb,vis)/eps)[i]:.2f}" for i in [np.argmin(abs(yp-t)) for t in [3,6,10,15,20,30,50,100,200,500,800]]))
