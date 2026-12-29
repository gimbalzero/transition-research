import sys,re
for f in sys.argv[1:]:
    t=open(f).read(); 
    if 'balance' not in t: print(f,'unfinished');continue
    if 'nan' in t: print(f,'BLEW UP');continue
    m=re.search(r'averaged.*?energy ([\d.]+) \+- ([\d.]+).*?> (-?[\d.]+) \+- ([\d.]+)',t).groups(); b=[float(x) for x in re.findall(r'(-?[\d.]+) \+- [\d.]+',t[t.index('balance'):])]
    fl=float(re.search(r'_f([\d.]*\d)_',f).group(1)); st=0
    es=[l.split()[:2] for l in t.splitlines() if re.match(r'^\d',l)]
    st=b[1]+b[2]+b[3]-b[0]                  # stirred = what balance leaves
    print(f"{f.split('/')[-1][:-4]:22s} E {float(m[0]):.3f}+-{float(m[1]):.3f} uv {float(m[2]):.4f}+-{float(m[3]):.4f} gain {b[0]:.3f} stir {st if fl else 0:.3f} visc {b[1]:.3f} out {b[2]:.3f} edge share {b[2]/(b[0]+(st if fl else 0)):.3f} | E(t) "+' '.join(e for _,e in es[3:]))
