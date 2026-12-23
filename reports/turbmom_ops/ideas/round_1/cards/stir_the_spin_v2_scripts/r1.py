from v2 import *
chs=list(CH.values())
# search ranges fixed before fitting
lo=[0.05,0.2,0.3,5]; hi=[2.0,2.0,30,300]
for name,f in [('F5 ball',F5),('F5 local (control)',F5loc)]:
    s=least_squares(res,[0.4,0.8,1.0,50],bounds=(lo,hi),args=(f,chs),x_scale=[0.3,0.5,1,30])
    print(name,'free',s.x.round(3),'rms',rms(s.fun).__round__(3),'a*ct',(s.x[0]*s.x[2]).round(3));print('  ',[round(rms(res(s.x,f,[q])),3) for q in chs]);print('  ',bl_line(f,s.x))
    np.save(name.split()[1]+'_free.npy',s.x)
    g=lambda p,q,f=f: f([p[0],p[1],0.312/p[0],p[2]],q)
    s=least_squares(res,[0.4,0.8,50],bounds=([0.05,0.2,5],[1.0,2.0,300]),args=(g,chs),x_scale=[0.3,0.5,30])
    p=[s.x[0],s.x[1],0.312/s.x[0],s.x[2]]
    print(name,'a*ct=0.312',np.round(p,3),'rms',round(rms(s.fun),3));print('  ',[round(rms(res(p,f,[q])),3) for q in chs]);print('  ',bl_line(f,p))
    np.save(name.split()[1]+'_tied.npy',p)
