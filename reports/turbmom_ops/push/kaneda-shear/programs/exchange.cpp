// The form's exchange sum alone, fed with given energies and memories: X_k(t) = sum over trios of T int_0^t ds g_k g_q g_m(t,s) U_q(s) (U_m(s) - U_k(s)), the same sum, weights and nodes as round.cpp. For Ealhswith's split.
// usage: exchange dk N dt nt U.txt g.txt kband|lo:hi     U.txt: one line a node k = dk .. N dk, U(k,s) at s = 0, dt .. nt dt;  g.txt the same with g(k;t,s), t = nt dt
//   U = E/(4 pi k²), int E dk = (3/2) <u'^2>;  g holds viscosity (g ~ exp(-nu k² (t-s)) without exchange) and g(k;t,t) = 1;  the result holds NO viscosity: dE/dt = X part - 2 nu k² E
// prints k, dE/dt by exchange at each node, then the band's sum a component (2/3 int E dk, half weight at an edge), as round.cpp prints its band
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
using namespace std;static double nu=0;
struct Co{double T,h,S,Z1,Z2,P,D;};
static Co coef(double k,double q,double m,double w){                       // k along z, q in the xz plane, m = k + q; half traces across k
  double c=(m*m-k*k-q*q)/(2*k*q);c=min(1.,max(-1.,c));double s=sqrt(1-c*c),Q[3]={q*s,0,q*c},M[3]={q*s,0,k+q*c},K[3]={0,0,k};
  auto pr=[](const double*n,const double*v,double*o){double n2=n[0]*n[0]+n[1]*n[1]+n[2]*n[2],d=(n[0]*v[0]+n[1]*v[1]+n[2]*v[2])/n2;for(int i=0;i<3;i++)o[i]=v[i]-d*n[i];};
  double Qk[3],Mk[3],Mq[3],MQk[3],QMk[3],QMq[3];pr(Q,K,Qk);pr(M,K,Mk);pr(M,Q,Mq);pr(M,Qk,MQk);pr(Q,Mk,QMk);pr(Q,Mq,QMq);double kQk=k*Qk[2],m2=m*m,pm=(1-M[0]*M[0]/m2+1)/2,pq=(1-Q[0]*Q[0]/(q*q)+1)/2;Co o;
  double x=(m*m+q*q-k*k)/(2*m*q),y=(k*k+q*q-m*m)/(2*k*q),z=(k*k+m*m-q*q)/(2*k*m);double W=2*M_PI/k*q*m*w;
  o.T=4*M_PI*k*m*q*(m/k*(x*y+z*z*z))*w;o.h=W*2*kQk*(Q[0]*Q[0]/2)/m2;o.S=W*-nu*(m2-k*k)*(kQk*pm+MQk[0]*Q[0]/2);o.Z1=W*-nu*(q*q-k*k)*-(Qk[0]*Q[0]/2);o.Z2=W*-nu*(q*q-k*k)*-(Qk[0]*Mq[0]/2+QMq[0]*Q[0]/2);
  o.P=W*(kQk*pm+(MQk[0]+QMk[0])*Q[0]/2+Qk[0]*Mk[0]/2);o.D=W*(kQk*pm+Mk[0]*Qk[0]/2);(void)pq;return o;}
int main(int c,char**v){double dk=atof(v[1]),dt=atof(v[3]);int N=atoi(v[2]),nt=atoi(v[4]),TT=nt+1;double kb=atof(v[7]),kh=strchr(v[7],':')?atof(strchr(v[7],':')+1):1e99;vector<double> U((size_t)(N+1)*TT),g=U,X(N+1,0.);
  for(int a=0;a<2;a++){FILE*f=fopen(v[5+a],"r");if(!f){puts("NO FILE");return 2;}for(int i=1;i<=N;i++)for(int s=0;s<TT;s++)if(fscanf(f,"%lf",&(a?g:U)[(size_t)i*TT+s])!=1){puts("FILE TOO SHORT");return 2;}double x;if(fscanf(f,"%lf",&x)==1){puts("FILE TOO LONG");return 2;}fclose(f);}
  for(int i=1;i<=N;i++)if(fabs(g[(size_t)i*TT+nt]-1)>1e-9){puts("g(t,t) IS NOT 1");return 2;}
  for(double e:{kb,kh})if(e>0&&e<1e98&&fabs(e/dk-lround(e/dk))>1e-6){puts("BAND EDGE NOT ON THE NODES");return 2;}
  #pragma omp parallel for schedule(dynamic,1)
  for(int ik=1;ik<=N;ik++){double x=0;for(int iq=1;iq<=N;iq++)for(int im=max(1,abs(ik-iq));im<=min(N,ik+iq);im++){Co o=coef(ik*dk,iq*dk,im*dk,dk*dk*((im==abs(ik-iq)||im==ik+iq)?.5:1));const double*gk=&g[(size_t)ik*TT],*gq=&g[(size_t)iq*TT],*gm=&g[(size_t)im*TT],*Uk=&U[(size_t)ik*TT],*Uq=&U[(size_t)iq*TT],*Um=&U[(size_t)im*TT];double y=0;
      #pragma omp simd reduction(+:y)
      for(int s=0;s<=nt;s++)y+=(nt==0?0:(s==0||s==nt)?dt/2:dt)*gk[s]*gq[s]*gm[s]*Uq[s]*(Um[s]-Uk[s]);
      x+=o.T*y;}X[ik]=x;}
  double b=0,z=0,za=0;for(int i=1;i<=N;i++){double k=i*dk,w=4*M_PI*k*k*dk*2/3;printf("%.6g %.10e\n",k,4*M_PI*k*k*X[i]);z+=w*X[i];za+=w*fabs(X[i]);if(k>kb-1e-9&&k<kh+1e-9)b+=w*X[i]*((fabs(k-kb)<1e-9||fabs(k-kh)<1e-9)?.5:1);}
  printf("# band %s: %.10e a component; sum over all %.1e of the sum of sizes (zero for ANY U and g: no check of the input)\n",v[7],b,z/za);}
