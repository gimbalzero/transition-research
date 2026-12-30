// (1),(3)-(8) of push/next-form with C = G R(s), stirred, on a net of waves that moves with the shear U = S y. All averages real (parity).
// usage: settle S f nu K2 dt J T net way every out [start [answers]];   net 2: the memory of the CUT equations (page 3c): a coupling at r counts only if k, q and k+q are all in the net at r; a wave that leaves is a loss at once.
//   net 3: the same on the fluid's TRUE paths (page 3c, A): the path moves with every partner while it is in, so one whose product is dropped costs the full carrying loss. For deciding runs.
//   net 1: loss by partners that lead out is kept (first runs), 0: such partners dropped. Both are wrong at second order for the cut equations (cut.py).
//   K2 < 0: fixed labels, cube of half side -K2.   way: 0 full answers, 1 bent swirl by linear motion, 2 no scattered part, 3 no exchange
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <map>
#include <array>
#include <algorithm>
#include <omp.h>
#include <ctime>
#include <string>
#include <unistd.h>
using namespace std; typedef array<double,9> M3; typedef array<double,3> V3; typedef array<int,3> L3;
static double S,nu,start=.02;static bool cube=0;
static inline double dot(const V3&a,const V3&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static inline M3 mul(const M3&a,const M3&b){M3 o;for(int i=0;i<3;i++)for(int j=0;j<3;j++)o[3*i+j]=a[3*i]*b[j]+a[3*i+1]*b[3+j]+a[3*i+2]*b[6+j];return o;}
static inline M3 mulT(const M3&a,const M3&b){M3 o;for(int i=0;i<3;i++)for(int j=0;j<3;j++)o[3*i+j]=a[3*i]*b[3*j]+a[3*i+1]*b[3*j+1]+a[3*i+2]*b[3*j+2];return o;}
static inline V3 mv(const M3&a,const V3&v){return {a[0]*v[0]+a[1]*v[1]+a[2]*v[2],a[3]*v[0]+a[4]*v[1]+a[5]*v[2],a[6]*v[0]+a[7]*v[1]+a[8]*v[2]};}
static inline V3 mtv(const M3&a,const V3&v){return {a[0]*v[0]+a[3]*v[1]+a[6]*v[2],a[1]*v[0]+a[4]*v[1]+a[7]*v[2],a[2]*v[0]+a[5]*v[1]+a[8]*v[2]};}
static inline void add(M3&o,double c,const M3&a){for(int i=0;i<9;i++)o[i]+=c*a[i];}
static inline void out(M3&o,double c,const V3&a,const V3&b){for(int i=0;i<3;i++)for(int j=0;j<3;j++)o[3*i+j]+=c*a[i]*b[j];}
static const M3 Z9={0,0,0,0,0,0,0,0,0},Id={1,0,0,0,1,0,0,0,1};
static M3 proj(const V3&k){M3 o=Id;out(o,-1/dot(k,k),k,k);return o;}
static V3 wave(const L3&n,double t){return {(double)n[0],n[1]-S*t*n[0],(double)n[2]};}
static M3 Lop(const V3&k){M3 o=Z9;double k2=dot(k,k);V3 kA={0,k[0]*S,0};out(o,2/k2,k,kA);o[1]-=S;for(int i=0;i<3;i++)o[4*i]-=nu*k2;return o;}
static M3 prop(const L3&n,double t,double dt){int ns=4;double h=dt/ns;M3 y=Id;for(int i=0;i<ns;i++){double a=t+i*h;M3 L0=Lop(wave(n,a)),L1=Lop(wave(n,a+h/2)),L2=Lop(wave(n,a+h));
  M3 a1=mul(L0,y),x=y;add(x,h/2,a1);M3 a2=mul(L1,x);x=y;add(x,h/2,a2);M3 a3=mul(L1,x);x=y;add(x,h,a3);M3 a4=mul(L2,x);add(y,h/6,a1);add(y,h/3,a2);add(y,h/3,a3);add(y,h/6,a4);}return y;}
static double low(const M3&R,const V3&k){V3 a=fabs(k[0])>fabs(k[2])?V3{0,0,1}:V3{1,0,0};double c=dot(a,k)/dot(k,k);for(int i=0;i<3;i++)a[i]-=c*k[i];double s=sqrt(dot(a,a));for(auto&x:a)x/=s;
  V3 b={k[1]*a[2]-k[2]*a[1],k[2]*a[0]-k[0]*a[2],k[0]*a[1]-k[1]*a[0]};s=sqrt(dot(b,b));for(auto&x:b)x/=s;double A=dot(a,mv(R,a)),B=dot(a,mv(R,b)),C=dot(b,mv(R,b));return (A+C)/2-sqrt((A-C)*(A-C)/4+B*B);}
struct Slot{L3 n;int b,d;bool live;vector<double>G,C,I,J,J0,N,N0,GL,E,E0;vector<M3>R;M3 X,X0,Y;};   // arrays [row][comp][col], ring in both
int main(int c,char**v){
  S=atof(v[1]);double f=atof(v[2]);nu=atof(v[3]);double K2=atof(v[4]),dt=atof(v[5]);int J=atoi(v[6]);double T=atof(v[7]);int net=atoi(v[8]),leaky=net==1,way=atoi(v[9]),every=atoi(v[10]);const char*of=v[11];if(c>12)start=atof(v[12]);if(K2<0){cube=1;K2=K2*K2;}
  int W=J+1,P=(W+7)/8*8,nt=lround(T/dt); auto w_=[&](int i){return ((i%W)+W)%W;}; auto alive=[&](const V3&k){double a=dot(k,k);return a<=K2&&a>1e-9;}; auto Q=[&](const V3&k){return dot(k,k)<=3.2?f:0.;};
  vector<Slot*> sl; map<L3,int> id; int B=(int)ceil(sqrt(K2));
  auto rep=[](L3 n){return n[0]>0||(n[0]==0&&(n[1]>0||(n[1]==0&&n[2]>0)));}; auto neg=[](L3 n){return L3{-n[0],-n[1],-n[2]};};
  auto find=[&](const L3&n){auto it=id.find(rep(n)?n:neg(n));return it==id.end()?-1:it->second;};
  auto enter=[&](int i){if(cube&&i)return;for(int a=0;a<=B;a++)for(int z=-B;z<=B;z++){int sh=(int)lround(S*i*dt*a);for(int y=sh-B-1;y<=sh+B+1;y++){L3 n={a,y,z};if(!rep(n)||(cube?max(abs(n[0]),max(abs(y),abs(z)))>B:!alive(wave(n,i*dt)))||id.count(n))continue;
      Slot*s=new Slot;s->n=n;s->b=i;s->d=1<<30;s->live=1;s->G.assign((size_t)W*9*P,0);s->C=s->G;s->I.assign((size_t)W*12*P,0);s->J.assign(12*P,0);s->J0=s->J;s->N.assign(9*P,0);s->N0=s->N;s->GL=s->N;s->E=s->E0=s->N;s->R.assign(W,Z9);s->X=s->X0=Z9;s->Y=Id;
      int u=-1;for(size_t x=0;x<sl.size();x++)if(!sl[x]){u=x;break;}if(u<0){u=sl.size();sl.push_back(0);}sl[u]=s;id[n]=u;}}};
  #define AT(A,nc,r,e) (A.data()+((size_t)w_(r)*(nc)+(e))*P)
  auto G3=[&](const double*a,int s){M3 o;for(int e=0;e<9;e++)o[e]=a[e*P+w_(s)];return o;};
  auto put=[&](double*a,int s,const M3&m){for(int e=0;e<9;e++)a[e*P+w_(s)]=m[e];};
  auto refresh=[&](int i){ int s0=max(0,i-J);                       // rows and columns that end at i: C, I, J
    #pragma omp parallel for schedule(dynamic,4)
    for(size_t u=0;u<sl.size();u++){Slot*s=sl[u];if(!s)continue;double t=i*dt;
      double*Gi=AT(s->G,9,i,0),*Ci=AT(s->C,9,i,0);
      for(int r=s0;r<=i;r++)put(Ci,r,s->live?mul(G3(Gi,r),s->R[w_(r)]):Z9);
      for(int r=s0;r<i;r++){double*I=AT(s->I,12,r,0);M3 a=Z9;if(r>=s->b&&i-1<=s->d){a=i-1>=r?G3(AT(s->C,9,i-1,0),r):Z9;}M3 b=G3(Ci,r);double tp=(i-1)*dt;int x=w_(i),y=w_(i-1);
        for(int p=0;p<3;p++){for(int q=0;q<3;q++)I[(3*p+q)*P+x]=I[(3*p+q)*P+y]+dt/2*(a[3*q+p]+b[3*q+p]);I[(9+p)*P+x]=I[(9+p)*P+y]+dt/2*(tp*a[3+p]+t*b[3+p]);}}
      {double*I=AT(s->I,12,i,0);M3 a=G3(Ci,s0);for(int e=0;e<12;e++)I[e*P+w_(s0)]=0;for(int r=s0+1;r<=i;r++){M3 b=G3(Ci,r);int x=w_(r),y=w_(r-1);
        for(int p=0;p<3;p++){for(int q=0;q<3;q++)I[(3*p+q)*P+x]=I[(3*p+q)*P+y]+dt/2*(a[3*p+q]+b[3*p+q]);I[(9+p)*P+x]=I[(9+p)*P+y]+dt/2*((r-1)*dt*a[3*p+1]+r*dt*b[3*p+1]);}a=b;}}
      if(s->live)for(int r=max(s0,s->b);r<=i;r++){int x=w_(r);if(r==i){for(int e=0;e<12;e++)s->J[e*P+x]=0;continue;}        // int G(r1,r)^T dr1, and with r1 (y column of the wave)
        M3 b=way==1?G3(s->GL.data(),r):G3(Gi,r),a=way==1?G3(s->N0.data(),r):G3(AT(s->G,9,i-1,0),r);     // N0 doubles as the old linear row when way==1 (set in the step)
        for(int p=0;p<3;p++){for(int q=0;q<3;q++)s->J[(3*p+q)*P+x]=s->J0[(3*p+q)*P+x]+dt/2*(a[3*q+p]+b[3*q+p]);s->J[(9+p)*P+x]=s->J0[(9+p)*P+x]+dt/2*((i-1)*dt*a[3+p]+t*b[3+p]);}}
    }};
  // BAL set: balance of the longest streak (0,0,1), u2² (and u1u2, u1²) in parts, mean over the last shear period: gain, part of the loss that goes with C_k(.,1), with C_k(.,2). Changes nothing else.
  bool bal=getenv("BAL");double bb[3][3]={{0}},bR[4]={0};int bn=0,bfrom=1<<30;double cu[2][4][2]={},cR[2]={0};int cn[2]={0};auto cw=[&](int lag,int x){int n=lround(.5*(x+1)/dt);return lag<n?1.:lag==n?.5:0.;};   // return and loss with the memory cut at look-back ages .5 to 2 (plan_return.md): mean over the period, and whole times only
  
  vector<vector<double>> GLold;
  auto rates=[&](int i){ int s0=max(0,i-J); double t=i*dt; vector<int> kk;for(size_t u=0;u<sl.size();u++)if(sl[u]&&sl[u]->live)kk.push_back(u);
    vector<pair<int,L3>> ps;for(size_t u=0;u<sl.size();u++)if(sl[u]){ps.push_back({(int)u,sl[u]->n});ps.push_back({(int)u,neg(sl[u]->n)});}
    #pragma omp parallel
    { vector<double> K((size_t)W*9*P),H(9*P),A(9*P),cs(3*P),K2x((size_t)W*9*P);
    #pragma omp for schedule(dynamic,1)
    for(size_t z=0;z<kk.size();z++){Slot*s=sl[kk[z]];L3 n=s->n;V3 k=wave(n,t);double k2=dot(k,k);M3 Pk=proj(k);int bk=max(s0,s->b);
      fill(K.begin(),K.end(),0.);fill(H.begin(),H.end(),0.);fill(A.begin(),A.end(),0.);bool ex=0;M3 Xa=Z9;double gy=-S*n[0];M3 lg=Z9;{V3 a={-S*k[1]/k2,S*k[0]/k2,0};out(lg,1,a,k);} // (A^T-A)k k^T/k2
      for(auto&pq:ps){Slot*q=sl[pq.first];L3 nq=pq.second,nm={n[0]+nq[0],n[1]+nq[1],n[2]+nq[2]};if(way==3)break;V3 qt=wave(nq,t),m={k[0]+qt[0],k[1]+qt[1],k[2]+qt[2]};double m2=dot(m,m);if(m2<1e-9)continue;
        int um=find(nm);Slot*sm=um>=0?sl[um]:0;bool ml=sm&&sm->live;if(net==3?!sm&&!q->live:net==2?!sm:!ml&&!leaky)continue;
        int lo=s0,hi=i;if(net==2){lo=max(bk,max(sm->b,q->b));hi=min(i,min(sm->d,q->d));if(lo>hi)continue;}
        if(net==3){if(sm){lo=max(bk,max(sm->b,q->b));hi=min(i,min(sm->d,q->d));}else{lo=1;hi=0;}}   // lo > hi: never all in; the path still moves with q   // the time in which all three are in the net
        auto cvec=[&](const double*I,int s1,double sg,double*o){for(int e=0;e<3;e++){const double*a=I+3*e*P,*b=I+(9+e)*P;double top=a[w_(s1)]*n[0]+a[P+w_(s1)]*n[1]+a[2*P+w_(s1)]*n[2]+b[w_(s1)]*gy;double*x=o+e*P;
            #pragma omp simd
            for(int j=0;j<W;j++)x[j]=sg*(top-(a[j]*n[0]+a[P+j]*n[1]+a[2*P+j]*n[2]+b[j]*gy));
            if(net==2){for(int y=s0;y<lo;y++)x[w_(y)]=x[w_(lo)];for(int y=s1+1;y<=i;y++)x[w_(y)]=0;}}};
        if(net==3&&q->live&&!ml){cvec(AT(q->I,12,i,0),i,1.,cs.data());    // the path slides past a swirl that q doesn't carry: full loss k.c, and the nudge's shift
          for(int j=0;j<W;j++){double x[3]={cs[j],cs[P+j],cs[2*P+j]},kc=k[0]*x[0]+k[1]*x[1]+k[2]*x[2];for(int a=0;a<3;a++){double pc=Pk[3*a]*x[0]+Pk[3*a+1]*x[1]+Pk[3*a+2]*x[2];H[4*a*P+j]+=kc;for(int b=0;b<3;b++)H[(3*a+b)*P+j]+=pc*qt[b];}}}
        if(q->live&&(net<2||ml)){cvec(AT(q->I,12,i,0),i,1.,cs.data());V3 q1=mv(Pk,qt);M3 h=Z9;out(h,2/m2,q1,q1);
          #pragma omp simd
          for(int j=0;j<W;j++){double kc=k[0]*cs[j]+k[1]*cs[P+j]+k[2]*cs[2*P+j];for(int e=0;e<9;e++)H[e*P+j]+=h[e]*kc;}}
        if(way!=2){ double q2=dot(qt,qt);M3 Bq=lg,Bm=lg;{V3 a={0,qt[0]*S,0};out(Bq,2/q2,qt,a);V3 b={0,m[0]*S,0};out(Bm,2/m2,m,b);}for(int e=0;e<3;e++){Bq[4*e]-=nu*(q2-k2);Bm[4*e]-=nu*(m2-k2);} Bq=mul(Pk,Bq);Bm=mul(Pk,Bm);
          int bm=ml?sm->b:0; V3 gn={0,-S*nq[0],0};
          auto part=[&](const M3&Bm,const M3&Bq,vector<double>&K){for(int r=net==3?max(bk,q->b):max(bk,lo);r<=(net==3?i:hi);r++){bool win=net<3||(r>=lo&&r<=hi);double tr=r*dt;V3 kr=wave(n,tr),qr=wave(nq,tr);double*Kr=K.data()+(size_t)w_(r)*9*P;M3 cst=Z9;
            if(win&&ml&&r>=bm&&r>=q->b&&r<=q->d){M3 E=mul(Bm,way==1?G3(sm->GL.data(),r):G3(AT(sm->G,9,i,0),r));cvec(AT(q->I,12,r,0),net==3?i:hi,1.,cs.data());
              const double*c0=cs.data(),*c1=c0+P,*c2=c1+P;
              #pragma omp simd
              for(int j=0;j<W;j++){double kc=kr[0]*c0[j]+kr[1]*c1[j]+kr[2]*c2[j];for(int a=0;a<3;a++){double Ec=E[3*a]*c0[j]+E[3*a+1]*c1[j]+E[3*a+2]*c2[j];for(int b=0;b<3;b++)Kr[(3*a+b)*P+j]+=E[3*a+b]*kc+Ec*qr[b];}}}
            if(net==3?win:net==2||(ml&&r>=bm&&r>=q->b&&r<=q->d)){          // the partner's own path keeps the shift after m has left
              if(q->live){V3 jj;const L3&l=nm;double x=-S*nm[0];bool flip=!(rep(nm));(void)flip;for(int e=0;e<3;e++){const double*a=sm->J.data()+3*e*P,*b=sm->J.data()+(9+e)*P;int y=w_(r);
                  jj[e]=(a[y]*nq[0]+a[P+y]*nq[1]+a[2*P+y]*nq[2]+b[y]*gn[1]);(void)l;(void)x;}
                M3 Cq=mul(Bq,G3(AT(q->C,9,i,0),r));out(cst,-1,mv(Cq,kr),jj);out(cst,-1,mv(Cq,jj),qr);}}
            if(q->live){cvec(AT(q->I,12,i,0),r,-1.,cs.data());                                           // -c_q(r,t) q^T, corrected sign
              for(int a=0;a<3;a++)for(int b=0;b<3;b++){double*o=Kr+(3*a+b)*P,e0=Bq[3*a]*qr[b],e1=Bq[3*a+1]*qr[b],e2=Bq[3*a+2]*qr[b],e3=cst[3*a+b];
                #pragma omp simd
                for(int j=0;j<W;j++)o[j]+=e0*cs[j]+e1*cs[P+j]+e2*cs[2*P+j]+e3;}}
          } };
          part(Bm,Bq,K);
          if(net>=2){bool gm=ml&&!alive(wave(nm,(i+1)*dt)),gq=q->live&&!alive(wave(nq,(i+1)*dt));if(gm||gq){if(!ex)fill(K2x.begin(),K2x.end(),0.);ex=1;M3 no=Z9,all=Z9;add(all,-1,Pk);part(gm?all:no,gq?all:no,K2x);}} } }
      if(way!=2&&way!=3)for(int r=bk;r<=i;r++){M3 o=Z9;const double*Kr=K.data()+(size_t)w_(r)*9*P,*g=AT(s->G,9,r,0);
        for(int s1=bk;s1<=r;s1++){if(s1==i)continue;double w=(r==s1||r==i)?dt/2:dt;int j=w_(s1);for(int a=0;a<3;a++)for(int b=0;b<3;b++)A[(3*a+b)*P+j]+=w*(Kr[3*a*P+j]*g[b*P+j]+Kr[(3*a+1)*P+j]*g[(3+b)*P+j]+Kr[(3*a+2)*P+j]*g[(6+b)*P+j]);}}
      fill(s->E.begin(),s->E.end(),0.);
      if(ex)for(int r=bk;r<=i;r++){const double*Kr=K2x.data()+(size_t)w_(r)*9*P,*g=AT(s->G,9,r,0);
        for(int s1=bk;s1<=r;s1++){if(s1==i)continue;double w=(r==s1||r==i)?dt/2:dt;int j=w_(s1);for(int a=0;a<3;a++)for(int b=0;b<3;b++)s->E[(3*a+b)*P+j]+=w*(Kr[3*a*P+j]*g[b*P+j]+Kr[(3*a+1)*P+j]*g[(3+b)*P+j]+Kr[(3*a+2)*P+j]*g[(6+b)*P+j]);}}
      for(int s1=bk;s1<=i;s1++){int j=w_(s1);M3 g=G3(AT(s->G,9,i,0),s1),h;for(int e=0;e<9;e++)h[e]=H[e*P+j];M3 x=mul(h,g);for(int e=0;e<9;e++)s->N[e*P+j]=A[e*P+j]-x[e];}
      if(way!=3)for(auto&pp:ps){Slot*p=sl[pp.first];if(!p->live)continue;L3 np=pp.second,nq={n[0]-np[0],n[1]-np[1],n[2]-np[2]};int uq=find(nq);if(uq<0||!sl[uq]->live)continue;Slot*q=sl[uq];
        for(int r=max(max(bk,p->b),q->b);r<=i;r++){double w=(r==s0||r==i)?dt/2:dt,tr=r*dt;V3 kr=wave(n,tr),pr=wave(np,tr);M3 Cp=G3(AT(p->C,9,i,0),r),Cq=G3(AT(q->C,9,i,0),r),Gp=G3(AT(p->G,9,i,0),r),Ck=G3(AT(s->C,9,i,0),r),Gk=G3(AT(s->G,9,i,0),r);
          V3 qk=mtv(Cq,k),pk=mtv(Cp,k);M3 g=Z9;add(g,dot(qk,kr),Cp);out(g,1,mv(Cp,kr),qk);out(g,1,mv(Cq,kr),pk);add(g,dot(pk,kr),Cq);add(Xa,.5*w,mulT(g,Gk));
          V3 cp=mv(Cq,pr),ck=mv(Ck,pr);M3 l=mulT(Gp,Ck);V3 kl=mtv(l,k);M3 o=Z9;add(o,dot(k,cp),l);out(o,1,cp,kl);V3 a=mv(Gp,qk),b=mv(Cq,mtv(Gp,k));for(int e=0;e<3;e++)a[e]+=b[e];out(o,1,a,ck);add(Xa,-w,o);
          if(bal&&i>=bfrom&&n[0]==0&&n[1]==0&&n[2]==1){const int ij[3][2]={{1,1},{0,1},{0,0}};M3 gg=mulT(g,Gk);for(int z=0;z<3;z++){int a=ij[z][0],b=ij[z][1];bb[z][0]+=.5*w*(gg[3*a+b]+gg[3*b+a]);
              for(int j=0;j<2;j++){auto part=[&](int a,int b){double c=Ck[3*b+j],kg=k[0]*Gp[j]+k[1]*Gp[3+j]+k[2]*Gp[6+j];V3 ab=mv(Gp,qk);V3 b2=mv(Cq,mtv(Gp,k));return dot(k,cp)*Gp[3*a+j]*c+cp[a]*kg*c+(ab[a]+b2[a])*c*pr[j];};double v=-w*(part(a,b)+part(b,a));bb[z][1+j]+=v;if(z==0)for(int x=0;x<4;x++){cu[0][x][j]+=cw(i-r,x)*v;if(i%lround(1/(S*dt))==0)cu[1][x][j]+=cw(i-r,x)*v;}}}}}}
      Xa=mul(Pk,Xa);for(int a=0;a<3;a++)for(int b=0;b<3;b++)s->X[3*a+b]=Xa[3*a+b]+Xa[3*b+a];
    } } };
  enter(0);for(auto s:sl)if(s){V3 k=wave(s->n,0);M3 p=proj(k);add(s->R[0],dot(k,k)<=3.2?start:0,p);for(int e=0;e<9;e++)s->R[0][e]-=0;put(AT(s->G,9,0,0),0,p);put(s->GL.data(),0,p);}
  refresh(0);rates(0); FILE*fo=fopen(of,getenv("RESUME")&&access((string(of)+".ck").c_str(),R_OK)==0?"r+b":"wb"); int per=S>0?lround(1/(S*dt)):0; double worst=0,E0=0,cg=0,cv=0,co=0,cs=0;auto flow=[&](int i,double w){for(auto s:sl)if(s&&s->live){const M3&R=s->R[w_(i)];V3 k=wave(s->n,i*dt);double tr=R[0]+R[4]+R[8];cg-=w*2*S*R[1];cv+=w*2*nu*dot(k,k)*tr;cs+=w*2*Q(k);}};for(auto s:sl)if(s)E0+=s->R[0][0]+s->R[0][4]+s->R[0][8];
  printf("# t energy <u1u2> lowest/E wave(at t) exchange-sum/E  size of G by age (energy weighted): 1/e age | since the start: gain, viscous loss, carried out, stirred, left over | lowest of R(t)-G R(s) G^T over E\n");
  double Est=0;for(auto s:sl)if(s)Est+=s->R[0][0]+s->R[0][4]+s->R[0][8];
  // saved state, <out>.ck, every CKSEC seconds (default 1200); with RESUME set it goes on from there, bit-identical
  string ck=string(of)+".ck"; int i1=1; const char*cks=getenv("CKSEC"); double cksec=cks?atof(cks):1200; time_t last=time(0);
  auto state=[&](FILE*g,bool sv,int&i){ auto io=[&](void*x,size_t n){if((sv?fwrite(x,1,n,g):fread(x,1,n,g))!=n){printf("STATE FILE BROKEN\n");exit(3);}};
    long pos=sv?ftell(fo):0,ns=sl.size();io(&i,4);io(&pos,8);io(&ns,8);double*q[]={&worst,&E0,&cg,&cv,&co,&cs,&Est};for(double*x:q)io(x,8);
    if(!sv){for(auto s:sl)delete s;sl.assign(ns,0);id.clear();if(ftruncate(fileno(fo),pos)||fseek(fo,pos,SEEK_SET))exit(3);}
    for(long u=0;u<ns;u++){char h=sl[u]!=0;io(&h,1);if(!h)continue;if(!sv){Slot*s=sl[u]=new Slot;s->G.resize((size_t)W*9*P);s->C=s->G;s->I.resize((size_t)W*12*P);s->J.resize(12*P);s->J0=s->J;s->N.resize(9*P);s->N0=s->GL=s->E=s->E0=s->N;s->R.assign(W,Z9);}
      Slot*s=sl[u];io(&s->n,sizeof(L3));io(&s->b,4);io(&s->d,4);io(&s->live,1);for(auto*x:{&s->G,&s->C,&s->I,&s->J,&s->J0,&s->N,&s->N0,&s->GL,&s->E,&s->E0})io(x->data(),x->size()*8);io(s->R.data(),s->R.size()*72);io(&s->X,72);io(&s->X0,72);io(&s->Y,72);if(!sv)id[s->n]=u;} };
  if(getenv("RESUME")){FILE*g=fopen(ck.c_str(),"rb");if(g){int i;state(g,0,i);fclose(g);i1=i+1;printf("# resumed after t = %.3f\n",i*dt);}}
  for(int i=i1;i<=nt;i++){ double t0=(i-1)*dt,t=i*dt; flow(i-1,dt/2);
    for(size_t u=0;u<sl.size();u++){Slot*s=sl[u];if(!s)continue;if(s->live&&!cube&&!alive(wave(s->n,t))){s->live=0;s->d=i-1;const M3&R=s->R[w_(i-1)];co+=R[0]+R[4]+R[8];}if(!s->live&&s->d<i-J){id.erase(s->n);delete s;sl[u]=0;}}
    enter(i);int s0=max(0,i-J);vector<int> kk;for(size_t u=0;u<sl.size();u++)if(sl[u]&&sl[u]->live)kk.push_back(u);
    #pragma omp parallel for
    for(size_t u=0;u<sl.size();u++)if(sl[u]&&!sl[u]->live){Slot*s=sl[u];for(int e=0;e<9;e++)fill(AT(s->G,9,i,e),AT(s->G,9,i,e)+P,0.);s->R[w_(i)]=Z9;}
    vector<vector<double>> No(sl.size()),Eo(sl.size());
    #pragma omp parallel for
    for(size_t z=0;z<kk.size();z++){Slot*s=sl[kk[z]];s->Y=s->b<i?prop(s->n,t0,dt):Id;No[kk[z]]=s->N;Eo[kk[z]]=s->E;s->X0=s->X;s->J0=s->J;
      if(way==1){vector<double> old=s->GL;for(int r=max(s0,s->b);r<i;r++)put(s->GL.data(),r,mul(s->Y,G3(old.data(),r)));put(s->GL.data(),i,proj(wave(s->n,t)));s->N0=old;}}
    bfrom=bal&&i>nt-per?1<<30:1<<30;
    for(int ev=0;ev<3;ev++){                                  // predictor, two corrections
      #pragma omp parallel for
      for(size_t z=0;z<kk.size();z++){Slot*s=sl[kk[z]];V3 k=wave(s->n,t),k0=wave(s->n,t0);M3 p=proj(k);M3 R=Z9;double w=ev?dt/2:dt;
        for(int e=0;e<9;e++)for(int r=0;r<W;r++)if(r!=w_(i))AT(s->G,9,i,e)[r]=0;
        if(s->b<i){R=s->R[w_(i-1)];add(R,w,s->X0);add(R,dt/2*Q(k0),proj(k0));R=mulT(mul(s->Y,R),s->Y);
          for(int r=max(s0,s->b);r<i;r++){M3 g=G3(AT(s->G,9,i-1,0),r);if(way!=3){add(g,w,G3(No[kk[z]].data(),r));if(net>=2)add(g,1,G3(Eo[kk[z]].data(),r));}g=mul(s->Y,g);if(ev)add(g,dt/2,G3(s->N.data(),r));put(AT(s->G,9,i,0),r,g);}
          add(R,dt/2*Q(k),p);if(ev)add(R,dt/2,s->X);}
        put(AT(s->G,9,i,0),i,p);s->R[w_(i)]=R;}
      refresh(i);if(ev<2)rates(i);}
    if(bal&&i>nt-per)bfrom=i;rates(i); flow(i,dt/2);
    if(bal&&i>=bfrom){int u=find(L3{0,0,1});M3 R=sl[u]->R[w_(i)];bR[0]+=R[4];bR[1]+=R[1];bR[2]+=R[0];bR[3]+=sl[u]->X[4];bn++;cR[0]+=R[4];cn[0]++;if(i%per==0){cR[1]+=R[4];cn[1]++;}}
    double E=0,uv=0,lo=1e9,xs=0;V3 kw={0,0,0};vector<double> gs(W,0.);for(int u:kk){Slot*s=sl[u];M3&R=s->R[w_(i)];V3 k=wave(s->n,t);double tr=R[0]+R[4]+R[8];E+=tr;uv+=2*R[1];xs+=s->X[0]+s->X[4]+s->X[8];if(s->b<i){double l=low(R,k);if(l<lo){lo=l;kw=k;}}
      for(int r=max(s0,s->b);r<=i;r++){M3 g=G3(AT(s->G,9,i,0),r);double a=0;for(double x:g)a+=x*x;gs[i-r]+=tr*sqrt(a/2);}}
    int a=1;while(a<=i-s0&&gs[a]>gs[0]*exp(-1.))a++;worst=min(worst,cube?lo/E0:lo/E);
    if(i%every==0||i==nt){double two=0;for(int u:kk){Slot*s=sl[u];V3 k=wave(s->n,t);for(int r=max(s0,s->b);r<i;r++){M3 g=G3(AT(s->G,9,i,0),r),z=mulT(mul(g,s->R[w_(r)]),g),d=s->R[w_(i)];add(d,-1,z);two=min(two,low(d,k));}}
      printf("%.3f %.6f %.6f %.3e (%.2f,%.2f,%.2f) %.1e %s%.2f oldest %.3f | %.4f %.4f %.4f %.4f %.1e | %.2e\n",t,E,uv,lo/E,kw[0],kw[1],kw[2],xs/E,a>i-s0?">":"",a*dt,gs[i-s0]/gs[0],cg,cv,co,cs,Est+cg+cs-cv-co-E,two/E);fflush(stdout);}
    if(!isfinite(E)||E>1e4){printf("RUN-OFF at %.3f\n",t);break;}
    if(per?i%per==0:i%lround(1/dt)==0){int nk=kk.size();double hd[2]={t,(double)nk};fwrite(hd,8,2,fo);for(int u:kk){V3 k=wave(sl[u]->n,t);fwrite(k.data(),8,3,fo);fwrite(sl[u]->R[w_(i)].data(),8,9,fo);}}
    if(i<nt&&difftime(time(0),last)>=cksec){fflush(fo);FILE*g=fopen((ck+".new").c_str(),"wb");int j=i;state(g,1,j);fclose(g);rename((ck+".new").c_str(),ck.c_str());last=time(0);if(getenv("STOPCK"))_exit(9);}
  } unlink(ck.c_str());if(c>13){FILE*fg=fopen(v[13],"wb");for(auto s:sl)if(s&&s->live&&s->b==0&&nt<=J){double h[3]={(double)s->n[0],(double)s->n[1],(double)s->n[2]};fwrite(h,8,3,fg);M3 g=G3(AT(s->G,9,nt,0),0);fwrite(g.data(),8,9,fg);}fclose(fg);}   // answers to a nudge at the start
  fclose(fo);if(bal&&bn){const char*nm[3]={"u2u2","u1u2","u1u1"};for(int z=0;z<3;z++)printf("BAL %s: R %.6f gain %.6f with C_k(.,1) %.6f with C_k(.,2) %.6f sum %.6f\n",nm[z],bR[z]/bn,bb[z][0]/bn,bb[z][1]/bn,bb[z][2]/bn,(bb[z][0]+bb[z][1]+bb[z][2])/bn);printf("BAL X22 of the program %.6f\n",bR[3]/bn);for(int m=0;m<2;m++){printf("CUT %s: R22 %.6f, return and loss over R22 at ages .5 1 1.5 2:",m?"whole times":"period mean",cR[m]/cn[m]);for(int x=0;x<4;x++)printf("  %.4f %.4f",cu[m][x][0]/cR[m],-cu[m][x][1]/cR[m]);puts("");}}
  printf("lowest over the whole run %.3e\n",worst);return 0;}
