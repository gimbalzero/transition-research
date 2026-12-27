#!/usr/bin/env bash
# Form 1c without its cut on box D: the runs of condition N3 (plan_scale.md), settings of C2, in a folder of their own.  Once; not beside another chain.
#   tools/exact_check_uncut_chain.sh SUMS OUT HASHES
set -eu
cd "$(dirname "$0")/.."
SUMS=$1 OUT=$2
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
t="python tools/exact_check_uncut.py"
echo "commit $(git rev-parse --short HEAD) $(date -u +%FT%TZ)"
$t prepare "$SUMS" "$OUT" "$3"
f() { echo "== $1 $(date -u +%FT%TZ)"; $t form "$OUT" --name "$@"; }
side="--first 0.005 --ratio 1.21"
f main --Nv 48
f ages --Nv 48 $side
f border5 --Nv 48 $side --border 1e-5
f border7 --Nv 48 $side --border 1e-7
f modes --Nv 64 $side
for g in 0 1 2 3 4; do f left$g --Nv 48 $side --leave $g; done
echo "all runs done $(date -u +%FT%TZ)"
