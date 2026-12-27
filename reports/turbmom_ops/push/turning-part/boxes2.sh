#!/usr/bin/env bash
# boxes2.sh DIR : the two follow-up runs of compare2.py, four at a time, one core each
set -eu
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 OUTD=$1
one() { [ -f "$OUTD/$4.ok" ] || { python made_box.py "$1" "$2" "$3" "$OUTD/$4.npz" && touch "$OUTD/$4.ok"; }; }; export -f one
{ echo "fine 1 2 fin_1"; echo "fine 3 2 fin_3"; for i in $(seq 0 15); do echo "early $((1000 + 15 * i)) 15 ear_$i"; done; } | xargs -P 4 -L 1 bash -c 'one "$@"' _
echo "ALL BOXES DONE"
