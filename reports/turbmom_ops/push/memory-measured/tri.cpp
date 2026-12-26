// Lattice sums of Kaneda's theory on all waves |k| <= kmax of a 2 pi box. g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC
#include <cmath>
#include <vector>
#include <cstring>
#include <omp.h>
typedef long L;
extern "C" {
// M[k2][p2]: mu(k,t) = sum_p2 M U(p2) int G(p2);  average over the waves of one length (wedge 0<=x<=y<=z with multiplicity)
static int mult(int x,int y,int z){int perm=(x==y&&y==z)?1:((x==y||y==z)?3:6);int s=1;if(x)s*=2;if(y)s*=2;if(z)s*=2;return perm*s;}
void damping(int K2,double*M){int K=(int)floor(sqrt((double)K2)+1e-9);std::vector<int> W;
 for(int x=0;x<=K;x++)for(int y=x;y<=K;y++)for(int z=y;z<=K;z++){int r=x*x+y*y+z*z;if(r&&r<=K2){W.push_back(x);W.push_back(y);W.push_back(z);}}
 int n=W.size()/3;std::vector<double> c(K2+1,0.);for(int i=0;i<n;i++){int*w=&W[3*i];c[w[0]*w[0]+w[1]*w[1]+w[2]*w[2]]+=mult(w[0],w[1],w[2]);}
 #pragma omp parallel
 {std::vector<double> m((L)(K2+1)*(K2+1),0.);
 #pragma omp for schedule(dynamic,8)
 for(int i=0;i<n;i++){int*w=&W[3*i];int k2=w[0]*w[0]+w[1]*w[1]+w[2]*w[2];double f=mult(w[0],w[1],w[2])/c[k2];double*r=&m[(L)k2*(K2+1)];
  for(int x=-K;x<=K;x++)for(int y=-K;y<=K;y++)for(int z=-K;z<=K;z++){int p2=x*x+y*y+z*z;if(!p2||p2>K2)continue;
   int d=w[0]*x+w[1]*y+w[2]*z;int s2=k2+p2+2*d;if(!s2)continue;double sn=(double)k2*p2-(double)d*d;r[p2]+=f*sn*sn/((double)k2*p2*s2);}}
 #pragma omp critical
 for(L j=0;j<(L)(K2+1)*(K2+1);j++)M[j]+=m[j];}}
// G = two-time average of each wave, R = its answer to a nudge: gain has R on K, loss R on P (equal in the theory)
// tables by shell: gain[K][P][Q][t] and loss[K][P][Q][t] (source on leg P); sh[k2] = shell or -1; G[k2*nt + t]; sample: every st-th wedge wave
void tables(int K2,int ns,int nt,const int*sh,const double*U,const float*G,const float*R,double*gain,double*loss){
 int K=(int)floor(sqrt((double)K2)+1e-9);std::vector<int> W;
 for(int x=0;x<=K;x++)for(int y=x;y<=K;y++)for(int z=y;z<=K;z++){int r=x*x+y*y+z*z;if(r&&r<=K2&&sh[r]>=0){W.push_back(x);W.push_back(y);W.push_back(z);}}
 int n=W.size()/3;L sz=(L)ns*ns*ns*nt;
 #pragma omp parallel
 {std::vector<double> g(sz,0.),l(sz,0.);std::vector<float> tg(nt);
 #pragma omp for schedule(dynamic,8)
 for(int i=0;i<n;i++){double k[3]={(double)W[3*i],(double)W[3*i+1],(double)W[3*i+2]};int k2=k[0]*k[0]+k[1]*k[1]+k[2]*k[2];double mu=mult(W[3*i],W[3*i+1],W[3*i+2]);int a=sh[k2];
  const float*Gk=G+(L)k2*nt,*Rk=R+(L)k2*nt;
  for(int x=-K;x<=K;x++)for(int y=-K;y<=K;y++)for(int z=-K;z<=K;z++){int p2=x*x+y*y+z*z;if(!p2||p2>K2||sh[p2]<0)continue;
   double p[3]={(double)x,(double)y,(double)z},q[3]={-k[0]-x,-k[1]-y,-k[2]-z};int q2=q[0]*q[0]+q[1]*q[1]+q[2]*q[2];if(!q2||q2>K2||sh[q2]<0)continue;
   double nn[3]={k[1]*p[2]-k[2]*p[1],k[2]*p[0]-k[0]*p[2],k[0]*p[1]-k[1]*p[0]};double s=sqrt(nn[0]*nn[0]+nn[1]*nn[1]+nn[2]*nn[2]);if(s<1e-9)continue;for(double&v:nn)v/=s;
   // polarisations: 0 = n, 1 = n x wave/|wave|
   double e[3][2][3];const double*w[3]={k,p,q};for(int j=0;j<3;j++){double c=1/sqrt(w[j][0]*w[j][0]+w[j][1]*w[j][1]+w[j][2]*w[j][2]);
     for(int m=0;m<3;m++)e[j][0][m]=nn[m];e[j][1][0]=(nn[1]*w[j][2]-nn[2]*w[j][1])*c;e[j][1][1]=(nn[2]*w[j][0]-nn[0]*w[j][2])*c;e[j][1][2]=(nn[0]*w[j][1]-nn[1]*w[j][0])*c;}
   auto D=[](const double*A,const double*B){return A[0]*B[0]+A[1]*B[1]+A[2]*B[2];};
   double Akk=0,Akp=0;
   for(int c=0;c<8;c++){const double*A=e[0][c&1],*B=e[1][(c>>1)&1],*C=e[2][(c>>2)&1];double AB=D(A,B),BC=D(B,C),CA=D(C,A);
    double bk=.5*(D(k,B)*CA+D(k,C)*AB),bp=.5*(D(p,A)*BC+D(p,C)*AB);Akk+=bk*bk;Akp+=bk*bp;}
   double f=2*mu,ga=f*Akk*U[p2]*U[q2],lo=f*Akp*U[k2]*U[q2];const float*Gp=G+(L)p2*nt,*Gq=G+(L)q2*nt,*Rp=R+(L)p2*nt;
   L j=(((L)a*ns+sh[p2])*ns+sh[q2])*nt;double*gg=&g[j],*ll=&l[j];
   for(int t=0;t<nt;t++){gg[t]+=ga*Rk[t]*Gp[t]*Gq[t];ll[t]+=lo*Gk[t]*Rp[t]*Gq[t];}}}
 #pragma omp critical
 for(L j=0;j<sz;j++){gain[j]+=g[j];loss[j]+=l[j];}}}
// per wave of length k2: in[k2] = sum 2 Akk Up Uq theta, rate[k2] = -sum 4 Akp Uq theta; w[t] quadrature weights; at most nr waves of each length
void transfer(int K2,int nt,int nr,const double*U,const float*G,const float*w,double*in,double*rate){
 int K=(int)floor(sqrt((double)K2)+1e-9);std::vector<int> W;std::vector<int> c(K2+1,0);std::vector<double> tot(K2+1,0.);
 for(int x=0;x<=K;x++)for(int y=x;y<=K;y++)for(int z=y;z<=K;z++){int r=x*x+y*y+z*z;if(r&&r<=K2&&c[r]<nr){c[r]++;tot[r]+=mult(x,y,z);W.push_back(x);W.push_back(y);W.push_back(z);}}
 int n=W.size()/3;
 #pragma omp parallel for schedule(dynamic,4)
 for(int i=0;i<n;i++){double k[3]={(double)W[3*i],(double)W[3*i+1],(double)W[3*i+2]};int k2=k[0]*k[0]+k[1]*k[1]+k[2]*k[2];double f=2*mult(W[3*i],W[3*i+1],W[3*i+2])/tot[k2],a=0,b=0;const float*Gk=G+(L)k2*nt;
  for(int x=-K;x<=K;x++)for(int y=-K;y<=K;y++)for(int z=-K;z<=K;z++){int p2=x*x+y*y+z*z;if(!p2||p2>K2)continue;
   double p[3]={(double)x,(double)y,(double)z},q[3]={-k[0]-x,-k[1]-y,-k[2]-z};int q2=q[0]*q[0]+q[1]*q[1]+q[2]*q[2];if(!q2||q2>K2)continue;
   double nn[3]={k[1]*p[2]-k[2]*p[1],k[2]*p[0]-k[0]*p[2],k[0]*p[1]-k[1]*p[0]};double s=sqrt(nn[0]*nn[0]+nn[1]*nn[1]+nn[2]*nn[2]);if(s<1e-9)continue;for(double&v:nn)v/=s;
   double e[3][2][3];const double*v[3]={k,p,q};for(int j=0;j<3;j++){double o=1/sqrt(v[j][0]*v[j][0]+v[j][1]*v[j][1]+v[j][2]*v[j][2]);
     for(int m=0;m<3;m++)e[j][0][m]=nn[m];e[j][1][0]=(nn[1]*v[j][2]-nn[2]*v[j][1])*o;e[j][1][1]=(nn[2]*v[j][0]-nn[0]*v[j][2])*o;e[j][1][2]=(nn[0]*v[j][1]-nn[1]*v[j][0])*o;}
   auto D=[](const double*A,const double*B){return A[0]*B[0]+A[1]*B[1]+A[2]*B[2];};double Akk=0,Akp=0;
   for(int c=0;c<8;c++){const double*A=e[0][c&1],*B=e[1][(c>>1)&1],*C=e[2][(c>>2)&1];double AB=D(A,B),BC=D(B,C),CA=D(C,A);double bk=.5*(D(k,B)*CA+D(k,C)*AB),bp=.5*(D(p,A)*BC+D(p,C)*AB);Akk+=bk*bk;Akp+=bk*bp;}
   const float*Gp=G+(L)p2*nt,*Gq=G+(L)q2*nt;float th=0;for(int t=0;t<nt;t++)th+=w[t]*Gk[t]*Gp[t]*Gq[t];
   a+=Akk*U[p2]*U[q2]*th;b-=2*Akp*U[q2]*th;}
  #pragma omp critical
  {in[k2]+=f*a;rate[k2]+=f*b;}}}
}
