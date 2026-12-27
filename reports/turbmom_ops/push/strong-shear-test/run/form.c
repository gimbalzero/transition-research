/* The form (3)-(8) of push/next-form/page.md, all box waves and all births together. Written from the equations (Gislind). Real arithmetic: partners round
   at birth, so all averages are real and G_(-n) = G_n.
   Slots: ns waves (one of n,-n), the first nk are solved, the others move linearly. Matrices row-major. t index i, births s<=i.
   G[slot][i][9][s] (J1 = J+1 births). gin: which answer stands inside (1 full, 0 linear): f[0] G_k in S and Z, f[1] G_m in S, f[2] G_m in j,
   f[3] partners in S and Z (1 = g(t)/g(r) G_q(t,r) R_q(r): the force that holds the energy moves the partner's own swirl too; 0 as given), f[4] partners in h (same), f[5] scattered part (1 on, 0 off, 2 carried back without history, 3 fixed places),
   f[6] h: 1 from (5), 2 form 1c's (present averages), 0 none; f[7] cap; f[8] evaluations per step, f[9]: 1 = waves beyond the solved ones are dead (their answer 0 in S and j) instead of moving linearly. */
#include <math.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
#define M3(a,b,o) for(int x_=0;x_<3;x_++)for(int y_=0;y_<3;y_++)(o)[3*x_+y_]=(a)[3*x_]*(b)[y_]+(a)[3*x_+1]*(b)[3+y_]+(a)[3*x_+2]*(b)[6+y_];
static inline void mv(const double*a,const double*v,double*o){for(int x=0;x<3;x++)o[x]=a[3*x]*v[0]+a[3*x+1]*v[1]+a[3*x+2]*v[2];}
static inline void mtv(const double*a,const double*v,double*o){for(int x=0;x<3;x++)o[x]=a[x]*v[0]+a[3+x]*v[1]+a[6+x]*v[2];}
static inline double dot(const double*a,const double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static void kof(const double*Kt,const double*n,double*k){for(int a=0;a<3;a++)k[a]=Kt[3*a]*n[0]+Kt[3*a+1]*n[1]+Kt[3*a+2]*n[2];}
static void inv3(const double*a,double*o){double c0=a[4]*a[8]-a[5]*a[7],c1=a[5]*a[6]-a[3]*a[8],c2=a[3]*a[7]-a[4]*a[6],d=1/(a[0]*c0+a[1]*c1+a[2]*c2);
  o[0]=c0*d;o[1]=(a[2]*a[7]-a[1]*a[8])*d;o[2]=(a[1]*a[5]-a[2]*a[4])*d;o[3]=c1*d;o[4]=(a[0]*a[8]-a[2]*a[6])*d;o[5]=(a[2]*a[3]-a[0]*a[5])*d;o[6]=c2*d;o[7]=(a[1]*a[6]-a[0]*a[7])*d;o[8]=(a[0]*a[4]-a[1]*a[3])*d;}
/* the cap in the plane across k: 0<M<=1 least tr(SM)+tr(R M^-1); S,R 2x2 symmetric (xx,xy,yy) */
static double capf(double th,const double*S,const double*R,double*m1,double*m2){double c=cos(th),s=sin(th);
  double S1=S[0]*c*c+2*S[1]*c*s+S[2]*s*s,S2=S[0]*s*s-2*S[1]*c*s+S[2]*c*c,R1=R[0]*c*c+2*R[1]*c*s+R[2]*s*s,R2=R[0]*s*s-2*R[1]*c*s+R[2]*c*c;
  R1=fmax(R1,0);R2=fmax(R2,0); *m1=S1>R1?sqrt(R1/S1):1;*m2=S2>R2?sqrt(R2/S2):1; return S1**m1+S2**m2+(*m1>0?R1/ *m1:0)+(*m2>0?R2/ *m2:0);}
int cap2(const double*S,const double*R,double*M){ double a=R[0]-S[0],b=R[1]-S[1],c=R[2]-S[2]; if(a+c>=0&&a*c-b*b>=0){M[0]=M[2]=1;M[1]=0;return 0;}
  double m1,m2,bf=1e300,bt=0; const int n=24; for(int i=0;i<n;i++){double f=capf(i*M_PI/2/n,S,R,&m1,&m2);if(f<bf){bf=f;bt=i*M_PI/2/n;}}
  double lo=bt-M_PI/2/n,hi=bt+M_PI/2/n,g=.6180339887498949,x1=hi-g*(hi-lo),x2=lo+g*(hi-lo),f1=capf(x1,S,R,&m1,&m2),f2=capf(x2,S,R,&m1,&m2);
  for(int i=0;i<44;i++){if(f1<f2){hi=x2;x2=x1;f2=f1;x1=hi-g*(hi-lo);f1=capf(x1,S,R,&m1,&m2);}else{lo=x1;x1=x2;f1=f2;x2=lo+g*(hi-lo);f2=capf(x2,S,R,&m1,&m2);}}
  double th=(lo+hi)/2; capf(th,S,R,&m1,&m2); double co=cos(th),s=sin(th); M[0]=m1*co*co+m2*s*s;M[2]=m1*s*s+m2*co*co;M[1]=(m1-m2)*co*s; return 1;}
static void frame(const double*k,double*e){double kn=sqrt(dot(k,k)),h[3]={k[0]/kn,k[1]/kn,k[2]/kn};int m=fabs(h[0])<fabs(h[1])?(fabs(h[0])<fabs(h[2])?0:2):(fabs(h[1])<fabs(h[2])?1:2);
  double u[3]={0,0,0};u[m]=1;double d=h[m],s=0;for(int a=0;a<3;a++){e[a]=u[a]-d*h[a];s+=e[a]*e[a];}s=sqrt(s);for(int a=0;a<3;a++)e[a]/=s;
  e[3]=h[1]*e[2]-h[2]*e[1];e[4]=h[2]*e[0]-h[0]*e[2];e[5]=h[0]*e[1]-h[1]*e[0];}
/* wn[ns][3]; nq partners (both signs) qn; sm[nk][nq]: slot of k+q (-1: zero wave); sq[nq]: slot of q. Kt[J1][9], ggd[J1]=g'/g, gg[J1]=g, Yst[ns][J][9], GL,G [ns][J1][9][J1],
   C0[nq][J1][J1][9], M0[nq][J1][J1][9] (cumulated C K^T-matrix), Rq[nq][J1][9]; Rk[nk][J1][9] for the cap.  returns number of cap actions on slot 0 */
long solve(int ns,int nk,int nq,int J,double dt,double nu,const double*A,const double*wn,const double*qn,const int*sm,const int*sq,const double*Kt,const double*ggd,const double*gg,const double*Yst,
   const double*GL,double*G,const double*C0,const double*M0,const double*Rq,const double*Rk,const int*f,int nth){
  int J1=J+1; size_t row=9*(size_t)J1,blk=row*J1; omp_set_num_threads(nth); long ncap=0;
  double*NN=calloc((size_t)nk*9*J1,8),*NO=calloc((size_t)nk*9*J1,8),*jj=calloc((size_t)nk*nq*J1*3,8),*j0=calloc((size_t)nk*nq*J1*3,8);
  double*C1=0,*M1=0; if(f[3]||f[4]){C1=calloc((size_t)nq*J1*J1*9,8);M1=calloc((size_t)nq*J1*J1*9,8);}
  #define AT(T,q,r,x) ((T)+9*(((size_t)(q)*J1+(r))*J1+(x)))
  int nlive=f[9]?nk:ns; if(f[9])memset(G+nk*blk,0,(size_t)(ns-nk)*blk*8);
  for(int k=0;k<nlive;k++)for(int a=0;a<9;a++)G[k*blk+a*J1]=GL[k*blk+a*J1];
  if(C1)for(int q=0;q<nq;q++)memcpy(AT(C1,q,0,0),Rq+(size_t)q*J1*9,72);
  int nev=f[8]>0?f[8]:2;
  for(int i=1;i<=J;i++){
    memcpy(NO,NN,(size_t)nk*9*J1*8); memcpy(j0,jj,(size_t)nk*nq*J1*3*8);
    #pragma omp parallel for
    for(int k=0;k<nlive;k++)for(int a=0;a<9;a++)G[k*blk+i*row+a*J1+i]=GL[k*blk+i*row+a*J1+i];
    for(int ev=0;ev<=nev;ev++){
      /* new G: predictor (ev=0) or trapezoid */
      #pragma omp parallel for reduction(+:ncap)
      for(int k=0;k<nk;k++){ const double*Y=Yst+9*((size_t)k*J+i-1); double*Gn=G+k*blk+i*row,*Go=Gn-row,*No=NO+(size_t)k*9*J1,*Nn=NN+(size_t)k*9*J1; double w=ev?dt/2:dt;
        double ki[3],e[6];kof(Kt+9*i,wn+3*k,ki);frame(ki,e);
        for(int s=0;s<i;s++){double g[9],o[9];for(int a=0;a<9;a++)g[a]=Go[a*J1+s]+w*No[a*J1+s];M3(Y,g,o) if(ev)for(int a=0;a<9;a++)o[a]+=dt/2*Nn[a*J1+s];
          if(f[7]){ double GR[9],S[9];M3(o,Rk+9*((size_t)k*J1+s),GR) for(int x=0;x<3;x++)for(int y=0;y<3;y++)S[3*x+y]=GR[3*x]*o[3*y]+GR[3*x+1]*o[3*y+1]+GR[3*x+2]*o[3*y+2];
            const double*Rn=Rk+9*((size_t)k*J1+i); double s2[3],r2[3],m[3],t1[3],t2[3],u1[3],u2[3]; mv(S,e,t1);mv(S,e+3,t2);mv(Rn,e,u1);mv(Rn,e+3,u2);
            s2[0]=dot(e,t1);s2[1]=dot(e,t2);s2[2]=dot(e+3,t2);r2[0]=dot(e,u1);r2[1]=dot(e,u2);r2[2]=dot(e+3,u2);
            if(cap2(s2,r2,m)){ if(k==0&&ev==nev)ncap++; double Mm[9],z[9];for(int x=0;x<3;x++)for(int y=0;y<3;y++)Mm[3*x+y]=m[0]*e[x]*e[y]+m[1]*(e[x]*e[3+y]+e[3+x]*e[y])+m[2]*e[3+x]*e[3+y];
              M3(Mm,o,z) memcpy(o,z,72);} }
          for(int a=0;a<9;a++)Gn[a*J1+s]=o[a];} }
      if(ev==nev)break;
      /* partners' two-time averages from their own answers */
      if(C1){
        #pragma omp parallel for
        for(int q=0;q<nq;q++){ const double*Gq=G+sq[q]*blk+i*row; for(int s=0;s<=i;s++){double g[9],o[9];for(int a=0;a<9;a++)g[a]=Gq[a*J1+s]*gg[i]/gg[s];M3(g,Rq+9*((size_t)q*J1+s),o)
            if(s==i)memcpy(o,Rq+9*((size_t)q*J1+i),72); memcpy(AT(C1,q,i,s),o,72);double*c=AT(C1,q,s,i);for(int x=0;x<3;x++)for(int y=0;y<3;y++)c[3*x+y]=o[3*y+x];}
          double a[9],b[9]; for(int s=1;s<=i;s++){M3(AT(C1,q,i,s-1),Kt+9*(s-1),a) M3(AT(C1,q,i,s),Kt+9*s,b) for(int x=0;x<9;x++)AT(M1,q,i,s)[x]=AT(M1,q,i,s-1)[x]+dt/2*(a[x]+b[x]);}
          for(int r=0;r<i;r++){M3(AT(C1,q,r,i-1),Kt+9*(i-1),a) M3(AT(C1,q,r,i),Kt+9*i,b) for(int x=0;x<9;x++)AT(M1,q,r,i)[x]=AT(M1,q,r,i-1)[x]+dt/2*(a[x]+b[x]);} } }
      const double*Cs=f[3]?C1:C0,*Ms=f[3]?M1:M0,*Mh=f[4]?M1:M0; const double*Gk_=f[0]?G:GL,*GmS=f[1]?G:GL,*GmJ=f[2]?G:GL;
      #pragma omp parallel for schedule(dynamic,4)
      for(int k=0;k<nk;k++){ const double*n=wn+3*k,*nd=n; double kk[J1][3],P[9]; for(int r=0;r<=i;r++)kof(Kt+9*r,n,kk[r]); double*ki=kk[i],k2=dot(ki,ki);
        for(int x=0;x<3;x++)for(int y=0;y<3;y++)P[3*x+y]=(x==y)-ki[x]*ki[y]/k2;
        double*Nn=NN+(size_t)k*9*J1,*Gi=G+k*blk+i*row; memset(Nn,0,72*(size_t)J1); double Ka[9][J1] __attribute__((aligned(64))); double acc[9][J1]; memset(acc,0,sizeof acc);
        double kA[3]; mtv(A,ki,kA);
        /* h(t,s) */
        if(f[6]&&f[5]!=3)for(int q=0;q<nq;q++){ if(sm[(size_t)k*nq+q]<0)continue; double qi[3],m2=0,pq[3],Rkk=0;kof(Kt+9*i,qn+3*q,qi);for(int a=0;a<3;a++)m2+=(ki[a]+qi[a])*(ki[a]+qi[a]);mv(P,qi,pq);
          double v0[3]; mv(AT(Mh,q,i,i),nd,v0); double z0=dot(ki,v0); if(f[6]==2){double t[3];mv(Rq+9*((size_t)q*J1+i),ki,t);Rkk=dot(ki,t);}
          for(int s=0;s<i;s++){double v[3],kc;if(f[6]==2)kc=(i-s)*dt*Rkk;else{mv(AT(Mh,q,i,s),nd,v);kc=z0-dot(ki,v);}
            double c=2*kc/m2; double g[3]; for(int y=0;y<3;y++)g[y]=pq[0]*Gi[y*1*J1+s]+pq[1]*Gi[(3+y)*J1+s]+pq[2]*Gi[(6+y)*J1+s];
            for(int x=0;x<3;x++)for(int y=0;y<3;y++)Nn[(3*x+y)*J1+s]-=c*pq[x]*g[y];} }
        if(f[5]){
          double qq[J1][3];
          /* j update */
          for(int q=0;q<nq;q++){int m=sm[(size_t)k*nq+q];if(m<0)continue;double qo[3],qi[3];kof(Kt+9*(i-1),qn+3*q,qo);kof(Kt+9*i,qn+3*q,qi);const double*g1=GmJ+m*blk+i*row,*g0=g1-row;
            for(int r=0;r<i;r++)for(int y=0;y<3;y++)jj[3*(((size_t)k*nq+q)*J1+r)+y]=j0[3*(((size_t)k*nq+q)*J1+r)+y]+dt/2*(g0[y*J1+r]*qo[0]+g0[(3+y)*J1+r]*qo[1]+g0[(6+y)*J1+r]*qo[2]+g1[y*J1+r]*qi[0]+g1[(3+y)*J1+r]*qi[1]+g1[(6+y)*J1+r]*qi[2]);}
          for(int r=0;r<=i;r++){ memset(Ka,0,sizeof Ka); double*kr=kk[r];
            for(int q=0;q<nq;q++){ int m=sm[(size_t)k*nq+q]; if(m<0)continue; double qi[3],qr[3],mi[3],Bm[9],Bq[9],Gm[9],BG[9]; kof(Kt+9*i,qn+3*q,qi);kof(Kt+9*r,qn+3*q,qr);
              for(int a=0;a<3;a++)mi[a]=ki[a]+qi[a]; const double*gm=GmS+m*blk+i*row; for(int a=0;a<9;a++)Gm[a]=gm[a*J1+r]; const double*Cir=AT(Cs,q,i,r);
              if(f[5]==3){ double Ckr[3],u[3],CGk[3],GCk[3],w[3]; mv(Cir,kr,Ckr); mtv(Gm,ki,u); mv(Cir,u,CGk); mtv(Cir,ki,w); mv(Gm,w,GCk); double c=dot(ki,Ckr);
                for(int x=0;x<3;x++)for(int y=0;y<3;y++){double v=-(c*Gm[3*x+y]+GCk[x]*qr[y]+Ckr[x]*u[y]+CGk[x]*qr[y]);double*o=Ka[3*x+y];for(int s=0;s<=r;s++)o[s]+=v;}
                continue; }
              double m2=dot(mi,mi),q2=dot(qi,qi),mA[3],qA[3]; mtv(A,mi,mA);mtv(A,qi,qA);
              for(int x=0;x<3;x++){double Wk=0;for(int z=0;z<3;z++)Wk+=(A[3*z+x]-A[3*x+z])*ki[z];
                for(int y=0;y<3;y++){double c=Wk*ki[y]/k2;Bm[3*x+y]=2*mi[x]*mA[y]/m2+c-(x==y)*nu*(m2-k2);Bq[3*x+y]=2*qi[x]*qA[y]/q2+c-(x==y)*(nu*(q2-k2)-ggd[i]);}}
              M3(Bm,Gm,BG)
              const double*j=jj+3*(((size_t)k*nq+q)*J1+r); double cS0[3],cZ0[3],Cj[3],Ck[3],v[3],a0[3],a1[3],zer[3]={0,0,0}; const double*jv=r<i?j:zer;
              mv(AT(Ms,q,r,i),nd,cS0); mv(AT(Ms,q,i,r),nd,cZ0); mv(Cir,jv,Cj); mv(Cir,kr,Ck); for(int a=0;a<3;a++)v[a]=cZ0[a]-Cj[a]; mv(BG,cS0,a0);mv(Bq,v,a1); for(int a=0;a<3;a++)a0[a]+=a1[a];
              double sg0=dot(kr,cS0),BCk[3]; mv(Bq,Ck,BCk);
              /* s-dependent: cS = cS0 - Ms[r][s] n, cZ = cZ0 - Ms[i][s] n */
              double k0[9]; for(int x=0;x<3;x++)for(int y=0;y<3;y++)k0[3*x+y]=BG[3*x+y]*sg0+a0[x]*qr[y]-BCk[x]*jv[y];
              const double*m1=AT(Ms,q,r,0),*m2_=AT(Ms,q,i,0); double u1[3][J1],u2[3][J1];
              for(int s=0;s<=r;s++)for(int a=0;a<3;a++){u1[a][s]=m1[9*s+3*a]*nd[0]+m1[9*s+3*a+1]*nd[1]+m1[9*s+3*a+2]*nd[2];u2[a][s]=m2_[9*s+3*a]*nd[0]+m2_[9*s+3*a+1]*nd[1]+m2_[9*s+3*a+2]*nd[2];}
              for(int x=0;x<3;x++)for(int y=0;y<3;y++){double*o=Ka[3*x+y];double c=k0[3*x+y],p0=BG[3*x+y]*kr[0]+BG[3*x]*qr[y],p1=BG[3*x+y]*kr[1]+BG[3*x+1]*qr[y],p2=BG[3*x+y]*kr[2]+BG[3*x+2]*qr[y],q0=Bq[3*x]*qr[y],q1=Bq[3*x+1]*qr[y],q2_=Bq[3*x+2]*qr[y];
                #pragma GCC ivdep
                for(int s=0;s<=r;s++)o[s]+=c-(p0*u1[0][s]+p1*u1[1][s]+p2*u1[2][s]+q0*u2[0][s]+q1*u2[1][s]+q2_*u2[2][s]);} }
            /* times the answer inside, trapezoid in r from s to t */
            const double*g=(f[5]==2)?0:Gk_+k*blk+r*row; double Bk[9];
            if(f[5]==2){ double z[9],kn=sqrt(k2*dot(kr,kr));for(int x=0;x<3;x++)for(int y=0;y<3;y++)z[3*x+y]=Gi[(3*x+y)*J1+r]+ki[x]*kr[y]/kn; inv3(z,Bk); for(int x=0;x<3;x++)for(int y=0;y<3;y++)Bk[3*x+y]-=kr[x]*ki[y]/kn; }
            for(int s=0;s<=r;s++){ double w=(r==s||r==i)?dt/2:dt; if(r==s&&r==i)w=0; double gg[9],kk_[9],o[9]; for(int a=0;a<9;a++)kk_[a]=Ka[a][s];
              if(g)for(int a=0;a<9;a++)gg[a]=g[a*J1+s]; else {double h[9];for(int a=0;a<9;a++)h[a]=Gi[a*J1+s];M3(Bk,h,gg)}
              M3(kk_,gg,o) for(int a=0;a<9;a++)acc[a][s]+=w*o[a]; } }
        }
        for(int s=0;s<=i;s++){double a[9],o[9];for(int x=0;x<9;x++)a[x]=acc[x][s];M3(P,a,o)for(int x=0;x<9;x++)Nn[x*J1+s]+=o[x];}
      }
    }
  }
  free(NN);free(NO);free(jj);free(j0);free(C1);free(M1); return ncap; }
