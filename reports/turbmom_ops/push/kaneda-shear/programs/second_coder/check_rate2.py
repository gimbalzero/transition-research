import numpy as np, subprocess
exec(open('check_rate.py').read().split('for s,p in')[0])
ref={}
for s,p in ((0,4),(0,6),(0,8),(1,4),(1,6)):
    rows=[list(map(float,l.split())) for l in subprocess.run(['./lra','rate',str(s),str(p)],capture_output=True,text=True).stdout.split('\n') if l and l[0].isdigit()]
    mx=max(abs(r[1]) for r in rows)
    err=[]
    for r in rows:
        a=scalar(r[0]); err.append((abs(r[1]-a)/mx,r[0],r[1],a))
    print('set',s,'p',p,'worst',max(err))
    for e in err[:8:2]: print('     k %.3f code %.6e ref %.6e'%(e[1],e[2],e[3]))
