#!/bin/bash
# the runs with copies: only after a judge has cleared page.md and lines.md. Saves every 50 time units and resumes.
R=$1; cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for c in "8 1" "8 2" "16 1" "16 2"; do set -- $c; python programs/copies.py --N 24 --nu .053333 --M $1 --seed $2 --T 600 --out $R/copies_$1_$2 & done; wait; echo COPIES DONE
