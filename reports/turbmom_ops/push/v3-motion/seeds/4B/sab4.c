/* Sabra shell model, k_n=2^n, a=1,b=c=-1/2, no viscosity. Child law: drain -c k_N |u_N| u_N on last shell. Forced on shells 0,1. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex C;
static int N; static double cc;
static void nl(const C*u,C*d){ for(int n=0;n<=N;n++){double k=ldexp(1.0,n);C s=0;
 if(n+2<=N) s+=1.0*2*k*u[n+2]*conj(u[n+1]);
 if(n+1<=N&&n>=1) s+=-0.5*k*u[n+1]*conj(u[n-1]);
 if(n>=2) s-=-0.5*(k/2)*u[n-1]*u[n-2];
 d[n]=I*s;} }
static void rhs(const C*u,C*d){nl(u,d); d[0]+=0.5+0.5*I; d[1]+=0.25+0.25*I; double D0=0;for(int n=0;n<=N;n++)D0+=ldexp(1.0,2*n)*creal(u[n]*conj(u[n])); double nu=cc*sqrt(D0)/ldexp(1.0,2*N); for(int n=0;n<=N;n++)d[n]-=nu*ldexp(1.0,2*n)*u[n];}
int main(int argc,char**argv){N=atoi(argv[1]);cc=atof(argv[2]);double T=atof(argv[3]);double dtf=atof(argv[4]);int seed=atoi(argv[5]);
 double dt=dtf/ldexp(1.0,N); C u[32],k1[32],k2[32],k3[32],k4[32],t[32]; srand(seed);
 for(int n=0;n<=N;n++)u[n]=pow(2.0,-n/3.0)*cexp(I*6.2831853*rand()/RAND_MAX)*0.5;
 double Pi[32]={0},Ch[32]={0},De[32]={0},E[32]={0},S3[32]={0};long ns=0; long steps=(long)(T/dt), skip=steps/3;
 for(long it=0;it<steps;it++){
  rhs(u,k1);for(int n=0;n<=N;n++)t[n]=u[n]+.5*dt*k1[n];rhs(t,k2);for(int n=0;n<=N;n++)t[n]=u[n]+.5*dt*k2[n];
  rhs(t,k3);for(int n=0;n<=N;n++)t[n]=u[n]+dt*k3[n];rhs(t,k4);
  for(int n=0;n<=N;n++)u[n]+=dt/6*(k1[n]+2*k2[n]+2*k3[n]+k4[n]);
  if(it>skip&&it%20==0){C d[32];nl(u,d);double f=0,D=0;ns++;double D0=0;for(int n=0;n<=N;n++)D0+=ldexp(1.0,2*n)*creal(u[n]*conj(u[n]));double nu=cc*sqrt(D0)/ldexp(1.0,2*N);
   for(int n=0;n<=N;n++){double a=cabs(u[n]);E[n]+=a*a;S3[n]+=a*a*a; f+=-creal(conj(u[n])*d[n]);D+=ldexp(1.0,2*n)*a*a;
     Pi[n]+=f;Ch[n]+=nu*D;De[n]+=sqrt(D)*D/ldexp(1.0,2*n);}}
  if(!isfinite(creal(u[N]))){printf("blowup\n");return 1;}
 }
 for(int r=1;r<=8;r++)printf("r%d %.3f ",r,(Pi[N-r]+Ch[N-r])/De[N-r]); printf("| ");
 printf("self %.4f drain %.4f flux3 %.4f | E:",cc, Ch[N]/ns, Pi[2]/ns+Ch[2]/ns); for(int n=0;n<=N;n++)printf(" %.2g",E[n]/ns); printf("\n");}
