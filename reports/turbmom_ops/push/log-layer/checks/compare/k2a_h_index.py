# h of T2s with second_hand/t2.py after its index is corrected (T.gradc[:, i, j]) against checks/k2a.log; run with T2S=1 from second_hand/
import sys,re,numpy as np,t2
g=t2.YGrid(8,1.3); lab=[1,3,2]
ros={}
for l in open('../checks/k2a.log'):
    m=re.match(r'tau (\S+) t (\S+) \((\d),(\d)\).* h (\S+)j$',l)
    if m: ros[float(m[1]),float(m[2]),int(m[3]),int(m[4])]=complex(m[5]+'j')
for tk in (0.3,0.9,1.4):
    T=t2.Target(g,tk,[.5,2.]); a,n=t2.partner_sum(T,5,5,1.,batch=24,what='h')
    for it,tau in enumerate((.5,2.)):
        for p in ((1,1),(2,2),(3,3),(1,3),(2,3)):
            v=a[0][it,lab.index(p[0]),lab.index(p[1])]; r=ros[tau,tk,*p]
            print(tk,tau,p,f'{v:.5f}  program {r:.5f}  off {abs(v-r)/abs(v):.1e}',flush=True)
