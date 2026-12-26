// Sums of form 1c (no cap) on the waves of the box, no roundness assumed. g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC
#include <cmath>
#include <vector>
#include <cstring>
typedef long L;typedef float F;
extern "C" {
// h_k = 2 sum_p (k.B_p.k) p p^T/|k+p|^2 for the nk waves ks; B sym: aa bb cc ab ac bc
void hsum(int nk,const F*ks,int n,const F*p,const F*B,double*out){
 #pragma omp parallel for schedule(static)
 for(int i=0;i<nk;i++){F a=ks[3*i],b=ks[3*i+1],c=ks[3*i+2];const F*x=p,*y=p+n,*z=p+2*(L)n;const F*B0=B,*B1=B+n,*B2=B+2*(L)n,*B3=B+3*(L)n,*B4=B+4*(L)n,*B5=B+5*(L)n;
  double o[6]={0,0,0,0,0,0};
  for(int s=0;s<n;s+=2048){int e=s+2048<n?s+2048:n;F o0=0,o1=0,o2=0,o3=0,o4=0,o5=0;
   #pragma omp simd reduction(+:o0,o1,o2,o3,o4,o5)
   for(int j=s;j<e;j++){F u=a+x[j],v=b+y[j],w=c+z[j],r=u*u+v*v+w*w;F f=a*a*B0[j]+b*b*B1[j]+c*c*B2[j]+2*(a*b*B3[j]+a*c*B4[j]+b*c*B5[j]);
    f=r>1e-3f?f/(r>1e-3f?r:1.f):0.f;F X=f*x[j],Y=f*y[j];o0+=X*x[j];o1+=Y*y[j];o2+=f*z[j]*z[j];o3+=X*y[j];o4+=X*z[j];o5+=Y*z[j];}
   o[0]+=o0;o[1]+=o1;o[2]+=o2;o[3]+=o3;o[4]+=o4;o[5]+=o5;}
  for(int m=0;m<6;m++)out[6*(L)i+m]=2*o[m];}}
static inline void proj(const F*k,F P[3][3]){F s=k[0]*k[0]+k[1]*k[1]+k[2]*k[2];for(int i=0;i<3;i++)for(int j=0;j<3;j++)P[i][j]=(i==j)-k[i]*k[j]/s;}
// coupling tensor of leg k (first index) with x (second) and y (third), each made perpendicular
static inline void coup(const F*k,const F Pk[3][3],const F Px[3][3],const F Py[3][3],F o[3][3][3]){F kx[3],ky[3],A[3][3],C[3][3];
 for(int i=0;i<3;i++){kx[i]=k[0]*Px[0][i]+k[1]*Px[1][i]+k[2]*Px[2][i];ky[i]=k[0]*Py[0][i]+k[1]*Py[1][i]+k[2]*Py[2][i];}
 for(int i=0;i<3;i++)for(int j=0;j<3;j++){A[i][j]=Pk[i][0]*Py[0][j]+Pk[i][1]*Py[1][j]+Pk[i][2]*Py[2][j];C[i][j]=Pk[i][0]*Px[0][j]+Pk[i][1]*Px[1][j]+Pk[i][2]*Px[2][j];}
 for(int a=0;a<3;a++)for(int b=0;b<3;b++)for(int c=0;c<3;c++)o[a][b][c]=.5f*(kx[b]*A[a][c]+ky[c]*C[a][b]);}
// answer of the class to its signed nudge: lab = integer labels, id = index of a label, cls = bit mask of the wave, k0 = labels as numbers, kt[t] present waves, G[t][wave][9], U energies.
// legs: out wave has bit OUT; pairs (P,Q) with bits (LP,LQ), ordered. w[t] unused; out: [t][3] trace, w*trace, ab+ba
void trio(int n,const int*lab,int M,const int*id,const int*cls,int no,const int*outs,const F*mult,int LP,int LQ,int nt,const F*kt,const F*G,const double*U,int ax,int bx,double*out){
 int W=2*M+1;
 #pragma omp parallel
 {std::vector<double> o(3*nt,0.);
 #pragma omp for schedule(dynamic,8)
 for(int io=0;io<no;io++){int i=outs[io];const int*a=lab+3*i;F k[3]={(F)a[0],(F)a[1],(F)a[2]},Pk[3][3];proj(k,Pk);double wd=2.*a[ax]*a[bx]/(k[0]*k[0]+k[1]*k[1]+k[2]*k[2]);
  for(int j=0;j<n;j++){if(!(cls[j]&LP))continue;const int*b=lab+3*j;int c[3]={-a[0]-b[0],-a[1]-b[1],-a[2]-b[2]};if(abs(c[0])>M||abs(c[1])>M||abs(c[2])>M)continue;
   int q=id[((c[0]+M)*(L)W+c[1]+M)*W+c[2]+M];if(q<0||!(cls[q]&LQ))continue;
   F p[3]={(F)b[0],(F)b[1],(F)b[2]},r[3]={(F)c[0],(F)c[1],(F)c[2]},Pp[3][3],Pq[3][3];proj(p,Pp);proj(r,Pq);
   F s[3][3][3],bk[3][3][3],bp[3][3][3],bq[3][3][3];coup(k,Pk,Pp,Pq,bk);coup(p,Pp,Pk,Pq,bp);coup(r,Pq,Pk,Pp,bq);
   F f1=U[j]*U[q],f2=U[i]*U[q],f3=U[i]*U[j];for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)s[x][y][z]=f1*bk[x][y][z]+f2*bp[y][x][z]+f3*bq[z][x][y];
   for(int t=0;t<nt;t++){const F*g=G+(L)t*n*9,*gk=g+9*(L)i,*gp=g+9*(L)j,*gq=g+9*(L)q,*K=kt+3*((L)t*n+i);F Pt[3][3];proj(K,Pt);
    F u[3][3][3],v[3][3][3];
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)u[x][y][z]=gq[3*z]*s[x][y][0]+gq[3*z+1]*s[x][y][1]+gq[3*z+2]*s[x][y][2];
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)v[x][y][z]=gp[3*y]*u[x][0][z]+gp[3*y+1]*u[x][1][z]+gp[3*y+2]*u[x][2][z];
    for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)u[x][y][z]=gk[3*x]*v[0][y][z]+gk[3*x+1]*v[1][y][z]+gk[3*x+2]*v[2][y][z];
    F Z[3][3],Y[3][3];for(int x=0;x<3;x++)for(int d=0;d<3;d++){F e=0;for(int m=0;m<3;m++)e+=K[m]*(u[x][m][d]+u[x][d][m]);Z[x][d]=.5f*e;}
    for(int x=0;x<3;x++)for(int d=0;d<3;d++)Y[x][d]=Pt[d][0]*Z[x][0]+Pt[d][1]*Z[x][1]+Pt[d][2]*Z[x][2];
    double tr=2*mult[io]*(Y[0][0]+Y[1][1]+Y[2][2]);o[3*t]+=tr;o[3*t+1]+=wd*tr;o[3*t+2]+=2*mult[io]*(Y[ax][bx]+Y[bx][ax]);}}}
 #pragma omp critical
 for(int t=0;t<3*nt;t++)out[t]+=o[t];}}
}
