#!/usr/bin/env python3
"""mkchan.py: write grid (PLOT3D unformatted, 1 block) and cfl3d.inp for a periodic 2-D channel slab.
usage: mkchan.py outdir kdim jdim ncyc force [--mach M] [--reue_mil R] [--couette U] [--stretch s] [--dt CFL]
Grid: i=1,2 -> y=0,-1 (spanwise, symmetry); j -> x in [0,Lx]; k -> z in [0,2] (wall normal). H=1."""
import sys, struct, numpy as np, os, argparse
ap=argparse.ArgumentParser()
ap.add_argument('outdir'); ap.add_argument('kdim',type=int); ap.add_argument('jdim',type=int)
ap.add_argument('ncyc',type=int); ap.add_argument('force',type=float)
ap.add_argument('--mach',type=float,default=0.02); ap.add_argument('--reue_mil',type=float,default=1e-4)
ap.add_argument('--couette',type=float,default=None,help='top wall x-velocity (a_inf units): use BC 2034 on top')
ap.add_argument('--stretch',type=float,default=0.0,help='tanh stretching parameter (0=uniform)')
ap.add_argument('--cfl',type=float,default=-20.0); ap.add_argument('--lx',type=float,default=1.0)
ap.add_argument('--twall',type=float,default=1.0)
ap.add_argument('--keys',default='')
a=ap.parse_args()
os.makedirs(a.outdir,exist_ok=True)
nk,nj,ni=a.kdim,a.jdim,2
s=np.linspace(0,1,nk)
if a.stretch>0: s=0.5*(1+np.tanh(a.stretch*(2*s-1))/np.tanh(a.stretch))
zz=2.0*s
xx=np.linspace(0,a.lx,nj)
X=np.empty((nk,nj,ni));Y=np.empty_like(X);Z=np.empty_like(X)
for i in range(ni):
  for j in range(nj):
    X[:,j,i]=xx[j]; Y[:,j,i]=-float(i); Z[:,j,i]=zz
def rec(b): return struct.pack('i',len(b))+b+struct.pack('i',len(b))
with open(os.path.join(a.outdir,'chan.p3dbin'),'wb') as o:
  o.write(rec(struct.pack('i',1))); o.write(rec(struct.pack('3i',ni,nj,nk)))
  o.write(rec(np.concatenate([X.ravel(),Y.ravel(),Z.ravel()]).astype('<f8').tobytes()))
topbc=2034 if a.couette is not None else 2004
keys='ifullns 1\nxdir_only_source %.10e\n'%a.force
if a.couette is not None: keys+='uub_2034 %.10e\n'%a.couette
keys+=a.keys+('\n' if a.keys else '')
inp=f"""I/O FILES
chan.p3dbin
plot3dg.bin
plot3dq.bin
cfl3d.out
cfl3d.res
cfl3d.turres
cfl3d.blomax
cfl3d.out15
cfl3d.prout
cfl3d.out20
ovrlp.bin
patch.bin
restart.bin
>
{keys}<
    periodic channel
     XMACH     ALPHA      BETA  REUE,MIL   TINF,DR     IALPH    IHSTRY
 {a.mach:.6f}    00.000       0.0  {a.reue_mil:.8f}     540.0         0         0
      SREF      CREF      BREF       XMC       YMC       ZMC
   2.00000   2.00000    1.0000   0.00000      0.00      0.00
        DT     IREST   IFLAGTS      FMAX     IUNST    CFLTAU
 {a.cfl:8.3f}         0       000   05.0000         0       10.
     NGRID   NPLOT3D    NPRINT    NWREST      ICHK       I2D    NTSTEP       ITA
        -1         1         1      {a.ncyc:5d}         0         1         1         1
       NCG       IEM  IADVANCE    IFORCE  IVISC(I)  IVISC(J)  IVISC(K)
         0         0         0       001         0         1         1
    IDIM    JDIM    KDIM
      02{nj:8d}{nk:8d}
    ILAMLO    ILAMHI    JLAMLO    JLAMHI    KLAMLO    KLAMHI
         0         0         0         0         0         0
     INEWG    IGRIDC        IS        JS        KS        IE        JE        KE
         0         0         0         0         0         0         0         0
  IDIAG(I)  IDIAG(J)  IDIAG(K)  IFLIM(I)  IFLIM(J)  IFLIM(K)
         1         1         1         0         0         0
   IFDS(I)   IFDS(J)   IFDS(K)  RKAP0(I)  RKAP0(J)  RKAP0(K)
         1         1         1   0.33333   0.33333   0.33333
      GRID     NBCI0   NBCIDIM     NBCJ0   NBCJDIM     NBCK0   NBCKDIM    IOVRLP
         1         1         1         1         1         1         1         0
I0:   GRID   SEGMENT    BCTYPE      JSTA      JEND      KSTA      KEND     NDATA
         1         1      1001         0         0         0         0         0
IDIM: GRID   SEGMENT    BCTYPE      JSTA      JEND      KSTA      KEND     NDATA
         1         1      1001         0         0         0         0         0
J0:   GRID   SEGMENT    BCTYPE      ISTA      IEND      KSTA      KEND     NDATA
         1         1      2005         0         0         0         0         4
      BLNB     DTHTX     DTHTY     DTHTZ
       1.0       0.0       0.0       0.0
JDIM: GRID   SEGMENT    BCTYPE      ISTA      IEND      KSTA      KEND     NDATA
         1         1      2005         0         0         0         0         4
      BLNB     DTHTX     DTHTY     DTHTZ
       1.0       0.0       0.0       0.0
K0:   GRID   SEGMENT    BCTYPE      ISTA      IEND      JSTA      JEND     NDATA
         1         1      2004         0         0         0         0         2
              TWTYPE        CQ
                  {a.twall:.3f}        0.
KDIM: GRID   SEGMENT    BCTYPE      ISTA      IEND      JSTA      JEND     NDATA
         1         1      {topbc}         0         0         0         0         2
              TWTYPE        CQ
                  {a.twall:.3f}        0.
      MSEQ    MGFLAG    ICONSF       MTT      NGAM
         1         0         0         0        02
      ISSC EPSSSC(1) EPSSSC(2) EPSSSC(3)      ISSR EPSSSR(1) EPSSSR(2) EPSSSR(3)
         0       0.3       0.3       0.3         0       0.3       0.3      0.3
      NCYC    MGLEVG     NEMGL     NITFO
{a.ncyc:10d}         1        00       000
      MIT1      MIT2      MIT3      MIT4      MIT5      MIT6      MIT7     MIT8
        01        01        01        01        01         1         1        1
   1-1 BLOCKING DATA:
      NBLI
         0
 NUMBER   GRID     :    ISTA   JSTA   KSTA   IEND   JEND   KEND  ISVA1  ISVA2
 NUMBER   GRID     :    ISTA   JSTA   KSTA   IEND   JEND   KEND  ISVA1  ISVA2
  PATCH SURFACE DATA:
    NINTER  
         0
  PLOT3D OUTPUT:
   GRID IPTYPE ISTART   IEND   IINC JSTART   JEND   JINC KSTART   KEND   KINC
      1      0      0      0      0      0      0      0      0      0      0
 IMOVIE
      0
  PRINT OUT:
   GRID IPTYPE ISTART   IEND   IINC JSTART   JEND   JINC KSTART   KEND   KINC
      1      0      0      0      0      0      0      0      1      1      1
  CONTROL SURFACE:
  NCS
    0
   GRID ISTART   IEND   JSTART   JEND   KSTART   KEND   IWALL  INORM
"""
open(os.path.join(a.outdir,'cfl3d.inp'),'w').write(inp)
