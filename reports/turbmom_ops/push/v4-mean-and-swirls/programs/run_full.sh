#!/bin/bash
# the four full runs of lines.md.  run_full.sh RUNDIR
R=$1; cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for s in 1 2; do for N in 24 32; do python programs/copies.py --N $N --nu .053333 --seed $s --T 1500 --out $R/full_${N}_.053333_$s & done; done; wait
