# CFL3D build record
- Source: https://github.com/nasa/CFL3D @ 776d5169f34d26ae65701c87038e63b125b7d86a (HEAD "Merge branch 'master'"), cloned to src/.
- Packages: `apt-get update; apt-get install -y gfortran make` -> GNU Fortran (Ubuntu 13.3.0-6ubuntu2~24.04.2) 13.3.0.
- build/Install was read and NOT used: its Linux branch hard-codes Intel flags (-xHost -ip, mpif90). Instead
  `cp build/makefile_mac_gfortran_example build/Makefile` (shipped example, gfortran, -fdefault-real-8, -DNOREDIRECT) and edited
  FFLAG/FFLAG_SPEC to: `-O2 -w -fallow-argument-mismatch -fbacktrace -I ../../$(CFLLIBSD)`.
  (-fallow-argument-mismatch is needed by gfortran >= 10 for legacy F77 calls.)
- Commands (cd src/build): `make linkall && make cfl3d_seq`  (log: build_seq.log; 2m20s wall). Result: build/cfl/seq/cfl3d_seq
  (double precision, sequential, no MPI, no CGNS). splitter/precfl3d/ronnie not built (single-block 2-D case; precfl3d runs inside cfl3d_seq).
- -DNOREDIRECT build: the input file must be named cfl3d.inp in the cwd.
