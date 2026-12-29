// The ordinary pair closure (Kraichnan's direct interaction, read at fixed places, own two-time averages) in the endless box of endless.cpp, zeroth and first order in the gradient. Yardstick.
//   dG(t,s)/dt = L G - int_s^t Sig(t,r) G(r,s) dr        dC(t,s)/dt = L C - int_0^t Sig(t,r) C(r,s) dr + int_0^s D(t,r) G(s,r)^T dr
//   Sig, D as in pairs.cpp. C(t,s) = P(t)[c0 + c1 e + c2 (k^ e k^) + c3 w]P(s); at equal times c0 = U, c1 = a1, c2 = a2, c3 = 0.
// usage: endless_pairs nu dk N dt T [mode [wd]]   mode 1: no exchange       output as endless.cpp
#define TESTING
#include "endless.cpp"
static vector<double> cc[4];
static inline void Cp4(int i,int r,int x,double c[4]){if(r>=x)for(int f=0;f<4;f++)c[f]=cc[f][I3(i,r,x)];else{for(int f=0;f<4;f++)c[f]=cc[f][I3(i,x,r)];c[3]=-c[3];}}
struct Kern{vector<double> S[4],Q[4];void size(){for(int f=0;f<4;f++){S[f].assign((size_t)(N+1)*TT,0);Q[f]=S[f];}}};
static void kernels(int t,Kern&F){double tt=t*dt;                          // Sig(t,r), D(t,r) for all r <= t
  #pragma omp parallel for schedule(dynamic,1)
  for(int ik=1;ik<=N;ik++){double k=ik*dk;for(int f=0;f<4;f++)for(int r=0;r<=t;r++)F.S[f][I2(ik,r)]=F.Q[f][I2(ik,r)]=0;if(mode==1)continue;Wv kw;kw.set(0,0,k);Mat Pt=kw.proj(tt);Vec kt=kw.at(tt);
    for(int iq=1;iq<=N;iq++)for(int im=abs(ik-iq);im<=min(N,ik+iq);im++){if(im==0)continue;double q=iq*dk,m=im*dk,ct=(m*m-k*k-q*q)/(2*k*q);ct=min(1.,max(-1.,ct));double st=sqrt(1-ct*ct),wt=2*M_PI/k*q*m*dk*dk*((im==abs(ik-iq)||im==ik+iq)?.5:1);Wv qw,mw;qw.set(q*st,0,q*ct);mw.set(q*st,0,k+q*ct);
      for(int r=0;r<=t;r++){double rt=r*dt,c[4],p[4];Cp4(iq,t,r,c);Cp4(im,t,r,p);size_t o=I3(im,t,r);Mat Cq=qw.op(tt,rt,c[0],c[1],c[2],c[3]),Cm=mw.op(tt,rt,p[0],p[1],p[2],p[3]),Gm=mw.op(tt,rt,g[0][o],g[1][o],g[2][o],g[3][o]),Pr=kw.proj(rt);Vec kr=kw.at(rt),qr=qw.at(rt);
        Vec ck=mv(Cq,kr),kc=tv(Cq,kt),gk=tv(Gm,kt),a=mv(Gm,kc),b=mv(Cq,gk),pk=mv(Cm,kr);D kck=dot(kt,ck);Mat X,Y;
        for(int i=0;i<3;i++)for(int j=0;j<3;j++){X.m[i][j]=kck*Gm.m[i][j]+(a.v[i]+b.v[i])*qr.v[j]+ck.v[i]*gk.v[j];Y.m[i][j]=kck*Cm.m[i][j]+pk.v[i]*kc.v[j];}
        X=mm(mm(Pt,X),Pr);Y=mm(mm(Pt,Y),Pr);D O[2][2];for(int i=0;i<2;i++)for(int j=0;j<2;j++)O[i][j]=X.m[i][j];S4 s=pick(O);for(int i=0;i<2;i++)for(int j=0;j<2;j++)O[i][j]=Y.m[i][j];S4 d=pick(O);
        F.S[0][I2(ik,r)]+=wt*s.k0;F.S[1][I2(ik,r)]+=wt*s.k1;F.S[2][I2(ik,r)]+=wt*s.k2;F.S[3][I2(ik,r)]+=wt*s.k3;F.Q[0][I2(ik,r)]+=wt*d.k0;F.Q[1][I2(ik,r)]+=wt*d.k1;F.Q[2][I2(ik,r)]+=wt*d.k2;F.Q[3][I2(ik,r)]+=wt*d.k3;}}}}
struct Rt{vector<double> c[4],g[4];void size(){for(int f=0;f<4;f++){c[f].assign((size_t)(N+1)*TT,0);g[f]=c[f];}}};      // rates without -nu k^2; c at s = t: one side only (R's rate is that plus its transpose)
static inline void put(double w,const double z[4],const double b[4],double*o){o[0]+=w*z[0]*b[0];for(int f=1;f<4;f++)o[f]+=w*(z[0]*b[f]+z[f]*b[0]);}
static void prates(int t,Kern&K,Rt&F){kernels(t,K);
  #pragma omp parallel for schedule(dynamic,1)
  for(int i=1;i<=N;i++){double k=i*dk,l[4]={0,-1,2*nu*t*dt*k*k,-1};for(int s=0;s<=t;s++){double o[4]={0,0,0,0},u[4]={0,0,0,0},z[4],b[4];
      for(int r=0;r<=t;r++){double w=t==0?0:(r==0||r==t)?dt/2:dt;for(int f=0;f<4;f++)z[f]=K.S[f][I2(i,r)];Cp4(i,r,s,b);put(-w,z,b,o);}
      for(int r=0;r<=s;r++){double w=s==0?0:(r==0||r==s)?dt/2:dt;for(int f=0;f<4;f++){z[f]=K.Q[f][I2(i,r)];b[f]=g[f][I3(i,s,r)];}b[3]=-b[3];put(w,z,b,o);}
      for(int r=s;r<=t&&s<t;r++){double w=(r==s||r==t)?dt/2:dt;for(int f=0;f<4;f++){z[f]=K.S[f][I2(i,r)];b[f]=g[f][I3(i,r,s)];}put(-w,z,b,u);}
      Cp4(i,t,s,b);for(int f=1;f<4;f++)o[f]+=l[f]*b[0];for(int f=1;f<4;f++)u[f]+=l[f]*g[0][I3(i,t,s)];for(int f=0;f<4;f++){F.c[f][I2(i,s)]=o[f];F.g[f][I2(i,s)]=u[f];}}}}
#ifndef TESTPAIRS
int main(int c,char**v){nu=atof(v[1]);dk=atof(v[2]);N=atoi(v[3]);dt=atof(v[4]);double T=atof(v[5]);nt=lround(T/dt);if(c>6)mode=atoi(v[6]);double wd=c>7?atof(v[7]):2./9;alloc();for(auto&x:cc)x.assign((size_t)(N+1)*TT*TT,0);
  double z=0;for(int i=1;i<=N;i++){double k=i*dk;z+=4*M_PI*k*k*(k*k*exp(-wd*k*k))*2./3*dk;}for(int i=1;i<=N;i++){double k=i*dk;cc[0][I3(i,0,0)]=k*k*exp(-wd*k*k)/z;g[0][I3(i,0,0)]=1;}
  Kern K;K.size();Rt F0,F1;F0.size();F1.size();prates(0,K,F0);int ev=lround(.1/dt);if(ev<1)ev=1;
  auto say=[&](int t,const Rt&F){if(t%ev&&t!=nt)return;double u=0,x=0,xa=0,cu=0,last=0,lo=1;printf("S %.4f",t*dt);for(int i=1;i<=N;i++){double k=i*dk,w=4*M_PI*k*k,Ui=cc[0][I3(i,t,t)];u+=w*dk*2./3*Ui;x+=w*F.c[0][I2(i,t)];xa+=w*fabs(F.c[0][I2(i,t)]);lo=min(lo,Ui);double d=-w*(7./30*cc[1][I3(i,t,t)]-cc[2][I3(i,t,t)]/15+t*dt*Ui/5);cu+=dk/2*(last+d);last=d;double tw=2*k;if(fabs(tw-lround(tw))<1e-9)printf(" %.1f:%.6f",k,cu+t*dt*k*w*Ui/15);}
    printf("\nV %.4f",t*dt);for(int s=0;s<=t;s+=ev){double c1=0;for(int i=1;i<=N;i++){double k=i*dk;c1+=4*M_PI*k*k*dk*2./3*cc[0][I3(i,t,s)];}printf(" %.1f:%.6f",s*dt,c1);}
    printf("\n%.4f u2 %.6f sigma %.6f  exchange sum/turned over %.1e  lowest U %.1e\n",t*dt,u,cu+dk/2*last,x/(xa+1e-300),lo);fflush(stdout);};
  say(0,F0);
  for(int t=1;t<=nt;t++){for(int ph=0;ph<2;ph++){double h=ph?dt/2:dt,h1=ph?dt/2:0;
      for(int i=1;i<=N;i++){double k=i*dk,E=exp(-nu*k*k*dt);for(int f=0;f<4;f++){for(int s=0;s<t;s++){cc[f][I3(i,t,s)]=E*(cc[f][I3(i,t-1,s)]+h*F0.c[f][I2(i,s)])+h1*F1.c[f][I2(i,s)];g[f][I3(i,t,s)]=E*(g[f][I3(i,t-1,s)]+h*F0.g[f][I2(i,s)])+h1*F1.g[f][I2(i,s)];}
          cc[f][I3(i,t,t)]=f==3?0:E*E*(cc[f][I3(i,t-1,t-1)]+2*h*F0.c[f][I2(i,t-1)])+2*h1*F1.c[f][I2(i,t)];g[f][I3(i,t,t)]=f==0;}}
      prates(t,K,F1);}
    F0=F1;say(t,F0);}}
#endif
