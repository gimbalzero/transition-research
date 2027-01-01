#!/usr/bin/env bash
# budget.sh <slope> <draws> <work dir>: exact held flow with its budget by size. Start again to go on from the saves.
set -e; here=$(cd "$(dirname "$0")" && pwd); s=$1; n=$2; mkdir -p "$3"; cd "$3"
[ -x ./exact ] || { cp "$here/exact.cpp.txt" exact.cpp; g++ -O3 -march=native -ffast-math -fopenmp -o exact exact.cpp; }
[ -e e$s.done ] && exit 0
HELD=1 HS=$s CKEVERY=200 NX=3 NY=2 OMP_NUM_THREADS=4 ./exact 1 0 .04 20 .025 75 30 $n 72 e$s .0166667 > e$s.log 2>&1 && touch e$s.done
