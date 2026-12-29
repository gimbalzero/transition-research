#!/bin/bash
# Lines, second edition. Only after a judge has opened the gate. run_copies.sh RUNDIR END ; saves every 50 time units, resumes.
R=$1; T=${2:-1000}; cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cat <<J | xargs -P 4 -I{} sh -c 'python programs/copies.py --nu .053333 --T '$T' {}'
--N 24 --M 16 --seed 1 --out $R/c16_1
--N 32 --M 8 --seed 1 --out $R/c8_1_32
--N 24 --M 8 --seed 1 --cfl .7 --out $R/c8_1_half
--N 24 --M 8 --seed 1 --out $R/c8_1
--N 24 --M 8 --seed 2 --out $R/c8_2
--N 24 --M 8 --seed 1 --spread 3 --out $R/c8_1_big
--N 24 --seed 1 --xmean --out $R/base_1
--N 24 --seed 2 --xmean --out $R/base_2
J
echo COPIES DONE
