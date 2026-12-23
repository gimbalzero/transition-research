from v2 import *
chs=list(CH.values())
def F5mean(p,q):
    qq=dict(q); qq['M2']=q['Sm']**2; return F5(p,qq)
pr=np.load('ball_tied.npy'); tied=lambda a,cd,A:[a,cd,0.312/a,A]
g=lambda p,q: F5(tied(p[0],1.0,p[1]),q); h=lambda p,q: F5mean(tied(p[0],1.0,p[1]),q)
for n,fn in [('rms spin',g),('mean spin',h)]:
    s=least_squares(res,[0.27,57],bounds=([0.05,5],[1,300]),args=(fn,chs),x_scale=[0.3,30])
    for lab,lo in [('y/h>0.6',0.6),('y/h>0.85',0.85)]:
        e=np.concatenate([np.log(fn(s.x,q)/q['tv'])[q['yv']>=lo] for q in chs]); print(n,s.x.round(3),lab,'rms',round(rms(e),3),'mean ratio',round(float(np.exp(e.mean())),3))
