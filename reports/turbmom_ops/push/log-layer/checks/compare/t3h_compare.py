import numpy as np,re,glob
D=__file__.rsplit('/checks/',1)[0]+'/'      # run where t3h_N16.npz and t3h_N20.npz are (second_hand/t3h.py N16 16 10 0.9 -16 20 7 7 10; N20 20 ...)
t=open(D+'second_hand/t3h.txt').read()
def tab(head):
    b=t[t.index(head):].splitlines()[2:5]; return np.array([[float(x) for x in l.split()[1:]] for l in b])
ref=[tab('(i) A=1'),tab('(ii) A=exp'),tab('(ii) h(2)')]
JJ=[tab('J(0.5) (h=0'),tab('J(2)\n')]
p=open(D+'checks/t3h.log').read(); p=p[p.index('net: d 0.12'):]; p=p[:p.index('997 s')]
num=lambda pat:np.array([[float(x) for x in re.findall(r'<f\d> (\S+)',l)] for l in p.splitlines() if l.startswith(pat)])
pr=[num('(i)'),num('(ii) h at 0.5'),num('(ii) h at 2')]; pj=[num('J, h = 0, age 0.5'),num('J, h = 0, age 2.0')]
print('program (fine) against second hand N=96, %')
for n,a,b in zip(('H','h(0.5)','h(2)','J(0.5)','J(2)'),pr+pj,ref+JJ): print(n,np.round(100*(a/b-1),3).tolist())
for f in ('N16','N20'):
    z=np.load(f't3h_{f}.npz'); print(f,{k:z[k].shape for k in z})
    for k in z:
        if z[k].shape==(3,3,4):
            for n,i in (('H',0),('h(0.5)',1),('h(2)',2)): print('  second hand',f,'against N=96, %',n,np.round(100*(z[k][:,i]/ref[i]-1),2).tolist())
for f in ('N16','N20'):
    z=np.load(f't3h_{f}.npz')
    for n,i in (('H',0),('h(0.5)',1),('h(2)',2)): print('  second hand',f,'against N=96, %',n,np.round(100*(np.array([z[f'h{k}'][i] for k in range(3)])/ref[i]-1),2).tolist())
