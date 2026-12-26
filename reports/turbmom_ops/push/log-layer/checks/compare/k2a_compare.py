import re,sys
Z=r'([+-][\d.]+(?:e[+-]\d+)?)(?:([+-][\d.]+(?:e[+-]\d+)?)i)?'
c=lambda a,b: complex(float(a),float(b or 0))
# usage: k2a_compare.py log: program against the second hand's table
L={}
for l in open(__file__.rsplit('/checks/',1)[0]+'/second_hand/t2s_table.txt'):
    m=re.match(r'(\S+) (\S+) \((\d),(\d)\) G1 '+Z+r' \| G2 '+Z+r' \| X '+Z,l)
    if m: L[float(m[2]),float(m[1]),int(m[3]),int(m[4])]=(c(m[5],m[6]),c(m[7],m[8]),c(m[9],m[10]))
w=0
for l in open(sys.argv[1]):
    m=re.match(r'tau (\S+) t (\S+) \((\d),(\d)\).*gain (\S+)j  loss (\S+)j  net (\S+)j',l)
    if not m: continue
    k=float(m[1]),float(m[2]),int(m[3]),int(m[4]); g,s,n=(complex(x+'j') for x in (m[5],m[6],m[7])); a,b,x=L[k]
    d=k[2]==k[3]; r=abs(n-x)/abs(x)
    print(k,f'net program {n:.5f} second {x:.5f} off {r:.1e} of the net, {abs(n-x)/(abs(a)+abs(b)):.1e} of the single terms', f'gain off {abs(g-2*a.real)/abs(2*a):.1e} loss off {abs(s-2*b.real)/abs(2*b):.1e}' if d else '')
