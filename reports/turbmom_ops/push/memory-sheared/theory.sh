#!/usr/bin/env bash
# theory.sh SET DIR OUTDIR THREADS : the theories' side for one finished set, own spectrum, two age steps, three clocks. Skips what is there.
set -eu
cd "$(dirname "$0")"; s=$1; d=$2; o=$3; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=$4; mkdir -p "$o"; nu=0.0169; [ "$s" = C ] && nu=0.0118
for sub in 1 2; do for c in 1.0 0.7 1.4; do f=$o/${s}_${sub}_$c.npz; [ -f "$f" ] || { nice -n 10 python predict.py 96 $nu 0.48 10 0.5 "$d/$s/w_*.npz" "$f.tmp.npz" $sub $c 2>/dev/null; mv "$f.tmp.npz" "$f"; }; done; done
