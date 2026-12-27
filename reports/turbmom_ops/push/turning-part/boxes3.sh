#!/usr/bin/env bash
# boxes3.sh DIR : the run of compare3.py, four processes, one core each
set -eu
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
seq 0 3 | xargs -P 4 -I{} bash -c 'python made_box.py half $((1000 + 15 * {})) 15 "'"$1"'/hal_{}.npz"'
echo "ALL BOXES DONE"
