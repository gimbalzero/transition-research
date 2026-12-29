#!/bin/bash
# does the full runs, checks line 4 (a missing or broken run fails; nets 24 and 32 within 5%), then starts the copies; saves every 50 time units and resumes
R=$1; cd "$(dirname "$0")/.."; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for s in 1 2; do for N in 24 32; do python programs/copies.py --N $N --nu .053333 --seed $s --T 1500 --out $R/full_${N}_.053333_$s & done; done; wait
python programs/read.py 100 $R/full_*053*.npz | tee logs/full.log.txt
python - <<'P' || { echo "NET CHECK FAILED"; exit 1; }
import re,sys
a={24:[],32:[]}
for l in open("logs/full.log.txt"):
    m=re.match(r"full_(\d+)_\S+ .*? A ([\d.]+)",l)
    if m: a[int(m[1])].append(float(m[2]))
x,y=[sum(v)/len(v) for v in a.values()]; print("net check: A",x,y,"ratio",x/y); sys.exit(not (abs(x/y-1)<=.05 and all(len(v)==2 for v in a.values())))
P
for c in "8 1" "8 2" "16 1" "16 2"; do set -- $c; python programs/copies.py --N 24 --nu .053333 --M $1 --seed $2 --T 600 --out $R/copies_$1_$2 & done; wait; echo ALL DONE
