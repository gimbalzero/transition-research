#!/usr/bin/env bash
# boxes.sh DIR : all my made-up boxes, four at a time, one core each. Finished files are kept, so it can be started again.
set -eu
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 OUTD=$1; mkdir -p "$OUTD"
one() { [ -f "$OUTD/$4.ok" ] || { nice -n 5 python made_box.py "$1" "$2" "$3" "$OUTD/$4.npz" && touch "$OUTD/$4.ok"; }; }; export -f one
{ echo "linear 1 6 lin_1"; for i in 1 3; do echo "carry $i 2 car_$i"; done; for i in $(seq 0 15); do echo "gauss $((100 + 9 * i)) 9 gau_$i"; done
  for i in 1 2 3 4; do for k in step shear grid base; do echo "paired-$k $i 1 ${k}_$i"; done; done; } | xargs -P 4 -L 1 bash -c 'one "$@"' _
echo "ALL BOXES DONE"
