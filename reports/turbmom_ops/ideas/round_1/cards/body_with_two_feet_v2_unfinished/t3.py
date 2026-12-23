exec(open('t2.py').read().split("for mode in ('ball','local'):")[0])
C_pop=C['pop']
r=minimize_scalar(lambda c:rms(550,'pop',c)[0]**2+rms(2000,'pop',c)[0]**2,bounds=(1,200),method='bounded',options=dict(xatol=0.05))
print('pop c fit',r.x,{Re:(round(float(rms(Re,'pop',r.x)[0]),4),float('%.1e'%rms(Re,'pop',r.x)[1])) for Re in (180,550,950,2000)})
for Re in (180,2000):
    e,err,(P,Pi,R,d)=rms(Re,'pop',r.x); n=len(P.yf)//2; h=d['Ret']
    print('  ',Re,[(int(v),round(float(np.interp(v,P.yf[:n+1],Pi[:n+1])),3),round(float(np.interp(v,d['y'],d['uv'])),3)) for v in (1,2,5,10,30,100,0.2*h,0.5*h,0.8*h) if v<h])
