import numpy as np
exec(open('screen.py').read().split("grid=np.linspace")[0])
C1,C2=1.8,0.6
def model(W):
    b=2/3+(4*W-2*C2*W+2*C2/3-2/3)/C1
    a=2/3+(2-4*W-C2*(2-2*W-2/3)-2/3)/C1
    return np.sqrt(np.maximum((b*(1-C2)+W*(a-b)*(2-C2))/C1,0)), b
h=np.loadtxt(D+'channel_dns/hoyas_jimenez_Re2000.prof',comments='%')
kc=.5*(h[:,3]**2+h[:,4]**2+h[:,5]**2); sc=np.abs(h[:,10])/np.maximum(kc,1e-12); bc=h[:,4]**2/np.maximum(kc,1e-12)
F=np.linspace(0.2,0.6,9); sch=np.interp(F,h[:,0],sc); bch=np.interp(F,h[:,0],bc)
print('S3  channel s %.3f b %.3f'%(sch.mean(),bch.mean()))
for R,Rn in [(3,'R3'),(6,'R6'),(10,'R10'),(20,'R20'),(40.5,'R40')]:
  for Re in [40000]:
    a=np.loadtxt(D+f'curved_channel_dns/{Rn}_Re{Re}_stats_out.dat',comments='#')
    y=a[:,1];U=a[:,2];k=.5*(a[:,5]**2+a[:,6]**2+a[:,7]**2);uv=a[:,8];g=a[:,9];r=R-0.5+y
    i=np.where((uv[:-1]>0)&(uv[1:]<=0)&(y[:-1]>0.1)&(y[:-1]<0.9))[0][0]; y0=y[i]
    for side,yy,dl in [('convex',F*y0,y0),('concave',1-F*(1-y0),1-y0)]:
      f=lambda q:np.interp(yy,y,q)
      W=-f(U)/f(r)/f(g); s=np.abs(f(uv))/f(k); b=f(a[:,6]**2)/f(k)
      sm,bm=model(W)
      rd=s/sch; rm=sm/model(0)[0]
      print(Rn,Re,side,'W med %.3f | s/s_ch DNS %.2f model %.2f med err %.0f%% | b/b_ch DNS %.2f model %.2f'%(np.median(W),np.median(rd),np.median(rm),100*np.median(abs(rm/rd-1)),np.median(b/bch),np.median(bm/model(0)[1])))
print('S4')
def st(y,uvv,v,up,fr):
    return np.interp(fr,y,uvv/v**2), np.interp(fr,y,uvv/up/(v*y))
FR=np.array([0.2,0.4,0.6,0.9])
for Re in ['550','950','2000']:
    h=np.loadtxt(D+f'channel_dns/hoyas_jimenez_Re{Re}.prof',comments='%'); yh=h[1:,0]; yp=h[1:,1]; up=np.gradient(h[:,2],h[:,1])[1:]
    uvv=np.abs(h[1:,10]); v=h[1:,4]
    print('channel',Re,'uv/v2',np.round(np.interp(FR,yh,uvv/v**2),2),'nut/(v y)',np.round(np.interp(FR,yh,uvv/np.maximum(np.abs(up),1e-9)/(v*yp)),3),'v+',np.round(np.interp(FR,yh,v),2))
for f in ['coue507','coue986']:
    L=[l.split() for l in open(D+f'couette_dns/{f}.dat')]
    a=np.array([[float(x) for x in l] for l in L if len(l)==7 and l[0][0].isdigit()])
    yh,yp,U,u,v,w,uv=a.T; up=np.gradient(U,yp); uvv=np.abs(uv); m=(yh>0)&(yh<=1.001)&(v>0)
    yh,yp,up,uvv,v=[x[m] for x in (yh,yp,up,uvv,v)]
    print(f,'uv/v2',np.round(np.interp(FR,yh,uvv/v**2),2),'nut/(v y)',np.round(np.interp(FR,yh,uvv/np.abs(up)/(v*yp)),3),'v+',np.round(np.interp(FR,yh,v),2))
