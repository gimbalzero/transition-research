#!/bin/bash
# Runs of carry_lines.md, only after a judge has opened the gate. run_carry.sh DIR ; saves every 50 units, resumes.
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MALLOC_MMAP_THRESHOLD_=1000000000 MALLOC_TRIM_THRESHOLD_=2000000000
D=$1; mkdir -p $D; cd "$(dirname "$0")/.."
cat <<J | xargs -P 4 -I{} sh -c 'python programs/carry.py --T 1200 {}'
--N 48 --seed 5 --out $D/f48_5
--N 48 --seed 5 --xmean --out $D/b48_5
--N 32 --seed 3 --out $D/f32_3
--N 32 --seed 4 --out $D/f32_4
--N 32 --seed 3 --xmean --out $D/b32_3
--N 32 --seed 4 --xmean --out $D/b32_4
J
echo CARRY DONE
