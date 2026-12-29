// Exact equations cut to the moving net of settle.cpp, many draws with stirring drawn anew each step. Averages over draws and over periods after Tstart.
// usage: draws S f nu K2 dt T Tstart ndraw seed out [start]    ndraw is rounded up to 8 x threads
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <map>
#include <array>
#include <random>
#include <omp.h>
using namespace std; typedef array<double,9> M3; typedef array<double,3> V3; typedef array<int,3> L3; static double S,nu; const int NB=8;
static inline double dot(const V3&a,const V3&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static V3 wave(const L3&n,double t){return {(double)n[0],n[1]-S*t*n[0],(double)n[2]};}
static V3 lin(const V3&k,const V3&u){double k2=dot(k,k),c=2*k[0]*S*u[1]/k2;return {c*k[0]-S*u[1]-nu*k2*u[0],c*k[1]-nu*k2*u[1],c*k[2]-nu*k2*u[2]};}
static M3 prop(const L3&n,double t,double dt){M3 o;for(int c=0;c<3;c++){V3 y={0,0,0};y[c]=1;int ns=2;double h=dt/ns;for(int i=0;i<ns;i++){double a=t+i*h;auto ax=[&](V3 x,double w,V3 d){for(int e=0;e<3;e++)x[e]+=w*d[e];return x;};
  V3 a1=lin(wave(n,a),y),a2=lin(wave(n,a+h/2),ax(y,h/2,a1)),a3=lin(wave(n,a+h/2),ax(y,h/2,a2)),a4=lin(wave(n,a+h),ax(y,h,a3));for(int e=0;e<3;e++)y[e]+=h/6*(a1[e]+2*a2[e]+2*a3[e]+a4[e]);}for(int e=0;e<3;e++)o[3*e+c]=y[e];}return o;}
struct Md{double r[3][NB],i[3][NB];}; struct Tri{int k,p,q;double sp,sq;};
int main(int c,char**v){S=atof(v[1]);double f=atof(v[2]);nu=atof(v[3]);double K2=atof(v[4]),dt=atof(v[5]),T=atof(v[6]),T0=atof(v[7]);int nd=atoi(v[8]),seed=atoi(v[9]);double start=c>11?atof(v[11]):.02;
  int nt=lround(T/dt),B=(int)ceil(sqrt(K2)),per=lround((S>0?1/S:1)/dt);
  struct Step{vector<L3> n;vector<int> old;vector<V3> k;vector<M3> Y;vector<Tri> tr;}; vector<Step> st(nt+1);
  #pragma omp parallel for schedule(dynamic,8)
  for(int i=0;i<=nt;i++){Step&s=st[i];double t=i*dt;map<L3,int> id;for(int a=0;a<=B;a++)for(int z=-B;z<=B;z++){int sh=(int)lround(S*t*a);for(int y=sh-B-1;y<=sh+B+1;y++){L3 n={a,y,z};if(!(a>0||(y>0||(y==0&&z>0))))continue;V3 k=wave(n,t);double k2=dot(k,k);if(k2>K2||k2<1e-9)continue;id[n]=s.n.size();s.n.push_back(n);s.k.push_back(k);s.Y.push_back(i<nt?prop(n,t,dt):M3{});}}
    if(i>=per&&S>0)continue;                             // the net repeats after a shear period, in the same order: its trios are kept once
    int N=s.n.size();for(int k=0;k<N;k++)for(int p2=0;p2<2*N;p2++){int p=p2/2;double sp=p2%2?-1:1;L3 q;for(int e=0;e<3;e++)q[e]=s.n[k][e]-(int)sp*s.n[p][e];double sq=1;auto it=id.find(q);if(it==id.end()){sq=-1;it=id.find(L3{-q[0],-q[1],-q[2]});if(it==id.end())continue;}s.tr.push_back({k,p,it->second,sp,sq});}}
  for(int i=1;i<=nt;i++){map<L3,int> id;for(size_t a=0;a<st[i-1].n.size();a++)id[st[i-1].n[a]]=a;for(auto&n:st[i].n){auto it=id.find(n);st[i].old.push_back(it==id.end()?-1:it->second);}}
  int nb=(nd+NB-1)/NB; const Step&se=st[nt]; vector<vector<double>> RB(nb,vector<double>(se.n.size()*9,0.)),EB(nb,vector<double>(2*(nt/per+1),0.)),BB(nb,vector<double>(4,0.));  // BB: gain from the shear, viscous loss, carried out by leaving waves, change of energy
  #pragma omp parallel for schedule(dynamic,1)
  for(int b=0;b<nb;b++){mt19937_64 g(seed*100003ull+b);normal_distribution<double> nd_;vector<Md> u(st[0].n.size()),a1,a2,x;
    auto kick=[&](vector<Md>&u,const Step&s,double amp){for(size_t k=0;k<s.n.size();k++){double k2=dot(s.k[k],s.k[k]);if(k2>3.2)continue;double A=sqrt(amp/2);for(int l=0;l<NB;l++){V3 r={nd_(g),nd_(g),nd_(g)},m={nd_(g),nd_(g),nd_(g)};double pr=dot(r,s.k[k])/k2,pi=dot(m,s.k[k])/k2;for(int e=0;e<3;e++){u[k].r[e][l]+=A*(r[e]-pr*s.k[k][e]);u[k].i[e][l]+=A*(m[e]-pi*s.k[k][e]);}}}};
    auto nl=[&](const vector<Md>&u,const Step&s,vector<Md>&o){o.assign(s.n.size(),Md{});for(auto&T:(S>0?st[(&s-&st[0])%per].tr:s.tr)){const V3&k=s.k[T.k];const Md&p=u[T.p],&q=u[T.q];Md&d=o[T.k];
        for(int l=0;l<NB;l++){double cr=k[0]*q.r[0][l]+k[1]*q.r[1][l]+k[2]*q.r[2][l],ci=T.sq*(k[0]*q.i[0][l]+k[1]*q.i[1][l]+k[2]*q.i[2][l]);for(int e=0;e<3;e++){double pr=p.r[e][l],pi=T.sp*p.i[e][l];d.r[e][l]+=cr*pi+ci*pr;d.i[e][l]-=cr*pr-ci*pi;}}}
      for(size_t k=0;k<s.n.size();k++){double k2=dot(s.k[k],s.k[k]);for(int l=0;l<NB;l++){double a=0,b=0;for(int e=0;e<3;e++){a+=o[k].r[e][l]*s.k[k][e];b+=o[k].i[e][l]*s.k[k][e];}for(int e=0;e<3;e++){o[k].r[e][l]-=a/k2*s.k[k][e];o[k].i[e][l]-=b/k2*s.k[k][e];}}}};
    auto mvto=[&](const vector<Md>&u,double w,const vector<Md>&n,const Step&s,const Step&s1,vector<Md>&o){o.assign(s1.n.size(),Md{});for(size_t k=0;k<s1.n.size();k++){int j=s1.old[k];if(j<0)continue;const M3&Y=s.Y[j];for(int e=0;e<3;e++)for(int h=0;h<3;h++)for(int l=0;l<NB;l++){o[k].r[e][l]+=Y[3*e+h]*(u[j].r[h][l]+w*n[j].r[h][l]);o[k].i[e][l]+=Y[3*e+h]*(u[j].i[h][l]+w*n[j].i[h][l]);}}};
    kick(u,st[0],start);int ns=0;
    auto acc=[&](const vector<Md>&u,const Step&s,double w){for(size_t k=0;k<s.n.size();k++){double e2=0,c=0;for(int l=0;l<NB;l++){for(int e=0;e<3;e++)e2+=u[k].r[e][l]*u[k].r[e][l]+u[k].i[e][l]*u[k].i[e][l];c+=u[k].r[0][l]*u[k].r[1][l]+u[k].i[0][l]*u[k].i[1][l];}BB[b][0]-=w*2*S*c/NB;BB[b][1]+=w*2*nu*dot(s.k[k],s.k[k])*e2/NB;}};
    auto en=[&](const vector<Md>&u,const vector<char>*out){double z=0;for(size_t k=0;k<u.size();k++)if(!out||(*out)[k])for(int e=0;e<3;e++)for(int l=0;l<NB;l++)z+=u[k].r[e][l]*u[k].r[e][l]+u[k].i[e][l]*u[k].i[e][l];return z/NB;};
    int i0=lround(T0/dt);
    for(int i=0;i<nt;i++){if(f>0)kick(u,st[i],f*dt/2);if(i>=i0){vector<char> gone(st[i].n.size(),1);for(int j:st[i+1].old)if(j>=0)gone[j]=0;acc(u,st[i],i==i0?dt/2:dt);BB[b][2]+=en(u,&gone);if(i==i0)BB[b][3]-=en(u,0);}
      nl(u,st[i],a1);mvto(u,dt,a1,st[i],st[i+1],x);vector<Md> y;mvto(u,dt/2,a1,st[i],st[i+1],y);nl(x,st[i+1],a2);u=y;for(size_t k=0;k<u.size();k++)for(int e=0;e<3;e++)for(int l=0;l<NB;l++){u[k].r[e][l]+=dt/2*a2[k].r[e][l];u[k].i[e][l]+=dt/2*a2[k].i[e][l];}
      if(f>0)kick(u,st[i+1],f*dt/2);             // half a kick before and after each step (a whole one after it gave 1% too much energy)
      if((i+1)%per==0){double E=0,uv=0;map<array<long,3>,int> id;const Step&s=st[i+1];bool av=(i+1)*dt>=T0-1e-9;if(av){ns++;for(size_t k=0;k<se.n.size();k++)id[{lround(se.k[k][0]),lround(se.k[k][1]),lround(se.k[k][2])}]=k;}
        for(size_t k=0;k<s.n.size();k++){int j=av?id.at({lround(s.k[k][0]),lround(s.k[k][1]),lround(s.k[k][2])}):-1;for(int e=0;e<3;e++)for(int h=0;h<3;h++){double z=0;for(int l=0;l<NB;l++)z+=u[k].r[e][l]*u[k].r[h][l]+u[k].i[e][l]*u[k].i[h][l];z/=NB;if(e==h)E+=z;if(e==0&&h==1)uv+=2*z;if(av)RB[b][9*j+3*e+h]+=z;}}
        EB[b][2*((i+1)/per)]=E;EB[b][2*((i+1)/per)+1]=uv;}}
    acc(u,st[nt],dt/2);BB[b][3]+=en(u,0);for(auto&z:BB[b])z/=T-T0;
    for(auto&z:RB[b])z/=ns;}
  auto ms=[&](auto get){double m=0,s=0;for(int b=0;b<nb;b++)m+=get(b);m/=nb;for(int b=0;b<nb;b++)s+=pow(get(b)-m,2);printf("%.6f +- %.6f  ",m,sqrt(s/nb/(nb-1.)));return m;};
  printf("# t  energy  <u1u2>  (mean +- one standard error, %d draws)\n",nb*NB);for(int i=1;i<=nt/per;i++)if(i%max(1,nt/per/10)==0){printf("%.2f ",i*per*dt);ms([&](int b){return EB[b][2*i];});ms([&](int b){return EB[b][2*i+1];});puts("");}
  printf("averaged from %.2f: energy ",T0);ms([&](int b){double z=0;int n=0;for(int i=1;i<=nt/per;i++)if(i*per*dt>=T0-1e-9){z+=EB[b][2*i];n++;}return z/n;});printf(" <u1u2> ");ms([&](int b){double z=0;int n=0;for(int i=1;i<=nt/per;i++)if(i*per*dt>=T0-1e-9){z+=EB[b][2*i+1];n++;}return z/n;});puts("");
  printf("balance a unit time (no stirring counted): gain from shear ");ms([&](int b){return BB[b][0];});printf(" viscous loss ");ms([&](int b){return BB[b][1];});printf(" carried out ");ms([&](int b){return BB[b][2];});printf(" change of energy ");ms([&](int b){return BB[b][3];});printf(" what is left ");ms([&](int b){return BB[b][0]-BB[b][1]-BB[b][2]-BB[b][3];});puts("");
  FILE*fo=fopen(v[10],"wb");double hd[2]={T,(double)se.n.size()};fwrite(hd,8,2,fo);for(size_t k=0;k<se.n.size();k++){fwrite(se.k[k].data(),8,3,fo);M3 R={},V={};for(int b=0;b<nb;b++)for(int e=0;e<9;e++)R[e]+=RB[b][9*k+e]/nb;for(int b=0;b<nb;b++)for(int e=0;e<9;e++)V[e]+=pow(RB[b][9*k+e]-R[e],2)/nb/(nb-1.);for(auto&z:V)z=sqrt(z);fwrite(R.data(),8,9,fo);fwrite(V.data(),8,9,fo);}fclose(fo);}
