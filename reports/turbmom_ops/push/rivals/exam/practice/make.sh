#!/bin/sh
# usage: sh make.sh OUTDIR   (run from anywhere inside the repository). Builds the practice net and the example form in OUTDIR.
set -e
R=$(git rev-parse --show-toplevel)/reports/turbmom_ops/push; H=$R/rivals/exam/practice; mkdir -p "$1"; cd "$1"
cp "$R/many-waves/programs/build.py.txt" build.py
for f in mw.py pairs.py pk.c; do cp "$R/many-waves/run/$f.txt" $f; done
cp "$H/pairs_form.py.txt" pairs_form.py; cp "$H/net.py.txt" net.py
gcc -O3 -march=native -ffast-math -shared -fPIC -o libpk.so pk.c
python net.py practice_S4.npz; python net.py practice_signs.npz signs; python net.py practice_dead.npz dead
echo "now: OMP_NUM_THREADS=1 python pairs_form.py practice_S4.npz out.npz 0 0"
