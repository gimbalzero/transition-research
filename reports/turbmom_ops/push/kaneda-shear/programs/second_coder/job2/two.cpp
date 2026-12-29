// Closures A, A with B_w=0 ("kaneda"), B for round decay. k: nodal elements (Gauss nodes). (t,s): spectral elements on the
// triangle, collapsed-square map on diagonal blocks, Picard iteration element by element.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <string>
using std::vector;
static const double PI=acos(-1.0);
static double NU=0.03, KP=3.0;
static void gauss(int n,vector<double>&x,vector<double>&w){x.resize(n);w.resize(n);
 for(int i=0;i<n;i++){double z=cos(PI*(i+.75)/(n+.5)),pp=0;for(int it=0;it<100;it++){double p1=1,p2=0;for(int j=1;j<=n;j++){double p3=p2;p2=p1;p1=((2*j-1)*z*p2-(j-1)*p3)/j;}pp=n*(z*p1-p2)/(z*z-1);double dz=p1/pp;z-=dz;if(fabs(dz)<1e-15)break;}
  x[n-1-i]=z;w[n-1-i]=2/((1-z*z)*pp*pp);}}
static void lag(const vector<double>&xn,double x,double*out){int n=xn.size();for(int i=0;i<n;i++){double v=1;for(int j=0;j<n;j++)if(j!=i)v*=(x-xn[j])/(xn[i]-xn[j]);out[i]=v;}}
static double E0(double k){return 32*sqrt(2/PI)*pow(KP,-5)*pow(k,4)*exp(-2*k*k/(KP*KP));}

struct KGrid{int ne,np,n; vector<double> br,xi,wg,k,w;
 double node(int e,int i)const{return br[e]+(br[e+1]-br[e])*(xi[i]+1)/2;}
 void phi(int e,double q,double*o)const{double t=2*(q-br[e])/(br[e+1]-br[e])-1;lag(xi,t,o);}
 void init(vector<double>b,int p){br=b;ne=b.size()-1;np=p+1;n=ne*np;gauss(np,xi,wg);
  for(int e=0;e<ne;e++)for(int i=0;i<np;i++){k.push_back(node(e,i));w.push_back(wg[i]*(br[e+1]-br[e])/2);}}
};
// triad tensor: entry for node pair (a,b), list of m, with weights onto the test nodes of a's and b's elements
struct Triad{int a,b; vector<int> m; vector<double> C; /* per m: 2*np */};
static vector<Triad> triads(const KGrid&G,int ng){
 int np=G.np;vector<double>x,w;gauss(ng,x,w);
 vector<Triad>T;
 for(int ek=0;ek<G.ne;ek++)for(int ep=ek;ep<G.ne;ep++){
  double a=G.br[ek],b=G.br[ek+1],c=G.br[ep],d=G.br[ep+1];double fac=(ek==ep)?1:2;
  vector<Triad> loc(np*np);for(int i=0;i<np;i++)for(int j=0;j<np;j++){loc[i*np+j].a=ek*np+i;loc[i*np+j].b=ep*np+j;}
  for(int eq=0;eq<G.ne;eq++){double e=G.br[eq],f=G.br[eq+1];
   // any admissible point?
   double gapmin=std::max({0.0,c-b,a-d});
   if(f<=gapmin+1e-12||e>=b+d-1e-12)continue;
   vector<double>C((size_t)np*np*np*2*np,0);
   vector<double>bk={a,b};for(double u:{c,d})for(double v:{e,f}){for(double z:{u+v,u-v,v-u})if(z>a&&z<b)bk.push_back(z);}
   for(double z:{c,d,e,f})if(z>a&&z<b)bk.push_back(z);
   std::sort(bk.begin(),bk.end());
   vector<double>fk(np),fp(np),fq(np),inner(np),tmp((size_t)np*np);
   for(size_t s=0;s+1<bk.size();s++){if(bk[s+1]-bk[s]<1e-10)continue;
    for(int ik=0;ik<ng;ik++){double k=bk[s]+(bk[s+1]-bk[s])*(x[ik]+1)/2,wk=w[ik]*(bk[s+1]-bk[s])/2;G.phi(ek,k,fk.data());
     vector<double>bp={c,d};for(double z:{k,e-k,f-k,k-e,k-f,k+e,k+f})if(z>c&&z<d)bp.push_back(z);std::sort(bp.begin(),bp.end());
     for(size_t t=0;t+1<bp.size();t++){if(bp[t+1]-bp[t]<1e-10)continue;
      for(int ip=0;ip<ng;ip++){double p=bp[t]+(bp[t+1]-bp[t])*(x[ip]+1)/2,wp=w[ip]*(bp[t+1]-bp[t])/2;
       double lo=std::max(e,fabs(k-p)),hi=std::min(f,k+p);if(hi-lo<1e-12)continue;
       std::fill(inner.begin(),inner.end(),0.0);
       for(int iq=0;iq<ng;iq++){double q=lo+(hi-lo)*(x[iq]+1)/2,wq=w[iq]*(hi-lo)/2;
        double cx=(p*p+q*q-k*k)/(2*p*q),cy=(k*k+q*q-p*p)/(2*k*q),cz=(k*k+p*p-q*q)/(2*k*p);
        double v=wq*2*PI*k*k*p*p*q*(cx*cy+cz*cz*cz);G.phi(eq,q,fq.data());for(int m=0;m<np;m++)inner[m]+=v*fq[m];}
       G.phi(ep,p,fp.data());
       double W=fac*wk*wp;
       for(int i=0;i<np;i++)for(int j=0;j<np;j++){double fij=W*fk[i]*fp[j];for(int m=0;m<np;m++){double v=fij*inner[m];double*o=&C[(((size_t)i*np+j)*np+m)*2*np];
          for(int tt=0;tt<np;tt++){o[tt]+=v*fk[tt];o[np+tt]-=v*fp[tt];}}}
      }}}}
   for(int i=0;i<np;i++)for(int j=0;j<np;j++){Triad&L=loc[i*np+j];for(int m=0;m<np;m++){L.m.push_back(eq*np+m);double*o=&C[(((size_t)i*np+j)*np+m)*2*np];L.C.insert(L.C.end(),o,o+2*np);}}
  }
  for(auto&L:loc)if(!L.m.empty())T.push_back(std::move(L));
 }
 return T;}

// transfer T_j = R_j/(w_j k_j^2), given g[s][n] (at time t) and U[s][n]=gQ and weights W[s] of the memory integral
static void transfer(const KGrid&G,const vector<Triad>&T,int S,const double*g,const double*U,const double*W,double*out){
 int n=G.n,np=G.np;
 vector<double>gt((size_t)n*S),Ut((size_t)n*S);for(int j=0;j<n;j++)for(int s=0;s<S;s++){gt[(size_t)j*S+s]=g[(size_t)s*n+j];Ut[(size_t)j*S+s]=U[(size_t)s*n+j];}
 vector<double>v(S),R(n,0);
 for(const Triad&L:T){const double*ga=&gt[(size_t)L.a*S],*gb=&gt[(size_t)L.b*S],*Ua=&Ut[(size_t)L.a*S],*Ub=&Ut[(size_t)L.b*S];
  for(int s=0;s<S;s++)v[s]=W[s]*(ga[s]*Ub[s]-Ua[s]*gb[s]);
  int ea=L.a/np*np,eb=L.b/np*np;const double*C=L.C.data();
  for(size_t i=0;i<L.m.size();i++,C+=2*np){const double*um=&Ut[(size_t)L.m[i]*S];double J=0;
   #pragma omp simd reduction(+:J)
   for(int s=0;s<S;s++)J+=v[s]*um[s];
   for(int t=0;t<np;t++){R[ea+t]+=C[t]*J;R[eb+t]+=C[np+t]*J;}}}
 // consistent mass M_ab=int phi_a phi_b k^2 dk, element by element (L2 projection)
 vector<double>x,w,ph(np);gauss(np+3,x,w);
 for(int e=0;e<G.ne;e++){vector<double>M((size_t)np*np,0),r(R.begin()+e*np,R.begin()+(e+1)*np);
  for(size_t a=0;a<x.size();a++){double h=G.br[e+1]-G.br[e],k=G.br[e]+h*(x[a]+1)/2;G.phi(e,k,ph.data());for(int i=0;i<np;i++)for(int j=0;j<np;j++)M[i*np+j]+=w[a]*h/2*k*k*ph[i]*ph[j];}
  for(int c=0;c<np;c++)for(int i=c+1;i<np;i++){double f=M[i*np+c]/M[c*np+c];for(int j=c;j<np;j++)M[i*np+j]-=f*M[c*np+j];r[i]-=f*r[c];}
  for(int i=np-1;i>=0;i--){double v=r[i];for(int j=i+1;j<np;j++)v-=M[i*np+j]*out[e*np+j];out[e*np+i]=v/M[i*np+i];}}
}

// ---------- response-equation tensors, pointwise in k ----------
struct Kern{vector<double> WS,Wh,W1,WZ,Ws,Wd;}; // [k][a][b] or [k][b]
static Kern kernels(const KGrid&G,int ng){
 int n=G.n,np=G.np;size_t n3=(size_t)n*n*n;Kern K;K.WS.assign(n3,0);K.WZ.assign(n3,0);K.Ws.assign(n3,0);K.Wd.assign(n3,0);K.Wh.assign((size_t)n*n,0);K.W1.assign((size_t)n*n,0);
 vector<double>x,w,fq(np),fm(np);gauss(ng,x,w);
 for(int j=0;j<n;j++){double k=G.k[j];
  for(int eq=0;eq<G.ne;eq++){double c=G.br[eq],d=G.br[eq+1];
   vector<double>bq={c,d};for(double z:G.br)for(double u:{z-k,z+k,k-z})if(u>c&&u<d)bq.push_back(u);if(k>c&&k<d)bq.push_back(k);std::sort(bq.begin(),bq.end());
   for(size_t t=0;t+1<bq.size();t++){if(bq[t+1]-bq[t]<1e-10)continue;
    for(int iq=0;iq<ng;iq++){double q=bq[t]+(bq[t+1]-bq[t])*(x[iq]+1)/2,wq=w[iq]*(bq[t+1]-bq[t])/2;G.phi(eq,q,fq.data());
     for(int em=0;em<G.ne;em++){double lo=std::max(G.br[em],fabs(k-q)),hi=std::min(G.br[em+1],k+q);if(hi-lo<1e-12)continue;
      for(int im=0;im<ng;im++){double m=lo+(hi-lo)*(x[im]+1)/2,wm=w[im]*(hi-lo)/2;G.phi(em,m,fm.data());
       double W=2*PI*q*m/k*wq*wm;
       // second argument = m (wave number of k+q)
       double mu=(m*m-k*k-q*q)/(2*k*q),s2=1-mu*mu;
       double sA=s2/2*(2*k*k-k*q*mu-2*k*k*q*q*s2/(m*m)),zA=k*q*mu*s2/2,h=k*k*q*q*s2*s2/(m*m);
       double sig=s2/2*(2*k*k-k*q*mu-2*k*k*q*q*s2/(m*m)+k*q*mu*(k*k-q*q)/(m*m));
       double Bm=-NU*(m*m-k*k),Bq=-NU*(q*q-k*k);
       // for D the same node is p=|k-q|
       double nu2=(k*k+q*q-m*m)/(2*k*q),s2d=1-nu2*nu2;
       double dd=k*k*s2d*(2*k*k-5*k*q*nu2+q*q+2*q*q*nu2*nu2)/(m*m)/2;
       for(int b=0;b<np;b++){int bb=eq*np+b;double f=W*fq[b];K.Wh[(size_t)j*n+bb]+=f*h;K.W1[(size_t)j*n+bb]+=f*Bq*zA;
        for(int a=0;a<np;a++){size_t id=((size_t)j*n+em*np+a)*n+bb;double v=f*fm[a];
         K.WS[id]+=v*Bm*sA;K.WZ[id]+=v*Bq*zA*(-(q*q-k*k)/(m*m));K.Ws[id]+=v*sig;K.Wd[id]+=v*dd;}}
      }}}}}}
 return K;}
// ---------- time ----------
struct Time{int ne,m,mp;double H;vector<double>xi,S,cc;
 void init(int ne_,int m_,double tmax){ne=ne_;m=m_;mp=m+1;H=tmax/ne;xi.resize(mp);for(int i=0;i<mp;i++)xi[i]=(1-cos(PI*i/m))/2;
  vector<double>x,w,ph(mp);gauss(30,x,w);S.assign((size_t)mp*mp,0);
  for(int i=1;i<mp;i++)for(int a=0;a<30;a++){double u=xi[i]*(x[a]+1)/2;lag(xi,u,ph.data());for(int l=0;l<mp;l++)S[i*mp+l]+=w[a]*xi[i]/2*ph[l];}
  cc.assign(S.end()-mp,S.end());}
 int el(double t,int Emax)const{int e=(int)floor(t/H);return std::max(0,std::min(e,Emax));}
};
static inline void axpy(double*o,double a,const double*x,int n){
 #pragma omp simd
 for(int i=0;i<n;i++)o[i]+=a*x[i];}
static inline double dot(const double*a,const double*b,int n){double s=0;
 #pragma omp simd reduction(+:s)
 for(int i=0;i<n;i++)s+=a[i]*b[i];return s;}
struct St{vector<int>idx;vector<double>w;};
// stencil for f(t,s), s<=t, on the triangle (node numbers, not yet times Nk)
static St stencil2(const Time&T,double t,double s,int Emax){
 int e=T.el(t,Emax),e2=T.el(s,e);double xt=(t-e*T.H)/T.H,xs;
 if(e2==e){xs=(t-e*T.H>1e-13)?(s-e*T.H)/(t-e*T.H):0;}else xs=(s-e2*T.H)/T.H;
 xs=std::max(0.0,std::min(1.0,xs));
 vector<double>a(T.mp),b(T.mp);lag(T.xi,xt,a.data());lag(T.xi,xs,b.data());
 St o;int base=(e*(e+1)/2+e2)*T.mp*T.mp;for(int i=0;i<T.mp;i++)for(int j=0;j<T.mp;j++){double v=a[i]*b[j];if(fabs(v)>1e-14){o.idx.push_back(base+i*T.mp+j);o.w.push_back(v);}}
 return o;}
static inline void eval(const St&s,const vector<double>&f,int n,double*o){std::fill(o,o+n,0.0);for(size_t a=0;a<s.idx.size();a++)axpy(o,s.w[a],&f[(size_t)s.idx[a]*n],n);}
struct QP{double w;St rs;/* (r,s) or (s,r) */ int rowbase;vector<double>rw; bool below;};

int main(int argc,char**argv){
 if(argc<8){fprintf(stderr,"mode(A|K|B) set p kmax H m ng_extra\n");return 1;}
 std::string mode=argv[1];int set=atoi(argv[2]),p=atoi(argv[3]);double kmax=atof(argv[4]),H=atof(argv[5]);int m=atoi(argv[6]),ngx=atoi(argv[7]);
 bool isB=mode=="B";bool scat=mode=="A";
 vector<double>br={0,.75,1.5,2.25,3,4,5,6.5,8,10,12.5,15.5,19,23,28,34,40};
 if(set==1){vector<double>f;for(size_t i=0;i+1<br.size();i++){f.push_back(br[i]);f.push_back((br[i]+br[i+1])/2);}f.push_back(br.back());br=f;}
 if(kmax>40){br.push_back(50);br.push_back(60);} if(kmax>60){br.push_back(75);br.push_back(90);}
 KGrid G;G.init(br,p);int n=G.n;
 auto tri=triads(G,p+ngx);Kern K=kernels(G,p+ngx+2);
 if(!scat){std::fill(K.WS.begin(),K.WS.end(),0);std::fill(K.WZ.begin(),K.WZ.end(),0);std::fill(K.W1.begin(),K.W1.end(),0);}
 double tmax=1.6;Time T;T.init((int)llround(tmax/H),m,tmax);int ne=T.ne,mp=T.mp;H=T.H;
 int nb=ne*(ne+1)/2,bs=mp*mp,NN=nb*bs,Nt=ne*m+1;
 auto blk=[&](int e,int e2){return (e*(e+1)/2+e2)*bs;};
 vector<double>g((size_t)NN*n,0),c((size_t)NN*n,0),Ut((size_t)Nt*n,0),Tt((size_t)Nt*n,0);
 vector<double>visc(n);for(int j=0;j<n;j++){visc[j]=NU*G.k[j]*G.k[j];Ut[j]=E0(G.k[j])/(8*PI*G.k[j]*G.k[j]);}
 auto Esum=[&](const double*U,int pw){double s=0;for(int j=0;j<n;j++)s+=8*PI*G.w[j]*pow(G.k[j],pw)*U[j];return s;};
 auto band=[&](const double*U){vector<double>x,w,ph(G.np);gauss(20,x,w);double s=0;for(int e=0;e<G.ne;e++){if(G.br[e]<1.5-1e-9||G.br[e+1]>10+1e-9)continue;for(int i=0;i<20;i++){double k=G.br[e]+(G.br[e+1]-G.br[e])*(x[i]+1)/2;G.phi(e,k,ph.data());double u=0;for(int a=0;a<G.np;a++)u+=ph[a]*U[e*G.np+a];s+=w[i]*(G.br[e+1]-G.br[e])/2*8*PI*k*k*u;}}return s;};
 printf("cfg mode=%s set=%d p=%d kmax=%g H=%g m=%d ngx=%d nodes=%d\n",mode.c_str(),set,p,kmax,H,m,ngx,n);
 printf("RES t 0.0 u2 %.7f band %.7f share %.7f two %.7f Z %.5f\n",Esum(Ut.data(),2)/3,band(Ut.data())/3,band(Ut.data())/Esum(Ut.data(),2),Esum(Ut.data(),2)/3,Esum(Ut.data(),4));
 vector<double>gx,gw;gauss(m+2,gx,gw);vector<double>ex,ew;gauss(24,ex,ew);
 double Zint=0,maxcons=0;vector<double>Zt(Nt,0);Zt[0]=Esum(Ut.data(),4);
 for(int E=0;E<ne;E++){
  double T0=E*H;int b0=E*m,nrow=(E+1)*mp;
  vector<double>tn(mp);for(int i=0;i<mp;i++)tn[i]=T0+H*T.xi[i];
  auto rowid=[&](int i,int nr){int e2=nr/mp,l=nr%mp;return blk(E,e2)+i*mp+l;};
  auto snode=[&](int i,int e2,int j){return e2<E?e2*H+H*T.xi[j]:T0+H*T.xi[i]*T.xi[j];};
  // weights: exponential in t (U: 2 nu k^2; g,c: nu k^2)
  vector<double>EwU((size_t)mp*mp*n,0),Ew((size_t)mp*mp*n,0),DW((size_t)mp*mp*bs*n,0),dec((size_t)bs*n,0);
  vector<double>ph(mp),ps(mp);
  for(int i=0;i<mp;i++)for(int which=0;which<2;which++)for(int k=0;k<n;k++){double lam=(which?2:1)*visc[k],dt=H*T.xi[i];int seg=1+(int)(lam*dt/6);
    for(int sg=0;sg<seg;sg++)for(int a=0;a<24;a++){double tau=dt*(sg+(ex[a]+1)/2)/seg;lag(T.xi,tau/H,ph.data());double f=ew[a]*dt/(2*seg)*exp(-lam*(dt-tau));
     for(int l=0;l<mp;l++)(which?EwU:Ew)[((size_t)i*mp+l)*n+k]+=f*ph[l];}}
  for(int i=0;i<mp;i++)for(int j=0;j<mp;j++){double t=tn[i],s=snode(i,E,j),dt=t-s;
    for(int k=0;k<n;k++)dec[((size_t)i*mp+j)*n+k]=exp(-visc[k]*dt);
    if(dt<=1e-14)continue;int seg=1+(int)(visc[n-1]*dt/8);
    for(int sg=0;sg<seg;sg++)for(int a=0;a<24;a++){double tau=s+dt*(sg+(ex[a]+1)/2)/seg,wt=ew[a]*dt/(2*seg);
     lag(T.xi,(tau-T0)/H,ph.data());double sig=(tau-T0>1e-14)?std::min(1.0,(s-T0)/(tau-T0)):0;lag(T.xi,sig,ps.data());
     for(int k=0;k<n;k++){double f=wt*exp(-visc[k]*(t-tau));for(int i2=0;i2<mp;i2++)for(int j2=0;j2<mp;j2++)DW[(((size_t)i*mp+j)*bs+i2*mp+j2)*n+k]+=f*ph[i2]*ps[j2];}}}
  // quadrature points for the (t_i,s) integrals
  vector<vector<QP>>Q((size_t)mp*nrow);
  for(int i=0;i<mp;i++)for(int nr=0;nr<nrow;nr++){int e2=nr/mp,j=nr%mp;double t=tn[i],s=snode(i,e2,j);
    vector<double>bp={s,t};for(int e=0;e<=E;e++){double z=e*H;if(z>s+1e-12&&z<t-1e-12)bp.push_back(z);}
    if(isB){bp.push_back(0);for(int e=1;e<=E;e++){double z=e*H;if(z<s-1e-12)bp.push_back(z);}}
    std::sort(bp.begin(),bp.end());
    for(size_t a=0;a+1<bp.size();a++){double lo=bp[a],hi=bp[a+1];if(hi-lo<1e-12)continue;
     for(size_t q=0;q<gx.size();q++){double r=lo+(hi-lo)*(gx[q]+1)/2;QP P;P.w=gw[q]*(hi-lo)/2;P.below=r<s;
      P.rs=P.below?stencil2(T,s,r,E):stencil2(T,r,s,E);
      int er=T.el(r,E);double xr;if(er<E)xr=(r-er*H)/H;else xr=(t-T0>1e-14)?(r-T0)/(t-T0):0;
      P.rowbase=er*mp;P.rw.resize(mp);lag(T.xi,xr,P.rw.data());Q[(size_t)i*nrow+nr].push_back(std::move(P));}}}
  // initial guess
  vector<double>U((size_t)mp*n);for(int i=0;i<mp;i++)for(int k=0;k<n;k++)U[(size_t)i*n+k]=Ut[(size_t)b0*n+k]*exp(-2*visc[k]*H*T.xi[i]);
  auto Uat=[&](double r,int Emax,double*o){int e=T.el(r,Emax);vector<double>a(mp);lag(T.xi,(r-e*H)/H,a.data());std::fill(o,o+n,0.0);
     for(int l=0;l<mp;l++){const double*src=(e==E)?&U[(size_t)l*n]:&Ut[(size_t)(e*m+l)*n];axpy(o,a[l],src,n);}};
  for(int e2=0;e2<=E;e2++)for(int i=0;i<mp;i++)for(int j=0;j<mp;j++){size_t id=(size_t)(blk(E,e2)+i*mp+j)*n;
    if(e2<E){ // value at t=T_E
      size_t prev=(size_t)(blk(E-1,e2)+m*mp+j)*n;
      for(int k=0;k<n;k++){double d=exp(-visc[k]*H*T.xi[i]);g[id+k]=g[prev+k]*d;c[id+k]=c[prev+k]*d;}
    }else{vector<double>u(n);Uat(snode(i,E,j),E,u.data());for(int k=0;k<n;k++){double d=dec[((size_t)i*mp+j)*n+k];g[id+k]=d;c[id+k]=d*u[k];}}}
  double diff=1;int it;
  vector<double>Ng((size_t)mp*nrow*n),Nc((size_t)mp*nrow*n),Tn(Tt.begin()+(size_t)b0*n,Tt.begin()+(size_t)(b0+1)*n);
  vector<double>Tcur((size_t)mp*n);
  for(it=0;it<80&&diff>1e-9;it++){
   diff=0;
   // Us: U at every node's s
   vector<double>Us((size_t)mp*nrow*n),Fd((size_t)Nt*n,0);
   for(int i=0;i<mp;i++)for(int nr=0;nr<nrow;nr++)Uat(snode(i,nr/mp,nr%mp),E,&Us[((size_t)i*nrow+nr)*n]);
   // A, K: phi = g(t,s) U(s) over the current row blocks; F(t,s)=int_0^s phi(t,r) dr
   static vector<double>F; F.resize((size_t)NN*n);
   if(!isB)for(int i=0;i<mp;i++){vector<double>cum(n,0);
     for(int e2=0;e2<=E;e2++){for(int j=0;j<mp;j++){size_t id=(size_t)rowid(i,e2*mp+j)*n;for(int k=0;k<n;k++)c[id+k]=g[id+k]*Us[((size_t)i*nrow+e2*mp+j)*n+k];}
       double len=(e2<E)?H:H*T.xi[i];
       for(int j=0;j<mp;j++){double*o=&F[(size_t)rowid(i,e2*mp+j)*n];std::copy(cum.begin(),cum.end(),o);for(int l=0;l<mp;l++)axpy(o,T.S[j*mp+l]*len,&c[(size_t)rowid(i,e2*mp+l)*n],n);}
       const double*last=&F[(size_t)rowid(i,e2*mp+m)*n];std::copy(last,last+n,cum.begin());}}
   // full-row quadrature weights 0..t_i
   auto rw=[&](int i,int nr){int e2=nr/mp,l=nr%mp;return T.cc[l]*((e2<E)?H:H*T.xi[i]);};
   // exchange
   for(int i=0;i<mp;i++){vector<double>gr((size_t)nrow*n),ur((size_t)nrow*n),W(nrow);
     for(int nr=0;nr<nrow;nr++){size_t id=(size_t)rowid(i,nr)*n;W[nr]=rw(i,nr);for(int k=0;k<n;k++){gr[(size_t)nr*n+k]=g[id+k];ur[(size_t)nr*n+k]=c[id+k];}}
     transfer(G,tri,nrow,gr.data(),ur.data(),W.data(),&Tcur[(size_t)i*n]);
     double a=0,bsum=0;for(int k=0;k<n;k++){double v=G.w[k]*G.k[k]*G.k[k]*Tcur[(size_t)i*n+k];a+=v;bsum+=fabs(v);}if(bsum>0)maxcons=std::max(maxcons,fabs(a)/bsum);}
   for(int i=0;i<mp;i++){
    if(!isB){
     // F(r,r) on the row
     vector<double>Frr((size_t)nrow*n,0),Gam((size_t)nrow*n,0),gq(n),tmp(n);
     for(int nr=0;nr<nrow;nr++){double r=snode(i,nr/mp,nr%mp);St st=stencil2(T,r,r,E);eval(st,F,n,&Frr[(size_t)nr*n]);}
     for(int nr=0;nr<nrow;nr++){for(const QP&P:Q[(size_t)i*nrow+nr]){eval(P.rs,g,n,gq.data());axpy(&Gam[(size_t)nr*n],P.w,gq.data(),n);}}
     vector<double>V(scat?(size_t)nrow*n*n:0,0),Mv((size_t)nrow*n,0),inner(n);
     if(scat)for(int nr=0;nr<nrow;nr++){size_t id=(size_t)rowid(i,nr)*n;
       for(int k=0;k<n;k++){double*v=&V[((size_t)nr*n+k)*n];for(int a=0;a<n;a++)axpy(v,g[id+a],&K.WS[((size_t)k*n+a)*n],n);}
       for(int b=0;b<n;b++)tmp[b]=Frr[(size_t)nr*n+b]+Us[((size_t)i*nrow+nr)*n+b]*Gam[(size_t)nr*n+b];
       for(int k=0;k<n;k++){double v=dot(&V[((size_t)nr*n+k)*n],tmp.data(),n)+dot(&K.W1[(size_t)k*n],&F[id],n);
         for(int a=0;a<n;a++)v+=Gam[(size_t)nr*n+a]*dot(&K.WZ[((size_t)k*n+a)*n],&c[id],n);
         Mv[(size_t)nr*n+k]=v;}}
     for(int nr=0;nr<nrow;nr++){size_t id=(size_t)rowid(i,nr)*n;double*N=&Ng[((size_t)i*nrow+nr)*n];
       vector<double>h(n),diffF(n),Frs(n),Mq(n),Vq((size_t)n*n);
       const double*Ftt=&F[(size_t)(blk(E,E)+i*mp+m)*n];
       for(int b=0;b<n;b++)diffF[b]=Ftt[b]-F[id+b];
       for(int k=0;k<n;k++){h[k]=dot(&K.Wh[(size_t)k*n],diffF.data(),n);N[k]=-h[k]*g[id+k];
          if(scat)N[k]-=Gam[(size_t)nr*n+k]*dot(&K.W1[(size_t)k*n],&F[id],n);}
       if(scat)for(const QP&P:Q[(size_t)i*nrow+nr]){
         eval(P.rs,g,n,gq.data());eval(P.rs,F,n,Frs.data());
         std::fill(Mq.begin(),Mq.end(),0.0);std::fill(Vq.begin(),Vq.end(),0.0);
         for(int l=0;l<mp;l++){axpy(Mq.data(),P.rw[l],&Mv[(size_t)(P.rowbase+l)*n],n);axpy(Vq.data(),P.rw[l],&V[(size_t)(P.rowbase+l)*n*n],n*n);}
         for(int k=0;k<n;k++)N[k]+=P.w*gq[k]*(Mq[k]-dot(&Vq[(size_t)k*n],Frs.data(),n));}
     }
    }else{
     vector<double>Sg((size_t)nrow*n,0),D((size_t)nrow*n,0),va(n);
     for(int nr=0;nr<nrow;nr++){size_t id=(size_t)rowid(i,nr)*n;
       for(int k=0;k<n;k++){double s=0,d=0;for(int a=0;a<n;a++){s+=g[id+a]*dot(&K.Ws[((size_t)k*n+a)*n],&c[id],n);d+=c[id+a]*dot(&K.Wd[((size_t)k*n+a)*n],&c[id],n);}Sg[(size_t)nr*n+k]=s;D[(size_t)nr*n+k]=d;}}
     for(int nr=0;nr<nrow;nr++){double*N=&Ng[((size_t)i*nrow+nr)*n],*M=&Nc[((size_t)i*nrow+nr)*n];std::fill(N,N+n,0.0);std::fill(M,M+n,0.0);
       vector<double>gq(n),cq(n),Sq(n),Dq(n);
       for(const QP&P:Q[(size_t)i*nrow+nr]){
         std::fill(Sq.begin(),Sq.end(),0.0);std::fill(Dq.begin(),Dq.end(),0.0);
         for(int l=0;l<mp;l++){axpy(Sq.data(),P.rw[l],&Sg[(size_t)(P.rowbase+l)*n],n);axpy(Dq.data(),P.rw[l],&D[(size_t)(P.rowbase+l)*n],n);}
         eval(P.rs,c,n,cq.data());
         if(P.below){eval(P.rs,g,n,gq.data());for(int k=0;k<n;k++)M[k]+=P.w*(Dq[k]*gq[k]-Sq[k]*cq[k]);}
         else{eval(P.rs,g,n,gq.data());for(int k=0;k<n;k++){N[k]-=P.w*Sq[k]*gq[k];M[k]-=P.w*Sq[k]*cq[k];}}}
     }
    }
   }
   // update U
   vector<double>Unew(U);
   double um=0;for(int k=0;k<n;k++)um=std::max(um,fabs(Ut[(size_t)b0*n+k]));
   for(int i=1;i<mp;i++)for(int k=0;k<n;k++){double v=Ut[(size_t)b0*n+k]*exp(-2*visc[k]*H*T.xi[i]);for(int l=0;l<mp;l++)v+=EwU[((size_t)i*mp+l)*n+k]*Tcur[(size_t)l*n+k];
      diff=std::max(diff,fabs(v-U[(size_t)i*n+k])/um);Unew[(size_t)i*n+k]=v;}
   U=Unew;
   // update g (and c for B)
   for(int e2=0;e2<=E;e2++)for(int i=0;i<mp;i++)for(int j=0;j<mp;j++){
     size_t id=(size_t)(blk(E,e2)+i*mp+j)*n;vector<double>vg(n,0),vc(n,0);
     if(e2<E){if(i==0)continue;size_t prev=(size_t)(blk(E-1,e2)+m*mp+j)*n;
       for(int k=0;k<n;k++){double d=exp(-visc[k]*H*T.xi[i]);vg[k]=g[prev+k]*d;vc[k]=c[prev+k]*d;}
       for(int l=0;l<mp;l++){const double*w=&Ew[((size_t)i*mp+l)*n],*Na=&Ng[((size_t)l*nrow+e2*mp+j)*n];for(int k=0;k<n;k++)vg[k]+=w[k]*Na[k];
          if(isB){const double*Mb=&Nc[((size_t)l*nrow+e2*mp+j)*n];for(int k=0;k<n;k++)vc[k]+=w[k]*Mb[k];}}
     }else{vector<double>u(n);Uat(snode(i,E,j),E,u.data());
       for(int k=0;k<n;k++){double d=dec[((size_t)i*mp+j)*n+k];vg[k]=d;vc[k]=d*u[k];}
       for(int i2=0;i2<mp;i2++)for(int j2=0;j2<mp;j2++){const double*w=&DW[(((size_t)i*mp+j)*bs+i2*mp+j2)*n],*Na=&Ng[((size_t)i2*nrow+E*mp+j2)*n];for(int k=0;k<n;k++)vg[k]+=w[k]*Na[k];
          if(isB){const double*Mb=&Nc[((size_t)i2*nrow+E*mp+j2)*n];for(int k=0;k<n;k++)vc[k]+=w[k]*Mb[k];}}}
     for(int k=0;k<n;k++){diff=std::max(diff,fabs(vg[k]-g[id+k]));g[id+k]=vg[k];if(isB){diff=std::max(diff,fabs(vc[k]-c[id+k])/um);c[id+k]=vc[k];}}
   }
  }
  if(!(diff<=1e-9)){printf("NOT CONVERGED element %d diff %g\n",E,diff);return 1;}
  for(int i=1;i<mp;i++){std::copy(&U[(size_t)i*n],&U[(size_t)i*n]+n,&Ut[(size_t)(b0+i)*n]);std::copy(&Tcur[(size_t)i*n],&Tcur[(size_t)i*n]+n,&Tt[(size_t)(b0+i)*n]);
    Zt[b0+i]=Esum(&U[(size_t)i*n],4);}
  for(int l=0;l<mp;l++){double z=Zt[b0+l];Zint+=T.cc[l]*H*z;}
  double tend=T0+H;
  for(double to:{.4,.8,1.2,1.6})if(fabs(tend-to)<1e-9){
    const double*Ue=&Ut[(size_t)(b0+m)*n];double u2=Esum(Ue,2)/3,two=0;
    size_t id=(size_t)(blk(E,0)+m*mp+0)*n;
    vector<double>x,w,ph(G.np);gauss(20,x,w);
    for(int e=0;e<G.ne;e++)for(int i=0;i<20;i++){double k=G.br[e]+(G.br[e+1]-G.br[e])*(x[i]+1)/2,ww=w[i]*(G.br[e+1]-G.br[e])/2;G.phi(e,k,ph.data());double v=0;
      for(int a=0;a<G.np;a++)v+=ph[a]*(isB?c[id+e*G.np+a]:g[id+e*G.np+a]);two+=ww*(isB?8*PI*k*k*v:E0(k)*v)/3;}
    double bd=band(Ue)/3,mn=0,mx=0;for(int k=0;k<n;k++){mn=std::min(mn,Ue[k]);mx=std::max(mx,Ue[k]);}
    double bal=Esum(Ut.data(),2)-2*NU*Zint;
    printf("RES t %.1f u2 %.7f band %.7f share %.7f two %.7f Z %.5f balance %.2e minU/maxU %.1e Ekmax %.1e its %d cons %.1e\n",tend,u2,bd,bd/u2,two,Esum(Ue,4),(3*u2-bal)/(3*u2),mn/mx,8*PI*pow(G.k[n-1],2)*Ue[n-1],it,maxcons);fflush(stdout);
  }
 }
}
