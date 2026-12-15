"""Result 116 (reservation): the frozen candidate list. Every cell of every audited column whose current value lies
within 2% (Result 106's distance d) of a band edge, read from the committed JSONs only (no solve):
Result 106 verdict (Vf, label, tags) <- Result 113 moved cells <- Result 115 APG cells (F8 on). Writes
validation/turbmom_r116_candidates.json and prints the table."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/'src')); sys.path.insert(0,str(ROOT/'validation'))
from turbmom import scorecard as SC
import turbmom_r106_common as C
V=ROOT/'validation'
ver=json.loads((V/'turbmom_r106_verdict.json').read_text())['cells']
r113=json.loads((V/'turbmom_r113_rescore.json').read_text())
r115=json.loads((V/'turbmom_r115_rescore.json').read_text())
BAND={r.key:(r.lo,r.hi) for r in SC.ROWS}
err=lambda k:k.startswith(('zpg','apg','par','kkh'))
def d(a,b,k): return (1+a/100)/(1+b/100)-1 if err(k) else a/b-1
cur={}
for col,cells in ver.items():
    for k,c in cells.items():
        p=c['label']=='CONVERGED' and c['new_pass']
        cur[(col,k)]=dict(v=c['Vf'],pass_=bool(p),src='R109',tags=c['tags'],label=c['label'])
for m in r113['moved']:
    cur[(m['column'],m['key'])].update(v=m['new_value'],pass_=m['new_pass'],src='R113 '+m['why'],
        tags=[] if m['new_pass'] else cur[(m['column'],m['key'])]['tags'])  # a pass under R113 carries no failing tag
for ck,c in r115['cells'].items():
    col,k=ck.split('|'); on=c['on']
    cur[(col,k)].update(v=on.get('Vf'),pass_=c['r115_pass'],src='R115',tags=on.get('tags',[]))
out=[]
for (col,k),c in sorted(cur.items()):
    v=c['v']
    if v is None or k not in BAND: continue
    lo,hi=BAND[k]
    dl=min(abs(d(v,e,k)) for e in (lo,hi) if e not in (None,float('inf'),float('-inf')))
    if dl<=0.02:
        out.append((col,C.FAMILY[k],k,v,lo,hi,dl,c['pass_'],c['src'],','.join(c['tags'])))
import collections
print(len(out)); cnt=collections.Counter((o[0],o[1]) for o in out); print(dict(cnt))
for o in out: print(f"{o[0]:10s} {o[1]:5s} {o[2]:22s} {o[3]:+9.4f} [{o[4]},{o[5]}] d_edge {100*o[6]:.2f}% pass={o[7]} {o[8]} {o[9]}")
OUT=V/'turbmom_r116_candidates.json'
json.dump([dict(column=o[0],family=o[1],key=o[2],value=o[3],band=[o[4],o[5]],d_edge=o[6],passes=o[7],src=o[8],tags=o[9]) for o in out],open(OUT,'w'),indent=1)
