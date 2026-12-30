// The exact flow's own return of the longest streak (plan_return.md). Same cut equations, scheme and stirring as draws.cpp; beside each draw two fields w_1, w_2:
//   dw_j/dt = L w_j + B(u, w_j + s_j e_j) on all waves but the streak k = (0,0,1),  B(a,b) = N(a,b) + N(b,a),  w_j = 0 at each window's start.   (B(s, s_j e_j) = 0: collinear waves don't interact)
// The streak's slot of w_j always holds s_j e_j, so the push is in the ordinary product.
// usage: draws_return mode S f nu K2 dt T T0 ndraw seed out        windows of 4 from T0 to T; one line a batch of 8 draws in out
//   main: parts at ages .5 to 4 | flow: energy, stress, R22 only | step: main and, from the same state in each window, step 2 dt with the stirring summed by wave label
//   weak: given streak, no exchange among the rest (known answer 1) | copy: known answers 2 and 3, prints misses
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <map>
#include <set>
#include <array>
#include <random>
#include <string>
#include <omp.h>
using namespace std; typedef array<double,9> M3; typedef array<double,3> V3; typedef array<int,3> L3; static double S,nu; const int NB=8; const L3 KS={0,0,1};
static inline double dot(const V3&a,const V3&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static V3 wave(const L3&n,double t){return {(double)n[0],n[1]-S*t*n[0],(double)n[2]};}
static V3 lin(const V3&k,const V3&u){double k2=dot(k,k),c=2*k[0]*S*u[1]/k2;return {c*k[0]-S*u[1]-nu*k2*u[0],c*k[1]-nu*k2*u[1],c*k[2]-nu*k2*u[2]};}
static M3 prop(const L3&n,double t,double dt){M3 o;for(int c=0;c<3;c++){V3 y={0,0,0};y[c]=1;int ns=2;double h=dt/ns;for(int i=0;i<ns;i++){double a=t+i*h;auto ax=[&](V3 x,double w,V3 d){for(int e=0;e<3;e++)x[e]+=w*d[e];return x;};
  V3 a1=lin(wave(n,a),y),a2=lin(wave(n,a+h/2),ax(y,h/2,a1)),a3=lin(wave(n,a+h/2),ax(y,h/2,a2)),a4=lin(wave(n,a+h),ax(y,h,a3));for(int e=0;e<3;e++)y[e]+=h/6*(a1[e]+2*a2[e]+2*a3[e]+a4[e]);}for(int e=0;e<3;e++)o[3*e+c]=y[e];}return o;}
struct Md{double r[3][NB],i[3][NB];}; typedef vector<Md> Fd; struct Tri{int k,p,q;double sp,sq;}; typedef map<L3,Md> Noise;
struct Step{vector<L3> n;vector<int> old;vector<V3> k;vector<M3> Y;vector<Tri> tr,ts,tk;int ks;};
struct Net{double dt;int nt,per;vector<Step> st;const vector<Tri>&tri(int i,int w=0)const{const Step&s=st[i%per];return w==0?s.tr:w==1?s.ts:s.tk;}};
static Net build(double K2,double dt,double T){Net N;N.dt=dt;int nt=N.nt=lround(T/dt),B=(int)ceil(sqrt(K2)),per=N.per=lround(1/S/dt);N.st.resize(nt+1);
  #pragma omp parallel for schedule(dynamic,8)
  for(int i=0;i<=nt;i++){Step&s=N.st[i];double t=i*dt;map<L3,int> id;for(int a=0;a<=B;a++)for(int z=-B;z<=B;z++){int sh=(int)lround(S*t*a);for(int y=sh-B-1;y<=sh+B+1;y++){L3 n={a,y,z};if(!(a>0||(y>0||(y==0&&z>0))))continue;V3 k=wave(n,t);double k2=dot(k,k);if(k2>K2||k2<1e-9)continue;id[n]=s.n.size();s.n.push_back(n);s.k.push_back(k);s.Y.push_back(i<nt?prop(n,t,dt):M3{});}}s.ks=id.at(KS);
    if(i>=per)continue;int M=s.n.size();for(int k=0;k<M;k++)for(int p2=0;p2<2*M;p2++){int p=p2/2;double sp=p2%2?-1:1;L3 q;for(int e=0;e<3;e++)q[e]=s.n[k][e]-(int)sp*s.n[p][e];double sq=1;auto it=id.find(q);if(it==id.end()){sq=-1;it=id.find(L3{-q[0],-q[1],-q[2]});if(it==id.end())continue;}s.tr.push_back({k,p,it->second,sp,sq});if(p==s.ks||it->second==s.ks)s.ts.push_back(s.tr.back());if(k==s.ks)s.tk.push_back(s.tr.back());}}
  for(int i=1;i<=nt;i++){map<L3,int> id;for(size_t a=0;a<N.st[i-1].n.size();a++)id[N.st[i-1].n[a]]=a;for(auto&n:N.st[i].n){auto it=id.find(n);N.st[i].old.push_back(it==id.end()?-1:it->second);}}return N;}
static void project(const Step&s,Fd&o){for(size_t k=0;k<s.n.size();k++){double k2=dot(s.k[k],s.k[k]);for(int l=0;l<NB;l++){double a=0,b=0;for(int e=0;e<3;e++){a+=o[k].r[e][l]*s.k[k][e];b+=o[k].i[e][l]*s.k[k][e];}for(int e=0;e<3;e++){o[k].r[e][l]-=a/k2*s.k[k][e];o[k].i[e][l]-=b/k2*s.k[k][e];}}}}
static void pro(const Net&N,int i,const Fd&a,const Fd&b,Fd&o,bool clear=true,int tw=0){const Step&s=N.st[i];if(clear)o.assign(s.n.size(),Md{});for(auto&T:N.tri(i,tw)){const V3&k=s.k[T.k];const Md&p=a[T.p],&q=b[T.q];Md&d=o[T.k];     // N(a,b) = -i sum (k.b_q) a_p, not projected
    for(int l=0;l<NB;l++){double cr=k[0]*q.r[0][l]+k[1]*q.r[1][l]+k[2]*q.r[2][l],ci=T.sq*(k[0]*q.i[0][l]+k[1]*q.i[1][l]+k[2]*q.i[2][l]);for(int e=0;e<3;e++){double pr=p.r[e][l],pi=T.sp*p.i[e][l];d.r[e][l]+=cr*pi+ci*pr;d.i[e][l]-=cr*pr-ci*pi;}}}}
static void both(const Net&N,int i,const Fd&a,const Fd&b,Fd&o,int tw=0){pro(N,i,a,b,o,true,tw);pro(N,i,b,a,o,false,tw);project(N.st[i],o);}
static void self(const Net&N,int i,const Fd&u,Fd&o){pro(N,i,u,u,o);project(N.st[i],o);}
static void move(const Net&N,int i,const Fd&u,double w,const Fd&n,Fd&o){const Step&s=N.st[i],&s1=N.st[i+1];o.assign(s1.n.size(),Md{});for(size_t k=0;k<s1.n.size();k++){int j=s1.old[k];if(j<0)continue;const M3&Y=s.Y[j];for(int e=0;e<3;e++)for(int h=0;h<3;h++)for(int l=0;l<NB;l++){o[k].r[e][l]+=Y[3*e+h]*(u[j].r[h][l]+w*n[j].r[h][l]);o[k].i[e][l]+=Y[3*e+h]*(u[j].i[h][l]+w*n[j].i[h][l]);}}}
static void add(Fd&u,double w,const Fd&n){for(size_t k=0;k<u.size();k++)for(int e=0;e<3;e++)for(int l=0;l<NB;l++){u[k].r[e][l]+=w*n[k].r[e][l];u[k].i[e][l]+=w*n[k].i[e][l];}}
static void kick(const Net&N,int i,Fd&u,double amp,const Noise&z){const Step&s=N.st[i];double A=sqrt(amp/2);for(size_t k=0;k<s.n.size();k++){double k2=dot(s.k[k],s.k[k]);if(k2>3.2)continue;const Md&r=z.at(s.n[k]);for(int l=0;l<NB;l++){double a=0,b=0;for(int e=0;e<3;e++){a+=r.r[e][l]*s.k[k][e];b+=r.i[e][l]*s.k[k][e];}for(int e=0;e<3;e++){u[k].r[e][l]+=A*(r.r[e][l]-a/k2*s.k[k][e]);u[k].i[e][l]+=A*(r.i[e][l]-b/k2*s.k[k][e]);}}}}
static void given(Md&m,double t){m=Md{};for(int l=0;l<NB;l++){m.r[0][l]=.1*cos(2*t+.3);m.i[0][l]=.1*sin(2*t+.3);m.r[1][l]=.07*cos(2*t-.3);m.i[1][l]=.07*sin(2*t-.3);}}
static const int NA=8;enum{RET,LOS,R22,X22,R12,NQ};typedef array<double,NA*NQ> Rec;                  // sums over windows; divided at the end
struct Run{ const Net&N;double f;bool weak;Fd u,w[2],v[3];double eps[3]={0,0,0};int vj=-1;           // v: copies whose push from s_vj is raised by eps
  Run(const Net&n,double f_,bool wk):N(n),f(f_),weak(wk){}
  void slot(int i,Fd&uu,Fd*ww,Fd*vv){int ks=N.st[i].ks;if(weak)given(uu[ks],i*N.dt);if(ww)for(int j=0;j<2;j++){Md m={};for(int l=0;l<NB;l++){m.r[j][l]=uu[ks].r[j][l];m.i[j][l]=uu[ks].i[j][l];}ww[j][ks]=m;}if(vv&&vj>=0)for(int c=0;c<3;c++)vv[c][ks]=uu[ks];}
  void open(int i){for(int j=0;j<2;j++)w[j].assign(u.size(),Md{});slot(i,u,w,0);if(vj>=0){for(int c=0;c<3;c++)v[c]=u;}}
  void rates(int i,const Fd&uu,const Fd*ww,const Fd*vv,Fd&a,Fd*b,Fd*d){if(weak)a.assign(uu.size(),Md{});else self(N,i,uu,a);int ks=N.st[i].ks;
    if(ww)for(int j=0;j<2;j++){if(weak){Fd o(uu.size(),Md{});o[ks]=ww[j][ks];both(N,i,uu,o,b[j],1);}                // only trios with the streak as partner: the others are zero here
     else both(N,i,uu,ww[j],b[j]);b[j][ks]=Md{};}
    if(vv&&vj>=0)for(int c=0;c<3;c++){self(N,i,vv[c],d[c]);Fd o(uu.size(),Md{}),x;for(int l=0;l<NB;l++){o[ks].r[vj][l]=vv[c][ks].r[vj][l];o[ks].i[vj][l]=vv[c][ks].i[vj][l];}both(N,i,vv[c],o,x);x[ks]=Md{};add(d[c],eps[c],x);}}
  void step(int i,const Noise&za,const Noise&zb,bool W){double dt=N.dt;auto kk=[&](int i,const Noise&z){if(f>0){kick(N,i,u,f*dt/2,z);if(vj>=0)for(int c=0;c<3;c++)kick(N,i,v[c],f*dt/2,z);}slot(i,u,W?w:0,v);};kk(i,za);
    Fd a1,a2,x,y,b1[2],b2[2],wx[2],wy[2],d1[3],d2[3],vx[3],vy[3];bool cp=vj>=0;rates(i,u,W?w:0,cp?v:0,a1,b1,d1);move(N,i,u,dt,a1,x);move(N,i,u,dt/2,a1,y);if(W)for(int j=0;j<2;j++){move(N,i,w[j],dt,b1[j],wx[j]);move(N,i,w[j],dt/2,b1[j],wy[j]);}if(cp)for(int c=0;c<3;c++){move(N,i,v[c],dt,d1[c],vx[c]);move(N,i,v[c],dt/2,d1[c],vy[c]);}
    slot(i+1,x,W?wx:0,vx);rates(i+1,x,W?wx:0,cp?vx:0,a2,b2,d2);u=y;add(u,dt/2,a2);if(W)for(int j=0;j<2;j++){w[j]=wy[j];add(w[j],dt/2,b2[j]);}if(cp)for(int c=0;c<3;c++){v[c]=vy[c];add(v[c],dt/2,d2[c]);}kk(i+1,zb);}
  void read(int i,int ia,Rec&R){int ks=N.st[i].ks;Fd o;auto q=[&](const Fd&o){double z=0;for(int l=0;l<NB;l++)z+=2*(u[ks].r[1][l]*o[ks].r[1][l]+u[ks].i[1][l]*o[ks].i[1][l]);return z/NB;};
    both(N,i,u,w[0],o,2);R[NA*RET+ia]+=q(o);both(N,i,u,w[1],o,2);R[NA*LOS+ia]-=q(o);pro(N,i,u,u,o,true,2);project(N.st[i],o);R[NA*X22+ia]+=q(o);double a=0,b=0;for(int l=0;l<NB;l++){a+=u[ks].r[1][l]*u[ks].r[1][l]+u[ks].i[1][l]*u[ks].i[1][l];b+=u[ks].r[0][l]*u[ks].r[1][l]+u[ks].i[0][l]*u[ks].i[1][l];}R[NA*R22+ia]+=a/NB;R[NA*R12+ia]+=b/NB;}
};
int main(int c,char**A){string mode=A[1];S=atof(A[2]);double f=atof(A[3]);nu=atof(A[4]);double K2=atof(A[5]),dt=atof(A[6]),T=atof(A[7]),T0=atof(A[8]);int nd=atoi(A[9]),seed=atoi(A[10]);bool st2=mode=="step",weak=mode=="weak",copy=mode=="copy",flow=mode=="flow";
  Net F=build(K2,dt,T),G=st2?build(K2,2*dt,T):Net();int nt=F.nt,nw=lround(4/dt),ha=lround(.5/dt),i0=lround(T0/dt),nb=(nd+NB-1)/NB;if((nt-i0)%nw){puts("T - T0 MUST BE WHOLE WINDOWS");return 2;}
  vector<vector<L3>> lab((nt+nw-1)/nw);for(int i=0;i<=nt;i++)for(size_t k=0;k<F.st[i].n.size();k++)if(dot(F.st[i].k[k],F.st[i].k[k])<=3.2)for(int d:{i/nw,(i-1)/nw})if(d>=0&&d<(int)lab.size()&&i>=d*nw&&i<=(d+1)*nw){auto&x=lab[d];bool h=false;for(auto&n:x)h|=n==F.st[i].n[k];if(!h)x.push_back(F.st[i].n[k]);}   // labels stirred at any time in each window
  FILE*fo=fopen(A[11],"w");double worst[2][3][4]={};
  #pragma omp parallel for schedule(dynamic,1)
  for(int b=0;b<nb;b++){mt19937_64 g(seed*1000003ull+b);normal_distribution<double> nrm;auto draw=[&](int i){Noise z;for(auto&n:lab[i/nw]){Md m;for(int l=0;l<NB;l++)for(int e=0;e<3;e++){m.r[e][l]=nrm(g);m.i[e][l]=nrm(g);}z[n]=m;}return z;};
    Run r(F,f,weak);r.u.assign(F.st[0].n.size(),Md{});{Noise z=draw(0);kick(F,0,r.u,.02,z);}Rec R={},Q={};double E=0,uv=0,r22=0;int nr=0;vector<array<double,8>> miss;
    int nwin=(nt-i0)/nw;
    for(int i=0;i<nt;i++){bool in=i>=i0;int j=(i-i0)%nw,wi=(i-i0)/nw;
      if(in&&j==0&&!flow){vector<int> pj=copy&&(wi==0||wi==2)?vector<int>{0,1}:vector<int>{-1};Fd keep=r.u;mt19937_64 g0=g;auto nk=nrm;
        for(size_t pi=0;pi<pj.size();pi++){if(pi){r.u=keep;g=g0;nrm=nk;}r.vj=pj[pi];r.eps[0]=0;r.eps[1]=5e-4;r.eps[2]=1e-3;r.open(i);Run r2(G,f,false);if(st2){r2.u=r.u;r2.open(i/2);}Noise za2;
        for(int m=0;m<nw;m++){int ii=i+m;Noise a=draw(ii),z=draw(ii);if(st2){Noise s;for(auto&x:a){Md o;const Md&y=z.at(x.first);for(int l=0;l<NB;l++)for(int e=0;e<3;e++){o.r[e][l]=(x.second.r[e][l]+y.r[e][l])*M_SQRT1_2;o.i[e][l]=(x.second.i[e][l]+y.i[e][l])*M_SQRT1_2;}s[x.first]=o;}if(m%2==0)za2=s;else r2.step(ii/2,za2,s,true);}
          r.step(ii,a,z,true);int a1=m+1;if(a1%ha==0&&pi==0){r.read(ii+1,a1/ha-1,R);if(st2)r2.read((ii+1)/2,a1/ha-1,Q);}
          if(copy&&r.vj>=0){int ia=a1==ha?0:a1==4*ha?1:a1==8*ha?2:-1;if(ia>=0){double d0=0,n=0,wn=0,e1=0,e2=0;const Fd&W=r.w[r.vj];int ks=F.st[ii+1].ks;for(size_t k=0;k<W.size();k++)if((int)k!=ks)for(int e=0;e<3;e++)for(int l=0;l<NB;l++){auto add=[&](double u,double v0,double v1,double v2,double w){d0+=pow(v0-u,2);n+=u*u;wn+=w*w;e1+=pow((v1-v0)/5e-4-w,2);e2+=pow((v2-v0)/1e-3-w,2);};add(r.u[k].r[e][l],r.v[0][k].r[e][l],r.v[1][k].r[e][l],r.v[2][k].r[e][l],W[k].r[e][l]);add(r.u[k].i[e][l],r.v[0][k].i[e][l],r.v[1][k].i[e][l],r.v[2][k].i[e][l],W[k].i[e][l]);}
              Fd o,p,q,x=r.u,y=r.u,B;double h=1e-3;Fd W0=W;add(x,h,W0);add(y,-h,W0);x[ks]=y[ks]=Md{};Fd up=r.u;up[ks]=Md{};self(F,ii+1,x,p);self(F,ii+1,y,q);both(F,ii+1,up,W0,B);double cn=0,cd=0;for(int l=0;l<NB;l++){for(auto pr:{make_pair((p[ks].r[1][l]-q[ks].r[1][l])/2/h,B[ks].r[1][l]),make_pair((p[ks].i[1][l]-q[ks].i[1][l])/2/h,B[ks].i[1][l])}){cn+=pow(pr.first-pr.second,2);cd+=pr.second*pr.second;}}
              #pragma omp critical
              {double z[4]={sqrt(d0/n),sqrt(e1/wn),sqrt(e2/wn),sqrt(cn/cd)};for(int y=0;y<4;y++)worst[r.vj][ia][y]=max(worst[r.vj][ia][y],z[y]);}}}
        }}
        r.vj=-1;i+=nw-1;
      } else r.step(i,draw(i),draw(i),false);
      int e=i+1;if(flow&&e>=i0&&e%F.per==0){nr++;const Step&s=F.st[e];for(size_t k=0;k<s.n.size();k++)for(int l=0;l<NB;l++){for(int h=0;h<3;h++)E+=(pow(r.u[k].r[h][l],2)+pow(r.u[k].i[h][l],2))/NB;uv+=2*(r.u[k].r[0][l]*r.u[k].r[1][l]+r.u[k].i[0][l]*r.u[k].i[1][l])/NB;if((int)k==s.ks)r22+=(pow(r.u[k].r[1][l],2)+pow(r.u[k].i[1][l],2))/NB;}}
    }
    #pragma omp critical
    {fprintf(fo,"%d",b);if(flow)fprintf(fo," %.6e %.6e %.6e",E/nr,uv/nr,r22/nr);else{for(double x:R)fprintf(fo," %.6e",x/nwin);if(st2)for(double x:Q)fprintf(fo," %.6e",x/nwin);}fputc('\n',fo);}
  }
  fclose(fo);if(copy)for(int j=0;j<2;j++)for(int a=0;a<3;a++)printf("push of s_%d, age %s: copy without extra push off by %.1e | (v-u)/push - w over w: %.2e at 5e-4, %.2e at 1e-3, ratio %.3f | contraction %.1e\n",j+1,a==0?".5":a==1?"2":"4",worst[j][a][0],worst[j][a][1],worst[j][a][2],worst[j][a][2]/worst[j][a][1],worst[j][a][3]);
  printf("%s: %d draws, seed %d, step %g, written\n",mode.c_str(),nb*NB,seed,dt);}
