from v2 import *
chs=list(CH.values())
def dy(q): return np.minimum(q['dv'],2-q['dv']) if q['kind']=='ch' else q['dv']
def brad(p,q):     # tau = a1 K, damped
    a1,A=p; k=q['kv']; return a1*k*(1-np.exp(-np.sqrt(k)*dy(q)/q['nu']/A))
def sst(p,q):      # smaller of Bradshaw and mixing length (SST-like limiter)
    a1,A,kap=p; k=q['kv']; d=dy(q); f=1-np.exp(-np.sqrt(k)*d/q['nu']/A)
    return np.minimum(a1*k*f,(kap*d*f)**2*q['Sv']**2)
def harmS(p,q):    # 1/tau = 1/(a1 K) + 1/((kap d S)^2)
    a1,A,kap=p; k=q['kv']; d=dy(q); f=1-np.exp(-np.sqrt(k)*d/q['nu']/A)
    return f/(1/(a1*k)+1/(kap*d*q['Sv'])**2)
for n,f,p0 in [('tau=a1 K',brad,[0.3,50]),('SST-like min',sst,[0.3,50,0.41]),('harmonic',harmS,[0.3,50,0.4])]:
    s=least_squares(res,p0,args=(f,chs))
    print(n,s.x.round(3),'ch',round(rms(s.fun),3),[round(rms(res(s.x,f,[q])),3) for q in chs],'|',bl_line(f,s.x))
# where does each fail: rms by zone, channel
p5=np.load('ball_tied.npy'); b=least_squares(res,[0.3,50],args=(brad,chs)).x
for lab,sel in [('y+<30',lambda q:q['yv']*q['Re']<30),('30..0.6h',lambda q:(q['yv']*q['Re']>=30)&(q['yv']<0.6)),('>0.6h',lambda q:q['yv']>=0.6)]:
    for n,f,p in [('ball',F5,p5),('a1K',brad,b)]:
        e=np.concatenate([np.log(f(p,q)/q['tv'])[sel(q)] for q in chs]); print(lab,n,round(rms(e),3),'mean ratio',round(float(np.exp(e.mean())),3))
