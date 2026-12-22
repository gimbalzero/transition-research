import numpy as np
D='/home/user/transition-research/data/'
def pipe(Re,N):
    a=np.loadtxt(D+f'rotating_pipe_dns/stats_inn_Retau{Re}_N{N}.dat',comments='#')
    s=np.loadtxt(D+'rotating_pipe_dns/summary_all_cases.dat',comments='#',dtype=str)
    nom={'500':495.29,'1140':1136.59,'2000':1979.32}[Re]
    for row in s:
        if abs(float(row[1])-nom)<1 and abs(float(row[2])-float(N))<1e-6: break
    Reb,Ret=float(row[8]),float(row[9]); Ubp=Reb/(2*Ret)
    yc=a[:,1]; r=Ret-yc
    V=a[:,2]+float(N)*Ubp*r/Ret
    w=a[:,5]; v=a[:,6]
    uv=np.interp(yc,a[:,0],a[:,8]); Up=-np.interp(yc,a[:,0],a[:,9])
    o=np.argsort(r); r,V,w,v,uv,Up=[x[o] for x in (r,V,w,v,uv,Up)]
    return dict(x=r/Ret,r=r,V=V,w2=w*w,v2=v*v,uv=uv,Up=Up)
grid=np.linspace(0.3,0.7,9); g2=np.linspace(0.3,0.8,11)
print('S1')
for Re in ['500','1140','2000']:
    for N in ['0.25','0.5','1','2','4']:
        d=pipe(Re,N); n=d['r']*np.gradient(d['V'],d['r'])/d['V']; rat=d['w2']/d['v2']
        f=lambda q:np.interp(grid,d['x'],q); n0=f(n); ni=3.5*f(rat)-2.5; nii=2*f(rat)-1
        print(Re,N,'nDNS %.2f w2/v2 %.2f IP %.2f PC %.2f | med err IP %.2f PC %.2f EVM %.2f'%(np.median(n0),np.median(f(rat)),np.median(ni),np.median(nii),np.median(abs(ni-n0)),np.median(abs(nii-n0)),np.median(abs(1-n0))))
print('S2')
for Re in ['500','1140','2000']:
    d0=pipe(Re,'0'); t0=np.interp(g2,d0['x'],d0['uv']/(d0['v2']*d0['Up']))
    for N in ['0.25','0.5','1','2','4']:
        d=pipe(Re,N); f=lambda q:np.interp(g2,d['x'],q)
        T=f(d['uv']/(d['v2']*d['Up']))/t0
        q=f(d['V']/d['r']); Vp=f(np.gradient(d['V'],d['r']))
        Pi=1/(1+t0**2*q*1.4*(0.4*Vp+q)/0.16); Pii=1/(1+t0**2*2*q*(Vp+q))
        print(Re,N,'T_DNS %.2f IP %.2f PC %.2f | med err IP %.0f%% PC %.0f%% ; T,IP,PC at r/R .8: %.2f %.2f %.2f'%(np.median(T),np.median(Pi),np.median(Pii),100*np.median(abs(Pi/T-1)),100*np.median(abs(Pii/T-1)),T[-1],Pi[-1],Pii[-1]))
C1,C2=1.8,0.6
def model(W):
    b=2/3+(4*W-2*C2*W+2*C2/3-2/3)/C1
    a=2/3+(2-4*W-C2*(2-2*W-2/3)-2/3)/C1
    s2=(b*(1-C2)+W*(a-b)*(2-C2))/C1
    return np.sqrt(np.maximum(s2,0)),a,b
W=np.linspace(-3,2,500001); s,a,b=model(W); pos=W[(s>0)&(b>0)&(a>0)]
print('S3 model: s(0)=%.3f b(0)=%.3f, turbulent for W in [%.3f, %.3f]; s max %.3f at W=%.3f'%(model(0)[0],model(0)[2],pos.min(),pos.max(),s.max(),W[s.argmax()]))
