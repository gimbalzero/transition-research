/* The next form (3)-(8) with its own partners C = G R, joined to the exchange (1), all waves of a net together; optional cap of 1c (Torhild).
   Everything in frames: G_k(t,s) = E_k(t) g(t,s) E_k(s)^T, R_k = E_k R2 E_k^T, g and R2 2x2; C_q(t,r) = E_q(t) c E_q(r)^T, c = g R2(r).
   A wave is a representative and a flip f (mirror x3 -> -x3); -k shares the frame of k (averages are real).
   nk solved representatives, no outside ones (linear motion, or dead). Matrices: E[2][3] row = one frame vector. nw partners (both signs).
   M_q(r,s) = int_0^s c_q(r,r') E_q(r')^T Kt(r') dr'  (2x3), Kt n = k(t);   JM_m(r) = int_r^t g_m(r1,r)^T E_m(r1)^T Kt(r1) dr1 (2x3); q.G_m = -k.G_m.
   opt: 5 memory off (h = S = Z = 0; use with opt 2 = 0). dead = 2: a trio with a leg outside the net is dropped in h, S, Z too (condition C3; pass nr = nk then).
   opt: 0 cap, 1 dead beyond the net, 2 scattered part, 3 evaluations per step, 4 fading: 1 own past, 2 partners' present average (1c's reading) */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#define AL __attribute__((aligned(64)))
static inline double dot(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static inline void mv(const double*a,const double*v,double*o){for(int x=0;x<3;x++)o[x]=a[3*x]*v[0]+a[3*x+1]*v[1]+a[3*x+2]*v[2];}
static inline void mtv(const double*a,const double*v,double*o){for(int x=0;x<3;x++)o[x]=a[x]*v[0]+a[3+x]*v[1]+a[6+x]*v[2];}
static inline void m2(const double*a,const double*b,double*o){double p=a[0]*b[0]+a[1]*b[2],q=a[0]*b[1]+a[1]*b[3],r=a[2]*b[0]+a[3]*b[2],s=a[2]*b[1]+a[3]*b[3];o[0]=p;o[1]=q;o[2]=r;o[3]=s;}
static inline void fr(const double*E,int f,double*o){memcpy(o,E,48);if(f){o[2]=-o[2];o[5]=-o[5];}}
static inline void ab(const double*A,const double*B,double*o){for(int x=0;x<2;x++)for(int y=0;y<2;y++)o[2*x+y]=dot(A+3*x,B+3*y);}
/* the cap: 0<M<=1 of least tr(SM)+tr(R M^-1); S,R as (xx,xy,yy). The judge's construction (own.py, capM): the free map T with T S T = R if T <= 1,
   else 1 across one direction e and mu = sqrt(R_e/S_e) along it, e where sqrt(S_e)-sqrt(R_e) is largest */
#define NTH 180
static double CT[NTH],ST[NTH]; void tab(void){for(int i=0;i<NTH;i++){CT[i]=cos(i*M_PI/NTH);ST[i]=sin(i*M_PI/NTH);}}
static inline double capF(double c,double s,const double*S,const double*R,double*a,double*b){*a=fmax(c*c*S[0]+2*c*s*S[1]+s*s*S[2],0);*b=fmax(c*c*R[0]+2*c*s*R[1]+s*s*R[2],0);return sqrt(*a)-sqrt(*b);}
int cap2(const double*S,const double*R0,double*M){double a=R0[0]-S[0],b=R0[1]-S[1],c=R0[2]-S[2];if(a+c>=0&&a*c-b*b>=0)return 0;
  double R[3]={R0[0],R0[1],R0[2]},h=(R[0]+R[2])/2,d=sqrt((R[0]-R[2])*(R[0]-R[2])/4+R[1]*R[1]);
  if(h-d<0){double l=fmax(h+d,0); if(d>0){double x=(R[0]-R[2])/2/d,y=R[1]/d;R[0]=l*(1+x)/2;R[2]=l*(1-x)/2;R[1]=l*y/2;}else R[0]=R[1]=R[2]=0;}   /* negative part of R taken as empty */
  double hs=(S[0]+S[2])/2,ds=sqrt((S[0]-S[2])*(S[0]-S[2])/4+S[1]*S[1]),dS=S[0]*S[2]-S[1]*S[1];
  if(dS>0&&hs-ds>1e-12*(hs+ds)){double q=sqrt(dS),be=fmax(sqrt(fmax(R[0]*R[2]-R[1]*R[1],0)),1e-14*(R[0]+R[2])),D=2*be*be+be*(S[0]*R[0]+2*S[1]*R[1]+S[2]*R[2])/q;
    if(D>0){double f=sqrt(be/q/D),t0=f*(be*S[2]/q+R[0]),t1=f*(-be*S[1]/q+R[1]),t2=f*(be*S[0]/q+R[2]);
      if((t0+t2)/2+sqrt((t0-t2)*(t0-t2)/4+t1*t1)<=1+1e-12){M[0]=t0;M[1]=M[2]=t1;M[3]=t2;return 1;}}}
  double bf=-1e300;int bi=0;for(int i=0;i<NTH;i++){double f=capF(CT[i],ST[i],S,R,&a,&b);if(f>bf){bf=f;bi=i;}}
  double lo=(bi-1)*M_PI/NTH,hi=(bi+1)*M_PI/NTH,g=.6180339887498949,x1=hi-g*(hi-lo),x2=lo+g*(hi-lo),f1=capF(cos(x1),sin(x1),S,R,&a,&b),f2=capF(cos(x2),sin(x2),S,R,&a,&b);
  for(int i=0;i<24;i++){if(f1>f2){hi=x2;x2=x1;f2=f1;x1=hi-g*(hi-lo);f1=capF(cos(x1),sin(x1),S,R,&a,&b);}else{lo=x1;x1=x2;f1=f2;x2=lo+g*(hi-lo);f2=capF(cos(x2),sin(x2),S,R,&a,&b);}}
  {double w=hi-lo;lo-=w;hi+=w;for(int i=0;i<48;i++){double t=(lo+hi)/2,c_=cos(t),s_=sin(t),da=(S[2]-S[0])*c_*s_+S[1]*(c_*c_-s_*s_),db=(R[2]-R[0])*c_*s_+R[1]*(c_*c_-s_*s_);   /* zero of the slope */
    capF(c_,s_,S,R,&a,&b);if(da*sqrt(b)-db*sqrt(a)>0)lo=t;else hi=t;}}
  double th=(lo+hi)/2,co=cos(th),si=sin(th),F=capF(co,si,S,R,&a,&b),mu=F>1e-13?sqrt(b/a):1;M[0]=1+(mu-1)*co*co;M[3]=1+(mu-1)*si*si;M[1]=M[2]=(mu-1)*co*si;return 1;}
/* sizes: E[nr][J1][6], Yst[nr][J][4], R[nk][J1][4] (R[.][0] given), kn[nk][3], qn[nw][3], qr,qf[nw]; sm,sf[nk*nw] rep of k+q (-1 zero wave) and flip;
   xq[nk*nw]: partner index of k-p, -1 if outside. Out: R, Xh[J1][nk][4], G0[nk][J1][4] (answer to a nudge at 0), act[nk][J1] number of ages capped */
int solve(int nk,int nr,int nw,int J,double dt,double nu,const double*A,const double*kn,const double*qn,const int*qr,const int*qf,const int*sm,const int*sf,const int*xq,
          const double*Kt,const double*E,const double*Yst,const double*Ysg,double*R,double*Xh,double*G0,int*act,const int*opt,int nth){
  int J1=J+1,Jp=(J1+7)/8*8; omp_set_num_threads(nth); tab(); int cap=opt[0],dead=opt[1],sc=opt[2],nev=opt[3],now=opt[4]==2,off=opt[5],no=nr-nk;
  size_t row=4*(size_t)Jp;
  #define AAL(n) ({size_t b_=((size_t)(n)*8+63)/64*64+64;double*p_=aligned_alloc(64,b_);memset(p_,0,b_);p_;})
  double*g=AAL(nk*J1*row),*NN=AAL(nk*row),*NO=AAL(nk*row),*M=AAL((size_t)J1*nk*6*Jp),*c1=AAL(nk*row),*c0=AAL(nk*row),*JM=AAL((size_t)nr*6*Jp),*J0=AAL((size_t)nr*6*Jp);
  double*gl=AAL((size_t)no*row+1),*gl0=AAL((size_t)no*row+1),*EK=AAL((size_t)nr*J1*6),*X=AAL(nk*4),*XO=AAL(nk*4),*MN=now?AAL((size_t)nk*6*Jp):0;
  #define GG(k,i) (g+((size_t)(k)*J1+(i))*row)
  #define MM(r,k) (M+((size_t)(r)*nk+(k))*6*Jp)
  #define EE(k,i) (E+((size_t)(k)*J1+(i))*6)
  #define RR(k,i) (R+((size_t)(k)*J1+(i))*4)
  #define EKK(k,i) (EK+((size_t)(k)*J1+(i))*6)
  for(int k=0;k<nr;k++)for(int i=0;i<J1;i++)for(int a=0;a<2;a++)mtv(Kt+9*i,EE(k,i)+3*a,EKK(k,i)+3*a);
  for(int k=0;k<nk;k++){for(int i=0;i<J1;i++){GG(k,i)[0*Jp+i]=1;GG(k,i)[3*Jp+i]=1;} for(int a=0;a<4;a++)c1[k*row+a*Jp]=RR(k,0)[a]; G0[k*4*J1]=1;G0[k*4*J1+3]=1;}
  for(int m=0;m<no;m++){gl[m*row]=1;gl[m*row+3*Jp]=1;}
  #define REFRESH(i) { _Pragma("omp parallel for") for(int k=0;k<nk;k++){ double*c=c1+k*row,*co=c0+k*row,*gi=GG(k,i),*Mi=MM(i,k); \
      for(int s=0;s<=i;s++){const double*r=RR(k,s);for(int x=0;x<2;x++)for(int y=0;y<2;y++)c[(2*x+y)*Jp+s]=gi[(2*x)*Jp+s]*r[y]+gi[(2*x+1)*Jp+s]*r[2+y];} \
      for(int x=0;x<2;x++)for(int b=0;b<3;b++){double*o=Mi+(3*x+b)*Jp;o[0]=0;double p=c[(2*x)*Jp]*EKK(k,0)[b]+c[(2*x+1)*Jp]*EKK(k,0)[3+b]; \
        for(int s=1;s<=i;s++){double q=c[(2*x)*Jp+s]*EKK(k,s)[b]+c[(2*x+1)*Jp+s]*EKK(k,s)[3+b];o[s]=o[s-1]+dt/2*(p+q);p=q;}} \
      for(int r=0;r<i;r++){double*o=MM(r,k);for(int x=0;x<2;x++)for(int b=0;b<3;b++)o[(3*x+b)*Jp+i]=o[(3*x+b)*Jp+i-1]+dt/2*(co[x*Jp+r]*EKK(k,i-1)[b]+co[(2+x)*Jp+r]*EKK(k,i-1)[3+b]+c[x*Jp+r]*EKK(k,i)[b]+c[(2+x)*Jp+r]*EKK(k,i)[3+b]);} \
      double*j=JM+(size_t)k*6*Jp,*jo=J0+(size_t)k*6*Jp,*gp=GG(k,(i)-1);for(int x=0;x<2;x++)for(int b=0;b<3;b++){for(int r=0;r<i;r++) \
        j[(3*x+b)*Jp+r]=jo[(3*x+b)*Jp+r]+dt/2*(gp[x*Jp+r]*EKK(k,i-1)[b]+gp[(2+x)*Jp+r]*EKK(k,i-1)[3+b]+gi[x*Jp+r]*EKK(k,i)[b]+gi[(2+x)*Jp+r]*EKK(k,i)[3+b]); j[(3*x+b)*Jp+i]=0;} \
      if(now){double*o=MN+(size_t)k*6*Jp;double EtR[6],D0[6],D1[6];for(int s=0;s<=i;s++){double w[4],a[4],b2[4],z[4];for(int e=0;e<4;e++)a[e]=gi[e*Jp+s];ab(EE(k,s),EE(k,i),w);m2(a,w,b2);m2(b2,RR(k,i),z); \
          for(int a_=0;a_<2;a_++)mtv(Kt+9*s,EE(k,i)+3*a_,EtR+3*a_); for(int x=0;x<2;x++)for(int b=0;b<3;b++)D1[3*x+b]=z[2*x]*EtR[b]+z[2*x+1]*EtR[3+b]; \
          for(int e=0;e<6;e++){o[e*Jp+s]=s?o[e*Jp+s-1]+dt/2*(D0[e]+D1[e]):0;D0[e]=D1[e];}}} } }
  for(int i=1;i<=J;i++){
    {double*t=NO;NO=NN;NN=t;t=XO;XO=X;X=t;t=c0;c0=c1;c1=t;} memcpy(J0,JM,(size_t)nr*6*Jp*8);
    if(!dead&&no){double*t=gl0;gl0=gl;gl=t;
      #pragma omp parallel for
      for(int m=0;m<no;m++){const double*Y=Yst+4*((size_t)(nk+m)*J+i-1);double*a=gl0+m*row,*b=gl+m*row;
        for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int s=0;s<i;s++)b[(2*x+y)*Jp+s]=Y[2*x]*a[y*Jp+s]+Y[2*x+1]*a[(2+y)*Jp+s]; b[i]=b[3*Jp+i]=1;b[Jp+i]=b[2*Jp+i]=0;
        double*j=JM+(size_t)(nk+m)*6*Jp;const double*e0=EKK(nk+m,i-1),*e1=EKK(nk+m,i);
        for(int x=0;x<2;x++)for(int d=0;d<3;d++){for(int r=0;r<i;r++)j[(3*x+d)*Jp+r]+=dt/2*(a[x*Jp+r]*e0[d]+a[(2+x)*Jp+r]*e0[3+d]+b[x*Jp+r]*e1[d]+b[(2+x)*Jp+r]*e1[3+d]);j[(3*x+d)*Jp+i]=0;}}}
    for(int ev=0;ev<=nev;ev++){
      #pragma omp parallel for schedule(dynamic,4)
      for(int k=0;k<nk;k++){ const double*Yg=Ysg+4*((size_t)k*J+i-1),*Y=Yst+4*((size_t)k*J+i-1),Yt[4]={Y[0],Y[2],Y[1],Y[3]};double w=ev?dt/2:dt,a[4],b[4],*Ri=RR(k,i),*gi=GG(k,i),*go=GG(k,i-1);const double*no_=NO+k*row,*nn=NN+k*row;
        for(int e=0;e<4;e++)a[e]=RR(k,i-1)[e]+w*XO[4*k+e]; m2(Y,a,b);m2(b,Yt,a); for(int e=0;e<4;e++)Ri[e]=a[e]+(ev?dt/2*X[4*k+e]:0); Ri[1]=Ri[2]=(Ri[1]+Ri[2])/2;
        int nc=0; for(int s=0;s<i;s++){for(int e=0;e<4;e++)a[e]=go[e*Jp+s]+w*no_[e*Jp+s];m2(Yg,a,b);if(ev)for(int e=0;e<4;e++)b[e]+=dt/2*nn[e*Jp+s];
          if(cap){double t[4],S[4],bt[4]={b[0],b[2],b[1],b[3]},Mm[4];m2(b,RR(k,s),t);m2(t,bt,S);double S3[3]={S[0],(S[1]+S[2])/2,S[3]},R3[3]={Ri[0],Ri[1],Ri[3]};
            if(cap2(S3,R3,Mm)){m2(Mm,b,a);memcpy(b,a,32);if(fabs(Mm[0]-1)>1e-6||fabs(Mm[3]-1)>1e-6||fabs(Mm[1])>1e-6)nc++;}}
          for(int e=0;e<4;e++)gi[e*Jp+s]=b[e];}
        act[k*J1+i]=nc; }
      REFRESH(i)
      if(ev==nev)break;
      const double*Kti=Kt+9*i; const int CH=16; int nch=(nk+CH-1)/CH;
      #pragma omp parallel for schedule(dynamic,1)
      for(int ch=0;ch<nch;ch++){ int ka=ch*CH,kb=ka+CH>nk?nk:ka+CH,nl[16]; double*acc=aligned_alloc(64,16*row*8),*H=aligned_alloc(64,16*3*(size_t)Jp*8),*W2=aligned_alloc(64,16*6*(size_t)Jp*8),*Bs=malloc((size_t)16*nw*8*8);int*ls=malloc((size_t)16*nw*4);
        memset(acc,0,16*row*8);memset(H,0,16*3*(size_t)Jp*8);memset(W2,0,16*6*(size_t)Jp*8);
        for(int k=ka;k<kb;k++){ int u=k-ka;nl[u]=0;double ki[3],Ek[6];mv(Kti,kn+3*k,ki);memcpy(Ek,EE(k,i),48);double k2=dot(ki,ki),Wk[3];
          for(int x=0;x<3;x++){Wk[x]=0;for(int z=0;z<3;z++)Wk[x]+=(A[3*z+x]-A[3*x+z])*ki[z];Wk[x]/=k2;}
          double EW[2]={dot(Ek,Wk),dot(Ek+3,Wk)};
          for(int q=0;q<(off?0:nw);q++){int m=sm[(size_t)k*nw+q];if(m<0||(dead==2&&m>=nk))continue; int mf=sf[(size_t)k*nw+q],qq=qr[q];double qi[3],mi[3],Eq[6],n[3]={kn[3*k],kn[3*k+1],qf[q]?-kn[3*k+2]:kn[3*k+2]};mv(Kti,qn+3*q,qi);fr(EE(qq,i),qf[q],Eq);
            for(int a=0;a<3;a++)mi[a]=ki[a]+qi[a]; double mm=dot(mi,mi),q2=dot(qi,qi),pq[2]={dot(Ek,qi),dot(Ek+3,qi)},kE[2]={dot(ki,Eq),dot(ki,Eq+3)};
            const double*Mh=now?MN+(size_t)qq*6*Jp:MM(i,qq),*Mi=MM(i,qq); double cb[3];for(int b=0;b<3;b++)cb[b]=0; double kM[3]={0};
            double co=2/mm,*h=H+(size_t)u*3*Jp; double f6[6];for(int x=0;x<2;x++)for(int b=0;b<3;b++)f6[3*x+b]=kE[x]*n[b]; double kc0=0;for(int e=0;e<6;e++)kc0+=f6[e]*Mh[e*Jp+i];
            double p0=co*pq[0]*pq[0],p1=co*pq[0]*pq[1],p2=co*pq[1]*pq[1];
            #pragma omp simd
            for(int s=0;s<=i;s++){double kc=kc0-(f6[0]*Mh[s]+f6[1]*Mh[Jp+s]+f6[2]*Mh[2*Jp+s]+f6[3]*Mh[3*Jp+s]+f6[4]*Mh[4*Jp+s]+f6[5]*Mh[5*Jp+s]);h[s]+=p0*kc;h[Jp+s]+=p1*kc;h[2*Jp+s]+=p2*kc;}
            if(!sc)continue;
            double qA[3],Bq[4];mtv(A,qi,qA);for(int x=0;x<2;x++)for(int y=0;y<2;y++)Bq[2*x+y]=2*pq[x]*dot(qA,Eq+3*y)/q2+EW[x]*kE[y]-nu*(q2-k2)*dot(Ek+3*x,Eq+3*y);
            double*w=W2+(size_t)u*6*Jp; double cf[2][6];for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int b=0;b<3;b++)cf[x][3*y+b]=Bq[2*x+y]*n[b];
            const double*nq=qn+3*q;
            #pragma omp simd
            for(int s=0;s<=i;s++){for(int x=0;x<2;x++){double v=cf[x][0]*Mi[s]+cf[x][1]*Mi[Jp+s]+cf[x][2]*Mi[2*Jp+s]+cf[x][3]*Mi[3*Jp+s]+cf[x][4]*Mi[4*Jp+s]+cf[x][5]*Mi[5*Jp+s];w[3*x*Jp+s]+=v*nq[0];w[(3*x+1)*Jp+s]+=v*nq[1];w[(3*x+2)*Jp+s]+=v*nq[2];}}
            if(m>=nk&&dead)continue;
            double Em[6],mA[3],*B=Bs+((size_t)u*nw+nl[u])*8;fr(EE(m,i),mf,Em);mtv(A,mi,mA);for(int x=0;x<2;x++)for(int y=0;y<2;y++)B[2*x+y]=2*dot(Ek+3*x,mi)*dot(mA,Em+3*y)/mm+EW[x]*dot(ki,Em+3*y)-nu*(mm-k2)*dot(Ek+3*x,Em+3*y);
            memcpy(B+4,Bq,32);ls[(size_t)u*nw+nl[u]]=q;nl[u]++; } }
        if(sc)for(int r=0;r<=i;r++)for(int k=ka;k<kb;k++){ int u=k-ka;double Ka[4][Jp] AL;memset(Ka,0,sizeof Ka);double cst[4]={0},kr[3];const double*Er=EE(k,r),*Kr=Kt+9*r;mv(Kr,kn+3*k,kr);
          for(int l=0;l<nl[u];l++){int q=ls[(size_t)u*nw+l],qq=qr[q],f=qf[q],m=sm[(size_t)k*nw+q],mf=sf[(size_t)k*nw+q];const double*B=Bs+((size_t)u*nw+l)*8,*Bq=B+4;
            double Eq[6],Em[6],gm[4],BG[4],me[4],mq[4],a[4],b[4],n[3]={kn[3*k],kn[3*k+1],f?-kn[3*k+2]:kn[3*k+2]},nm[3]={kn[3*k],kn[3*k+1],mf?-kn[3*k+2]:kn[3*k+2]};
            fr(EE(qq,r),f,Eq);fr(EE(m,r),mf,Em); const double*gs=m<nk?GG(m,i):gl+(size_t)(m-nk)*row;for(int e=0;e<4;e++)gm[e]=gs[e*Jp+r];
            m2(B,gm,BG);ab(Em,Er,me);ab(Em,Eq,mq);m2(BG,me,a);m2(BG,mq,b);
            double ka2[2]={dot(kr,Eq),dot(kr,Eq+3)},qy[2],qv[3];const double*nq=qn+3*q;mv(Kr,nq,qv);qy[0]=dot(Er,qv);qy[1]=dot(Er+3,qv);
            const double*Mr=MM(r,qq);double mu[2];for(int x=0;x<2;x++)mu[x]=Mr[3*x*Jp+i]*n[0]+Mr[(3*x+1)*Jp+i]*n[1]+Mr[(3*x+2)*Jp+i]*n[2];
            const double*jm=JM+(size_t)m*6*Jp;double j2[2],jv[3];for(int x=0;x<2;x++)j2[x]=-(jm[3*x*Jp+r]*nm[0]+jm[(3*x+1)*Jp+r]*nm[1]+jm[(3*x+2)*Jp+r]*nm[2]);for(int x=0;x<3;x++)jv[x]=Em[x]*j2[0]+Em[3+x]*j2[1];
            double jk[2]={dot(Er,jv),dot(Er+3,jv)},jq[2]={dot(Eq,jv),dot(Eq+3,jv)},cc[4],BC[4];for(int e=0;e<4;e++)cc[e]=c1[qq*row+e*Jp+r];m2(Bq,cc,BC);
            double kmu=ka2[0]*mu[0]+ka2[1]*mu[1],D[4][6];
            for(int x=0;x<2;x++){double bm=b[2*x]*mu[0]+b[2*x+1]*mu[1],bk=BC[2*x]*ka2[0]+BC[2*x+1]*ka2[1],bj=BC[2*x]*jq[0]+BC[2*x+1]*jq[1];
              for(int y=0;y<2;y++){cst[2*x+y]+=a[2*x+y]*kmu+bm*qy[y]-bk*jk[y]-bj*qy[y];for(int d=0;d<2;d++){double dd=a[2*x+y]*ka2[d]+b[2*x+d]*qy[y];for(int e=0;e<3;e++)D[2*x+y][3*d+e]=dd;}}}
            double*o0=Ka[0],*o1=Ka[1],*o2=Ka[2],*o3=Ka[3];const double n0=n[0],n1=n[1],n2=n[2];
            #pragma omp simd aligned(Mr,o0,o1,o2,o3:64)
            for(int s=0;s<=r;s++){double u0=Mr[s]*n0+Mr[Jp+s]*n1+Mr[2*Jp+s]*n2,u1=Mr[3*Jp+s]*n0+Mr[4*Jp+s]*n1+Mr[5*Jp+s]*n2;
              o0[s]-=D[0][0]*u0+D[0][3]*u1;o1[s]-=D[1][0]*u0+D[1][3]*u1;o2[s]-=D[2][0]*u0+D[2][3]*u1;o3[s]-=D[3][0]*u0+D[3][3]*u1;} }
          const double*w=W2+(size_t)u*6*Jp,*ek=EKK(k,r),*gr=GG(k,r);double*ac=acc+u*row;
          for(int x=0;x<2;x++)for(int y=0;y<2;y++)for(int s=0;s<=r;s++){double v=cst[2*x+y];for(int b=0;b<3;b++)v+=ek[3*y+b]*(w[(3*x+b)*Jp+r]-w[(3*x+b)*Jp+s]);Ka[2*x+y][s]+=v;}
          for(int s=0;s<=r;s++){double wt=(r==s||r==i)?dt/2:dt;if(r==s&&r==i)wt=0;for(int x=0;x<2;x++)for(int y=0;y<2;y++)ac[(2*x+y)*Jp+s]+=wt*(Ka[2*x][s]*gr[y*Jp+s]+Ka[2*x+1][s]*gr[(2+y)*Jp+s]);} }
        for(int k=ka;k<kb;k++){int u=k-ka;double*nn=NN+k*row,*gi=GG(k,i),*h=H+(size_t)u*3*Jp,*ac=acc+u*row;
          for(int y=0;y<2;y++)for(int s=0;s<=i;s++){nn[y*Jp+s]=ac[y*Jp+s]-h[s]*gi[y*Jp+s]-h[Jp+s]*gi[(2+y)*Jp+s];nn[(2+y)*Jp+s]=ac[(2+y)*Jp+s]-h[Jp+s]*gi[y*Jp+s]-h[2*Jp+s]*gi[(2+y)*Jp+s];}
          /* exchange, trapezoid over births */
          double Y4[4]={0}; double kt[2][3]; const double*Ek=EE(k,i);mv(Kti,kn+3*k,kt[0]);
          for(int p=0;p<nw;p++){int q=xq[(size_t)k*nw+p];if(q<0)continue;int pr=qr[p],qq=qr[q];double sg[2][2][2]={{{0}}},sl[2][2][2]={{{0}}};
            double V[2][2][2],Vr[2][2][2],U[2][2][2];
            for(int r=0;r<=i;r++){double w=(r==0||r==i)?dt/2:dt;double Ep[6],Eq[6],kp[4],kq[4],pq_[4],kr[3],pv[3];const double*Er=EE(k,r);fr(EE(pr,r),qf[p],Ep);fr(EE(qq,r),qf[q],Eq);mv(Kt+9*r,kn+3*k,kr);mv(Kt+9*r,qn+3*p,pv);
              ab(Er,Ep,kp);ab(Er,Eq,kq);ab(Ep,Eq,pq_);double kEp[2]={dot(kr,Ep),dot(kr,Ep+3)},kEq[2]={dot(kr,Eq),dot(kr,Eq+3)},pEq[2]={dot(pv,Eq),dot(pv,Eq+3)},pEk[2]={dot(pv,Er),dot(pv,Er+3)};
              for(int d=0;d<2;d++)for(int y=0;y<2;y++)for(int z=0;z<2;z++){Vr[d][y][z]=.5*(kEq[z]*kp[2*d+y]+kEp[y]*kq[2*d+z]);U[d][y][z]=.5*(pEq[z]*kp[2*y+d]+pEk[y]*pq_[2*d+z]);}   /* U[x of p][y of k][z of q] */
              if(r==i)memcpy(V,Vr,sizeof V);
              double cp[4],cq[4],gp[4],ck[4],gk[4];for(int e=0;e<4;e++){cp[e]=c1[pr*row+e*Jp+r];cq[e]=c1[qq*row+e*Jp+r];gp[e]=GG(pr,i)[e*Jp+r];ck[e]=c1[k*row+e*Jp+r];gk[e]=GG(k,i)[e*Jp+r];}
              /* gain: s[b][c][e] = cp[b y] cq[c z] Vr[d][y][z] gk[e d];  loss: s[j][l][e] = gp[j x] U[x][y][z] ck[e y] cq[l z] */
              double t1[2][2][2],t2[2][2][2];
              for(int e=0;e<2;e++)for(int y=0;y<2;y++)for(int z=0;z<2;z++){t1[e][y][z]=gk[2*e]*Vr[0][y][z]+gk[2*e+1]*Vr[1][y][z];t2[e][y][z]=ck[2*e]*U[y][0][z]+ck[2*e+1]*U[y][1][z];}
              for(int e=0;e<2;e++)for(int b=0;b<2;b++)for(int c=0;c<2;c++){double x=0,y=0;for(int f=0;f<2;f++)for(int z=0;z<2;z++){x+=cp[2*b+f]*cq[2*c+z]*t1[e][f][z];y+=gp[2*b+f]*cq[2*c+z]*t2[e][f][z];}sg[b][c][e]+=w*x;sl[b][c][e]+=w*y;} }
            for(int a=0;a<2;a++)for(int e=0;e<2;e++)for(int b=0;b<2;b++)for(int c=0;c<2;c++)Y4[2*a+e]+=V[a][b][c]*(2*sg[b][c][e]-4*sl[b][c][e]); }
          X[4*k]=2*Y4[0];X[4*k+3]=2*Y4[3];X[4*k+1]=X[4*k+2]=Y4[1]+Y4[2]; }
        free(acc);free(H);free(W2);free(Bs);free(ls); }
    }
    for(int k=0;k<nk;k++)for(int e=0;e<4;e++){Xh[((size_t)i*nk+k)*4+e]=X[4*k+e];G0[(k*J1+i)*4+e]=GG(k,i)[e*Jp];}
  }
  free(g);free(NN);free(NO);free(M);free(c1);free(c0);free(JM);free(J0);free(gl);free(gl0);free(EK);free(X);free(XO);free(MN); return 0; }
