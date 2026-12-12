import numpy as np
R='/home/user/transition-research/data/'
def lm(path):
    return np.loadtxt(path,comments='%')
def couette(box):
    b=f'{R}couette_dns_lee_moser2018/LM_Couette_R0500_{box}_'
    uv=lm(b+'RSTE_uv_prof.txt'); k=lm(b+'RSTE_k_prof.txt'); fl=lm(b+'vel_fluc_prof.txt'); m=lm(b+'mean_prof.txt')
    y=uv[:,0]; P=uv[:,2]; TT=uv[:,3]; PS=uv[:,5]; PT=uv[:,6]; D=uv[:,7]
    eps=k[:,7]; Pk=k[:,2]; kk=fl[:,8]; uvv=fl[:,5]; vv=fl[:,3]; S=m[:,3]
    return y,P,TT+PT,PS,D,eps,Pk,kk,uvv,vv,S
def hj(re):
    uv=lm(f'{R}channel_dns/hoyas_jimenez_Re{re}.bal.uv'); kb=lm(f'{R}channel_dns/hoyas_jimenez_Re{re}.bal.kbal'); pr=lm(f'{R}channel_dns/hoyas_jimenez_Re{re}.prof')
    y=uv[:,0]; P=uv[:,3]; PS=uv[:,4]; T=uv[:,5]+uv[:,6]; D=uv[:,2]
    eps=kb[:,2]; Pk=kb[:,3]
    up,vp,wp=pr[:,3],pr[:,4],pr[:,5]; kk=0.5*(up**2+vp**2+wp**2); uvv=pr[:,10]; vv=vp**2
    yp=pr[:,1]; U=pr[:,2]; S=np.gradient(U,yp)
    return y,P,T,PS,D,eps,Pk,kk,uvv,vv,S
for name,dat in [('Cou LM500 100pi',couette('100PI')),('Cou LM500 20pi',couette('020PI')),('Chan HJ550',hj(550)),('Chan HJ2000',hj(2000))]:
    y,P,T,PS,D,eps,Pk,kk,uvv,vv,S=dat
    print('==',name, ' (signs: file)')
    print(' y/h   P_uv     T_uv    PS_uv    eps_uv  | T/P   PS/P  | tau/k tau/vv  P/eps  C1eff(C2=.6)')
    for yy in [0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,0.97]:
        i=np.argmin(abs(y-yy))
        epsk=abs(eps[i]); tau=-uvv[i] if 'Cou' in name else -uvv[i]
        # LRR-IP: PS = -C1 eps/k uv - C2 P_uv -> C1 = -(PS + C2 P)/(eps/k * uv)
        c1=-(PS[i]+0.6*P[i])/((epsk/kk[i])*uvv[i])
        print(f'{y[i]:5.2f} {P[i]:8.4f} {T[i]:8.4f} {PS[i]:8.4f} {D[i]:8.4f} | {T[i]/P[i]:5.2f} {PS[i]/P[i]:5.2f} | {abs(uvv[i])/kk[i]:5.3f} {abs(uvv[i])/vv[i]:5.3f} {abs(Pk[i])/epsk:5.2f} {c1:5.2f}')
