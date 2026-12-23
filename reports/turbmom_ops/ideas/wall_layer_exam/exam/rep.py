import json, numpy as np
from data import *
ref=lm('5200'); Sr=at(ref,'S',YD)
dat={}
for n,d in [('ch109',kas('109')),('ch150',kas('150')),('pipe180',pek('180')),('pipe180PZ',ppz()),('pipe361',pek('360')),('pipe550',pek('550')),('pipe1000',pek('1000')),('pl670',plate('0670')),('pl1000',plate('1000'))]:
    dat[n]=float(np.log(at(d,'S',YD)/Sr).mean())
def lim(x): return max(.034,abs(x)/2)
print({k:round(v,4) for k,v in dat.items()})
for card,files in [('P',['P']),('R',['R']),('Q',['Qneumann','Qfree'])]:
    res={}
    for f in files: res.update(json.load(open(f'res_{f}.json')))
    print('=====',card,len(res),'runs')
    convs=sorted({k.split('|')[0] for k in res})
    nom=[c for c in convs if card!='Q' or "0.39, 24, 0.62" in c]
    for c in nom:
        print(' conv',c)
        for key in res[c+'|2A']:
            v=[res[c+'|'+r][key] for r in ('1A','2A','1B','2B')]
            if key.startswith('L6'):
                print('   %-14s %.4f  spread %.1e argmax %.0f'%(key,v[1][0],max(x[0] for x in v)-min(x[0] for x in v),v[1][1])); continue
            base=key.replace('_end','')
            line=f'   {key:10s} form {v[1]:+.4f} (res/method spread {max(v)-min(v):.1e})'
            if base in dat:
                for dn in [base]+(['pipe180PZ'] if base=='pipe180' else []):
                    m=abs(v[1]-dat[dn]); line+=f' | data {dat[dn]:+.4f} miss {m:.4f} lim {lim(dat[dn]) if not base.startswith("pl") else .034:.4f}'
            print(line)
    if card=='Q':
        for key in res[convs[0]+'|2A']:
            for bc in ('neumann','free'):
                vals=[res[c+'|2A'][key] for c in convs if bc in c]
                vals=[x[0] if isinstance(x,list) else x for x in vals]
                print('  all consts',bc,key,'%.4f..%.4f'%(min(vals),max(vals)))
