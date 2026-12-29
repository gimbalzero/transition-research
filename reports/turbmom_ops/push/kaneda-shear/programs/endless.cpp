// Equations (1)-(8) of push/next-form in an endless box, zeroth and first order in a uniform gradient A (endless_box.md). Decay from independent swirls at t = 0.
// Waves carry their label at t = 0: k(t) = k0 - t A^T k0. R = P(t)[U + a1 e + a2 (k^ e k^)]P(t), G(t,s) = P(t)[g + b1 e + b2 (k^ e k^) + b3 w]P(s), a and b per unit gradient; e, w straining and turning part.
// Every tensor is held as value + first-order part under four test gradients seen from k (along z): two strains across k, one along k, one turn about k. Their projections give a1,a2,b1,b2,b3.
// prints: S t K:sigma up to size K (wave at the time of reading);  V t s:<v(t) v(s)> on the paths, no shear;  then u2, sigma, exchange sum
// usage: endless nu dk N dt T out [mode [flat [one [wd]]]]    mode: 0 all, 1 no exchange, 2 without scattered part (S, Z off), 3 without Z, 4 without S    flat > 0: that density in every size at the start; one: only size number one has any; wd: another width of the start than version 10's 2/9
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <omp.h>
using namespace std;
typedef double V4 __attribute__((vector_size(32)));
struct D{double a;V4 b;};                                                  // value, first-order parts under the four tests
static inline V4 v4(double x){return V4{x,x,x,x};}
static inline D operator*(const D&x,const D&y){return {x.a*y.a,x.a*y.b+x.b*y.a};}
static inline D operator*(double c,const D&x){return {c*x.a,c*x.b};}
static inline D operator+(const D&x,const D&y){return {x.a+y.a,x.b+y.b};}
static inline D operator-(const D&x,const D&y){return {x.a-y.a,x.b-y.b};}
static inline D inv(const D&x){double i=1/x.a;return {i,-i*i*x.b};}
struct Vec{D v[3];};struct Mat{D m[3][3];};
static inline D dot(const Vec&a,const Vec&b){return a.v[0]*b.v[0]+a.v[1]*b.v[1]+a.v[2]*b.v[2];}
static inline Vec mv(const Mat&A,const Vec&x){Vec o;for(int i=0;i<3;i++)o.v[i]=A.m[i][0]*x.v[0]+A.m[i][1]*x.v[1]+A.m[i][2]*x.v[2];return o;}
static inline Vec tv(const Mat&A,const Vec&x){Vec o;for(int i=0;i<3;i++)o.v[i]=A.m[0][i]*x.v[0]+A.m[1][i]*x.v[1]+A.m[2][i]*x.v[2];return o;}
static inline Mat mm(const Mat&A,const Mat&B){Mat o;for(int i=0;i<3;i++)for(int j=0;j<3;j++)o.m[i][j]=A.m[i][0]*B.m[0][j]+A.m[i][1]*B.m[1][j]+A.m[i][2]*B.m[2][j];return o;}
static inline Vec lin(double c,const Vec&x,double d,const Vec&y){Vec o;for(int i=0;i<3;i++)o.v[i]=c*x.v[i]+d*y.v[i];return o;}
static double AT[4][3][3]={{{1,0,0},{0,-1,0},{0,0,0}},{{0,1,0},{1,0,0},{0,0,0}},{{-.5,0,0},{0,-.5,0},{0,0,1}},{{0,1,0},{-1,0,0},{0,0,0}}};
static double shiftw=1;                                                    // 0: waves don't move inside the exchange (as the published weak-shear equations have it)
// one label wave n: its vector at a time, and G or C from scalars
struct Wv{double n[3],n2;V4 np[3];Mat P0,Ma,Mb,Me,Mn,Mw;                    // np = -A^T n;  P(t)P(r) = P0 + t Ma + r Mb;  P0 e P0, (nen) P0, P0 w P0 (first-order parts)
  void set(double x,double y,double z){n[0]=x;n[1]=y;n[2]=z;n2=x*x+y*y+z*z;double p[3][3],d[4][3][3];for(int i=0;i<3;i++)for(int j=0;j<3;j++)p[i][j]=(i==j)-n[i]*n[j]/n2;
    for(int T=0;T<4;T++){double q[3],nq=0;for(int i=0;i<3;i++){q[i]=-(AT[T][0][i]*n[0]+AT[T][1][i]*n[1]+AT[T][2][i]*n[2]);nq+=q[i]*n[i];}for(int i=0;i<3;i++)np[i][T]=q[i];for(int i=0;i<3;i++)for(int j=0;j<3;j++)d[T][i][j]=-(q[i]*n[j]+n[i]*q[j])/n2+2*nq*n[i]*n[j]/n2/n2;}
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){P0.m[i][j]={p[i][j],v4(0)};Ma.m[i][j]=Mb.m[i][j]=Me.m[i][j]=Mn.m[i][j]=Mw.m[i][j]={0,v4(0)};for(int T=0;T<4;T++){double a=0,b=0,e=0,w=0,ne=0;for(int l=0;l<3;l++){a+=d[T][i][l]*p[l][j];b+=p[i][l]*d[T][l][j];for(int m=0;m<3;m++){double es=(AT[T][l][m]+AT[T][m][l])/2,ws=(AT[T][l][m]-AT[T][m][l])/2;e+=p[i][l]*es*p[m][j];w+=p[i][l]*ws*p[m][j];ne+=n[l]*es*n[m]/n2;}}
        Ma.m[i][j].b[T]=a;Mb.m[i][j].b[T]=b;Me.m[i][j].b[T]=e;Mw.m[i][j].b[T]=w;Mn.m[i][j].b[T]=ne*p[i][j];}}}
  Vec at(double t)const{Vec o;for(int i=0;i<3;i++)o.v[i]={n[i],shiftw*t*np[i]};return o;}
  Mat op(double t,double r,double c0,double c1,double c2,double c3)const{Mat o;t*=shiftw*c0;r*=shiftw*c0;for(int i=0;i<3;i++)for(int j=0;j<3;j++)o.m[i][j]={c0*P0.m[i][j].a,t*Ma.m[i][j].b+r*Mb.m[i][j].b+c1*Me.m[i][j].b+c2*Mn.m[i][j].b+c3*Mw.m[i][j].b};return o;}
  Mat proj(double t)const{Mat o;t*=shiftw;for(int i=0;i<3;i++)for(int j=0;j<3;j++)o.m[i][j]={P0.m[i][j].a,t*(Ma.m[i][j].b+Mb.m[i][j].b)};return o;}};
struct S4{double k0,k1,k2,k3;};
static inline S4 pick(const D O[2][2]){double k1=((O[0][0].b[0]-O[1][1].b[0])/2+(O[0][1].b[1]+O[1][0].b[1])/2)/2;return {(O[0][0].a+O[1][1].a)/2,k1,(O[0][0].b[2]+O[1][1].b[2])/2+k1/2,(O[0][1].b[3]-O[1][0].b[3])/2};}
static double nu,dk,dt;static int N,nt,mode=0;
struct State{vector<double> U,a1,a2,g[4];};                                // U[i][t]; g[f][i][t][s]
static int TT;static inline size_t I2(int i,int t){return (size_t)i*TT+t;} static inline size_t I3(int i,int t,int s){return ((size_t)i*TT+t)*TT+s;}
static vector<double> U,a1,a2,g[4];                                       // functions of label wave, time(s)
static vector<double> cum[5],jc[5],jc0[5];                                 // cum[j][i][row r][upper x]: int_0^x C_q(r,r'){1,r'}..; jc[j][i][r]: int_r^t G(r1,r) {1,r1}..
static inline void Cf(int i,int r,int x,double c[4]){                      // C(r,x) = P(r)[c]P(x), both orders
  int hi=r>=x?r:x,lo=r>=x?x:r;double u=U[I2(i,lo)],p=a1[I2(i,lo)],q=a2[I2(i,lo)];double G0=g[0][I3(i,hi,lo)],G1=g[1][I3(i,hi,lo)],G2=g[2][I3(i,hi,lo)],G3=g[3][I3(i,hi,lo)];c[0]=G0*u;c[1]=G0*p+G1*u;c[2]=G0*q+G2*u;c[3]=(r>=x?1:-1)*G3*u;}
static void moments(int t){                                                // everything that ends at time t
  #pragma omp parallel for
  for(int i=1;i<=N;i++){double a[4],b[4];auto put=[&](int r,int x){if(x==0){for(int j=0;j<5;j++)cum[j][I3(i,r,0)]=0;return;}Cf(i,r,x-1,a);Cf(i,r,x,b);double h=dt/2;size_t o=I3(i,r,x),p=o-1;
      cum[0][o]=cum[0][p]+h*(a[0]+b[0]);cum[1][o]=cum[1][p]+h*(a[0]*(x-1)*dt+b[0]*x*dt);for(int j=1;j<4;j++)cum[1+j][o]=cum[1+j][p]+h*(a[j]+b[j]);};
    for(int r=0;r<t;r++)put(r,t);for(int x=0;x<=t;x++)put(t,x);
    for(int r=0;r<=t;r++){size_t o=I2(i,r);if(r==t){for(int j=0;j<5;j++)jc[j][o]=0;continue;}double h=dt/2;size_t p=I3(i,t-1,r),q=I3(i,t,r);
      jc[0][o]=jc0[0][o]+h*(g[0][p]+g[0][q]);jc[1][o]=jc0[1][o]+h*(g[0][p]*(t-1)*dt+g[0][q]*t*dt);for(int j=1;j<4;j++)jc[1+j][o]=jc0[1+j][o]+h*(g[j][p]+g[j][q]);}}}
struct Rate{vector<double> U,a1,a2,g[4];void size(){U.assign(N+1,0);a1=U;a2=U;for(auto&x:g)x.assign((size_t)(N+1)*TT,0);}};
static inline Vec cvec(const Wv&q,const Vec&k0v,const Wv&k,double row,int j){ // the five vectors that go with the five moments: C_q(row, r') k(r')
  Vec o;const Mat*M[3]={&q.Me,&q.Mn,&q.Mw};if(j==0){for(int i=0;i<3;i++){o.v[i]={0,v4(0)};for(int l=0;l<3;l++){o.v[i].a+=q.P0.m[i][l].a*k.n[l];o.v[i].b+=shiftw*row*q.Ma.m[i][l].b*k.n[l];}}}
  else if(j==1){for(int i=0;i<3;i++){o.v[i]={0,v4(0)};for(int l=0;l<3;l++)o.v[i].b+=shiftw*(q.Mb.m[i][l].b*k.n[l]+q.P0.m[i][l].a*k.np[l]);}}
  else for(int i=0;i<3;i++){o.v[i]={0,v4(0)};for(int l=0;l<3;l++)o.v[i].b+=M[j-2]->m[i][l].b*k.n[l];}
  return o;}
static Mat Bw(const Wv&w,const Wv&k,double t){Mat o;t*=shiftw;for(int i=0;i<3;i++)for(int j=0;j<3;j++)o.m[i][j]={0,v4(0)};V4 dw=v4(0),dq=v4(0);for(int l=0;l<3;l++){dw+=2*w.n[l]*w.np[l];dq+=2*k.n[l]*k.np[l];}
  for(int T=0;T<4;T++)for(int i=0;i<3;i++)for(int j=0;j<3;j++){double x=0;for(int l=0;l<3;l++)x+=2*w.n[i]*w.n[l]*AT[T][l][j]/w.n2+(AT[T][l][i]-AT[T][i][l])*k.n[l]*k.n[j]/k.n2;o.m[i][j].b[T]+=x;}
  for(int i=0;i<3;i++){o.m[i][i].a-=nu*(w.n2-k.n2);o.m[i][i].b-=nu*t*(dw-dq);}return o;}
static void rates(int t,Rate&F){                                           // all rates at time t from functions up to t
  double tt=t*dt;
  #pragma omp parallel
  { vector<double> K((size_t)4*TT*TT),H(4*TT);
  #pragma omp for schedule(dynamic,1)
  for(int ik=1;ik<=N;ik++){double k=ik*dk;fill(K.begin(),K.end(),0.);fill(H.begin(),H.end(),0.);double X0=0,X1=0,X2=0;Wv kw;kw.set(0,0,k);Mat Pt=kw.proj(tt);Vec kt=kw.at(tt);
    if(mode!=1)for(int iq=1;iq<=N;iq++)for(int im=abs(ik-iq);im<=min(N,ik+iq);im++){if(im==0)continue;double q=iq*dk,m=im*dk,ct=(m*m-k*k-q*q)/(2*k*q);ct=min(1.,max(-1.,ct));double st=sqrt(1-ct*ct),wt=2*M_PI/k*q*m*dk*dk*((im==abs(ik-iq)||im==ik+iq)?.5:1);
      Wv qw,mw;qw.set(q*st,0,q*ct);mw.set(q*st,0,k+q*ct);Vec dum;Vec qt=qw.at(tt),mt=mw.at(tt),pq=mv(Pt,qt);D im2=inv(dot(mt,mt));
      Vec ct_[5];for(int j=0;j<5;j++)ct_[j]=cvec(qw,dum,kw,tt,j);
      // h: 2 (k.c)(Pq)(Pq)^T/m^2
      {S4 h[5];for(int j=0;j<5;j++){D f=2*wt*(dot(kt,ct_[j])*im2);D O[2][2];for(int a=0;a<2;a++)for(int b=0;b<2;b++)O[a][b]=f*(pq.v[a]*pq.v[b]);h[j]=pick(O);}
        for(int j=0;j<5;j++){const double*c=&cum[j][I3(iq,t,0)];double e=c[t];for(int s=0;s<=t;s++){double x=e-c[s];H[s]+=h[j].k0*x;H[TT+s]+=h[j].k1*x;H[2*TT+s]+=h[j].k2*x;H[3*TT+s]+=h[j].k3*x;}}}
      Mat PBm,PBq;if(mode!=2){PBm=mm(Pt,Bw(mw,kw,tt));PBq=mm(Pt,Bw(qw,kw,tt));if(mode==3||mode==4)for(int a=0;a<3;a++)for(int b=0;b<3;b++)(mode==3?PBq:PBm).m[a][b]={0,v4(0)};}
      for(int r=0;r<=t;r++){double rt=r*dt;double wr=(t==0)?0:(r==0||r==t)?dt/2:dt;Vec kr=kw.at(rt),qr=qw.at(rt),mr=mw.at(rt);double c[4],cp[4],ck[4];size_t o=I3(im,t,r),ok=I3(ik,t,r);Mat Gm=mw.op(tt,rt,g[0][o],g[1][o],g[2][o],g[3][o]);Cf(iq,t,r,c);Mat Cq=qw.op(tt,rt,c[0],c[1],c[2],c[3]);
        if(mode!=2){ Mat Pr=kw.proj(rt),Y=mm(PBm,Gm);double*KK=K.data()+(size_t)r*4*TT;
          for(int j=0;j<5;j++){Vec cj=cvec(qw,dum,kw,rt,j),yc=mv(Y,cj);D kc=dot(kr,cj);D O[2][2];for(int a=0;a<2;a++){D z=kc*Y.m[a][2]+yc.v[a]*qr.v[2];for(int b=0;b<2;b++){O[a][b]=kc*Y.m[a][b]+yc.v[a]*qr.v[b];O[a][b].b+=z.a*Pr.m[2][b].b;}}S4 f=pick(O);
            Vec zc=mv(PBq,ct_[j]);D Q[2][2];for(int a=0;a<2;a++)for(int b=0;b<2;b++){Q[a][b]=-1*(zc.v[a]*qr.v[b]);Q[a][b].b-=(zc.v[a].a*qr.v[2].a)*Pr.m[2][b].b;}S4 z=pick(Q);
            const double*cr=&cum[j][I3(iq,r,0)],*cc=&cum[j][I3(iq,t,0)];double er=cr[t],et=cc[r];
            #pragma omp simd
            for(int s=0;s<=r;s++){double x=wt*(er-cr[s]),y=wt*(et-cc[s]);KK[s]+=f.k0*x+z.k0*y;KK[TT+s]+=f.k1*x+z.k1*y;KK[2*TT+s]+=f.k2*x+z.k2*y;KK[3*TT+s]+=f.k3*x+z.k3*y;}}
          // - C_q(t,r)[k j^T + j q^T],  j = int_r^t G_m(r1,r)^T q(r1) dr1
          Vec jj;{size_t oj=I2(im,r);double J[5];for(int j=0;j<5;j++)J[j]=jc[j][oj];for(int i=0;i<3;i++){jj.v[i]={0,v4(0)};for(int l=0;l<3;l++){jj.v[i].a+=J[0]*mw.P0.m[i][l].a*qw.n[l];jj.v[i].b+=shiftw*(J[0]*rt*mw.Ma.m[i][l].b*qw.n[l]+J[1]*(mw.Mb.m[i][l].b*qw.n[l]+mw.P0.m[i][l].a*qw.np[l]))+(J[2]*mw.Me.m[i][l].b+J[3]*mw.Mn.m[i][l].b-J[4]*mw.Mw.m[i][l].b)*qw.n[l];}}}
          Vec x1=mv(PBq,mv(Cq,kr)),x2=mv(PBq,mv(Cq,jj));D O[2][2];for(int a=0;a<2;a++){D z=x1.v[a]*jj.v[2]+x2.v[a]*qr.v[2];for(int b=0;b<2;b++){O[a][b]=-1*(x1.v[a]*jj.v[b]+x2.v[a]*qr.v[b]);O[a][b].b-=z.a*Pr.m[2][b].b;}}S4 f=pick(O);
          for(int s=0;s<=r;s++){KK[s]+=wt*f.k0;KK[TT+s]+=wt*f.k1;KK[2*TT+s]+=wt*f.k2;KK[3*TT+s]+=wt*f.k3;}}
        // exchange, one time average for three legs; p = m, partner -q
        if(wr>0){Cf(im,t,r,cp);Cf(ik,t,r,ck);Mat Cp=mw.op(tt,rt,cp[0],cp[1],cp[2],cp[3]),Ck=kw.op(tt,rt,ck[0],ck[1],ck[2],ck[3]),Gk=kw.op(tt,rt,g[0][ok],g[1][ok],g[2][ok],g[3][ok]);
          Vec qk=tv(Cq,kt),pk=tv(Cp,kt),pa=mv(Cp,kr),qa=mv(Cq,kr);D d1=dot(qk,kr),d2=dot(pk,kr);Mat ga;for(int a=0;a<3;a++)for(int b=0;b<3;b++)ga.m[a][b]=.5*(d1*Cp.m[a][b]+pa.v[a]*qk.v[b]+qa.v[a]*pk.v[b]+d2*Cq.m[a][b]);
          Vec c2=mv(Cq,mr),ckv=mv(Ck,mr);D kc=dot(kt,c2);Vec gk=tv(Gm,kt),av=mv(Gm,qk),bv=mv(Cq,gk);Vec kl;for(int b=0;b<3;b++)kl.v[b]=Ck.m[b][0]*gk.v[0]+Ck.m[b][1]*gk.v[1]+Ck.m[b][2]*gk.v[2];
          D O[2][2];Mat Q;for(int a=0;a<3;a++)for(int b=0;b<2;b++){D x=ga.m[a][0]*Gk.m[b][0]+ga.m[a][1]*Gk.m[b][1]+ga.m[a][2]*Gk.m[b][2];D l=Gm.m[a][0]*Ck.m[b][0]+Gm.m[a][1]*Ck.m[b][1]+Gm.m[a][2]*Ck.m[b][2];Q.m[a][b]=x-(kc*l+c2.v[a]*kl.v[b]+(av.v[a]+bv.v[a])*ckv.v[b]);}
          for(int a=0;a<2;a++)for(int b=0;b<2;b++){O[a][b]=Pt.m[a][0]*Q.m[0][b]+Pt.m[a][1]*Q.m[1][b]+Pt.m[a][2]*Q.m[2][b];}
          S4 f=pick(O);X0+=2*wr*wt*f.k0;X1+=2*wr*wt*f.k1;X2+=2*wr*wt*f.k2;}
      } }
    double u=U[I2(ik,t)];F.U[ik]=X0;F.a1[ik]=-2*u+X1;F.a2[ik]=4*nu*tt*k*k*u+X2;
    for(int s=0;s<t;s++){double G[4],o[4]={0,0,0,0};for(int f=0;f<4;f++)G[f]=g[f][I3(ik,t,s)];for(int r=s;r<=t;r++){double w=(r==s||r==t)?dt/2:dt;const double*KK=K.data()+(size_t)r*4*TT;double k0=KK[s];size_t p=I3(ik,r,s);double q0=g[0][p];o[0]+=w*k0*q0;for(int f=1;f<4;f++)o[f]+=w*(k0*g[f][p]+KK[f*TT+s]*q0);}
      double h0=H[s];F.g[0][I2(ik,s)]=-h0*G[0]+o[0];F.g[1][I2(ik,s)]=-G[0]-h0*G[1]-H[TT+s]*G[0]+o[1];F.g[2][I2(ik,s)]=2*nu*tt*k*k*G[0]-h0*G[2]-H[2*TT+s]*G[0]+o[2];F.g[3][I2(ik,s)]=-G[0]-h0*G[3]-H[3*TT+s]*G[0]+o[3];}
  } } }
static void alloc(){TT=nt+1;U.assign((size_t)(N+1)*TT,0);a1=U;a2=U;for(auto&x:g)x.assign((size_t)(N+1)*TT*TT,0);for(auto&x:cum)x.assign((size_t)(N+1)*TT*TT,0);for(int j=0;j<5;j++){jc[j].assign((size_t)(N+1)*TT,0);jc0[j]=jc[j];}}
#ifndef TESTING
int main(int c,char**v){nu=atof(v[1]);dk=atof(v[2]);N=atoi(v[3]);dt=atof(v[4]);double T=atof(v[5]);nt=lround(T/dt);if(c>7)mode=atoi(v[7]);double flat=c>8?atof(v[8]):0;int one=c>9?atoi(v[9]):0;double wd=c>10?atof(v[10]):2./9;alloc();   // start U ~ k^2 exp(-wd k^2)
  double z=0;for(int i=1;i<=N;i++){double k=i*dk;z+=4*M_PI*k*k*(k*k*exp(-wd*k*k))*2./3*dk;}for(int i=1;i<=N;i++){double k=i*dk;U[I2(i,0)]=flat>0?flat:k*k*exp(-wd*k*k)/z;if(one&&i!=one)U[I2(i,0)]=0;g[0][I3(i,0,0)]=1;}
  Rate F0,F1;F0.size();F1.size();moments(0);rates(0,F0);FILE*fo=fopen(v[6],"w");int ev=lround(.1/dt);if(ev<1)ev=1;
  auto say=[&](int t,const Rate&F){double u=0,s=0,x=0,xa=0,lo=1;for(int i=1;i<=N;i++){double k=i*dk,w=4*M_PI*k*k*dk;double Ui=U[I2(i,t)];u+=w*2./3*Ui;s-=w*(7./30*a1[I2(i,t)]-a2[I2(i,t)]/15);x+=w*2*F.U[i];xa+=w*2*fabs(F.U[i]);lo=min(lo,Ui);
      if(t%ev==0||t==nt){double gg=0;fprintf(fo,"%.4f %.4f %.8e %.8e %.8e",t*dt,k,Ui,a1[I2(i,t)],a2[I2(i,t)]);for(int f=0;f<4;f++)fprintf(fo," %.13e",g[f][I3(i,t,0)]);fprintf(fo,"\n");(void)gg;}}
    // the turn of P in R(t) itself: P(t)P(t) with U: xy part of the label average, -t(...) handled by a1, a2 of the label and this term
    double turn=0;for(int i=1;i<=N;i++){double k=i*dk;turn+=4*M_PI*k*k*dk*U[I2(i,t)]*t*dt*(1./3-2./15);}                    // <uv> from U dP/dt t, see endless_box.md
    double c0=0;for(int i=1;i<=N;i++){double k=i*dk;c0+=4*M_PI*k*k*dk*2./3*U[I2(i,0)]*g[0][I3(i,t,0)];}
    // sigma up to size K in the wave at the time of reading: label density summed to K, plus what crosses the border, t K E(K)/15, E = 4 pi K^2 U. Shells are differences; borders lie on the grid if dk divides 1/2.
    if(t%ev==0||t==nt){printf("S %.4f",t*dt);double cu=0,last=0;for(int i=1;i<=N;i++){double k=i*dk,d=-4*M_PI*k*k*(7./30*a1[I2(i,t)]-a2[I2(i,t)]/15+t*dt*U[I2(i,t)]/5);cu+=dk/2*(last+d);last=d;double tw=2*k;if(fabs(tw-lround(tw))<1e-9)printf(" %.1f:%.6f",k,cu+t*dt*k*4*M_PI*k*k*U[I2(i,t)]/15);}printf("\n");
      printf("V %.4f",t*dt);for(int s=0;s<=t;s+=ev){double c1=0;for(int i=1;i<=N;i++){double k=i*dk;c1+=4*M_PI*k*k*dk*2./3*U[I2(i,s)]*g[0][I3(i,t,s)];}printf(" %.1f:%.6f",s*dt,c1);}printf("\n");}
    if(t%ev==0||t==nt){printf("%.4f u2 %.6f sigma %.6f  v(t)v(0) %.6f  exchange sum/turned over %.1e  lowest U %.1e\n",t*dt,u,s-turn,c0,x/(xa+1e-300),lo);fflush(stdout);} };
  say(0,F0);vector<double> E(N+1),E2(N+1);for(int i=1;i<=N;i++){double k=i*dk;E[i]=exp(-nu*k*k*dt);E2[i]=E[i]*E[i];}
  for(int t=1;t<=nt;t++){for(int j=0;j<5;j++)jc0[j]=jc[j];
    for(int ph=0;ph<2;ph++){double h=ph?dt/2:dt,h1=ph?dt/2:0;
      for(int i=1;i<=N;i++){size_t o=I2(i,t),p=I2(i,t-1);U[o]=E2[i]*(U[p]+h*F0.U[i])+h1*F1.U[i];a1[o]=E2[i]*(a1[p]+h*F0.a1[i])+h1*F1.a1[i];a2[o]=E2[i]*(a2[p]+h*F0.a2[i])+h1*F1.a2[i];
        for(int s=0;s<t;s++)for(int f=0;f<4;f++){double f0=s<t-1?F0.g[f][I2(i,s)]:(f==1||f==3)?-1.:(f==2?2*nu*(t-1)*dt*i*dk*i*dk:0.);g[f][I3(i,t,s)]=E[i]*(g[f][I3(i,t-1,s)]+h*f0)+h1*F1.g[f][I2(i,s)];}
        g[0][I3(i,t,t)]=1;for(int f=1;f<4;f++)g[f][I3(i,t,t)]=0;}
      moments(t);rates(t,F1);}
    F0=F1;say(t,F0);}
  fclose(fo);}
#endif
