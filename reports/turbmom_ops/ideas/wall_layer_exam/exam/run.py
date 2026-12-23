import sys, json, itertools
from solver import *
card=sys.argv[1]
QC=[(bc,k,A,c) for bc in('neumann','free') for k,A,c in [(0.39,24,.62)]+list(itertools.product((.385,.395),(23.5,24.5),(.615,.625)))]
CONVS={'P':['raw','norm'],'Q':[x for x in QC if len(sys.argv)<3 or x[0]==sys.argv[2]],'R':['-']}[card]
CH={'ch5186':5185.897,'ch109':109.429,'ch150':150.479}
PIPE={n:pek(s)['Re'] for n,s in [('pipe180','180'),('pipe361','360'),('pipe550','550'),('pipe1000','1000')]}
def D(prof,ref): return float(np.log(PI(prof['y'],prof['S'])(YD)/PI(ref['y'],ref['S'])(YD)).mean())
def L6(y,l):
    m=np.isfinite(l); y,l=y[m],l[m]
    yy=np.linspace(60,100,801); f=PI(y[1:],l[1:]); return float(np.log((f(yy)/yy).max()/(f(200.)/200))), float(yy[(f(yy)/yy).argmax()])
out={}
for conv in CONVS:
    nominal = card!='Q' or conv[1:]==(0.39,24,.62)
    combos=[(1,'A'),(2,'A'),(1,'B'),(2,'B')] if nominal else [(2,'A')]
    for res,meth in combos:
        key=f'{conv}|{res}{meth}'; o=out[key]={}
        sols={n:wall(card,'plane',R,res,meth,conv) for n,R in CH.items()}
        sols.update({n:wall(card,'pipe',R,res,meth,conv) for n,R in PIPE.items()})
        ref=sols['ch5186']
        for n,s in sols.items():
            if n=='ch5186': continue
            o[n]=None if s is None or ref is None else D(s,ref)
        if card=='Q':
            s=wall(card,'plane',1100.,res,meth,conv)
            o['L6_ch1100']=None if s is None else L6(s['y'],s['l'])
        if ref is not None:
            o['L6_ch5186']=L6(ref['y'],ref['l'])
        # plates (not channel/pipe)
        for n,d in [('pl670',plate('0670')),('pl1000',plate('1000')),('pl4000',sill())]:
            tf0=PI(d['y'],d['tau'],extrapolate=False)
            for edge in ('d99','end'):
                if edge=='end' and card!='Q': continue
                ym=float(np.interp(1.0,d['d99'],d['y'])) if edge=='d99' else float(d['y'][-1])
                tf=lambda y,f=tf0,ym=d['y'][-1]: np.clip(np.nan_to_num(f(np.minimum(y,ym))),0,None)
                y,S,l=profile(card,tf,ym,lambda ys:np.ones_like(ys),res,meth,conv)
                sfx='' if edge=='d99' else '_end'
                if ref is not None: o[n+sfx]=D(dict(y=y,S=S),ref)
                if n=='pl4000': o['L6_pl4000'+sfx]=L6(y,l)
    print('done',conv,file=sys.stderr,flush=True)
guard().close()
json.dump(out,open(f'res_{card}{sys.argv[2] if len(sys.argv)>2 else ""}.json','w'),indent=0)
