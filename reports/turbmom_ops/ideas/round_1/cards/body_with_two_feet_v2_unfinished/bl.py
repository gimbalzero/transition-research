exec(open('t1.py').read().split("for mode in")[0])
CF={'ball':7.436,'local':16.46,'pop':14.50}
D=f'{DATA}/wall_budget_dns/zpg_sillero'
def bl(Re,mode,L=6,g=1.08,dm=60,prm=None,c=None):
    r=np.array([l.split() for l in open(f'{D}/Re_theta.{Re}.prof') if l.strip() and not l.startswith('%')],float)
    yp,U,uv=r[:,1],r[:,8],-r[:,5]; dl=yp[-1]/r[-1,0]
    f=[0.0];dd=0.3
    while f[-1]<L*dl:
        f.append(f[-1]+dd); dd=min(dd*g,max(dl/dm,0.06*f[-1]*(60/dm)))
    yf=np.array(f); y=0.5*(yf[1:]+yf[:-1])
    h=np.minimum(y,yf[-1]-y)
    P=Plane(yf,mode,h=h); P.d=y; P.df=yf.copy(); 
    S=np.gradient(U,yp); S[r[:,0]>1.3]=0
    G=np.interp(yf,yp,S,right=0)
    Pi,R,psi,it,err=apriori(P,G,c or CF[mode],prm or C[mode],itmax=1500)
    pts=np.geomspace(1,0.9*dl,60)
    rms=np.sqrt(np.mean((np.interp(pts,yf,Pi)-np.interp(pts,yp,uv))**2))
    return rms,err,it,[(v,round(float(np.interp(v*dl,yf,Pi)),3),round(float(np.interp(v*dl,yp,uv)),3)) for v in (0.05,0.1,0.2,0.4,0.6,0.8,1.0,1.2)]
for mode in ('pop',):
    for Re in (4000,6500):
        for kw in (dict(),dict(L=10,g=1.05,dm=100)):
            a=bl(Re,mode,**kw); print(mode,Re,'rms',round(float(a[0]),4),'err %.1e'%a[1],a[2],a[3])
