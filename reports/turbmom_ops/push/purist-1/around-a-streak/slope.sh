#!/usr/bin/env bash
# One slope of the held streak at net 20 on its own machine: slope.sh <slope> <work dir>. Safe to start again: it goes on from its last save.
set -e; here=$(cd "$(dirname "$0")" && pwd); s=$1; mkdir -p "$2"; cd "$2"
[ -x ./around ] || { cp "$here/first/around_fast.cpp.txt" around.cpp; g++ -O3 -march=native -ffast-math -fopenmp -mprefer-vector-width=512 -o around around.cpp; }
[ -e done ] && exit 0
[ -e out.txt ] && mv out.txt out.part.$(date +%s)
NX=3 NY=2 OMP_NUM_THREADS=4 CKP=save.ck CKE=60 ./around "$s" 20 .15 54 90 1 .0166667 > out.txt 2>> log.txt && touch done
