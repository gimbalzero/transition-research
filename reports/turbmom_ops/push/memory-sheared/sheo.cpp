// Sums of form 1c (no cap) on the waves of the box, no roundness assumed. g++ -O3 -march=native -ffast-math -fopenmp -shared -fPIC
#include <cmath>
#include <vector>
#include <cstring>
#include <cstdlib>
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
// exchange X_k (3x3, dR/dt of 1c) for no waves outs at one moment, split in gain (no R_k in the source) and loss; ages m = 0..nt-1 with weights w.
// G[m][wave][9]: from birth m to now; R[m][wave][9] at birth; lab waves kb[m][wave][3] at birth; know[wave][3] now. Partners: all waves of the box.
void exch(int n,const int*lab,int M,const int*id,int no,const int*outs,int nt,const F*w,const F*know,const F*kb,const F*G,const F*R,double*out){
 int W=2*M+1;
 #pragma omp parallel for schedule(dynamic,1)
 for(int io=0;io<no;io++){int i=outs[io];const int*a=lab+3*i;double o[2][3][3];memset(o,0,sizeof o);const F*K=know+3*(L)i;F Pt[3][3];proj(K,Pt);
  for(int j=0;j<n;j++){const int*b=lab+3*j;int c[3]={-a[0]-b[0],-a[1]-b[1],-a[2]-b[2]};if(abs(c[0])>M||abs(c[1])>M||abs(c[2])>M)continue;
   int q=id[((c[0]+M)*(L)W+c[1]+M)*W+c[2]+M];if(q<0||q<j)continue;F sym=q==j?1.f:2.f;
   F T[2][3][3][3];memset(T,0,sizeof T);
   for(int m=0;m<nt;m++){const F*kk=kb+3*((L)m*n);const F*k=kk+3*(L)i,*p=kk+3*(L)j,*r=kk+3*(L)q;F I[3][3]={{1,0,0},{0,1,0},{0,0,1}};
    const F*Rk=R+9*((L)m*n+i),*Rp=R+9*((L)m*n+j),*Rq=R+9*((L)m*n+q),*gk=G+9*((L)m*n+i),*gp=G+9*((L)m*n+j),*gq=G+9*((L)m*n+q);
    F Pk[3][3],Pp[3][3],Pq[3][3];proj(k,Pk);proj(p,Pp);proj(r,Pq);
    // S^k_abc = (b_k)_ade Rp_bd Rq_ce with (b_k)_ade = (1/2)[k_d Pk_ae + k_e Pk_ad]
    auto mv=[](const F*A,const F*v,F*x){for(int s=0;s<3;s++)x[s]=A[3*s]*v[0]+A[3*s+1]*v[1]+A[3*s+2]*v[2];};
    auto mm=[](const F*A,const F B[3][3],F C[3][3]){for(int s=0;s<3;s++)for(int t=0;t<3;t++)C[s][t]=A[3*s]*B[0][t]+A[3*s+1]*B[1][t]+A[3*s+2]*B[2][t];};
    F s0[3][3][3],s1[3][3][3];
    {F x[3],y[3],C[3][3],D[3][3];mv(Rp,k,x);mv(Rq,k,y);mm(Rq,Pk,C);mm(Rp,Pk,D);for(int A=0;A<3;A++)for(int B=0;B<3;B++)for(int Z=0;Z<3;Z++)s0[A][B][Z]=.5f*(x[B]*C[Z][A]+y[Z]*D[B][A]);}
    {F x[3],y[3],C[3][3],D[3][3];mv(Rk,p,x);mv(Rq,p,y);mm(Rq,Pp,C);mm(Rk,Pp,D);for(int A=0;A<3;A++)for(int B=0;B<3;B++)for(int Z=0;Z<3;Z++)s1[A][B][Z]=.5f*(x[A]*C[Z][B]+y[Z]*D[A][B]);}
    {F x[3],y[3],C[3][3],D[3][3];mv(Rk,r,x);mv(Rp,r,y);mm(Rp,Pq,C);mm(Rk,Pq,D);for(int A=0;A<3;A++)for(int B=0;B<3;B++)for(int Z=0;Z<3;Z++)s1[A][B][Z]+=.5f*(x[A]*C[B][Z]+y[B]*D[A][Z]);}
    for(int h=0;h<2;h++){F(*s)[3][3]=h?s1:s0;F u[3][3][3],v[3][3][3];
     for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)u[x][y][z]=gq[3*z]*s[x][y][0]+gq[3*z+1]*s[x][y][1]+gq[3*z+2]*s[x][y][2];
     for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)v[x][y][z]=gp[3*y]*u[x][0][z]+gp[3*y+1]*u[x][1][z]+gp[3*y+2]*u[x][2][z];
     for(int x=0;x<3;x++)for(int y=0;y<3;y++)for(int z=0;z<3;z++)T[h][x][y][z]+=w[m]*(gk[3*x]*v[0][y][z]+gk[3*x+1]*v[1][y][z]+gk[3*x+2]*v[2][y][z]);}}
   for(int h=0;h<2;h++){F Z[3][3];for(int x=0;x<3;x++)for(int d=0;d<3;d++){F e=0;for(int m=0;m<3;m++)e+=K[m]*(T[h][x][m][d]+T[h][x][d][m]);Z[x][d]=.5f*e;}
    for(int x=0;x<3;x++)for(int d=0;d<3;d++)o[h][x][d]+=sym*(Pt[d][0]*Z[x][0]+Pt[d][1]*Z[x][1]+Pt[d][2]*Z[x][2]);}}
  for(int h=0;h<2;h++)for(int x=0;x<3;x++)for(int d=0;d<3;d++)out[18*(L)io+9*h+3*x+d]=2*(o[h][x][d]+o[h][d][x]);}}
// fifth-order B-spline values of nf fields g[f][z][y][x] (N^3, periodic, coefficients already prefiltered) at np points c[3][np] = (z,y,x) in grid units
void spline5(int nf,int N,const F*g,int np,const double*c,double*out){
 auto wt=[](double f,F*w){double d=f;for(int i=0;i<6;i++){double x=fabs(d+2-i),r;if(x<1)r=11./20+x*x*(-.5+x*x*(.25-x/12));else if(x<2)r=17./40+x*(5./8+x*(-7./4+x*(5./4+x*(-3./8+x/24))));else if(x<3){double y=3-x;r=y*y*y*y*y/120;}else r=0;w[i]=r;}};
 // nf <= 16; fields interleaved so that one point is one vector
 F*t=(F*)aligned_alloc(64,(L)N*N*N*16*sizeof(F));L n3=(L)N*N*N;for(L s=0;s<n3;s+=4096){L e=s+4096<n3?s+4096:n3;for(int f=0;f<16;f++){const F*h=g+f*n3;if(f<nf)for(L x=s;x<e;x++)t[16*x+f]=h[x];else for(L x=s;x<e;x++)t[16*x+f]=0;}}
 for(int p=0;p<np;p++){F w[3][6];int id[3][6];for(int a=0;a<3;a++){double v=c[a*(L)np+p];int b=(int)floor(v);wt(v-b,w[a]);for(int i=0;i<6;i++)id[a][i]=((b-2+i)%N+N)%N;}
  alignas(64) F s[16]={0};
  for(int i=0;i<6;i++)for(int j=0;j<6;j++){F wy=w[0][i]*w[1][j];const F*r=t+(((L)id[0][i]*N+id[1][j])*N)*16;for(int k=0;k<6;k++){const F*q=r+16*id[2][k];F ww=wy*w[2][k];
   #pragma omp simd
   for(int f=0;f<16;f++)s[f]+=ww*q[f];}}
  for(int f=0;f<nf;f++)out[f*(L)np+p]=s[f];}
 free(t);}
}
