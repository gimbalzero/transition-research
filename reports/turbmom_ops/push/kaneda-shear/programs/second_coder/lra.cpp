// LRA, round decaying turbulence. Method: nodal elements in k (Gauss nodes), antisymmetrised weak-form triad
// tensor, two-time fields by Chebyshev-Lobatto collocation on time elements with Picard iteration.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <string>
using std::vector;
static const double PI=acos(-1.0), NU=0.01187, KP=4.75;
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
// angular integral
static double Iang(double k,double q){
 static vector<double>x,w; if(x.empty())gauss(48,x,w);
 double a=(k*k+q*q)/(2*k*q);
 if(a<2.0){ if(a-1<1e-12) { // q=k: int (1-mu)(1+mu)^2 /(2k^2) 
      return (4.0/3.0)/(2*k*q); }
   double v=pow(a*a-1,2)*log((a+1)/(a-1))-2*a*(a*a-5.0/3.0); return v/(2*k*q);}
 double s=0;for(int i=0;i<48;i++)s+=w[i]*pow(1-x[i]*x[i],2)/(a-x[i]);return s/(2*k*q);}
// response kernel: eta_j = sum_m K[j][m] int (gQ)_m ds
static vector<double> etakernel(const KGrid&G,double c){
 vector<double> K((size_t)G.n*G.n,0),x,w;gauss(24,x,w);vector<double>ph(G.np);
 for(int j=0;j<G.n;j++){double k=G.k[j];
  for(int e=0;e<G.ne;e++){vector<double>pts={G.br[e],G.br[e+1]};if(k>G.br[e]&&k<G.br[e+1])pts={G.br[e],k,G.br[e+1]};
   for(size_t s=0;s+1<pts.size();s++)for(int i=0;i<24;i++){double q=pts[s]+(pts[s+1]-pts[s])*(x[i]+1)/2,wq=w[i]*(pts[s+1]-pts[s])/2;
     G.phi(e,q,ph.data());double v=c*PI*k*k*wq*pow(q,4)*Iang(k,q);for(int m=0;m<G.np;m++)K[(size_t)j*G.n+e*G.np+m]+=v*ph[m];}}}
 return K;}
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

struct TEl{double t0,h;};
struct Result{double t,E,Z,two;};
// general solver: Q' = -2 nu k^2 Q + T ; dt g = -(nu k^2+eta) g
template<class TF>
static void march(int n,const vector<double>&visc /*nu k^2*/,const vector<double>&K,vector<TEl>&el,int m,vector<double>Q0,TF transferfn,
                  void(*report)(void*,double,const double*,const double*),void*ctx,const vector<double>&outt){
 vector<double>x(m+1);for(int i=0;i<=m;i++)x[i]=-cos(PI*i/m);
 vector<double>gx,gw;gauss(40,gx,gw);
 vector<double>S0((m+1)*(m+1),0),ph(m+1); // int_{-1}^{x_i} l_l
 for(int i=1;i<=m;i++)for(int a=0;a<40;a++){double u=-1+(x[i]+1)*(gx[a]+1)/2;lag(x,u,ph.data());for(int l=0;l<=m;l++)S0[i*(m+1)+l]+=gw[a]*(x[i]+1)/2*ph[l];}
 int N=el.size()*m+1;
 vector<double>Qh((size_t)N*n,0),Cw((size_t)N*N,0),tnode(N,0),Lprev((size_t)N*n,0),Tn(n,0);
 for(int j=0;j<n;j++)Qh[j]=Q0[j];
 for(size_t e=0;e<el.size();e++){
  int b=e*m,Ns=b+m+1;double h=el[e].h;
  vector<double>S(S0);for(double&v:S)v*=h/2;
  for(int i=0;i<=m;i++)tnode[b+i]=el[e].t0+h*(x[i]+1)/2;
  for(int i=1;i<=m;i++){for(int s=0;s<=b;s++)Cw[(size_t)(b+i)*N+s]=Cw[(size_t)b*N+s];for(int l=0;l<=m;l++)Cw[(size_t)(b+i)*N+b+l]+=S[i*(m+1)+l];}
  // exponential weights for Q
  vector<double>Ew((size_t)n*(m+1)*(m+1),0);
  for(int j=0;j<n;j++)for(int i=1;i<=m;i++){double dt=tnode[b+i]-tnode[b];int seg=1+(int)(2*visc[j]*dt/8);
    for(int sg=0;sg<seg;sg++)for(int a=0;a<40;a++){double tau=dt*(sg+(gx[a]+1)/2)/seg;lag(x,2*tau/h-1,ph.data());double f=gw[a]*dt/(2*seg)*exp(-2*visc[j]*(dt-tau));for(int l=0;l<=m;l++)Ew[((size_t)j*(m+1)+i)*(m+1)+l]+=f*ph[l];}}
  vector<double>Q((size_t)(m+1)*n),T((size_t)(m+1)*n),L((size_t)(m+1)*Ns*n,0),eta((size_t)(m+1)*Ns*n,0),g(Ns*(size_t)n),U(Ns*(size_t)n);
  for(int i=0;i<=m;i++)for(int j=0;j<n;j++){double dt=tnode[b+i]-tnode[b];Q[(size_t)i*n+j]=Qh[(size_t)b*n+j]*exp(-2*visc[j]*dt);T[(size_t)i*n+j]=Tn[j];
    for(int s=0;s<Ns;s++){double base=(s<=b)?Lprev[(size_t)s*n+j]-visc[j]*dt:-visc[j]*(tnode[b+i]-tnode[s]);L[((size_t)i*Ns+s)*n+j]=base;}}
  int it;double diff=1;
  for(it=0;it<60&&diff>2e-9;it++){
   diff=0;
   // eta(t_i,s)
   vector<double>Y((size_t)Ns*n),Phi((size_t)Ns*n),F((size_t)Ns*n),Qs(Qh.begin(),Qh.begin()+(size_t)Ns*n);
   for(int i=0;i<=m;i++)for(int j=0;j<n;j++)Qs[(size_t)(b+i)*n+j]=Q[(size_t)i*n+j];
   for(int i=0;i<=m;i++){
    for(int s=0;s<Ns;s++)for(int j=0;j<n;j++)F[(size_t)s*n+j]=exp(L[((size_t)i*Ns+s)*n+j])*Qs[(size_t)s*n+j];
    for(int s=0;s<Ns;s++)for(int j=0;j<n;j++){double v=0;const double*Kr=&K[(size_t)j*n],*Fr=&F[(size_t)s*n];
       #pragma omp simd reduction(+:v)
       for(int mm=0;mm<n;mm++)v+=Kr[mm]*Fr[mm];Y[(size_t)s*n+j]=v;}
    // Phi(s)=int_0^{t_s} Y ds'
    for(int j=0;j<n;j++)Phi[j]=0;
    for(int ee=0;ee<=(int)e;ee++){int bb=ee*m;double hh=el[ee].h;for(int r=1;r<=m;r++)for(int j=0;j<n;j++){double v=Phi[(size_t)bb*n+j];for(int l=0;l<=m;l++)v+=S0[r*(m+1)+l]*hh/2*Y[(size_t)(bb+l)*n+j];Phi[(size_t)(bb+r)*n+j]=v;}}
    for(int s=0;s<Ns;s++)for(int j=0;j<n;j++)eta[((size_t)i*Ns+s)*n+j]=Phi[(size_t)(b+i)*n+j]-Phi[(size_t)s*n+j];
   }
   // ln g
   for(int i=1;i<=m;i++)for(int s=0;s<Ns;s++){int r=s-b;for(int j=0;j<n;j++){
      double v=(s<=b)?Lprev[(size_t)s*n+j]-visc[j]*(tnode[b+i]-tnode[b]):-visc[j]*(tnode[b+i]-tnode[s]);
      for(int l=0;l<=m;l++){double wt=S[i*(m+1)+l]-((s>b)?S[r*(m+1)+l]:0);v-=wt*eta[((size_t)l*Ns+s)*n+j];}
      double&o=L[((size_t)i*Ns+s)*n+j];
      if(s<=b+i)diff=std::max(diff,fabs(exp(v)-exp(o)));
      o=v;}}
   // transfer and Q
   for(int i=1;i<=m;i++){
    for(int s=0;s<Ns;s++)for(int j=0;j<n;j++){g[(size_t)s*n+j]=exp(L[((size_t)i*Ns+s)*n+j]);U[(size_t)s*n+j]=g[(size_t)s*n+j]*Qs[(size_t)s*n+j];}
    transferfn(Ns,g.data(),U.data(),&Cw[(size_t)(b+i)*N],&T[(size_t)i*n]);}
   double qmax=0;for(int j=0;j<n;j++)qmax=std::max(qmax,fabs(Qh[j]));
   for(int i=1;i<=m;i++)for(int j=0;j<n;j++){double v=Qh[(size_t)b*n+j]*exp(-2*visc[j]*(tnode[b+i]-tnode[b]));for(int l=0;l<=m;l++)v+=Ew[((size_t)j*(m+1)+i)*(m+1)+l]*T[(size_t)l*n+j];
      diff=std::max(diff,fabs(v-Q[(size_t)i*n+j])/qmax);Q[(size_t)i*n+j]=v;}
  }
  if(!(diff<=2e-9)){printf("NOT CONVERGED element %zu diff %g\n",e,diff);exit(1);}
  for(int i=1;i<=m;i++)for(int j=0;j<n;j++)Qh[(size_t)(b+i)*n+j]=Q[(size_t)i*n+j];
  for(int j=0;j<n;j++)Tn[j]=T[(size_t)m*n+j];
  for(int s=0;s<Ns;s++)for(int j=0;j<n;j++)Lprev[(size_t)s*n+j]=L[((size_t)m*Ns+s)*n+j];
  double tend=el[e].t0+h;
  for(double to:outt)if(fabs(tend-to)<1e-9){
    // ln g(tend,0) is Lprev[0]
    report(ctx,tend,&Qh[(size_t)(b+m)*n],&Lprev[0]);
    double res=diff;fprintf(stderr,"t=%.3f picard its %d last change %.1e\n",tend,it,res);}
 }
}
struct Ctx{const KGrid*G;};
static void rep(void*c,double t,const double*Q,const double*L0){
 const KGrid&G=*((Ctx*)c)->G;double E=0,Z=0,two=0,qmin=0,qm=0;
 for(int j=0;j<G.n;j++){double k=G.k[j];E+=8*PI*G.w[j]*k*k*Q[j];Z+=8*PI*G.w[j]*pow(k,4)*Q[j];qm=std::max(qm,Q[j]);qmin=std::min(qmin,Q[j]);}
 vector<double>x,w,ph(G.np);gauss(20,x,w);
 for(int e=0;e<G.ne;e++)for(int i=0;i<20;i++){double k=G.br[e]+(G.br[e+1]-G.br[e])*(x[i]+1)/2;G.phi(e,k,ph.data());double l=0;for(int a=0;a<G.np;a++)l+=ph[a]*L0[e*G.np+a];two+=w[i]*(G.br[e+1]-G.br[e])/2*E0(k)*exp(l);}
 printf("RES t %.3f E %.6f Z %.5f two %.6f minQ/maxQ %.2e E(kmax)Z %.2e\n",t,E,Z,two,qmin/qm,8*PI*pow(G.k[G.n-1],2)*Q[G.n-1]);fflush(stdout);
}
static vector<TEl> times(double h,double tmax){vector<TEl>v;double br[]={0,.2,.4,.6,.86};
 for(int s=0;s<4;s++){if(br[s]>=tmax-1e-12)break;int n=(int)ceil((br[s+1]-br[s])/h-1e-9);double d=(br[s+1]-br[s])/n;for(int i=0;i<n;i++)v.push_back({br[s]+i*d,d});}return v;}
static vector<double> breaks(int set,double kmax){
 vector<double>b;
 if(set==0)b={0,1.5,3,4.5,6,8,10.5,13.5,17,22,28,35,43,51,60};
 else b={0,.75,1.5,2.25,3,3.75,4.5,5.25,6,7,8,9.25,10.5,12,13.5,15.25,17,19.5,22,25,28,31.5,35,39,43,47,51,55.5,60};
 if(set==0){if(kmax>60){b.push_back(74);b.push_back(90);}if(kmax>90){b.push_back(105);b.push_back(120);}}
 else{if(kmax>60)for(double z:{67.,74.,82.,90.})b.push_back(z);}
 return b;}

int main(int argc,char**argv){
 std::string mode=argc>1?argv[1]:"";
 if(mode=="run"){
  // c set p kmax h m nuscale
  double c=atof(argv[2]);int set=atoi(argv[3]),p=atoi(argv[4]);double kmax=atof(argv[5]),h=atof(argv[6]);int m=atoi(argv[7]);double tmax=argc>8?atof(argv[8]):.86;
  int ngx=argc>9?atoi(argv[9]):3;
  KGrid G;G.init(breaks(set,kmax),p);auto T=triads(G,p+ngx);size_t nt=0;for(auto&L:T)nt+=L.m.size();
  fprintf(stderr,"nodes %d triads %zu\n",G.n,nt);
  auto K=etakernel(G,c);vector<double>visc(G.n),Q0(G.n);for(int j=0;j<G.n;j++){visc[j]=NU*G.k[j]*G.k[j];Q0[j]=E0(G.k[j])/(8*PI*G.k[j]*G.k[j]);}
  double E=0,Z=0;for(int j=0;j<G.n;j++){E+=8*PI*G.w[j]*pow(G.k[j],2)*Q0[j];Z+=8*PI*G.w[j]*pow(G.k[j],4)*Q0[j];}
  printf("cfg c=%g set=%d p=%d kmax=%g h=%g m=%d ngx=%d nodes=%d\nRES t 0.000 E %.6f Z %.5f two %.6f\n",c,set,p,kmax,h,m,ngx,G.n,E,Z,E);
  // conservation and equipartition checks of the triad tensor
  {int S=1;vector<double>g(G.n,1),U=Q0,W(1,1),out(G.n);transfer(G,T,S,g.data(),U.data(),W.data(),out.data());double a=0,bb=0,z=0;for(int j=0;j<G.n;j++){double v=G.w[j]*G.k[j]*G.k[j]*out[j];a+=v;bb+=fabs(v);z+=v*G.k[j]*G.k[j];}
   printf("CHK conservation sum/sumabs %.2e (enstrophy production, this kernel %.4g)\n",a/bb,8*PI*z);
   vector<double>Uc(G.n,.37);transfer(G,T,S,g.data(),Uc.data(),W.data(),out.data());double mx=0;for(double v:out)mx=std::max(mx,fabs(v));printf("CHK equipartition max|T| %.2e\n",mx);}
  auto el=times(h,tmax);Ctx cx{&G};
  auto tf=[&](int Ns,const double*g,const double*U,const double*W,double*out){transfer(G,T,Ns,g,U,W,out);};
  march(G.n,visc,K,el,m,Q0,tf,rep,&cx,{.2,.4,.6,.86});
 } else if(mode=="manu"){
  // manufactured: one mode, Q=1 held (no transfer, nu=0): dt g=-a g int_s^t g => g=sech^2(sqrt(a/2) (t-s))
  double a=atof(argv[2]),h=atof(argv[3]);int m=atoi(argv[4]);
  vector<double>visc={0},K={a},Q0={1};auto el=times(h,.86);static double A;A=a;
  auto tf=[&](int,const double*,const double*,const double*,double*out){out[0]=0;};
  auto r=[](void*,double t,const double*,const double*L){double ex=pow(cosh(sqrt(A/2)*t),-2);printf("t %.2f g %.12f exact %.12f err %.2e\n",t,exp(L[0]),ex,exp(L[0])-ex);};
  march(1,visc,K,el,m,Q0,tf,r,nullptr,{.2,.4,.6,.86});
 } else if(mode=="visc"){
  // without D: exact viscous decay
  KGrid G;G.init(breaks(0,60),4);vector<double>visc(G.n),Q0(G.n),K((size_t)G.n*G.n,0);for(int j=0;j<G.n;j++){visc[j]=NU*G.k[j]*G.k[j];Q0[j]=E0(G.k[j])/(8*PI*G.k[j]*G.k[j]);}
  auto el=times(.05,.86);auto tf=[&](int,const double*,const double*,const double*,double*out){for(int j=0;j<G.n;j++)out[j]=0;};Ctx cx{&G};
  march(G.n,visc,K,el,6,Q0,tf,rep,&cx,{.2,.4,.6,.86});
  for(double t:{.2,.4,.6,.86}){double s=2/(KP*KP)+2*NU*t,s2=2/(KP*KP)+NU*t; // exact Gaussians
   double A=32*sqrt(2/PI)*pow(KP,-5);printf("EXACT t %.3f E %.6f Z %.5f two %.6f\n",t,A*3*sqrt(PI)/8*pow(s,-2.5),A*15*sqrt(PI)/16*pow(s,-3.5),A*3*sqrt(PI)/8*pow(s2,-2.5));}
 } else if(mode=="rate"){
  // transfer and eta of the discrete operators for the smooth test fields of check_tensor.py
  int set=atoi(argv[2]),p=atoi(argv[3]);KGrid G;G.init(breaks(set,60),p);auto T=triads(G,p+3);auto K=etakernel(G,1);
  vector<double>g(G.n),U(G.n),W(1,1),out(G.n);for(int j=0;j<G.n;j++){double k=G.k[j];g[j]=exp(-.11*pow(k,1.3));U[j]=g[j]*k*k*exp(-.7*k*k);}
  // transfer() forms g_a g_b (Q_b-Q_a) g_m Q_m with U=gQ
  transfer(G,T,1,g.data(),U.data(),W.data(),out.data());
  for(int j=0;j<G.n;j++){double k=G.k[j];if(k<7){double eta=0;for(int m=0;m<G.n;m++)eta+=K[(size_t)j*G.n+m]*G.k[m]*G.k[m]*exp(-.7*G.k[m]*G.k[m]);printf("%.10f %.10e %.10e\n",k,out[j],eta);}}
 }
}
