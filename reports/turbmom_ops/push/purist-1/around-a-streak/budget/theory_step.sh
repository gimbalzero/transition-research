#!/usr/bin/env bash
# theory_step.sh <slope> <save.ck of the settled run at t = 90> <work dir>: one net period more, with the budget by size.
set -e; here=$(cd "$(dirname "$0")" && pwd); s=$1; k=$(realpath "$2"); mkdir -p "$3"; cd "$3"
cp "$here/theory.cpp.txt" theory.cpp; g++ -O3 -march=native -ffast-math -fopenmp -mprefer-vector-width=512 -o theory theory.cpp
cp "$k" t.ck; BUD=1 NX=3 NY=2 OMP_NUM_THREADS=4 CKP=t.ck CKE=100000 ./theory "$s" 20 .15 54 91.5 1 .0166667 > theory$s.txt; rm -f t.ck
