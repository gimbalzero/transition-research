#!/usr/bin/env python3
"""mkturb.py: grid + cfl3d.inp for a half plane channel (wall at k=1, symmetry plane at k=kdim),
streamwise periodic (BC 2005, 2 cells), driven by xdir_only_source. Independent setup (no SU2 inputs used).

Units (CFL3D nondimensional): rho_inf=1, a_inf=1, grid length unit = H (half height = 1).
  u_tau = UB_TARGET/Ubplus_centre (fixed per row, all models and grids)
  F  = u_tau^2 / H                         (steady state: tau_w = F*H)
  mu = u_tau*H/Re_tau  (rho=1)  = XMACH/REUE  ->  REUE(per unit length) = XMACH/mu
"""
import numpy as np, os, struct, json, sys

ROWS = {  # Re_tau (case_inputs) and the row centre U_b+ (rows.json channel.Ub.*)
    186:  (186.33725, 15.711028562965646),
    547:  (546.73907, 18.400811187464583),
    934:  (933.96381, 19.827104887366495),
    2004: (2004.3044, 21.748211941310544),
    4179: (4178.88,   23.523412374148457),
}
CFLTAU = float(os.environ.get("CFLTAU","10"))
NCG = int(os.environ.get("NCG","0"))
NJ = int(os.environ.get("NJ","3"))
MODELS = {'sa': 5, 'sst': 7, 'w06': 6}

def g1_faces(retau, ratio=1.15, cap=0.02, H=1.0):
    """wall-normal cell faces on [0,H] (half channel). first cell top face at y+ = 1 (y+ = retau*y/H);
    geometric ratio exactly `ratio` while spacing < cap*H; then N uniform cells with spacing <= cap*H."""
    d1 = H / retau
    y = [0.0]; d = d1
    while d < cap * H:
        y.append(y[-1] + d); d *= ratio
    # cells so far all have spacing < cap; remaining uniform
    rem = H - y[-1]
    n = int(np.ceil(rem / (cap * H) - 1e-12))
    ys = y[-1] + rem * np.arange(1, n + 1) / n
    return np.array(y[:-1] + [y[-1]] + list(ys)) if False else np.concatenate([np.array(y), ys])

def refine(faces, level):
    f = faces
    for _ in range(level - 1):
        m = 0.5 * (f[1:] + f[:-1])
        g = np.empty(2 * len(f) - 1); g[0::2] = f; g[1::2] = m; f = g
    return f

def write_case(outdir, model, row, level, mach=0.05, cfl=20.0, ncyc=1000, irest=0,
               lx=0.1, extra_keys='', nsub=None):
    retau, ubc = ROWS[row]
    ut = mach / ubc                      # u_tau (a_inf units)
    force = ut * ut
    mu = ut / retau
    reue = mach / mu                     # per unit length
    faces = refine(g1_faces(retau), level)
    nk = len(faces); nj = NJ; ni = 2
    os.makedirs(outdir, exist_ok=True)
    xx = np.linspace(0, lx, nj)
    X = np.empty((nk, nj, ni)); Y = np.empty_like(X); Z = np.empty_like(X)
    for i in range(ni):
        for j in range(nj):
            X[:, j, i] = xx[j]; Y[:, j, i] = -float(i); Z[:, j, i] = faces
    def rec(b): return struct.pack('i', len(b)) + b + struct.pack('i', len(b))
    with open(os.path.join(outdir, 'chan.p3dbin'), 'wb') as o:
        o.write(rec(struct.pack('i', 1))); o.write(rec(struct.pack('3i', ni, nj, nk)))
        o.write(rec(np.concatenate([X.ravel(), Y.ravel(), Z.ravel()]).astype('<f8').tobytes()))
    iv = MODELS[model]
    kref = 2.25e-7 * mach ** 2           # k_inf = 2.25e-7 U_b^2 (design s6), U_b ~ mach
    keys = 'ifullns 1\nxdir_only_source %.12e\nedvislim 100000.\n' % force
    if model == 'sa':
        keys += 'tur10 %.6f\n' % float(os.environ.get('SA_TUR10', 0.2 * retau))
    else:
        if os.environ.get('INIT', 'eq') == 'design':
            keys += 'tur20 %.10e\neddy_visc_inf 0.009\n' % kref
        else:   # equilibrium-like initial field (see report): k0 = u_tau^2, mu_t/mu = 0.07 Re_tau
            keys += 'tur20 %.10e\neddy_visc_inf %.6f\n' % (ut * ut, 0.07 * retau)
        if model == 'w06':
            keys += 'i_wilcox06 1\n'
    keys += extra_keys + ('\n' if extra_keys and not extra_keys.endswith('\n') else '')
    inp = f"""I/O FILES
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
    half channel {model} row {row} level {level}
     XMACH     ALPHA      BETA  REUE,MIL   TINF,DR     IALPH    IHSTRY
 {mach:.8f}    00.000       0.0  {reue/1e6:.10e}     540.0         0         0
      SREF      CREF      BREF       XMC       YMC       ZMC
   2.00000   2.00000    1.0000   0.00000      0.00      0.00
        DT     IREST   IFLAGTS      FMAX     IUNST    CFLTAU
 {-cfl:8.3f}  {irest:8d}       000   05.0000         0 {CFLTAU:7.1f}
     NGRID   NPLOT3D    NPRINT    NWREST      ICHK       I2D    NTSTEP       ITA
        -1         1         1      {ncyc:5d}         0         1         1         1
       NCG       IEM  IADVANCE    IFORCE  IVISC(I)  IVISC(J)  IVISC(K)
         {NCG:1d}         0         0       001         0   {iv:7d}   {iv:7d}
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
                   1.000        0.
KDIM: GRID   SEGMENT    BCTYPE      ISTA      IEND      JSTA      JEND     NDATA
         1         1      1001         0         0         0         0         0
      MSEQ    MGFLAG    ICONSF       MTT      NGAM
         1         {1 if NCG>0 else 0}         0         0        02
      ISSC EPSSSC(1) EPSSSC(2) EPSSSC(3)      ISSR EPSSSR(1) EPSSSR(2) EPSSSR(3)
         0       0.3       0.3       0.3         0       0.3       0.3      0.3
      NCYC    MGLEVG     NEMGL     NITFO
{ncyc:10d}         {NCG+1}        00       000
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
    open(os.path.join(outdir, 'cfl3d.inp'), 'w').write(inp)
    meta = dict(model=model, row=row, level=level, retau=retau, ub_centre=ubc, mach=mach, u_tau=ut,
                force=force, mu=mu, reue=reue, nk=nk, nj=nj, cfl=cfl, lx=lx,
                dz1=float(faces[1] - faces[0]), yplus1=float((faces[1] - faces[0]) * retau),
                ncells=nk - 1)
    json.dump(meta, open(os.path.join(outdir, 'meta.json'), 'w'), indent=1)
    return meta

if __name__ == '__main__':
    for r in ROWS:
        f = g1_faces(ROWS[r][0]); d = np.diff(f)
        print(r, 'G1 cells', len(d), 'dz1', d[0], 'y+1', d[0] * ROWS[r][0], 'max ratio', (d[1:] / d[:-1]).max(), 'uniform d', d[-1])
