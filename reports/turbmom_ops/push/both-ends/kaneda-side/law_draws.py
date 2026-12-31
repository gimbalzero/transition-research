src=open("law.py").read().split("A=net(5")[0];exec(src)
A=net(5,[(0,1,2),(0,3,4)]);lam=np.array([1.,.7,1.5,.9,1.2]);R=np.array([1.,.8,1.3,.6,1.1]);T0,F0=low(A,lam,R)
print({i:round(T0[i],4) for i in((0,1,2),(0,3,4))},A[0,1,2],A[1,0,2],A[2,0,1])
for c in(.1,.2):
    u=draws(A,lam,R,c);print(c,"R",u.var(0).round(3),end=" ")
    for i in((0,1,2),(0,3,4)): p=u[:,i[0]]*u[:,i[1]]*u[:,i[2]];print(i,"T/c",(p.mean()/c).round(4),"+-",(p.std()/len(p)**.5/c).round(4),end=" ")
    C=u.T@u/len(u)
    for i in((1,2,3,4),(0,0,1,1),(0,0,2,2),(1,1,2,2)): p=np.prod(u[:,i],axis=1);g=C[i[0],i[1]]*C[i[2],i[3]]+C[i[0],i[2]]*C[i[1],i[3]]+C[i[0],i[3]]*C[i[1],i[2]];print(i,"F/c²",((p.mean()-g)/c/c).round(3),"+-",(p.std()/len(p)**.5/c/c).round(3),"hand",F0[i].round(3),end=" ")
    print()
