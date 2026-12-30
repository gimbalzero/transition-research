// The ordinary pair closure (Kraichnan's direct interaction, read at fixed places, own two-time averages) on settle.cpp's moving net, as a yardstick. U = S y, all averages real (parity).
//   dG(t,s)/dt = L G - int_s^t Sig(t,r) G(r,s) dr                 dC(t,s)/dt = L C - int Sig(t,r) C(r,s) dr + int^s D(t,r) G(s,r)^T dr      dR/dt = L R + X + transpose + stirring
//   Sig_k(t,r) = P_k sum_q [ (k C_q k_r) G_m + (G_m C_q^T k) q_r^T + (C_q k_r)(G_m^T k)^T + (C_q G_m^T k) q_r^T ],  m = k + q      D_k(t,r) = P_k sum_(p+q=k) [ (k C_q k_r) C_p + (C_p k_r)(C_q^T k)^T ] P_k_r
// usage: pairs S f nu K2 dt J T every out [start [mode]]     mode 1: no exchange
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <map>
#include <array>
#include <omp.h>
using namespace std; typedef array<double,9> M3; typedef array<double,3> V3; typedef array<int,3> L3; static double S,nu;
static double dot(const V3&a,const V3&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static M3 mul(const M3&a,const M3&b){M3 o;for(int i=0;i<3;i++)for(int j=0;j<3;j++)o[3*i+j]=a[3*i]*b[j]+a[3*i+1]*b[3+j]+a[3*i+2]*b[6+j];return o;}
static M3 mulT(const M3&a,const M3&b){M3 o;for(int i=0;i<3;i++)for(int j=0;j<3;j++)o[3*i+j]=a[3*i]*b[3*j]+a[3*i+1]*b[3*j+1]+a[3*i+2]*b[3*j+2];return o;}
static M3 tr(const M3&a){return {a[0],a[3],a[6],a[1],a[4],a[7],a[2],a[5],a[8]};}
static void add(M3&o,double c,const M3&a){for(int i=0;i<9;i++)o[i]+=c*a[i];}
static const M3 Z9={},Id={1,0,0,0,1,0,0,0,1};
static M3 proj(const V3&k){M3 o=Id;double q=dot(k,k);for(int i=0;i<3;i++)for(int j=0;j<3;j++)o[3*i+j]-=k[i]*k[j]/q;return o;}
static V3 wave(const L3&n,double t){return {(double)n[0],n[1]-S*t*n[0],(double)n[2]};}
static M3 Lop(const V3&k){M3 o=Z9;double k2=dot(k,k);for(int i=0;i<3;i++)o[3*i+1]+=2*k[i]*k[0]*S/k2;o[1]-=S;for(int i=0;i<3;i++)o[4*i]-=nu*k2;return o;}
static M3 prop(const L3&n,double t,double dt){int ns=4;double h=dt/ns;M3 y=Id;for(int i=0;i<ns;i++){double a=t+i*h;M3 L0=Lop(wave(n,a)),L1=Lop(wave(n,a+h/2)),L2=Lop(wave(n,a+h));
  M3 a1=mul(L0,y),x=y;add(x,h/2,a1);M3 a2=mul(L1,x);x=y;add(x,h/2,a2);M3 a3=mul(L1,x);x=y;add(x,h,a3);M3 a4=mul(L2,x);add(y,h/6,a1);add(y,h/3,a2);add(y,h/3,a3);add(y,h/6,a4);}return y;}
static double low(const M3&R,const V3&k){V3 a=fabs(k[0])>fabs(k[2])?V3{0,0,1}:V3{1,0,0};double c=dot(a,k)/dot(k,k);for(int i=0;i<3;i++)a[i]-=c*k[i];double s=sqrt(dot(a,a));for(auto&x:a)x/=s;V3 b={k[1]*a[2]-k[2]*a[1],k[2]*a[0]-k[0]*a[2],k[0]*a[1]-k[1]*a[0]};s=sqrt(dot(b,b));for(auto&x:b)x/=s;
  auto q=[&](const V3&x,const V3&y){double z=0;for(int i=0;i<3;i++)for(int j=0;j<3;j++)z+=x[i]*R[3*i+j]*y[j];return z;};double A=q(a,a),B=(q(a,b)+q(b,a))/2,C=q(b,b);return (A+C)/2-sqrt((A-C)*(A-C)/4+B*B);}
struct Slot{L3 n;int b,d;bool live;vector<double> C,G,Sg,D;vector<M3> NC,NG;M3 X;};   // C, G: [row r][comp][column s], rings of W; Sg, D at the present row
int main(int c,char**v){ S=atof(v[1]);double f=atof(v[2]);nu=atof(v[3]);double K2=atof(v[4]),dt=atof(v[5]);int J=atoi(v[6]);double T=atof(v[7]);int every=atoi(v[8]);double start=c>10?atof(v[10]):.02;int mode=c>11?atoi(v[11]):0;
  int W=J+1,nt=lround(T/dt),B=(int)ceil(sqrt(K2)),per=S>0?lround(1/(S*dt)):lround(1/dt); auto w=[&](int i){return i%W;}; auto Q=[&](const V3&k){return dot(k,k)<=3.2?f:0.;}; auto alive=[&](const V3&k){double a=dot(k,k);return a<=K2&&a>1e-9;};
  vector<Slot*> sl;map<L3,int> id; auto rep=[](const L3&n){return n[0]>0||(n[0]==0&&(n[1]>0||(n[1]==0&&n[2]>0)));}; auto neg=[](const L3&n){return L3{-n[0],-n[1],-n[2]};}; auto find=[&](const L3&n){auto it=id.find(rep(n)?n:neg(n));return it==id.end()?-1:it->second;};
  auto get=[&](const vector<double>&A,int r,int s){M3 o;const double*a=A.data()+(size_t)w(r)*9*W+w(s);for(int e=0;e<9;e++)o[e]=a[e*W];return o;}; auto put=[&](vector<double>&A,int r,int s,const M3&m){double*a=A.data()+(size_t)w(r)*9*W+w(s);for(int e=0;e<9;e++)a[e*W]=m[e];};
  auto enter=[&](int i){for(int a=0;a<=B;a++)for(int z=-B;z<=B;z++){int sh=lround(S*i*dt*a);for(int y=sh-B-1;y<=sh+B+1;y++){L3 n={a,y,z};if(!rep(n)||!alive(wave(n,i*dt))||id.count(n))continue;Slot*s=new Slot;s->n=n;s->b=i;s->d=1<<30;s->live=1;s->C.assign((size_t)W*9*W,0);s->G=s->C;s->Sg.assign(9*W,0);s->D=s->Sg;s->NC.assign(W,Z9);s->NG=s->NC;s->X=Z9;int u=sl.size();for(size_t x=0;x<sl.size();x++)if(!sl[x]){u=x;break;}if(u==(int)sl.size())sl.push_back(0);sl[u]=s;id[n]=u;}}};
  bool bal=getenv("BAL");double bb[3][3]={{0}},bR[4]={0};int bn=0,bfrom=1<<30;double cu[2][4][2]={},cR[2]={0};int cn[2]={0};auto cw=[&](int lag,int x){int n=lround(.5*(x+1)/dt);return lag<n?1.:lag==n?.5:0.;};   // return and loss with the memory cut at look-back ages .5 to 2 (plan_return.md): mean over the period, and whole times only
                // as in settle.cpp
  auto rates=[&](int i){ int s0=max(0,i-J);double t=i*dt;vector<double> tt(W,0.);for(int r=s0;r<=i;r++)tt[w(r)]=r*dt;
    #pragma omp parallel for schedule(dynamic,1)
    for(size_t u=0;u<sl.size();u++){Slot*s=sl[u];if(!s||!s->live)continue;L3 n=s->n;V3 k=wave(n,t);M3 Pk=proj(k);vector<double> A(9*W,0.),E(9*W,0.);
      if(mode!=1)for(size_t x=0;x<sl.size();x++)if(sl[x]&&sl[x]->live)for(int sg=1;sg>=-1;sg-=2){Slot*q=sl[x];L3 nq={sg*q->n[0],sg*q->n[1],sg*q->n[2]},nm={n[0]+nq[0],n[1]+nq[1],n[2]+nq[2]},np={n[0]-nq[0],n[1]-nq[1],n[2]-nq[2]};
        const double*c=q->C.data()+(size_t)w(i)*9*W; int um=find(nm),up=find(np);
        if(um>=0&&sl[um]->live){const double*g=sl[um]->G.data()+(size_t)w(i)*9*W;
          #pragma omp simd
          for(int j=0;j<W;j++){double kr[3]={(double)n[0],n[1]-S*tt[j]*n[0],(double)n[2]},qr[3]={(double)nq[0],nq[1]-S*tt[j]*nq[0],(double)nq[2]},ck[3],kc[3],gk[3];
            for(int a=0;a<3;a++){ck[a]=c[(3*a)*W+j]*kr[0]+c[(3*a+1)*W+j]*kr[1]+c[(3*a+2)*W+j]*kr[2];kc[a]=c[a*W+j]*k[0]+c[(3+a)*W+j]*k[1]+c[(6+a)*W+j]*k[2];gk[a]=g[a*W+j]*k[0]+g[(3+a)*W+j]*k[1]+g[(6+a)*W+j]*k[2];}
            double kck=k[0]*ck[0]+k[1]*ck[1]+k[2]*ck[2];
            for(int a=0;a<3;a++){double h=g[(3*a)*W+j]*kc[0]+g[(3*a+1)*W+j]*kc[1]+g[(3*a+2)*W+j]*kc[2]+c[(3*a)*W+j]*gk[0]+c[(3*a+1)*W+j]*gk[1]+c[(3*a+2)*W+j]*gk[2];for(int b=0;b<3;b++)A[(3*a+b)*W+j]+=kck*g[(3*a+b)*W+j]+h*qr[b]+ck[a]*gk[b];}}}
        if(up>=0&&sl[up]->live){const double*p=sl[up]->C.data()+(size_t)w(i)*9*W;
          #pragma omp simd
          for(int j=0;j<W;j++){double kr[3]={(double)n[0],n[1]-S*tt[j]*n[0],(double)n[2]},ck[3],kc[3],pk[3];
            for(int a=0;a<3;a++){ck[a]=c[(3*a)*W+j]*kr[0]+c[(3*a+1)*W+j]*kr[1]+c[(3*a+2)*W+j]*kr[2];kc[a]=c[a*W+j]*k[0]+c[(3+a)*W+j]*k[1]+c[(6+a)*W+j]*k[2];pk[a]=p[(3*a)*W+j]*kr[0]+p[(3*a+1)*W+j]*kr[1]+p[(3*a+2)*W+j]*kr[2];}
            double kck=k[0]*ck[0]+k[1]*ck[1]+k[2]*ck[2];for(int a=0;a<3;a++)for(int b=0;b<3;b++)E[(3*a+b)*W+j]+=kck*p[(3*a+b)*W+j]+pk[a]*kc[b];}}}
      int bk=max(s0,s->b);auto col=[&](const vector<double>&A,int r){M3 o;for(int e=0;e<9;e++)o[e]=A[e*W+w(r)];return o;};vector<M3> Sr(W),Dr(W);for(int r=bk;r<=i;r++){Sr[w(r)]=mul(Pk,col(A,r));Dr[w(r)]=mul(mul(Pk,col(E,r)),proj(wave(n,r*dt)));}
      for(int y=bk;y<=i;y++){M3 g=Z9,o=Z9;for(int r=bk;r<=i;r++){double h=(r==s0||r==i)?dt/2:dt;        // a wave that has come in counts fully from its first moment, as it does for its partners: else energy leaks (found by a judge)
        add(o,-h,mul(Sr[w(r)],r>=y?get(s->C,r,y):tr(get(s->C,y,r))));if(r>=y&&y<i){double h2=(r==y||r==i)?dt/2:dt;add(g,-h2,mul(Sr[w(r)],get(s->G,r,y)));}if(r<=y){double h3=(r==s0||r==y)?dt/2:dt;add(o,h3,mulT(Dr[w(r)],get(s->G,y,r)));}}
        s->NC[w(y)]=o;s->NG[w(y)]=g;} M3 h=s->NC[w(i)];s->X=h;add(s->X,1,tr(h));
      if(bal&&i>=bfrom&&n[0]==0&&n[1]==0&&n[2]==1){const int ij[3][2]={{1,1},{0,1},{0,0}};for(int z=0;z<3;z++){int a=ij[z][0],b=ij[z][1];for(int r=bk;r<=i;r++){double w1=(r==s0||r==i)?dt/2:dt;M3 G=get(s->G,i,r),c=get(s->C,i,r),D=mulT(Dr[w(r)],G);const M3&Q=Sr[w(r)];bb[z][0]+=w1*(D[3*a+b]+D[3*b+a]);for(int j=0;j<2;j++){double v=-w1*(Q[3*a+j]*c[3*b+j]+Q[3*b+j]*c[3*a+j]);bb[z][1+j]+=v;if(z==0)for(int x=0;x<4;x++){cu[0][x][j]+=cw(i-r,x)*v;if(i%per==0)cu[1][x][j]+=cw(i-r,x)*v;}}}}} } };
  enter(0);double Est=0,cg=0,cv=0,co=0,cs=0,worst=0;for(auto s:sl){V3 k=wave(s->n,0);M3 p=proj(k),r=Z9;add(r,dot(k,k)<=3.2?start:0,p);put(s->C,0,0,r);put(s->G,0,0,p);Est+=r[0]+r[4]+r[8];}rates(0);FILE*fo=fopen(v[9],"wb");
  auto flow=[&](int i,double h){for(auto s:sl)if(s&&s->live){M3 R=get(s->C,i,i);V3 k=wave(s->n,i*dt);cg-=h*2*S*R[1];cv+=h*2*nu*dot(k,k)*(R[0]+R[4]+R[8]);cs+=h*2*Q(k);}};
  printf("# t energy <u1u2> lowest/E wave(at t) exchange-sum/E | since the start: gain, viscous loss, carried out, stirred, left over\n");
  for(int i=1;i<=nt;i++){double t0=(i-1)*dt,t=i*dt;flow(i-1,dt/2);
    for(size_t u=0;u<sl.size();u++){Slot*s=sl[u];if(!s)continue;if(s->live&&!alive(wave(s->n,t))){M3 R=get(s->C,i-1,i-1);co+=R[0]+R[4]+R[8];id.erase(s->n);delete s;sl[u]=0;}} enter(i);int s0=max(0,i-J);
    vector<vector<M3>> C0(sl.size()),G0(sl.size());vector<M3> X0(sl.size()),Y(sl.size());
    for(size_t u=0;u<sl.size();u++)if(sl[u]){C0[u]=sl[u]->NC;G0[u]=sl[u]->NG;X0[u]=sl[u]->X;Y[u]=prop(sl[u]->n,t0,dt);}
    for(int ev=0;ev<3;ev++){double h=ev?dt/2:dt;
      #pragma omp parallel for
      for(size_t u=0;u<sl.size();u++)if(sl[u]){Slot*s=sl[u];V3 k=wave(s->n,t),k0=wave(s->n,t0);M3 p=proj(k),R=Z9;double*a=s->C.data()+(size_t)w(i)*9*W,*g=s->G.data()+(size_t)w(i)*9*W;for(int e=0;e<9*W;e++)if(e%W!=w(i))a[e]=g[e]=0;
        if(s->b<i){for(int y=max(s0,s->b);y<i;y++){M3 x=get(s->C,i-1,y),z=get(s->G,i-1,y);if(y==i-1){}add(x,h,C0[u][w(y)]);add(z,h,G0[u][w(y)]);x=mul(Y[u],x);z=mul(Y[u],z);if(ev){add(x,dt/2,s->NC[w(y)]);add(z,dt/2,s->NG[w(y)]);}put(s->C,i,y,x);put(s->G,i,y,z);}
          R=get(s->C,i-1,i-1);add(R,h,X0[u]);add(R,dt/2*Q(k0),proj(k0));R=mulT(mul(Y[u],R),Y[u]);add(R,dt/2*Q(k),p);if(ev)add(R,dt/2,s->X);}
        put(s->C,i,i,R);put(s->G,i,i,p);}
      if(bal&&i>nt-per&&ev==2)bfrom=i;rates(i);bfrom=1<<30;}
    if(bal&&i>nt-per){int u=find(L3{0,0,1});M3 R=get(sl[u]->C,i,i);bR[0]+=R[4];bR[1]+=R[1];bR[2]+=R[0];bR[3]+=sl[u]->X[4];bn++;cR[0]+=R[4];cn[0]++;if(i%per==0){cR[1]+=R[4];cn[1]++;}}
    flow(i,dt/2);double E=0,uv=0,xs=0,lo=1e9;V3 kw={0,0,0};int nk=0;for(auto s:sl)if(s){M3 R=get(s->C,i,i);V3 k=wave(s->n,t);nk++;E+=R[0]+R[4]+R[8];uv+=2*R[1];xs+=s->X[0]+s->X[4]+s->X[8];if(s->b<i){double l=low(R,k);if(l<lo){lo=l;kw=k;}}} worst=min(worst,lo/E);
    if(i%every==0||i==nt){printf("%.3f %.6f %.6f %.3e (%.2f,%.2f,%.2f) %.1e | %.4f %.4f %.4f %.4f %.1e\n",t,E,uv,lo/E,kw[0],kw[1],kw[2],xs/E,cg,cv,co,cs,Est+cg+cs-cv-co-E);fflush(stdout);}
    if(!isfinite(E)||E>1e4){puts("RUN-OFF");break;}
    if(i%per==0){double hd[2]={t,(double)nk};fwrite(hd,8,2,fo);for(auto s:sl)if(s){V3 k=wave(s->n,t);M3 R=get(s->C,i,i);fwrite(k.data(),8,3,fo);fwrite(R.data(),8,9,fo);}}
  } fclose(fo);if(bal&&bn){const char*nm[3]={"u2u2","u1u2","u1u1"};for(int z=0;z<3;z++)printf("BAL %s: R %.6f gain %.6f with C_k(.,1) %.6f with C_k(.,2) %.6f sum %.6f\n",nm[z],bR[z]/bn,bb[z][0]/bn,bb[z][1]/bn,bb[z][2]/bn,(bb[z][0]+bb[z][1]+bb[z][2])/bn);printf("BAL X22 of the program %.6f\n",bR[3]/bn);for(int m=0;m<2;m++){printf("CUT %s: R22 %.6f, return and loss over R22 at ages .5 1 1.5 2:",m?"whole times":"period mean",cR[m]/cn[m]);for(int x=0;x<4;x++)printf("  %.4f %.4f",cu[m][x][0]/cR[m],-cu[m][x][1]/cR[m]);puts("");}}printf("lowest over the whole run %.3e\n",worst);}
