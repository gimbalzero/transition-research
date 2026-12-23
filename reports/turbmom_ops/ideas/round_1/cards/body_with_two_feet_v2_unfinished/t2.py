exec(open('t1.py').read().split("for mode in")[0])
from scipy.optimize import minimize_scalar
def rms(Re,mode,c,prm=None):
    d,P,G=chan_inputs(Re,mode); Pi,R,psi,it,err=apriori(P,G,c,prm or C[mode]); n=len(P.yf)//2
    yp=np.geomspace(1,0.95*d['Ret'],60)
    r=np.interp(yp,P.yf[:n+1],Pi[:n+1])-np.interp(yp,d['y'],d['uv'])
    return np.sqrt(np.mean(r**2)),err,(P,Pi,R,d)
for mode in ('ball','local'):
    for c in (1,3,10,30,100):
        print(mode,c,[round(float(rms(Re,mode,c)[0]),3) for Re in (550,2000)])
    r=minimize_scalar(lambda c:rms(550,mode,c)[0]**2+rms(2000,mode,c)[0]**2,bounds=(1,200),method='bounded',options=dict(xatol=0.05))
    print(mode,'c fit',r.x,{Re:(round(float(rms(Re,mode,r.x)[0]),4),float('%.1e'%rms(Re,mode,r.x)[1])) for Re in (180,550,950,2000)})
    for Re in (180,2000):
        e,err,(P,Pi,R,d)=rms(Re,mode,r.x); n=len(P.yf)//2; h=d['Ret']
        print('  ',Re,[(int(v),round(float(np.interp(v,P.yf[:n+1],Pi[:n+1])),3),round(float(np.interp(v,d['y'],d['uv'])),3)) for v in (1,2,5,10,30,100,0.2*h,0.5*h,0.8*h) if v<h])
        k=0.5*(R[0]+R[1]+R[2]); print('     k+ body',[(int(v),round(float(np.interp(v,P.y,k)),2),round(float(np.interp(v,d['y'],d['k'])),2)) for v in (5,15,100,0.5*h) if v<h])
