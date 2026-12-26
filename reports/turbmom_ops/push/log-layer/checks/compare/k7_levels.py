import re,pickle,sys,numpy as np
D=__file__.rsplit("/checks/",1)[0]+"/"          # needs the second hand's .pkl files, which are not in the repository
t=open(D+'checks/k7.log').read()
blocks=re.split(r'(?=^net: )',t,flags=re.M)
def rd(b):
    h={(float(a),float(c)):[float(x) for x in re.findall(r'<f\d> (\S+)',v)] for a,c,v in re.findall(r'^h t (\S+) age (\S+): (.*?)   \[',b,re.M)}
    g={(k,float(a),float(c)):[complex(x) for x in re.findall(r'\(f\d,f\d\) (\S+)',v)] for k,a,c,v in re.findall(r'^G R G\^H, cap (on|off), t (\S+) age (\S+): (.*?)  trace',b,re.M)}
    return h,g
print([b.splitlines()[0][:150] for b in blocks if b.startswith('net')])
B=[rd(b) for b in blocks if b.startswith('net')]
c=[x for b,x in zip([b for b in blocks if b.startswith('net')],B) if 'd 0.14' in b.splitlines()[0] and 'steps 4;' in b.splitlines()[0]][0]
f=[x for b,x in zip([b for b in blocks if b.startswith('net')],B) if 'd 0.12' in b.splitlines()[0]][-1]
L={}
for lev in 'ab':
    for tt in (.1,.8,1.5):
        for cap in (0,1):
            try: L[lev,tt,cap]=pickle.load(open(D+f'second_hand/g_{lev}_1.0_0.0125_{tt}_{cap}.pkl','rb'))[0]
            except Exception as e: print('no',lev,tt,cap,e)
for tt in (.1,.8,1.5):
    for a in (.5,1.,2.):
        r=lambda x,y:' '.join(f'{100*(p/q-1).real:+6.2f}' for p,q in zip(x,y))
        lb=L['b',tt,0][a]['h']; print(tt,a,'h in % of second hand b:  its a',r(L['a',tt,0][a]['h'],lb),'| coarse',r(c[0][tt,a],lb),'| fine',r(f[0][tt,a],lb))
for tt in (.1,.8,1.5):
    for a in (.5,1.,2.):
        lb=L['b',tt,0][a]['GRG']; print(tt,a,'GRG no cap:  its a',r(L['a',tt,0][a]['GRG'],lb),'| coarse',r(c[1]['off',tt,a],lb),'| fine',r(f[1]['off',tt,a],lb))
