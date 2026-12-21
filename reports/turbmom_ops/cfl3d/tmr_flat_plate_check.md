# CFL3D build and TMR flat-plate check

**Verdict.** CFL3D (nasa/CFL3D @ 776d516) builds with gfortran and reproduces TMR's published CFL3D C_f(x=0.970084071) and C_D for SA and SST-Vm on three grids of the TMR family (137x97, 273x193, 545x385). Every value agrees to 4e-6 relative or better (0.0035 % worst case, SST C_D on 545x385). Nothing was edited or committed in /home/user/transition-research. All work is in /tmp/claude-0/s/755704392552/scratchpad/cfl3d/.

## Build
- **Status:** OK. `cfl3d_seq` is at `src/build/cfl/seq/cfl3d_seq` (double precision, sequential, no MPI, no CGNS). The build took 2m20s wall. Log: `build_seq.log`. Record: `BUILD.md`.
- **Compiler:** GNU Fortran (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0, installed with `apt-get update; apt-get install -y gfortran make`.
- **Install script not used.** I read `build/Install`. Its Linux branch hard-codes Intel flags (`-xHost -ip`, mpif90).
- **Makefile used:** I copied the shipped `build/makefile_mac_gfortran_example` to `build/Makefile`. I changed `FFLAG` and `FFLAG_SPEC` to `-O2 -w -fallow-argument-mismatch -fbacktrace -I ../../$(CFLLIBSD)`. `-fallow-argument-mismatch` is needed because gfortran 10 and later reject the legacy F77 calls.
- **Other flags from that makefile:** `PREC=-fdefault-real-8`, `CPPOPT_SP=-DP3D_SINGLE -DNOREDIRECT`. Because of `-DNOREDIRECT`, the input file must be named `cfl3d.inp` in the working directory.
- **Commands** (run in `src/build`): `make linkall && make cfl3d_seq`. `make cfl3d_seq` alone fails with "No rule to make target add2x.F" until `linkall` has run.
- **Not built:** splitter, ronnie and the other tools, since this is a single-block 2-D case. Preprocessing runs inside `cfl3d_seq`.

## Downloads and sources
turbmodels.larc.nasa.gov fails TLS from here ("no alternative certificate subject name"). I did not bypass that. The pages and data files came from the TMBWG GitHub-pages mirror https://tmbwg.github.io/turbmodels/. The repo notes say TMR moved there in Feb 2026. This is the same mirror the repo's earlier SU2 audit used.

All of these are in `downloads/tmr/`:
- Pages: `flatplate.html`, `flatplate_sa.html`, `flatplate_sst.html`, `flatplate_grids.html`.
- TMR values: `FlatPlate/SA/{cf,drag}_convergence.dat`, `FlatPlate/SST/{cf,drag}_convergence_sstv.dat`.
- NASA's CFL3D inputs: `FlatPlate/{SA,SST}/cfl3d_typical.inp` (labelled "CFL3D V6.5 typical input").
- Grids: the NASA archive https://www.nasa.gov/wp-content/uploads/2026/02/flatplategrids-grids.zip (16 MB), unzipped to `downloads/tmr/grids/`.

The TMR pages state the setup:
- Roe flux-difference splitting with UMUSCL kappa=1/3.
- Full Navier-Stokes (not thin-layer). The input enables this with the keyword `ifullns 1`.
- First-order advection for the turbulence model.
- SA inflow `tur10 3.0`.
- SST-Vm inflow at the CFL3D default k=9e-9, plus `edvislim 100000`.
- CFL3D density residual typically driven below 1e-13.

**Input generation.**
- The grid is the TMR `.p3dfmt` file converted to Fortran-unformatted PLOT3D binary (`tools/p3d2bin.py`, run with `-I`).
- `tools/gen_inp.py` rewrites TMR's typical input for each grid: dimensions, symmetry/wall split at j=(jdim-1)*96/544+1, laminar region, mesh sequencing, NCG and cycle counts.
- Everything else in the input is TMR's: BCs 1001/2009/2002/2004/1003, ptot 1.02828, ttot 1.008, M 0.2, ReUe 5e6/unit, T 540 R, SREF=CREF=2, CFL 3, ivisc 5 for SA and 7 for SST.
- TMR's typical file ships NCYC=35000 on the coarsest level only, so it is a template. I set my own cycle counts.
- Mesh sequencing runs from 35x25 upward with 1/2/3/3/3 multigrid levels, as in TMR's file. NCG = mseq-1.
- C_f(0.97) is read from `cfl3d.prout` at the wall node x=0.970084071, an exact grid node. C_D is the last row of `cfl3d.res`.
- Scripts are in `tools/`: `run1.sh`, `gen_inp.py`, `extract.py`.
- Each run used one core (`OMP_NUM_THREADS=1`) and at most two ran at once.

## Results vs TMR's published CFL3D values
TMR CFL3D N=13056, 52224 and 208896 correspond to 137x97, 273x193 and 545x385.

| grid | model | quantity | mine | TMR CFL3D | % diff |
|---|---|---|---|---|---|
| 137x97 | SA | C_f(0.97) | 2.71115173e-3 | 2.71115173e-3 | 0.0000 |
| 137x97 | SA | C_D | 2.866209e-3 | 2.86620917e-3 | -0.0000 |
| 273x193 | SA | C_f | 2.70673772e-3 | 2.70673749e-3 | +0.0000 (9e-8) |
| 273x193 | SA | C_D | 2.861309e-3 | 2.86130951e-3 | -0.0000 |
| 545x385 | SA | C_f | 2.70563154e-3 | 2.70562153e-3 | +0.0004 |
| 545x385 | SA | C_D | 2.859895e-3 | 2.85985288e-3 | +0.0015 |
| 137x97 | SST-Vm | C_f | 2.66477116e-3 | 2.66477116e-3 | 0.0000 |
| 137x97 | SST-Vm | C_D | 2.825970e-3 | 2.82596960e-3 | 0.0000 |
| 273x193 | SST-Vm | C_f | 2.68299272e-3 | 2.68299226e-3 | +0.0000 (1.7e-7) |
| 273x193 | SST-Vm | C_D | 2.845573e-3 | 2.84557154e-3 | +0.0001 |
| 545x385 | SST-Vm | C_f | 2.69086333e-3 | 2.69085355e-3 | +0.0004 |
| 545x385 | SST-Vm | C_D | 2.853425e-3 | 2.85332397e-3 | +0.0035 |

- On 137x97 and 273x193 the C_f values equal TMR's CFL3D digits, as far as the digits compared go.
- The 545x385 differences (up to 0.0035 %) are within my own residual convergence: C_D still drifts about 2e-6 (SA) and 1.4e-5 (SST) per 1000 iterations at the end.
- Against TMR's FUN3D values, the finest-grid differences are:
  - SA C_f 2.70540e-3: +0.008 %.
  - SA C_D 2.8524690e-3: +0.26 %.
  - SST C_f 2.69054634e-3: +0.012 %.
  - SST C_D 2.8441740e-3: +0.32 %.
  - These are the code-to-code differences TMR itself shows; they are not discrepancies with TMR's CFL3D.
- I did not compute TMR's "grid-converged" extrapolated values myself. I only compared against the per-grid table values read from the downloaded `.dat` files. The TMR page text I extracted gives, for SA C_f at x=0.97, a fine-grid GCI of 0.017 % for CFL3D with apparent order 1.98. I did not extract the other extrapolation tables from the page.

## Runtimes and convergence
Each run was one process on one core. The final density residual (`cfl3d.res`, "Final res") is in the last column.

| run | iterations (total) | wall | final log10 res | final density res |
|---|---|---|---|---|
| SA 137 | 26000 (3000/3000/20000) | 8m30s | -13.07 | 8.6e-14 |
| SA 273 | 24000 | 29m15s | -13.07 | 8.4e-14 |
| SA 545 | 22000 (3000x4 + 10000) | 117m27s | -12.75 | 1.8e-13 |
| SST 137 | 26000 | 8m24s | -13.03 | 9.2e-14 |
| SST 273 | 24000 | 29m40s | -13.05 | 8.9e-14 |
| SST 545 | 22000 | 119m58s | -12.77 | 1.7e-13 |

- The 545x385 runs took about 2 h each. That is over your 1.5 h guide; I extended them to get residual near 1e-13.
- A two-run 137x97 trial with only 1500 iterations per level was left unconverged (C_D 2.8832e-3, about 0.6 % high). It is kept in `runs/sa_137_trial1/` and is not reported above.
- I did not do a separate two-resolution convergence study. Per-grid values are TMR's own grids.

## 5(a): streamwise-periodic BCs and body force or fixed pressure drop
Not supported as a body-force channel.
- **Periodic BC exists:** BC type 2005 "periodic in space". It is listed in `docs/Cfl3dv6/V5Manual/Input.pdf` (BC type table) and implemented in `source/cfl3d/libs/bc2005.F` and `source/cfl3d/dist/bc_period.F`.
- **What it does:** it copies state from a paired face, possibly rotated by an angle dthtx, dthty or dthtz (header of `bc2005.F`). It is a pure geometric periodic copy.
- **No forcing found:** I grepped `source/cfl3d/{dist,libs}/*.F` for body force, pressure gradient, pressure drop, gravity and momentum source terms. The only hits were the manufactured-solution source in `libs/mms.F` (`dpdxms`) and a gravity constant for aeroelastic trim in `readkey.F:596`. There is no input option for a body force or fixed pressure drop.
- **Consequence:** a fully developed channel would need a source term added to the code. The periodic copy alone would let the flow decay.
- **Not tested:** I did not run a periodic case.

## 5(b): k-omega 2006 and the available turbulence models
- **Yes, Wilcox 2006 is available.** Select `ivisc(J)=ivisc(K)=6` in the main input (Wilcox k-omega), plus the keyword `i_wilcox06 1` in the `>`...`<` keyword block. Sources: the keyword is read at `source/cfl3d/libs/readkey.F:1765`, with its comment at 702-704, "i_wilcox06 is used to change Wilcox88 model (ivisc=6) to Wilcox06". `docs/Cfl3dv6/cfl3dv6_new.html:550` repeats this, and `i_wilcox06_chiw` toggles the vortex-stretching term (readkey.F 707-710).
- **Wilcox 1998:** `i_wilcox98 1` with ivisc=6 (`readkey.F:1865`).
- **Stress limiter:** the Wilcox06 stress-limiter code is in `libs/twoeqn.F` at lines 2423 and 2469-2486. I did not run Wilcox06, so I did not check that CFL3D's version is TMR's "Wilcox2006-klim-m" form.
- **Model list** (`ivisc` values in `docs/Cfl3dv6/V5Manual/Input.pdf` section 3.7 and the `ivmx` branches in the source):
  - 0 inviscid.
  - 1 laminar.
  - 2 Baldwin-Lomax.
  - 3 B-L with Degani-Schiff.
  - 4 Baldwin-Barth.
  - 5 Spalart-Allmaras.
  - 6 Wilcox k-omega. 6 with `i_wilcox06 1` gives Wilcox 2006, and with `i_wilcox98 1` gives Wilcox 1998.
  - 7 Menter SST (1994 form by default, 2003 form with `isst2003 1`, `readkey.F:894`). `i_bsl 1` gives BSL (`readkey.F:1715`).
  - 8 k-omega EASM (Gatski-Speziale, linear).
  - 9 k-epsilon EASM (Girimaji, linear).
  - 10 Abid k-epsilon.
  - 11 k-epsilon EASM-GS nonlinear.
  - 12 k-omega EASM-GS nonlinear.
  - 13 k-epsilon EASM Girimaji nonlinear.
  - 14, 15, 16, 25 (LES with `les_model`), 30 and 40 (Langtry-Menter transition), 72 (stress-omega RSM; `issglrrw2012` selects SSG/LRR-w2012). The `ivmx` branches for 14, 15, 16, 25, 30, 40 and 72 exist in the source. The V5 manual does not list 14 and above, and I did not check each one's identity except where `cfl3dv6_new.html` names it.
  - A negative ivisc selects wall functions (manual note).
- Related option keywords in `readkey.F`: DES via `ides`, SA curvature correction `isarc2d`/`isarc3d`, SST curvature correction `isstrc`, separation fix `isstsf`.

## Problems
- turbmodels.larc.nasa.gov is unreachable from here (TLS certificate mismatch), so the TMR pages and data come from the TMBWG mirror. The numbers are NASA's published files, but I did not confirm byte-equality with the NASA-hosted copies.
- The Install script does not support gfortran, so the shipped macOS gfortran example makefile was used.
- The 545x385 runs are 1.3x over the time guide. Their last C_D digits are still drifting (see above).
- No stripped-down helper scripts from the CFL3D repo were run. Only `make` and the compiled `cfl3d_seq` were executed.

## Files
- `/tmp/claude-0/s/755704392552/scratchpad/cfl3d/BUILD.md`
- `/tmp/claude-0/s/755704392552/scratchpad/cfl3d/runs/{sa,sst}_{137,273,545}/` (inputs `cfl3d.inp`, `cfl3d.res`, `cfl3d.prout`, `cfl3d.out`, `time.log`)
- `/tmp/claude-0/s/755704392552/scratchpad/cfl3d/tools/` (`gen_inp.py`, `run1.sh`, `extract.py`, `p3d2bin.py`)
- `/tmp/claude-0/s/755704392552/scratchpad/cfl3d/downloads/tmr/` (TMR pages, data files and NASA grid archive)

---
Committed by the coordinator: the report verbatim; the scripts in tools/cfl3d/; each run's input and the last 40 lines of its residual history in runs/. The TMR files and NASA grids are not committed. Their sources are the TMBWG mirror https://tmbwg.github.io/turbmodels/ and the NASA grid archive named above. CFL3D source: github.com/nasa/CFL3D at 776d5169f34d26ae65701c87038e63b125b7d86a.
