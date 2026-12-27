"""M as in C7, its errors and the words of C9. Reads local files, prints M (three groups), errors, yes/no. usage: read.py early start [shears] | settle start [d] | cells start | whole"""
import sys, json, numpy as np
from cells import *
import closures as cl, draws as dr
NR=2000
def groups(kn): z=np.abs(kn[:,0])<1e-9; return dict(all=np.ones(len(kn),bool),k1zero=z,k1not=~z)
def boot(Z,Ys,w,seed=7):
    """Z[pair, n], Ys {form: n}; halves a = even pairs, b = odd. Returns M and NR redraws of M per form, same redraws for all."""
    a,b=Z[::2],Z[1::2]; na,nb=len(a),len(b); rg=np.random.default_rng(seed)
    ca=np.stack([np.bincount(rg.integers(0,na,na),minlength=na) for _ in range(NR)])/na; cb=np.stack([np.bincount(rg.integers(0,nb,nb),minlength=nb) for _ in range(NR)])/nb
    A=np.concatenate([a.mean(0)[None],ca@a]); B=np.concatenate([b.mean(0)[None],cb@b]); den=((A*w)*B).sum(1); o={}
    for f,Y in Ys.items(): o[f]=np.sqrt(np.maximum((((Y-A)*w)*(Y-B)).sum(1),0)/den)
    return o,den
def ends(m,c): q=np.percentile(m[1:],[2.5,97.5]); return m[0],q[0]-c,q[1]+c
def clos(which,d,sh,form,W,J):
    if form=='trivial': cl.trivial(which,d,sh,W,J)
    z=np.load(cl.name(which,d,sh,form,W,J)); return z['kn'],z['mult'],z['Y']
FS=['candidate','1c','linear+h','round','memory off, cap','memory off, no cap','trivial']
def settle(which,d,sh,form):                                 # changes of Y over |Y| (labels, ages) at 1 and 1.5 tau0; waves missing in the smaller net count as empty
    kn,mu,Y=clos(which,d,sh,form,NET[d],48); _,_,Y72=clos(which,d,sh,form,NET[d],72); kl,_,Yl=clos(which,d,sh,form,NET_LOW[d],48); ix={tuple(k):i for i,k in enumerate(kn)}; F=np.zeros_like(Y); F[:,[ix[tuple(k)] for k in kl]]=Yl
    w=mu[:,None]*W6; nz=lambda y:np.sqrt((w*y*y).sum((1,2))); return nz(Y-F)/nz(Y),nz(Y72-Y)/nz(Y72)
def show(r): return '%.3f [%.3f, %.3f]'%(r[0],max(r[1],0),r[2])
if __name__=='__main__':
    what=sys.argv[1]
    if what=='early':                                       # C8
        which=sys.argv[2]
        for sh in ([int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else (0,4)):
            Z=dr.load(which,1,sh,1,'0.125',PAIRS[1]//dr.NB)[0]; kn=cl.box(NET[1]).kn; w=(cl.box(NET[1]).mult[:,None]*W6).ravel(); Y={}; ch={}
            for f in ('candidate','1c'): y,y0=(np.load(cl.name(which,1,sh,f,NET[1],J,1))['Y'][0] for J in (24,12)); Y[f]=y.ravel(); ch[f]=np.sqrt((w*(y-y0).ravel()**2).sum()/(w*y.ravel()**2).sum())
            o,_=boot(Z.reshape(len(Z),-1),Y,w)
            for f in Y: m,l,u=ends(o[f],0.); print('C8 start',which,'d 1 S tau0',sh,'age .125 tau0 %-10s'%f,'M',show((m,l,u)),'half width %.3f'%((u-l)/2),'closure change 12 to 24 ages %.4f'%ch[f],'| M <= .05 and half width <= .02:','yes' if m<=.05 and (u-l)/2<=.02 else 'NO',flush=True)
    if what=='settle':
        which=sys.argv[2]
        for d in ([int(sys.argv[3])] if len(sys.argv)>3 else (1,2)):
            for sh in (0,2,4):
                for f in FS:
                    if sh==0 and f in ('round','trivial'): continue
                    a,b=settle(which,d,sh,f); print('start',which,'d',d,'S tau0',sh,'%-18s'%f,'change at 1, 1.5 tau0: labels %.4f %.4f, ages %.4f %.4f'%(*a,*b),'| all <= .03:',*('yes' if max(x,y)<=.03 else 'NO' for x,y in zip(a,b)),flush=True)
    WORD=['candidate','memory off, cap','memory off, no cap','trivial']
    def settled(which,d,sh,i): return all(max(x[i] for x in settle(which,d,sh,f))<=.03 for f in WORD if not (sh==0 and f=='trivial'))
    def last(which,d,sh): return '1.5' if settled(which,d,sh,1) else '1' if settled(which,d,sh,0) else None     # a cell that isn't settled gets no draws
    if what=='last':
        print(*(f"{d}:{sh}:{last(sys.argv[2],d,sh)}" for d in (1,2) for sh in (0,2,4)))
    if what=='cells':                                       # C6, C7, C9
        which=sys.argv[2]; shs=[int(x) for x in sys.argv[3].split(',')]; nb={d:PAIRS[d]//dr.NB for d in (1,2)}
        for d in (1,2):
            kn=cl.box(NET[d]).kn; mu=cl.box(NET[d]).mult; w=(mu[:,None]*W6); g=groups(kn)
            for sh in shs:
                la=last(which,d,sh)
                if la is None: print('start',which,'d',d,'S tau0',sh,'| not settled, no draws: undecided at both ages'); continue
                full=dr.load(which,d,sh,1,la,nb[d]); hs=dr.load(which,d,sh,2,la,100//dr.NB); fs=[f for f in FS if not (sh==0 and f in ('round','trivial'))]
                for i,age in enumerate(('1','1.5')):
                    cell=f'start {which} d {d} S tau0 {sh} age {age} tau0'
                    if i==1 and la=='1': print(cell,'| not settled, no draws: undecided'); continue
                    Z=full[i+1]; P=Z[:100].mean(0); H=hs[i+1].mean(0); st={k:np.sqrt((w[s]*(P-H)[s]**2).sum()/(w[s]*H[s]**2).sum()) for k,s in g.items()}; keep={}; line={}
                    for k,s in g.items():
                        ww=w[s].ravel(); Y={f:clos(which,d,sh,f,NET[d],72)[2][i][s].ravel() for f in fs}; nc=np.load(cl.name(which,d,sh,'candidate, no cap',NET[d],48)); broke=bool(nc['brk'][i])
                        if not broke: Y['candidate, no cap']=nc['Y'][i][s].ravel()
                        o,den=boot(Z[:,s].reshape(len(Z),-1),Y,ww); nz=lambda y:np.sqrt((ww*y*y).sum())
                        for f in Y:
                            if f=='candidate, no cap': c=0.
                            else:
                                y48=clos(which,d,sh,f,NET[d],48)[2][i]; kl,_,yl=clos(which,d,sh,f,NET_LOW[d],48); ix={tuple(x):j for j,x in enumerate(kn)}; F=np.zeros_like(y48); F[[ix[tuple(x)] for x in kl]]=yl[i]
                                c=nz((y48-F)[s].ravel())/nz(y48[s].ravel())+nz(Y[f]-y48[s].ravel())/nz(Y[f])
                            keep[k,f]=(o[f],c); line[k,f]=ends(o[f],c+st[k])
                    print(cell,'| half step on 100 pairs: change of Y %.4f, within .01: %s'%(st['all'],'yes' if st['all']<=.01 else 'NO'),*(['| candidate without cap: broken'] if broke else []))
                    for f in FS+['candidate, no cap']:
                        if ('all',f) in line: print('    %-19s'%f,*('| %s %s'%(k,show(line[k,f])) for k in g),*(['| changes of closure %.3f'%keep['all',f][1]] if f!='candidate, no cap' else ['| ends without step or net change']))
                    m,l,u=line['all','candidate']; diff=lambda f:np.percentile((keep['all',f][0]-keep['all','candidate'][0])[1:],2.5)-keep['all',f][1]-keep['all','candidate'][1]-2*st['all']
                    a,b=diff('memory off, no cap'),diff('memory off, cap'); tf=sh!=0 and line['all','trivial'][2]<=.25
                    if st['all']>.01 or (u-l)/2>.06: word='undecided (noise or step)'
                    elif l>=.50: word='misses'
                    elif u<=.25: word='follows' if a>=.05 and not tf else 'averages near, memory not tested'
                    else: word='undecided'
                    if word=='follows' and b<.05: word+=', the cap alone would do it'
                    print('    WORD %s | half width %.3f, lower end of M(memory off, no cap) - M %.3f, with cap %.3f, trivial follows: %s'%(word,(u-l)/2,a,b,'yes' if tf else 'no'),flush=True)
                    np.savez(f"{LOCAL}/{tag('boot',which,d,sh,age)}.npz",m=keep['all','candidate'][0],c=keep['all','candidate'][1]+st['all'],word=word)
    if what=='whole':                                       # C10, over the eight cells at d = 2
        import os; cnt=dict(miss=[],net=0,follow=0)
        for which in ('I','II'):
            for sh in (2,4):
                for age in ('1','1.5'):
                    f=lambda d:f"{LOCAL}/{tag('boot',which,d,sh,age)}.npz"; z=np.load(f(2)) if os.path.exists(f(2)) else None; word=str(z['word']) if z is not None else 'undecided (not settled)'; ex=''
                    if word=='misses':
                        if os.path.exists(f(1)): y=np.load(f(1)); up=np.percentile((y['m']-z['m'])[1:],97.5)+y['c']+z['c']
                        else: up=np.inf
                        ex="upper end of M(d=1) - M(d=2) %.3f: %s"%(up,"counts" if up<=.10 else "the net's")
                        if up<=.10: cnt['miss'].append((which,sh))
                        else: cnt['net']+=1
                    if word.startswith('follows'): cnt['follow']+=1
                    print('cell start',which,'S tau0',sh,'age',age,'|',word,'|',ex)
        m=cnt['miss']; stop=len(m)>=4 and len({x[0] for x in m})==2 and len({x[1] for x in m})==2; go=cnt['follow']>=6 and not m and not cnt['net']
        print('misses that count',len(m),"| the net's",cnt['net'],'| follows',cnt['follow'],'| WHOLE ANSWER:','stop' if stop else 'go on' if go else 'no decision')
