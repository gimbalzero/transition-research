import itertools as it
import numpy as np
P,Q,R,S=K=np.array([[1,1,0],[-1,0,1],[0,1,1],[1,-1,0]])
def B(k,a,b):
    c=(k@a)*b+(k@b)*a
    return c-k*(k@c)/(k@k)
def pair(p,q,a,b):
    H=np.zeros((3,3))
    for sign in (1,-1):
        v=p+sign*q
        u=B(v,a,b)
        H+=np.outer(u,u)-np.outer(B(p,u,b),a)-sign*np.outer(B(q,u,a),b)
    assert abs(H.trace())<1e-7
    return H+H.T
signs=np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
def find():
    for n in (1,2,3,6,9,11,17,18):
        choices=[[a for a in map(np.array,it.product(range(-4,5),repeat=3)) if a@k==0 and a@a==n and tuple(a)>(0,0,0)] for k in K]
        for A in it.product(*choices):
            a,b,c,d=A
            x,y,z=c@B(R,a,b),a@B(P,b,c),b@B(Q,a,c)
            if min(abs(x),abs(y),abs(z))<.1:continue
            h=[pair(K[i],K[j],A[i],A[j]) for i,j in it.combinations(range(4),2)]
            if any(abs(w).max()<.01 for w in h):continue
            for m in (2,3,4,5,9):
                t=[];f=[]
                for v in signs:
                    M=(m+1)**2+(m-1)**2*np.outer(v,v)
                    t.append((x*M[0,1]-y*M[1,2]-z*M[0,2])/4)
                    f.append(sum(w*M[i,j]/4 for w,(i,j) in zip(h,it.combinations(range(4),2))))
                for i,j in it.combinations(range(3),2):
                    if t[i]*t[j]>=0:continue
                    for l,o in it.combinations(range(3),2):
                        if f[i][l,o]*f[j][l,o]<-1:
                            print(n,A,x,y,z,m,i,j,l,o,t,f[i],f[j],np.array(h)[:,l,o]);return
if __name__=='__main__':find()
