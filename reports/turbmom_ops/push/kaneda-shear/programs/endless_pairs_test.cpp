// Made-up functions as in endless_test.cpp with C = G R; prints X from the pair closure's rates and from endless.cpp's, and Sig, D and the whole rates of C and G for an independent program. usage: endless_pairs_test nu N dk nt dt
#define TESTPAIRS
#include "endless_pairs.cpp"
int main(int c,char**v){nu=atof(v[1]);N=atoi(v[2]);dk=atof(v[3]);nt=atoi(v[4]);dt=atof(v[5]);alloc();for(auto&x:cc)x.assign((size_t)(N+1)*TT*TT,0);
  for(int i=1;i<=N;i++){double k=i*dk;for(int t=0;t<=nt;t++){double x=t*dt;U[I2(i,t)]=exp(-.3*k*(1+.4*x))*(1+.2*k);a1[I2(i,t)]=.7*x*exp(-.2*k)*cos(k);a2[I2(i,t)]=(.3+x)*exp(-.25*k)*sin(k+.5);
      for(int s=0;s<=t;s++){double d=(t-s)*dt;g[0][I3(i,t,s)]=exp(-d*d*k*(.5+.1*s*dt));g[1][I3(i,t,s)]=-d*exp(-d*k*.6);g[2][I3(i,t,s)]=d*d*k*exp(-d*k)*(1+s*dt);g[3][I3(i,t,s)]=-.8*d*exp(-.4*d*k*k/(1+k));}}
    for(int t=0;t<=nt;t++)for(int s=0;s<=t;s++){double q[4];Cf(i,t,s,q);for(int f=0;f<4;f++)cc[f][I3(i,t,s)]=q[f];}}
  Rate F;F.size();for(int t=0;t<=nt;t++){for(int j=0;j<5;j++)jc0[j]=jc[j];moments(t);}rates(nt,F);Kern K;K.size();Rt P;P.size();prates(nt,K,P);double w=0,m=0;
  for(int i=1;i<=N;i++){double a[3]={F.U[i],F.a1[i],F.a2[i]};for(int f=0;f<3;f++){double y=2*P.c[f][I2(i,nt)];w=max(w,fabs(y-a[f]));m=max(m,fabs(a[f]));}}
  printf("X of the pair closure against endless.cpp's (checked by the judge's full tensors), same C and G: largest difference / largest rate %.1e\n",w/m);
  for(int i=1;i<=N;i++)for(int r=0;r<=nt;r++)printf("K %d %d %.12e %.12e %.12e %.12e %.12e %.12e %.12e %.12e\n",i,r,K.S[0][I2(i,r)],K.S[1][I2(i,r)],K.S[2][I2(i,r)],K.S[3][I2(i,r)],K.Q[0][I2(i,r)],K.Q[1][I2(i,r)],K.Q[2][I2(i,r)],K.Q[3][I2(i,r)]);
  for(int i=1;i<=N;i++)for(int r=0;r<nt;r++)printf("A %d %d %.12e %.12e %.12e %.12e %.12e %.12e %.12e %.12e\n",i,r,P.c[0][I2(i,r)],P.c[1][I2(i,r)],P.c[2][I2(i,r)],P.c[3][I2(i,r)],P.g[0][I2(i,r)],P.g[1][I2(i,r)],P.g[2][I2(i,r)],P.g[3][I2(i,r)]);}
