import sys,re
d=sys.argv[1]
cf=None
for l in open(d+'/cfl3d.prout'):
    p=l.split()
    if len(p)>=9 and p[0]=='1' and abs(float(p[3])-0.970084071)<1e-6 and len(p)>=15:
        try: cf=float(p[9]) if False else float(p[10-0])
        except: pass
# columns: I J K X Y Z dn P T Cf ...
cf=None
for l in open(d+'/cfl3d.prout'):
    p=l.split()
    if len(p)>=13:
        try:
            if abs(float(p[3])-0.970084071)<1e-6 and float(p[6])<1e-3 and float(p[9])>1e-4: cf=float(p[9]) # wall rows
        except: pass
res=[l.split() for l in open(d+'/cfl3d.res') if l.split() and l.split()[0].isdigit()]
last=res[-1]; 
print(d.split('/')[-1],'iters',last[0],'logres',last[1],'CD',last[3],'Cf(0.97)',cf)
# CD drift last 1000 iters
cd1=float(res[-1][3]); cd0=float(res[-1001][3]); print('  CD rel change over last 1000 its %.2e'%((cd1-cd0)/cd1))
