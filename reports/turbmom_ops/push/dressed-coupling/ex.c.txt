/* exact draws, complex half-plane swirls (Alberada's ex.c; added: third moments of each wave trio, saved state per batch).
   args: in h burn run nbatch seed every out start_amp maxbatch_this_call
   out: per batch R[k][a][b]=<u_a u_b*>, W[k][a][b]=<n_a u_b*> (re,im), <|n_a|^2>, X[t][a][b][c]=<u1a u2b u3c> (re,im) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <unistd.h>
#define LN 16
typedef double V[LN] __attribute__((aligned(64)));
typedef struct{V r,i;}Z;
static int M,nL,nE,nT,*li,*ei,*tr;static double*lv,*ev,*q;static uint64_t s0[LN],s1[LN];
static void uni(double*r){for(int l=0;l<LN;l++){uint64_t a=s0[l],b=s1[l];s0[l]=b;a^=a<<23;s1[l]=a^b^(a>>17)^(b>>26);r[l]=((s1[l]+b)>>12)*0x1.0p-52+0x1.0p-53;}}
static void nor(double*a,double*b){V u,v;uni(u);uni(v);for(int l=0;l<LN;l++){double r=sqrt(-2*log(u[l])),t=6.283185307179586*v[l];a[l]=r*cos(t);b[l]=r*sin(t);}}
static void full(const Z*x,Z*X){for(int i=0;i<M;i++)for(int l=0;l<LN;l++){X[i].r[l]=X[M+i].r[l]=x[i].r[l];X[i].i[l]=x[i].i[l];X[M+i].i[l]=-x[i].i[l];}}
static Z*X;
static void nl(const Z*x,Z*o){full(x,X);memset(o,0,M*sizeof(Z));for(int e=0;e<nE;e++){double c=ev[2*e],d=ev[2*e+1];Z*y=o+ei[3*e];const Z*a=X+ei[3*e+1],*b=X+ei[3*e+2];
 for(int l=0;l<LN;l++){double pr=a->r[l]*b->r[l]-a->i[l]*b->i[l],pi=a->r[l]*b->i[l]+a->i[l]*b->r[l];y->r[l]+=c*pr-d*pi;y->i[l]+=c*pi+d*pr;}}}
static void rhs(const Z*x,Z*o){nl(x,o);for(int e=0;e<nL;e++){double c=lv[2*e],d=lv[2*e+1];Z*y=o+li[2*e];const Z*a=x+li[2*e+1];for(int l=0;l<LN;l++){y->r[l]+=c*a->r[l]-d*a->i[l];y->i[l]+=c*a->i[l]+d*a->r[l];}}}
int main(int c,char**v){if(c<11)return 9;FILE*f=fopen(v[1],"rb");if(!f)return 1;double h=atof(v[2]);long burn=llround(atof(v[3])/h),run=llround(atof(v[4])/h);int nb=atoi(v[5]);uint64_t sd=atol(v[6]);
 int every=atoi(v[7]);double amp=atof(v[9]);int maxb=atoi(v[10]);int hd[3];
 if(fread(hd,4,3,f)!=3)return 1;M=hd[0];nL=hd[1];nE=hd[2];li=malloc(8*nL);lv=malloc(16*nL);ei=malloc(12L*nE);ev=malloc(16L*nE);q=malloc(8*M);
 if(fread(li,8,nL,f)!=nL||fread(lv,16,nL,f)!=nL||fread(ei,12,nE,f)!=nE||fread(ev,16,nE,f)!=nE||fread(q,8,M,f)!=M)return 2;
 if(fread(&nT,4,1,f)!=1)return 2;tr=malloc(12L*nT);if(fread(tr,12,nT,f)!=nT)return 2;fclose(f);
 int B=M/3;long rec=(long)B*36+M+54L*nT;long per=run/nb;
 #define AL(p,n) Z*p=aligned_alloc(64,(n)*sizeof(Z));
 AL(x,M)AL(k1,M)AL(k2,M)AL(k3,M)AL(k4,M)AL(y,M) X=aligned_alloc(64,2*M*sizeof(Z));
 char st[4096],tmp[4200];snprintf(st,sizeof st,"%s.state",v[8]);snprintf(tmp,sizeof tmp,"%s.tmp",st);
 long done=0;FILE*g=fopen(st,"rb");
 if(g){if(fread(&done,8,1,g)!=1||fread(x,sizeof(Z),M,g)!=M||fread(s0,8,LN,g)!=LN||fread(s1,8,LN,g)!=LN)return 3;fclose(g);
   if(truncate(v[8],done*rec*8))return 4;}
 else{uint64_t z=sd*0x9E3779B97F4A7C15ULL+12345;for(int l=0;l<LN;l++)for(int k=0;k<2;k++){z+=0x9E3779B97F4A7C15ULL;uint64_t y=z;y=(y^(y>>30))*0xBF58476D1CE4E5B9ULL;y=(y^(y>>27))*0x94D049BB133111EBULL;y^=y>>31;if(k)s1[l]=y;else s0[l]=y;}
   for(int i=0;i<M;i++){nor(x[i].r,x[i].i);for(int l=0;l<LN;l++){x[i].r[l]*=amp;x[i].i[l]*=amp;}}
   fclose(fopen(v[8],"wb"));}
 double*m=calloc(rec,8);long cnt=0;long s=done?done*per:-burn;int made=0;
 for(;s<per*nb&&made<maxb;s++){
  #define NOISE for(int i=0;i<M;i++)if(q[i]>0){V a,b;nor(a,b);double u=sqrt(q[i]*h/4);for(int l=0;l<LN;l++){x[i].r[l]+=u*a[l];x[i].i[l]+=u*b[l];}}
  #define FE for(int i=0;i<M;i++)for(int l=0;l<LN;l++)
  NOISE rhs(x,k1);FE{y[i].r[l]=x[i].r[l]+h/2*k1[i].r[l];y[i].i[l]=x[i].i[l]+h/2*k1[i].i[l];}rhs(y,k2);FE{y[i].r[l]=x[i].r[l]+h/2*k2[i].r[l];y[i].i[l]=x[i].i[l]+h/2*k2[i].i[l];}
  rhs(y,k3);FE{y[i].r[l]=x[i].r[l]+h*k3[i].r[l];y[i].i[l]=x[i].i[l]+h*k3[i].i[l];}rhs(y,k4);FE{x[i].r[l]+=h/6*(k1[i].r[l]+2*k2[i].r[l]+2*k3[i].r[l]+k4[i].r[l]);x[i].i[l]+=h/6*(k1[i].i[l]+2*k2[i].i[l]+2*k3[i].i[l]+k4[i].i[l]);} NOISE
  if(s>=0){
   if(s%every==0){nl(x,k1);full(x,X);cnt++;
    for(int k=0;k<B;k++)for(int a=0;a<3;a++)for(int b=0;b<3;b++){Z*p=x+3*k+a,*r=x+3*k+b,*w=k1+3*k+a;double t[4]={0};for(int l=0;l<LN;l++){t[0]+=p->r[l]*r->r[l]+p->i[l]*r->i[l];t[1]+=p->i[l]*r->r[l]-p->r[l]*r->i[l];t[2]+=w->r[l]*r->r[l]+w->i[l]*r->i[l];t[3]+=w->i[l]*r->r[l]-w->r[l]*r->i[l];}for(int j=0;j<4;j++)m[(k*9+a*3+b)*4+j]+=t[j];}
    for(int i=0;i<M;i++){double t=0;for(int l=0;l<LN;l++)t+=k1[i].r[l]*k1[i].r[l]+k1[i].i[l]*k1[i].i[l];m[B*36+i]+=t;}
    double*mx=m+B*36+M;
    for(int t=0;t<nT;t++){const Z*p=X+3*tr[3*t],*r=X+3*tr[3*t+1],*w=X+3*tr[3*t+2];
     for(int a=0;a<3;a++)for(int b=0;b<3;b++){V ar,ai;for(int l=0;l<LN;l++){ar[l]=p[a].r[l]*r[b].r[l]-p[a].i[l]*r[b].i[l];ai[l]=p[a].r[l]*r[b].i[l]+p[a].i[l]*r[b].r[l];}
      for(int cc=0;cc<3;cc++){double sr=0,si=0;for(int l=0;l<LN;l++){sr+=ar[l]*w[cc].r[l]-ai[l]*w[cc].i[l];si+=ar[l]*w[cc].i[l]+ai[l]*w[cc].r[l];}mx[0]+=sr;mx[1]+=si;mx+=2;}}}
   }
   if((s+1)%per==0){for(long i=0;i<rec;i++)m[i]/=(double)cnt*LN;FILE*o=fopen(v[8],"ab");fwrite(m,8,rec,o);fclose(o);memset(m,0,8*rec);cnt=0;done++;made++;
     g=fopen(tmp,"wb");fwrite(&done,8,1,g);fwrite(x,sizeof(Z),M,g);fwrite(s0,8,LN,g);fwrite(s1,8,LN,g);fclose(g);rename(tmp,st);}}
 }
 printf("batches %ld of %d\n",done,nb);return 0;}
