/* Exact small answer b in a given random flow v on uniform gradient A, one draw. Written from plan.md section 1 (Gislind).
   Coordinates xi moving with U: x = F(t) xi, box waves n integer, physical wave K = F^-T n.
     db/dt  = -A b + 2K(K.Ab)/K^2 - nu K^2 b + P[ v x curl b + b x curl v ]
     dD/dt  = F^-1 b + curl_xi( w x D ),   w = F^-1 v,  D = F^-1 (shift of the path by the nudge), as a field at the present place
     dph/dt = -div_xi( w ph ),             ph = exp(-i n0.a), a = place at birth
   reading  = < ph ( b + D.grad_xi v ) >   (projection on k(t) done outside).   Waves |n_i|<=K kept; v lies on |n_i|<=2, so 2K+2<N has no aliasing.
   mode 1: v itself is a full field, dv/dt = its own full equation, rescaled every step to a given energy (control C2). */
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef double R;
#define AL(n) ((R*)aligned_alloc(64,(((n)*sizeof(R)+63)/64)*64))
static __thread int N,N3,Kc; static __thread R *twr,*twi,*wr,*wi,*tr_,*ti_;
static void setup(int n){ if(N==n) return; N=n;N3=n*n*n; twr=AL(n);twi=AL(n);wr=AL(N3);wi=AL(N3);tr_=AL(n*n);ti_=AL(n*n);
  for(int i=0;i<n;i++){twr[i]=cos(2*M_PI*i/n);twi[i]=sin(2*M_PI*i/n);} }
/* Stockham, n points, M transforms side by side; sg=-1 forward, +1 back; result returned in x */
static void fft(int M,int sg,R*restrict xr,R*restrict xi,R*restrict yr,R*restrict yi){
  int n=N,s=M; R*ar=xr,*ai=xi,*br=yr,*bi=yi;
  while(n>1){ int p=(n%4==0)?4:(n%3==0)?3:2, m=n/p, ts=N/n;
    for(int q=0;q<m;q++){
      if(p==4){ R c1=twr[q*ts],s1=sg*twi[q*ts],c2=twr[2*q*ts%N],s2=sg*twi[2*q*ts%N],c3=twr[3*q*ts%N],s3=sg*twi[3*q*ts%N];
        R*a0=ar+s*q,*a1=a0+s*m,*a2=a1+s*m,*a3=a2+s*m,*e0=ai+s*q,*e1=e0+s*m,*e2=e1+s*m,*e3=e2+s*m;
        R*o0=br+s*4*q,*o1=o0+s,*o2=o1+s,*o3=o2+s,*u0=bi+s*4*q,*u1=u0+s,*u2=u1+s,*u3=u2+s;
        #pragma GCC ivdep
        for(int i=0;i<s;i++){ R pr=a0[i]+a2[i],pi=e0[i]+e2[i],mr=a0[i]-a2[i],mi=e0[i]-e2[i],qr=a1[i]+a3[i],qi=e1[i]+e3[i],dr=a1[i]-a3[i],di=e1[i]-e3[i];
          R jr=-sg*di,ji=sg*dr; o0[i]=pr+qr;u0[i]=pi+qi; R x=mr+jr,y=mi+ji; o1[i]=x*c1-y*s1;u1[i]=x*s1+y*c1;
          x=pr-qr;y=pi-qi; o2[i]=x*c2-y*s2;u2[i]=x*s2+y*c2; x=mr-jr;y=mi-ji; o3[i]=x*c3-y*s3;u3[i]=x*s3+y*c3; } }
      else if(p==3){ R c1=twr[q*ts],s1=sg*twi[q*ts],c2=twr[2*q*ts%N],s2=sg*twi[2*q*ts%N],h=sg*sqrt(3.)/2;
        R*a0=ar+s*q,*a1=a0+s*m,*a2=a1+s*m,*e0=ai+s*q,*e1=e0+s*m,*e2=e1+s*m,*o0=br+s*3*q,*o1=o0+s,*o2=o1+s,*u0=bi+s*3*q,*u1=u0+s,*u2=u1+s;
        #pragma GCC ivdep
        for(int i=0;i<s;i++){ R pr=a1[i]+a2[i],pi=e1[i]+e2[i],dr=a1[i]-a2[i],di=e1[i]-e2[i]; o0[i]=a0[i]+pr;u0[i]=e0[i]+pi;
          R mr=a0[i]-.5*pr,mi=e0[i]-.5*pi,jr=-h*di,ji=h*dr,x=mr+jr,y=mi+ji; o1[i]=x*c1-y*s1;u1[i]=x*s1+y*c1; x=mr-jr;y=mi-ji; o2[i]=x*c2-y*s2;u2[i]=x*s2+y*c2; } }
      else { R c1=twr[q*ts],s1=sg*twi[q*ts]; R*a0=ar+s*q,*a1=a0+s*m,*e0=ai+s*q,*e1=e0+s*m,*o0=br+s*2*q,*o1=o0+s,*u0=bi+s*2*q,*u1=u0+s;
        #pragma GCC ivdep
        for(int i=0;i<s;i++){ R x=a0[i]-a1[i],y=e0[i]-e1[i]; o0[i]=a0[i]+a1[i];u0[i]=e0[i]+e1[i]; o1[i]=x*c1-y*s1;u1[i]=x*s1+y*c1; } } }
    R*t=ar;ar=br;br=t; t=ai;ai=bi;bi=t; n=m; s*=p; }
  if(ar!=xr){ memcpy(xr,ar,sizeof(R)*N*M); memcpy(xi,ai,sizeof(R)*N*M);} }
static void fft3(int sg,R*r,R*i){ int n=N,n2=n*n; fft(n2,sg,r,i,wr,wi);
  for(int a=0;a<n;a++){ R*x=r+a*n2,*y=i+a*n2; fft(n,sg,x,y,wr,wi);
    for(int b=0;b<n;b++)for(int c=0;c<n;c++){tr_[c*n+b]=x[b*n+c];ti_[c*n+b]=y[b*n+c];}
    fft(n,sg,tr_,ti_,wr,wi);
    for(int b=0;b<n;b++)for(int c=0;c<n;c++){x[b*n+c]=tr_[c*n+b];y[b*n+c]=ti_[c*n+b];} }
  if(sg<0){R f=1./N3; for(int j=0;j<N3;j++){r[j]*=f;i[j]*=f;}} }
void test_fft(int n,int sg,R*r,R*i){ setup(n); fft3(sg,r,i); }

typedef struct { R*r,*i; } C;
static C cal(void){ C c={AL(N3),AL(N3)}; memset(c.r,0,sizeof(R)*N3);memset(c.i,0,sizeof(R)*N3);return c; }
static void cfree(C c){free(c.r);free(c.i);}
static int *nx,*ny,*nz; static __thread int *lst,nl;           /* kept waves */
#define WAV(j) R n0=((j)/(N*N)),n1=((j)/N)%N,n2=(j)%N; n0-=N*(n0>N/2);n1-=N*(n1>N/2);n2-=N*(n2>N/2);
static void Kof(const R*Fi,int j,R*k){ WAV(j) for(int a=0;a<3;a++) k[a]=Fi[a]*n0+Fi[3+a]*n1+Fi[6+a]*n2; } /* K_a = n_b Fi_ba */
static void nof(int j,R*k){ WAV(j) k[0]=n0;k[1]=n1;k[2]=n2; }

/* state: per nudge 6 fields (b,D); then ph; then (mode 1) v.  Fi: F^-1 at quarter steps, vq: partner amplitudes at half steps (given mode) */
typedef struct { int nn,mode,np; const R*A; const int*qn; R nu; } Par;
typedef struct { C v[3],o[3],w[3]; } VG;     /* v, curl v, w on the grid */
static void vgrid(const Par*p,const R*Fi,const R*vq,const C*vs,VG*g){
  for(int a=0;a<3;a++){ memset(g->v[a].r,0,sizeof(R)*N3);memset(g->v[a].i,0,sizeof(R)*N3);memset(g->o[a].r,0,sizeof(R)*N3);memset(g->o[a].i,0,sizeof(R)*N3); }
  int cnt=p->mode?nl:p->np;
  for(int q=0;q<cnt;q++){ int j; R V[6],k[3];
    if(p->mode){ j=lst[q]; for(int a=0;a<3;a++){V[a]=vs[a].r[j];V[3+a]=vs[a].i[j];} }
    else { const int*n=p->qn+3*q; j=((n[0]+N)%N)*N*N+((n[1]+N)%N)*N+(n[2]+N)%N; for(int a=0;a<6;a++)V[a]=vq[6*q+a]; }
    Kof(Fi,j,k);
    for(int a=0;a<3;a++){ int b=(a+1)%3,c=(a+2)%3; g->v[a].r[j]+=V[a]; g->v[a].i[j]+=V[3+a];
      g->o[a].r[j]+=-(k[b]*V[3+c]-k[c]*V[3+b]); g->o[a].i[j]+=k[b]*V[c]-k[c]*V[b]; } }
  /* v and curl v are real: pack two in one transform */
  for(int a=0;a<3;a++){ R*r=g->v[a].r,*i=g->v[a].i,*s=g->o[a].r,*t=g->o[a].i; for(int j=0;j<N3;j++){R x=r[j]-t[j],y=i[j]+s[j];r[j]=x;i[j]=y;}
    fft3(1,r,i); memcpy(s,i,sizeof(R)*N3); }
  for(int a=0;a<3;a++) for(int j=0;j<N3;j++) g->w[a].r[j]=Fi[3*a]*g->v[0].r[j]+Fi[3*a+1]*g->v[1].r[j]+Fi[3*a+2]*g->v[2].r[j]; }
static void cross(const C*re,const C*z,C*o,int add,int neg){ /* real field x complex field; neg: -(re x z)*/ R f=neg?-1:1;
  for(int a=0;a<3;a++){int b=(a+1)%3,c=(a+2)%3; R*p=re[b].r,*q=re[c].r,*zr=z[c].r,*yr=z[b].r,*zi=z[c].i,*yi=z[b].i,*u=o[a].r,*v=o[a].i;
    if(add) for(int j=0;j<N3;j++){u[j]+=f*(p[j]*zr[j]-q[j]*yr[j]);v[j]+=f*(p[j]*zi[j]-q[j]*yi[j]);}
    else for(int j=0;j<N3;j++){u[j]=f*(p[j]*zr[j]-q[j]*yr[j]);v[j]=f*(p[j]*zi[j]-q[j]*yi[j]);} } }
static void curlhat(const C*s,const R*Fi,C*o,int box){ for(int a=0;a<3;a++){memset(o[a].r,0,sizeof(R)*N3);memset(o[a].i,0,sizeof(R)*N3);}
  for(int l=0;l<nl;l++){int j=lst[l];R k[3]; if(box)nof(j,k);else Kof(Fi,j,k); for(int a=0;a<3;a++){int b=(a+1)%3,c=(a+2)%3;
    o[a].r[j]=-(k[b]*s[c].i[j]-k[c]*s[b].i[j]);o[a].i[j]=k[b]*s[c].r[j]-k[c]*s[b].r[j];}} }
static void tog(const C*s,C*o,int m){ for(int a=0;a<m;a++){memcpy(o[a].r,s[a].r,sizeof(R)*N3);memcpy(o[a].i,s[a].i,sizeof(R)*N3);fft3(1,o[a].r,o[a].i);} }
static void linproj(const Par*p,const R*Fi,const C*b,const C*nl_,C*d){ const R*A=p->A;     /* d = linear part of b + P nl */
  for(int l=0;l<nl;l++){int j=lst[l];R k[3];Kof(Fi,j,k);R k2=k[0]*k[0]+k[1]*k[1]+k[2]*k[2]; if(j==0)continue;
    for(int c=0;c<2;c++){ R x[3],y[3],f[3],s=0; for(int a=0;a<3;a++){x[a]=c?b[a].i[j]:b[a].r[j];f[a]=c?nl_[a].i[j]:nl_[a].r[j];}
      for(int a=0;a<3;a++){y[a]=A[3*a]*x[0]+A[3*a+1]*x[1]+A[3*a+2]*x[2]; s+=k[a]*(2*y[a]-f[a]);} s/=k2;
      for(int a=0;a<3;a++){R u=-y[a]+f[a]+k[a]*s; if(c)d[a].i[j]=u;else d[a].r[j]=u;} } } }
static void rhs(const Par*p,const R*Fi,const R*vq,C*S,C*D,VG*g,C*t){ int nn=p->nn; C*vs=S+6*nn+1; vgrid(p,Fi,vq,vs,g);
  for(int f=0;f<nn;f++){ C*b=S+6*f,*d=b+3,*B=t,*O=t+3,*Q=t+6;
    tog(b,B,3); curlhat(b,Fi,O,0); for(int a=0;a<3;a++)fft3(1,O[a].r,O[a].i);
    cross(g->v,O,Q,0,0); cross(g->o,B,Q,1,1);                      /* v x curl b + b x curl v */
    for(int a=0;a<3;a++)fft3(-1,Q[a].r,Q[a].i); linproj(p,Fi,b,Q,D+6*f);
    tog(d,B,3); cross(g->w,B,Q,0,0); for(int a=0;a<3;a++)fft3(-1,Q[a].r,Q[a].i); curlhat(Q,Fi,O,1);
    for(int a=0;a<3;a++)for(int l=0;l<nl;l++){int j=lst[l]; D[6*f+3+a].r[j]=O[a].r[j]+Fi[3*a]*b[0].r[j]+Fi[3*a+1]*b[1].r[j]+Fi[3*a+2]*b[2].r[j];
      D[6*f+3+a].i[j]=O[a].i[j]+Fi[3*a]*b[0].i[j]+Fi[3*a+1]*b[1].i[j]+Fi[3*a+2]*b[2].i[j];} }
  C*ph=S+6*nn,*dp=D+6*nn; tog(ph,t,1);
  for(int a=0;a<3;a++){ R*w=g->w[a].r; for(int j=0;j<N3;j++){t[1+a].r[j]=w[j]*t[0].r[j];t[1+a].i[j]=w[j]*t[0].i[j];} fft3(-1,t[1+a].r,t[1+a].i); }
  for(int l=0;l<nl;l++){int j=lst[l];R n[3];nof(j,n); dp->r[j]=n[0]*t[1].i[j]+n[1]*t[2].i[j]+n[2]*t[3].i[j]; dp->i[j]=-(n[0]*t[1].r[j]+n[1]*t[2].r[j]+n[2]*t[3].r[j]);}
  if(p->mode){ C Q[3]={t[0],t[1],t[2]}; for(int a=0;a<3;a++){int b=(a+1)%3,c=(a+2)%3; for(int j=0;j<N3;j++){Q[a].r[j]=g->v[b].r[j]*g->o[c].r[j]-g->v[c].r[j]*g->o[b].r[j];Q[a].i[j]=0;} fft3(-1,Q[a].r,Q[a].i);}
    linproj(p,Fi,vs,Q,D+6*nn+1); } }
/* readings at one time: path[nn][3] and fixed[nn][3] complex, edge share */
static void readout(const Par*p,const R*Fi,const R*vq,C*S,VG*g,C*t,int jn,R*out,R*edge){ int nn=p->nn; C*vs=S+6*nn+1,*ph=S+6*nn;
  C gr[9]; for(int i=0;i<9;i++)gr[i]=cal(); int cnt=p->mode?nl:p->np;
  for(int q=0;q<cnt;q++){ int j;R V[6],n[3]; if(p->mode){j=lst[q];for(int a=0;a<3;a++){V[a]=vs[a].r[j];V[3+a]=vs[a].i[j];}}
    else{const int*m=p->qn+3*q;j=((m[0]+N)%N)*N*N+((m[1]+N)%N)*N+(m[2]+N)%N;for(int a=0;a<6;a++)V[a]=vq[6*q+a];}
    nof(j,n); for(int a=0;a<3;a++)for(int c=0;c<3;c++){gr[3*a+c].r[j]-=n[c]*V[3+a];gr[3*a+c].i[j]+=n[c]*V[a];} }
  for(int i=0;i<9;i++)fft3(1,gr[i].r,gr[i].i);
  *edge=0;
  for(int f=0;f<nn;f++){ C*b=S+6*f,*d=b+3; tog(d,t,3); R tot=0,ed=0;
    for(int a=0;a<3;a++){ for(int j=0;j<N3;j++){R x=0,y=0;for(int c=0;c<3;c++){x+=gr[3*a+c].r[j]*t[c].r[j];y+=gr[3*a+c].r[j]*t[c].i[j];}t[3].r[j]=x;t[3].i[j]=y;}
      fft3(-1,t[3].r,t[3].i); R x=0,y=0;
      for(int l=0;l<nl;l++){int j=lst[l];R n[3];nof(j,n);int m=(((int)-n[0]+N)%N)*N*N+(((int)-n[1]+N)%N)*N+((int)-n[2]+N)%N;   /* mean of a product: wave j of one, -j of the other */
        R u=b[a].r[j]+t[3].r[j],v=b[a].i[j]+t[3].i[j]; x+=ph->r[m]*u-ph->i[m]*v; y+=ph->r[m]*v+ph->i[m]*u;
        R e=b[a].r[j]*b[a].r[j]+b[a].i[j]*b[a].i[j]; tot+=e; if(fabs(n[0])==Kc||fabs(n[1])==Kc||fabs(n[2])==Kc)ed+=e; }
      out[12*f+a]=x;out[12*f+3+a]=y;out[12*f+6+a]=b[a].r[jn];out[12*f+9+a]=b[a].i[jn]; }
    if(ed/tot>*edge)*edge=ed/tot; }
  for(int i=0;i<9;i++)cfree(gr[i]); }
/* n: grid, K: cut, nst steps, every: record every so many steps (nst%every==0), Fi[4*nst+1][9], vq[2*nst+1][np][6], b0[nn][3][2] at wave n0,
   ev[nst+1]: energy wanted (mode 1; <0: free). out[(nst/every+1)][nn][12], edge[...], ven: energy of v (mode 1) at records */
int run(int n,int K,int nst,int every,R dt,R nu,const R*A,const R*Fi,int np,const int*qn,const R*vq,int nn,const int*n0,const R*b0,int mode,const R*ev,R*out,R*edge,R*ven){
  setup(n); Kc=K; free(lst); lst=malloc(sizeof(int)*N3); nl=0; for(int j=0;j<N3;j++){WAV(j) if(fabs(n0)<=K&&fabs(n1)<=K&&fabs(n2)<=K)lst[nl++]=j;}
  Par p={nn,mode,np,A,qn,nu}; int nf=6*nn+1+(mode?3:0); C S[nf],S0[nf],D[nf],Y[nf],t[9]; for(int i=0;i<nf;i++){S[i]=cal();S0[i]=cal();D[i]=cal();Y[i]=cal();} for(int i=0;i<9;i++)t[i]=cal();
  VG g; for(int a=0;a<3;a++){g.v[a]=cal();g.o[a]=cal();g.w[a]=cal();}
  int jn=((n0[0]+N)%N)*N*N+((n0[1]+N)%N)*N+(n0[2]+N)%N, jm=((-n0[0]+N)%N)*N*N+((-n0[1]+N)%N)*N+(-n0[2]+N)%N;
  for(int f=0;f<nn;f++)for(int a=0;a<3;a++){S[6*f+a].r[jn]=b0[6*f+a];S[6*f+a].i[jn]=b0[6*f+3+a];} S[6*nn].r[jm]=1;
  if(mode)for(int q=0;q<np;q++){const int*m=qn+3*q;int j=((m[0]+N)%N)*N*N+((m[1]+N)%N)*N+(m[2]+N)%N;for(int a=0;a<3;a++){S[6*nn+1+a].r[j]=vq[6*q+a];S[6*nn+1+a].i[j]=vq[6*q+3+a];}}
  R*E1=AL(N3),*E2=AL(N3); int rec=0;
  for(int s=0;s<=nst;s++){
    if(s%every==0){ readout(&p,Fi+36*s,vq+(mode?0:12*np*s),S,&g,t,jn,out+12*nn*rec,edge+rec); if(mode){R e=0;for(int a=0;a<3;a++)for(int l=0;l<nl;l++){int j=lst[l];e+=S[6*nn+1+a].r[j]*S[6*nn+1+a].r[j]+S[6*nn+1+a].i[j]*S[6*nn+1+a].i[j];}ven[rec]=e;} rec++; }
    if(s==nst)break;
    for(int l=0;l<nl;l++){int j=lst[l];R k[3],q[5];for(int i=0;i<5;i++){Kof(Fi+9*(4*s+i),j,k);q[i]=k[0]*k[0]+k[1]*k[1]+k[2]*k[2];}
      E1[j]=exp(-nu*dt/12*(q[0]+4*q[1]+q[2]));E2[j]=exp(-nu*dt/12*(q[2]+4*q[3]+q[4]));}
    #define VISC(i) ((i)<6*nn?((i)%6<3):((i)>6*nn))
    for(int i=0;i<nf;i++){memcpy(S0[i].r,S[i].r,sizeof(R)*N3);memcpy(S0[i].i,S[i].i,sizeof(R)*N3);memset(Y[i].r,0,sizeof(R)*N3);memset(Y[i].i,0,sizeof(R)*N3);}
    /* RK4 with exact viscous factors: all stage slopes are carried to the end of the step */
    for(int st=0;st<4;st++){ int h=(st+1)/2; rhs(&p,Fi+36*s+18*h,mode?0:vq+6*np*(2*s+h),S,D,&g,t);
      R w=(st==0||st==3)?dt/6:dt/3;
      for(int i=0;i<nf;i++){ int vis=VISC(i); for(int c=0;c<2;c++){ R*x=c?S[i].i:S[i].r,*x0=c?S0[i].i:S0[i].r,*d=c?D[i].i:D[i].r,*y=c?Y[i].i:Y[i].r;
        for(int l=0;l<nl;l++){int j=lst[l];R e1=vis?E1[j]:1,e2=vis?E2[j]:1;
          y[j]+=w*d[j]*(st==0?e1*e2:st<3?e2:1);
          if(st==0)x[j]=e1*(x0[j]+dt/2*d[j]); else if(st==1)x[j]=e1*x0[j]+dt/2*d[j]; else if(st==2)x[j]=e2*(e1*x0[j]+dt*d[j]); else x[j]=e1*e2*x0[j]+y[j]; } } } }
    if(mode&&ev[s+1]>=0){R e=0;for(int a=0;a<3;a++)for(int l=0;l<nl;l++){int j=lst[l];e+=S[6*nn+1+a].r[j]*S[6*nn+1+a].r[j]+S[6*nn+1+a].i[j]*S[6*nn+1+a].i[j];}
      R f=sqrt(ev[s+1]/e);for(int a=0;a<3;a++)for(int l=0;l<nl;l++){int j=lst[l];S[6*nn+1+a].r[j]*=f;S[6*nn+1+a].i[j]*=f;}}
  }
  for(int i=0;i<nf;i++){cfree(S[i]);cfree(S0[i]);cfree(D[i]);cfree(Y[i]);} for(int i=0;i<9;i++)cfree(t[i]); for(int a=0;a<3;a++){cfree(g.v[a]);cfree(g.o[a]);cfree(g.w[a]);} free(E1);free(E2); return rec; }
