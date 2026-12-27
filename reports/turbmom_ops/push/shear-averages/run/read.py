"""M as in C7, its errors and the words of C9, with the judge's addendum: settled = ages only; labels tested on M itself, on the lower net. Reads local files, prints M (three groups), errors, yes/no.
usage: read.py early start shears set | settle start d | last start | count | cells start shears | whole"""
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
RIV=['memory off, cap','memory off, no cap','trivial']
def okage(which,d,sh,f,i): return settle(which,d,sh,f)[1][i]<=.03                       # C5, new: ages 48 against 72 only
def last(which,d,sh): return '1.5' if okage(which,d,sh,'candidate',1) else '1' if okage(which,d,sh,'candidate',0) else None     # a cell that isn't settled gets no draws
def norm(y,w): return np.sqrt((w*y*y).sum())
def half(which,d,sh,la,i,st,w,full):                          # C6: change of Y with half the step on the first 100 pairs
    H=dr.load(which,d,sh,2,la,st)[i+1].astype(float).mean(0); return norm(full[:100].mean(0)-H,w)/norm(H,w)
def upper(a,ca,b,cb): return np.percentile((a-b)[1:],97.5)+ca+cb
if __name__=='__main__':
    import os; what=sys.argv[1]; which=sys.argv[2] if len(sys.argv)>2 else ''
    if what=='early':                                       # C8; start II with the closures on all waves (second addendum)
        st=sys.argv[4]
        for sh in [int(x) for x in sys.argv[3].split(',')]:
            Z=dr.load(which,1,sh,1,'0.125',st)[0].astype(float); w=(cl.box(NET[1]).mult[:,None]*W6).ravel(); Y={}; ch={}
            for f in ('candidate','1c'): y,y0=(np.load(cl.name(which,1,sh,f,NET[1],J,1).replace('early_','earlyall_' if which=='II' else 'early_'))['Y'][0] for J in (24,12)); Y[f]=y.ravel(); ch[f]=norm((y-y0).ravel(),w)/norm(y.ravel(),w)
            o,_=boot(Z.reshape(len(Z),-1),Y,w)
            for f in Y: m,l,u=ends(o[f],0.); print('C8 start',which,'d 1 S tau0',sh,'age .125 tau0 pairs',len(Z),'%-10s'%f,'M',show((m,l,u)),'half width %.4f'%((u-l)/2),'closure change 12 to 24 ages %.4f'%ch[f],'| M <= .05 and half width <= .02:','yes' if m<=.05 and (u-l)/2<=.02 else 'NO',flush=True)
    if what=='settle':
        d=int(sys.argv[3])
        for sh in (0,2,4):
            for f in FS:
                if sh==0 and f in ('round','trivial'): continue
                a,b=settle(which,d,sh,f); print('start',which,'d',d,'S tau0',sh,'%-18s'%f,'change at 1, 1.5 tau0: ages %.4f %.4f'%tuple(b),'| <= .03:',*('yes' if x<=.03 else 'NO' for x in b),'| labels (bars nothing) %.4f %.4f'%tuple(a),flush=True)
    if what=='last': print(*(f"{d}:{sh}:{last(which,d,sh)}" for d in (1,2) for sh in (0,2,4)))
    if what=='count':                                       # addendum 5: before any exact draw in shear
        c=[(w,sh,age) for w in ('I','II') for sh in (2,4) for i,age in enumerate(('1','1.5')) if all(okage(w,d,sh,'candidate',i) for d in (1,2))]
        print('cells settled by ages at d = 2 and d = 1:',len(c),*c); print('four in both starts and both shears possible:','yes' if len(c)>=4 and len({x[0] for x in c})==2 and len({x[1] for x in c})==2 else 'NO')
    if what=='cells':                                       # C6, C7, C9
        for d in (1,2):
            kn=cl.box(NET[d]).kn; w=cl.box(NET[d]).mult[:,None]*W6; g=groups(kn)
            for sh in [int(x) for x in sys.argv[3].split(',')]:
                la=last(which,d,sh); fs=[f for f in FS if not (sh==0 and f in ('round','trivial'))]
                for i,age in enumerate(('1','1.5')):
                    cell=f'start {which} d {d} S tau0 {sh} age {age} tau0'
                    if la is None or (i==1 and la=='1'): print(cell,'| not settled, no draws: undecided'); continue
                    Z=dr.load(which,d,sh,1,la)[i+1].astype(float); keep={}; line={}
                    H=dr.load(which,d,sh,2,la)[i+1].astype(float).mean(0); st={k:norm((Z[:100].mean(0)-H)[s],w[s])/norm(H[s],w[s]) for k,s in g.items()}
                    nc=np.load(cl.name(which,d,sh,'candidate, no cap',NET[d],48)); mo=np.load(cl.name(which,d,sh,'memory off, no cap',NET[d],72)); broke=bool(nc['brk'][i]); mobroke=bool(mo['brk'][i])
                    y72={f:clos(which,d,sh,f,NET[d],72)[2][i] for f in fs}; y48={f:clos(which,d,sh,f,NET[d],48)[2][i] for f in fs}; fin=[f for f in fs if np.isfinite(y72[f]).all()]
                    for k,s in g.items():
                        ww=w[s].ravel(); Y={f:y72[f][s].ravel() for f in fin}
                        if not broke: Y['candidate, no cap']=nc['Y'][i][s].ravel()
                        o,_=boot(Z[:,s].reshape(len(Z),-1),Y,ww)
                        for f in Y: c=0. if f=='candidate, no cap' else norm(Y[f]-y48[f][s].ravel(),ww)/norm(Y[f],ww); keep[k,f]=(o[f],c); line[k,f]=ends(o[f],c+st[k])
                    lab=settle(which,d,sh,'candidate')[0][i]
                    print(cell,'| half step on 100 pairs: change of Y %.4f, within .01: %s'%(st['all'],'yes' if st['all']<=.01 else 'NO'),*(['| candidate without cap: broken'] if broke else []),*(['| memory off without cap: broken'] if mobroke else []),*(["| label change of Y above .03: the cut flow isn't settled there"] if lab>.03 else []))
                    for f in FS+['candidate, no cap']:
                        if ('all',f) in line: print('    %-19s'%f,*('| %s %s'%(k,show(line[k,f])) for k in g),*(['| age change %.4f'%keep['all',f][1]] if f!='candidate, no cap' else ['| ends without age change']))
                    m,l,u=line['all','candidate']; diff=lambda f:np.percentile((keep['all',f][0]-keep['all','candidate'][0])[1:],2.5)-keep['all',f][1]-keep['all','candidate'][1]-2*st['all'] if ('all',f) in keep else np.inf
                    a,b=diff('memory off, no cap'),diff('memory off, cap'); tf=sh!=0 and line['all','trivial'][2]<=.25; riv=all(okage(which,d,sh,f,i) or (f=='memory off, no cap' and mobroke) for f in RIV if not (sh==0 and f=='trivial'))
                    if st['all']>.01 or (u-l)/2>.06: word='undecided (noise or step)'
                    elif l>=.50: word='misses'
                    elif u<=.25: word='follows' if riv and a>=.05 and not tf and (b>=.05 or not mobroke) else 'averages near, memory not tested'
                    else: word='undecided'
                    if word=='follows' and b<.05: word+=', the cap alone would do it'
                    print('    WORD %s | half width %.3f, lower end of M(memory off) - M: no cap %.3f, with cap %.3f, trivial follows: %s, rivals settled: %s'%(word,(u-l)/2,a,b,'yes' if tf else 'no','yes' if riv else 'no'),flush=True)
                    cut={}
                    if sh!=0:                               # addendum 4: M on the lower net, closure at 48 ages; its age change taken from the wider net
                        bl=cl.box(NET_LOW[d]); wl=bl.mult[:,None]*W6; Zl=dr.load(which,d,sh,1,la,'low')[i+1].astype(float); sl=half(which,d,sh,la,i,'low',wl,Zl); yl=clos(which,d,sh,'candidate',NET_LOW[d],48)[2][i]
                        ml=boot(Zl.reshape(len(Zl),-1),dict(c=yl.ravel()),wl.ravel())[0]['c']; c=keep['all','candidate'][1]; A,ca=keep['all','candidate'][0],c+st['all']; cb=c+sl; cut=dict(ml=ml,cl=cb,up_low=upper(ml,cb,A,ca),up_wide=upper(A,ca,ml,cb))
                        print('    lower net, labels %d: candidate %s, half step %.4f | upper end of M(lower) - M(wider) %.3f, of M(wider) - M(lower) %.3f'%(NET_LOW[d],show(ends(ml,cb)),sl,cut['up_low'],cut['up_wide']),flush=True)
                    np.savez(f"{LOCAL}/{tag('boot',which,d,sh,age)}.npz",m=keep['all','candidate'][0],c=keep['all','candidate'][1]+st['all'],word=word,**cut)
    if what=='whole':                                       # C10 with the addendum, over the eight cells at d = 2
        miss=[]; blocked=follow=anymiss=0
        for w in ('I','II'):
            for sh in (2,4):
                for age in ('1','1.5'):
                    f=lambda d:f"{LOCAL}/{tag('boot',w,d,sh,age)}.npz"; z=np.load(f(2)) if os.path.exists(f(2)) else None; word=str(z['word']) if z is not None else 'undecided (not settled)'; ex=''
                    if word=='misses':
                        anymiss+=1; y=np.load(f(1)) if os.path.exists(f(1)) else None; up=upper(y['m'],y['c'],z['m'],z['c']) if y is not None else np.inf; ul=float(z['up_low']); ok=up<=.10 and ul<=.10
                        ex="upper end of M(d=1) - M(d=2) %.3f, of M(lower net) - M(wider) %.3f: %s"%(up,ul,'counts' if ok else ' and '.join((["the net's"] if up>.10 else [])+(["the cut's"] if ul>.10 else []))); miss+=[(w,sh)] if ok else []; blocked+=not ok
                    if word.startswith('follows'): ok=float(z['up_wide'])<=.10; follow+=ok; ex="upper end of M(wider net) - M(lower) %.3f: %s"%(z['up_wide'],'counts' if ok else "doesn't count")
                    print('cell start',w,'S tau0',sh,'age',age,'|',word,'|',ex)
        stop=len(miss)>=4 and len({x[0] for x in miss})==2 and len({x[1] for x in miss})==2; go=follow>=6 and not anymiss
        print('misses that count',len(miss),"| the net's or the cut's",blocked,'| follows that count',follow,'| WHOLE ANSWER:','stop' if stop else 'go on' if go else 'no decision')
