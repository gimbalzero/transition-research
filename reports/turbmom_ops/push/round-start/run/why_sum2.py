"""Second look: is the miss rounding? Same runs with a patched copy of joined.c that also returns the gross exchange (sizes of all gains and losses before they cancel)
and the largest answer g(t,s) from any birth. Prints ratios only, never an average or L."""
import os, json, ctypes, subprocess, numpy as np, joined
from joined import *; from start import start, NU
s=open(f"{HERE}/joined.c").read(); a="Y4[2*a+e]+=V[a][b][c]*(2*sg[b][c][e]-4*sl[b][c][e]);"; assert s.count(a)==1
s=s.replace(a,a+" {double z=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int c=0;c<2;c++)z+=fabs(V[a][b][c])*(2*fabs(sg[b][c][a])+4*fabs(sl[b][c][a]));gk_+=2*z;}").replace("double Y4[4]={0};","double Y4[4]={0},gk_=0;").replace("X[4*k]=2*Y4[0];","GROSS[i*nk+k]=gk_;X[4*k]=2*Y4[0];")
s=s.replace("int solve(","double GROSS[200000],GMAX[1000];\nint solve(").replace("for(int k=0;k<nk;k++)for(int e=0;e<4;e++){Xh[","GMAX[i]=0;for(int k=0;k<nk;k++)for(int e=0;e<4;e++)for(int s=0;s<i;s++)GMAX[i]=fmax(GMAX[i],fabs(GG(k,i)[e*Jp+s]));\n    for(int k=0;k<nk;k++)for(int e=0;e<4;e++){Xh[")
p=f"{joined.TMP}/gross"; open(p+".c","w").write(s); subprocess.check_call(["gcc","-O3","-march=native","-ffast-math","-fopenmp","-shared","-fPIC","-w",p+".c","-o",p+".so","-lm"]); joined.F=L=ctypes.CDLL(p+".so")
tau0=json.load(open(f"{HERE}/tau0.json"))["tau0"]
for W in (3,4):
    for cap in (0,1):
        b=Box(W); b.run(start(b),shear(4.),NU,2*tau0,64,cap=cap); w=np.trace(b.X,axis1=2,axis2=3)*b.mult; gr=np.array((D*(65*b.nk)).in_dll(L,"GROSS")).reshape(65,b.nk)@b.mult; gm=np.array((D*65).in_dll(L,"GMAX")); I=range(8,65,8)
        print("W %d cap %d"%(W,cap),"| sum/net",*("%.0e"%(abs(w[i].sum())/np.abs(w[i]).sum()) for i in I),"| gross/net",*("%.0e"%(gr[i]/np.abs(w[i]).sum()) for i in I),"| sum/gross, largest %.0e"%max(abs(w[i].sum())/gr[i] for i in range(1,65)),"| largest answer",*("%.0e"%gm[i] for i in I),flush=True)
