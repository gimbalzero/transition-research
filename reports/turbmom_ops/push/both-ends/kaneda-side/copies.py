"""Checks the identity of page.md section 3: copies coupled by numbers phi_abc (symmetric), scaled so that sum_bc phi_abc phi_a'bc = delta. tau = part of the exact push between legs that the copies keep.
sum over all of ( s-way of joining four copies less t-way )^2 / n = 2 (1 - tau)   so tau <= 1, and tau = 1 only if all ways of joining agree"""
import numpy as np,itertools
rng=np.random.default_rng(1)
def sym(x): return sum(np.transpose(x,p) for p in itertools.permutations(range(3)))/6
def scale(f):                                  # f -> phi with sum_bc phi phi = 1, by repeated symmetric scaling
    for _ in range(400):
        w,v=np.linalg.eigh(np.einsum('abc,dbc->ad',f,f));s=v@np.diag(np.maximum(w,1e-14)**(-1/6))@v.T;f=np.einsum('abc,ax,by,cz->xyz',f,s,s,s,optimize=True)
    return f
def look(name,f):
    n=len(f);b=np.abs(np.einsum('abc,dbc->ad',f,f)-np.eye(n)).max();t=np.einsum('aij,bjk,cki,abc->',f,f,f,f,optimize=True)/n;d=np.einsum('abe,ecd->abcd',f,f)-np.einsum('ace,ebd->abcd',f,f);print(f"{name}: n {n}, scaling off by {b:.0e}, tau {t:+.6f}, sum of squares / n {(d**2).sum()/n:.6f}, 2(1-tau) {2*(1-t):.6f}")
for n in(1,2,5,12): look("random numbers",scale(sym(rng.normal(size=(n,)*3))))
for n in(4,12,20): look("random signs one by one",scale(sym(rng.choice([-1.,1.],size=(n,)*3))))
q=np.linalg.qr(rng.normal(size=(6,6)))[0];look("six separate exact flows, seen in a turned basis",np.einsum('ia,ib,ic->abc',q,q,q))
for m in(3,5):                               # real symmetric or hermitian matrices as copies: d_abc
    B=[]
    for i in range(m):
        for j in range(i,m):
            x=np.zeros((m,m),complex)
            if i==j: x[i,i]=1;B.append(x)
            else: x[i,j]=x[j,i]=2**-.5;B.append(x);y=np.zeros((m,m),complex);y[i,j]=-1j*2**-.5;y[j,i]=1j*2**-.5;B.append(y)
    B=np.array(B);f=np.einsum('aij,bjk,cki->abc',B,B,B,optimize=True);f=np.real(f+np.transpose(f,(1,0,2)));look(f"copies as {m} x {m} matrices",scale(f))
