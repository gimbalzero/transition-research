// Round decay without shear, scalars only: the form (Kaneda's step, with or without our viscous terms) and the ordinary pair closure, on evenly spaced sizes fine enough for large slow carriers. Same nodes and time steps as endless.cpp and endless_pairs.cpp.
// usage: round who nu dk N dt T startfile kband [V [every]]     who: form | bare (S, Z off) | pairs | none (no exchange);  startfile: lines "k E(k)" at the nodes, E = 4 pi k² U, int E dk = (3/2) <u'^2>
//   kband: energy at k >= kband is printed (trapezoid, half weight at the edge), or low:high for a band with both edges on the nodes;  V: a uniform random ride of rms V a component, as the limit of a carrier with k -> 0 (acts in pairs only: loss V² k² times the memory)
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <omp.h>
using namespace std;
static int N,nt,TT;static double nu,dk,dt;static inline size_t I2(int i,int t){return (size_t)i*TT+t;}static inline size_t I3(int i,int t,int s){return ((size_t)i*TT+t)*TT+s;}
struct Co{double T,h,S,Z1,Z2,P,D;};
static Co coef(double k,double q,double m,double w){                       // k along z, q in the xz plane, m = k + q; half traces across k
  double c=(m*m-k*k-q*q)/(2*k*q);c=min(1.,max(-1.,c));double s=sqrt(1-c*c),Q[3]={q*s,0,q*c},M[3]={q*s,0,k+q*c},K[3]={0,0,k};
  auto pr=[](const double*n,const double*v,double*o){double n2=n[0]*n[0]+n[1]*n[1]+n[2]*n[2],d=(n[0]*v[0]+n[1]*v[1]+n[2]*v[2])/n2;for(int i=0;i<3;i++)o[i]=v[i]-d*n[i];};
  double Qk[3],Mk[3],Mq[3],MQk[3],QMk[3],QMq[3];pr(Q,K,Qk);pr(M,K,Mk);pr(M,Q,Mq);pr(M,Qk,MQk);pr(Q,Mk,QMk);pr(Q,Mq,QMq);double kQk=k*Qk[2],m2=m*m,pm=(1-M[0]*M[0]/m2+1)/2,pq=(1-Q[0]*Q[0]/(q*q)+1)/2;Co o;
  double x=(m*m+q*q-k*k)/(2*m*q),y=(k*k+q*q-m*m)/(2*k*q),z=(k*k+m*m-q*q)/(2*k*m);double W=2*M_PI/k*q*m*w;
  o.T=4*M_PI*k*m*q*(m/k*(x*y+z*z*z))*w;o.h=W*2*kQk*(Q[0]*Q[0]/2)/m2;o.S=W*-nu*(m2-k*k)*(kQk*pm+MQk[0]*Q[0]/2);o.Z1=W*-nu*(q*q-k*k)*-(Qk[0]*Q[0]/2);o.Z2=W*-nu*(q*q-k*k)*-(Qk[0]*Mq[0]/2+QMq[0]*Q[0]/2);
  o.P=W*(kQk*pm+(MQk[0]+QMk[0])*Q[0]/2+Qk[0]*Mk[0]/2);o.D=W*(kQk*pm+Mk[0]*Qk[0]/2);(void)pq;return o;}
int main(int c,char**v){string who=v[1];nu=atof(v[2]);dk=atof(v[3]);N=atoi(v[4]);dt=atof(v[5]);double T=atof(v[6]);nt=lround(T/dt);TT=nt+1;double kb=atof(v[8]),kh=strchr(v[8],':')?atof(strchr(v[8],':')+1):1e99,V=c>9?atof(v[9]):0;int ev=c>10?atoi(v[10]):max(1,(int)lround(.1/dt));bool pairs=who=="pairs",visc=who=="form",ex=who!="none";
  for(double e:{kb,kh})if(e>0&&e<1e98&&fabs(e/dk-lround(e/dk))>1e-6){puts("BAND EDGE NOT ON THE NODES");return 2;}
  size_t n3=(size_t)(N+1)*TT*TT;vector<double> g(n3,0.),C(n3,0.),J(n3,0.),U((size_t)(N+1)*TT,0.),jm((size_t)(N+1)*TT,0.),jm0=jm;                  // C(t,s), t >= s; J(r,x) = int_0^x C(r,r') dr'
  {FILE*f=fopen(v[7],"r");double k,e;int n=0;while(fscanf(f,"%lf %lf",&k,&e)==2){int i=lround(k/dk);if(i>=1&&i<=N){if(fabs(i*dk-k)>1e-9){puts("START NOT ON THE NODES");return 2;}C[I3(i,0,0)]=U[I2(i,0)]=e/(4*M_PI*k*k);n++;}}fclose(f);if(n!=N){printf("START HAS %d OF %d NODES\n",n,N);return 2;}for(int i=1;i<=N;i++)g[I3(i,0,0)]=1;}
  vector<double> X0(N+1),X1(N+1),F0((size_t)(N+1)*TT),F1=F0,H0=F0,H1=F0;    // F: rate of g; H: rate of C (pairs); X: rate of U; all without viscosity
  auto Cs=[&](int i,int r,int x){return r>=x?C[I3(i,r,x)]:C[I3(i,x,r)];};
  auto rates=[&](int t,vector<double>&X,vector<double>&F,vector<double>&H){
    if(visc||who=="bare"){
      #pragma omp parallel for
      for(int i=1;i<=N;i++){for(int r=0;r<t;r++){double c1=Cs(i,r,t-1),c2=Cs(i,r,t);J[I3(i,r,t)]=J[I3(i,r,t-1)]+dt/2*(c1+c2);jm[I2(i,r)]=jm0[I2(i,r)]+dt/2*(g[I3(i,t-1,r)]+g[I3(i,t,r)]);}J[I3(i,t,0)]=0;for(int x=1;x<=t;x++)J[I3(i,t,x)]=J[I3(i,t,x-1)]+dt/2*(C[I3(i,t,x-1)]+C[I3(i,t,x)]);jm[I2(i,t)]=0;}}
    #pragma omp parallel
    { vector<double> A(TT),h(TT),S(TT),DD(TT),K((size_t)TT*TT),gg(TT),cc(TT);
    #pragma omp for schedule(dynamic,1)
    for(int ik=1;ik<=N;ik++){double k=ik*dk;fill(h.begin(),h.end(),0.);fill(S.begin(),S.end(),0.);fill(DD.begin(),DD.end(),0.);fill(K.begin(),K.end(),0.);double x=0;vector<double> Wt(TT);for(int s=0;s<=t;s++)Wt[s]=t==0?0:(s==0||s==t)?dt/2:dt;
      const double*gk=&g[I3(ik,t,0)],*Uk=&U[I2(ik,0)];
      if(ex)for(int iq=1;iq<=N;iq++){const double*gq=&g[I3(iq,t,0)],*Cq=&C[I3(iq,t,0)],*Jt=&J[I3(iq,t,0)],*Uq=&U[I2(iq,0)];double hs=0,z1=0;if(visc)fill(A.begin(),A.end(),0.);for(int s=0;s<=t;s++)gg[s]=Wt[s]*gk[s]*gq[s]*Uq[s];
        for(int im=max(1,abs(ik-iq));im<=min(N,ik+iq);im++){Co o=coef(k,iq*dk,im*dk,dk*dk*((im==abs(ik-iq)||im==ik+iq)?.5:1));const double*gm=&g[I3(im,t,0)],*Um=&U[I2(im,0)],*Cm=&C[I3(im,t,0)];
          if(pairs){
            #pragma omp simd
            for(int r=0;r<=t;r++){S[r]+=o.P*gm[r]*Cq[r];DD[r]+=o.D*Cq[r]*Cm[r];}}
          else{ double y=0;
            #pragma omp simd reduction(+:y)
            for(int s=0;s<=t;s++)y+=gg[s]*gm[s]*(Um[s]-Uk[s]);
            x+=o.T*y;hs+=o.h;if(visc){z1+=o.Z1;const double*j=&jm[I2(im,0)];
              #pragma omp simd
              for(int r=0;r<=t;r++)A[r]+=o.S*gm[r];
              #pragma omp simd
              for(int r=0;r<=t;r++)S[r]+=o.Z2*Cq[r]*j[r];}}}
        if(!pairs){for(int s=0;s<=t;s++)h[s]+=hs*(Jt[t]-Jt[s]);if(visc)for(int r=0;r<=t;r++){const double*Jr=&J[I3(iq,r,0)];double a=A[r],e=Jr[t],er=Jt[r];double*KK=&K[(size_t)r*TT];
              #pragma omp simd
              for(int s=0;s<=r;s++)KK[s]+=a*(e-Jr[s])+z1*(er-Jt[s]);}}}
      if(pairs){double v2=V*V*k*k;for(int r=0;r<=t;r++){S[r]+=v2*gk[r];DD[r]+=v2*C[I3(ik,t,r)];}
        for(int s=0;s<=t;s++){double o=0,u=0;for(int r=0;r<=t;r++)o-=Wt[r]*S[r]*Cs(ik,r,s);for(int r=0;r<=s;r++)o+=(s==0?0:(r==0||r==s)?dt/2:dt)*DD[r]*g[I3(ik,s,r)];for(int r=s;r<=t&&s<t;r++)u-=((r==s||r==t)?dt/2:dt)*S[r]*g[I3(ik,r,s)];H[I2(ik,s)]=o;F[I2(ik,s)]=u;}X[ik]=2*H[I2(ik,t)];}
      else{X[ik]=x;for(int s=0;s<t;s++){double o=0;if(visc)for(int r=s;r<=t;r++)o+=((r==s||r==t)?dt/2:dt)*(K[(size_t)r*TT+s]+S[r])*g[I3(ik,r,s)];F[I2(ik,s)]=o-h[s]*gk[s];}}
    } } };
  auto say=[&](int t){double a=0,b=0,xs=0,xa=0,lo=1,m=0;for(int i=1;i<=N;i++){double k=i*dk,w=4*M_PI*k*k*dk*2./3;a+=w*U[I2(i,t)];if(k>kb-1e-9&&k<kh+1e-9)b+=w*U[I2(i,t)]*((fabs(k-kb)<1e-9||fabs(k-kh)<1e-9)?.5:1);xs+=w*X0[i];xa+=w*fabs(X0[i]);lo=min(lo,U[I2(i,t)]);m+=w*(pairs?C[I3(i,t,0)]:g[I3(i,t,0)]*U[I2(i,0)]);}
    printf("%.4f u2 %.8f band %.8f v(t)v(0) %.8f exchange %.1e lowest U %.1e\n",t*dt,a,b,m,xs/(xa+1e-300),lo);fflush(stdout);};
  rates(0,X0,F0,H0);say(0);
  for(int t=1;t<=nt;t++){jm0=jm;for(int ph=0;ph<2;ph++){double h=ph?dt/2:dt,h1=ph?dt/2:0;
      #pragma omp parallel for
      for(int i=1;i<=N;i++){double k=i*dk,E=exp(-nu*k*k*dt);U[I2(i,t)]=E*E*(U[I2(i,t-1)]+h*X0[i])+h1*X1[i];for(int s=0;s<t;s++){g[I3(i,t,s)]=E*(g[I3(i,t-1,s)]+h*F0[I2(i,s)])+h1*F1[I2(i,s)];C[I3(i,t,s)]=pairs?E*(C[I3(i,t-1,s)]+h*H0[I2(i,s)])+h1*H1[I2(i,s)]:g[I3(i,t,s)]*U[I2(i,s)];}g[I3(i,t,t)]=1;C[I3(i,t,t)]=U[I2(i,t)];}
      rates(t,X1,F1,H1);}
    swap(X0,X1);swap(F0,F1);swap(H0,H1);if(t%ev==0||t==nt)say(t);}
  if(getenv("DUMP")){FILE*f=fopen(getenv("DUMP"),"wb");for(int i=1;i<=N;i++)for(int s=0;s<=nt;s++){double z[3]={U[I2(i,s)],g[I3(i,nt,s)],X0[i]};fwrite(z,8,3,f);}fclose(f);}
  return 0;}
