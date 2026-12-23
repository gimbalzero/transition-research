import numpy as np, glob
R='/home/user/transition-research/data/'
def rows(f):
    out=[]
    for l in open(f):
        s=l.split()
        if not s or l.lstrip()[0] in '%*#': continue
        try: out.append([float(x) for x in s])
        except ValueError: continue
    n=max(set(map(len,out)),key=[len(r) for r in out].count)
    return np.array([r for r in out if len(r)==n])
def hj(name,Re):
    a=rows(R+'channel_dns/'+name)
    yh,yp,U,up,vp,wp,mOz,ox,oy,oz,uv=a[:,:11].T
    return dict(y=yh,yp=yp,U=U,dU=mOz,uv=-uv,uu=up**2,vv=vp**2,ww=wp**2,ox=ox,oy=oy,oz=oz,Re=Re)
def get():
    d={}
    for n,Re in [('hoyas_jimenez_Re550.prof',547),('hoyas_jimenez_Re950.prof',934),('hoyas_jimenez_Re2000.prof',2003),('lozano_jimenez_Re4200.prof',4179)]:
        d[Re]=hj(n,Re)
    return d
