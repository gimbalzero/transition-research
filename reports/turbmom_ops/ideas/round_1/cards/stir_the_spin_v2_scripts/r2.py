from v2 import *
chs=list(CH.values())
tied=lambda a,cd,A: [a,cd,0.312/a,A]
def fitp(f,p0,lo,hi,qs=chs):
    return least_squares(res,p0,bounds=(lo,hi),args=(f,qs),x_scale=np.abs(p0))
def show(tag,f,p):
    print(tag,np.round(p,3),'ch',round(rms(res(p,f,chs)),3),'|',bl_line(f,p),flush=True)
p5=list(np.load('ball_tied.npy'))
# cd fixed at 1: two fitted constants
g=lambda p,q: F5(tied(p[0],1.0,p[1]),q); s=fitp(g,[0.28,54],[0.05,5],[1,300]); show('F5 cd=1',F5,tied(s.x[0],1.0,s.x[1]))
# mean spin only (no stiffness in the ball's life)
def F5mean(p,q):
    qq=dict(q); qq['M2']=q['Sm']**2
    return F5(p,qq)
g=lambda p,q: F5mean(tied(*p),q); s=fitp(g,[0.28,0.9,54],[0.05,0.2,5],[1,2,300]); show('F5 mean-spin life',F5mean,tied(*s.x))
# no room at all (life only)
g=lambda p,q: F5(tied(p[0],1e3,p[1]),q); s=fitp(g,[0.28,54],[0.05,5],[1,300]); show('F5 no room',F5,tied(s.x[0],1e3,s.x[1]))
# no life (room only, strength sqrt K)
g=lambda p,q: F5([p[0],p[1],1e4,p[2]],q); s=fitp(g,[0.2,0.9,54],[0.02,0.2,5],[1,2,300]); show('F5 no life',F5,[s.x[0],s.x[1],1e4,s.x[2]])
# chosen numbers x1.5 and /1.5 (others frozen)
for i,n in [(0,'a'),(1,'cd'),(2,'ct'),(3,'A')]:
    for fac in [1.5,1/1.5]:
        p=list(p5); p[i]*=fac
        if i==1 and p[i]>1.0: p[i]=1.0
        show(f'{n} x{fac:.2f}',F5,p)
