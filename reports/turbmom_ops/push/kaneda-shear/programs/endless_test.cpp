// The rates of endless.cpp for made-up smooth functions (not a solution), printed for an independent program. usage: endless_test nu N dk nt dt shift mode
#define TESTING
#include "endless.cpp"
int main(int c,char**v){nu=atof(v[1]);N=atoi(v[2]);dk=atof(v[3]);nt=atoi(v[4]);dt=atof(v[5]);shiftw=atof(v[6]);mode=atoi(v[7]);alloc();
  for(int i=1;i<=N;i++){double k=i*dk;for(int t=0;t<=nt;t++){double x=t*dt;U[I2(i,t)]=exp(-.3*k*(1+.4*x))*(1+.2*k);a1[I2(i,t)]=.7*x*exp(-.2*k)*cos(k);a2[I2(i,t)]=(.3+x)*exp(-.25*k)*sin(k+.5);
      for(int s=0;s<=t;s++){double d=(t-s)*dt;g[0][I3(i,t,s)]=exp(-d*d*k*(.5+.1*s*dt));g[1][I3(i,t,s)]=-d*exp(-d*k*.6);g[2][I3(i,t,s)]=d*d*k*exp(-d*k)*(1+s*dt);g[3][I3(i,t,s)]=-.8*d*exp(-.4*d*k*k/(1+k));}}}
  Rate F;F.size();for(int t=0;t<=nt;t++){for(int j=0;j<5;j++)jc0[j]=jc[j];moments(t);}rates(nt,F);
  for(int i=1;i<=N;i++){printf("R %d %.15e %.15e %.15e\n",i,F.U[i],F.a1[i],F.a2[i]);for(int s=0;s<nt;s++)printf("G %d %d %.15e %.15e %.15e %.15e\n",i,s,F.g[0][I2(i,s)],F.g[1][I2(i,s)],F.g[2][I2(i,s)],F.g[3][I2(i,s)]);}}
